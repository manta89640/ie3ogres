"""SSD script text form: one statement per line, inline expressions, `{ }` blocks, `&` for wait=0.

The tree between text and the flat instruction list is plain JSON, which the editor's structured view edits:
  statement {"op": int, "wait": 0|1, "args": [arg, ...]}      block {"block": [node, ...]}
  bank-only message {"text": [main, ruby...]}
  arg {"int": n} {"fixed": x} {"str": s, "size"?: n} {"var": "L3"} {"ptr": "G1"} {"expr": statement} {"raw": [type, n]}
      {"msg": [main, ruby...], "fit"?: 7|9, "zero"?: true}
"size" is the byte length of a string entry the original compiler did not lay out canonically; "fit" and "zero"
reproduce its layout of message reference strings (see message.py).
"""

import json
import re

from . import message, opcodes
from .ssd import ENCODING, FX_ONE, T_EXPR, T_FIXED, T_INT, T_PTR, T_STRING, T_VAR, VAR_FILE, VAR_GLOBAL, Inst, StrEntry, entry_bytes

BLOCK_OPEN = 0x6001
BLOCK_CLOSE = 0x6002
VAR_PREFIX = {0: "L", VAR_GLOBAL: "G", VAR_FILE: "F"}
PREFIX_VAR = {v: k for k, v in VAR_PREFIX.items()}
INDENT = "    "


class ScriptSyntaxError(ValueError):
    def __init__(self, line: int, message: str):
        super().__init__(f"line {line}: {message}")
        self.line = line


def var_name(value: int) -> str | None:
    kind, index = value & ~0xFFFF, value & 0xFFFF
    return f"{VAR_PREFIX[kind]}{index}" if kind in VAR_PREFIX else None


def var_value(name: str) -> int:
    return PREFIX_VAR[name[0]] | int(name[1:])


# flat instructions <-> tree

def plain_string_node(value) -> dict:
    if not isinstance(value, StrEntry):
        return {"str": value}
    raw = value.raw
    text = raw.partition(b"\0")[0]
    node = {"str": text.decode(ENCODING), "size": len(raw)}
    tail = raw[len(text) + 1 :].rstrip(b"\0")
    if tail:
        node["tail"] = tail.hex()
    return node


def string_nodes(insts: list[Inst], bank: bytes | None) -> tuple[dict, list]:
    """Argument nodes for every string, keyed by (instruction, argument), and the bank's unreferenced messages."""
    nodes, pos = {}, 0
    for index, inst in enumerate(insts):
        for n, (arg_type, value) in enumerate(inst.args):
            if arg_type != T_STRING:
                continue
            node = None
            raw = entry_bytes(value)
            ref = raw.partition(b"\0")[0]
            match = message.REF.fullmatch(ref) if bank is not None else None
            if match and int(match.group(1)) == pos and pos + int(match.group(2)) <= len(bank):
                entries = message.split_entries(bank, pos, pos + int(match.group(2)))
                for fit, zero in message.ref_layouts() if entries else ():
                    if message.ref_raw(ref, entries[0], fit, zero) == raw:
                        node = {"msg": entries}
                        if fit != message.FIT_DEFAULT:
                            node["fit"] = fit
                        if zero:
                            node["zero"] = True
                        pos += int(match.group(2))
                        break
            nodes[index, n] = node or plain_string_node(value)
    trailing = [{"text": []}] if bank == b"" else []
    if bank is not None and pos < len(bank):
        entries = message.split_entries(bank, pos, len(bank))
        if entries is None:
            raise ValueError(f"message bank bytes from {pos} are not referenced in order")
        trailing = [{"text": entries} for entries in message.group_messages(entries)]
    return nodes, trailing


def tree_from_insts(insts: list[Inst], bank: bytes | None = None) -> list:
    position = 0
    strings, trailing = string_nodes(insts, bank)

    def statement() -> dict:
        nonlocal position
        inst = insts[position]
        position += 1
        args = []
        index = position - 1
        for n, (arg_type, value) in enumerate(inst.args):
            if arg_type == T_EXPR and value == position + 1:
                args.append({"expr": statement()})
            elif arg_type == T_STRING:
                args.append(strings[index, n])
            elif arg_type in (T_INT, T_FIXED):
                args.append({{T_INT: "int", T_FIXED: "fixed"}[arg_type]: value / FX_ONE if arg_type == T_FIXED else value})
            elif arg_type in (T_VAR, T_PTR) and var_name(value):
                args.append({"var" if arg_type == T_VAR else "ptr": var_name(value)})
            else:
                args.append({"raw": [arg_type, value]})
        return {"op": inst.op, "wait": inst.wait, "args": args}

    def block_args_canonical(inst, depth, partner):
        return inst.wait == 1 and inst.args == [(T_INT, depth), (T_INT, partner)]

    def nodes(depth: int) -> list:
        out = []
        while position < len(insts):
            inst = insts[position]
            if inst.op == BLOCK_CLOSE and inst.args and inst.args[0] == (T_INT, depth - 1) and depth > 0:
                return out
            if inst.op == BLOCK_OPEN and canonical_block(position, depth):
                advance()
                body = nodes(depth + 1)
                advance()
                out.append({"block": body})
                continue
            out.append(statement())
        return out

    def advance():
        nonlocal position
        position += 1

    def canonical_block(at: int, depth: int) -> bool:
        inst = insts[at]
        if len(inst.args) != 2 or inst.args[1][0] != T_INT:
            return False
        close = inst.args[1][1] - 1
        return (0 <= close < len(insts) and insts[close].op == BLOCK_CLOSE
                and block_args_canonical(inst, depth, close + 1) and block_args_canonical(insts[close], depth, at + 1))

    tree = nodes(0)
    if position != len(insts):
        raise ValueError(f"unbalanced block close at instruction {position + 1}")
    return tree + trailing


def string_arg(arg: dict):
    text = str(arg["str"])
    if "size" not in arg:
        return text
    data, size = text.encode(ENCODING), int(arg["size"])
    if "tail" in arg:
        data += b"\0" + bytes.fromhex(arg["tail"])
    if len(data) > size:
        raise ValueError(f"string {text!r} does not fit in its {size}-byte entry")
    return StrEntry(data + bytes(size - len(data)))


def insts_from_tree(tree: list) -> list[Inst]:
    insts, bank = insts_and_bank(tree)
    if bank is not None:
        raise ValueError("message literals need a message bank (event and match scripts only)")
    return insts


def insts_and_bank(tree: list) -> tuple[list[Inst], bytes | None]:
    insts: list[Inst] = []
    texts: list[tuple[int, list[str]]] = []

    def statement(node: dict):
        index = len(insts)
        inst = Inst(node["op"], node.get("wait", 1), [])
        insts.append(inst)
        for arg in node["args"]:
            kind, value = next(iter(arg.items()))
            if kind == "msg":
                inst.args.append((T_STRING, message.MessageRef(list(value), arg.get("fit", message.FIT_DEFAULT), bool(arg.get("zero")))))
            elif kind == "str":
                inst.args.append((T_STRING, string_arg(arg)))
            elif kind == "expr":
                inst.args.append((T_EXPR, len(insts) + 1))
                statement(value)
            elif kind == "int":
                inst.args.append((T_INT, int(value)))
            elif kind == "fixed":
                inst.args.append((T_FIXED, round(float(value) * FX_ONE)))
            elif kind in ("var", "ptr"):
                inst.args.append((T_VAR if kind == "var" else T_PTR, var_value(value)))
            elif kind == "raw":
                inst.args.append((int(value[0]), int(value[1])))
            else:
                raise ValueError(f"unknown argument kind {kind}")
        return index

    def nodes(items: list, depth: int):
        for node in items:
            if "text" in node:
                texts.append((len(insts), list(node["text"])))
            elif "block" in node:
                open_index = len(insts)
                insts.append(Inst(BLOCK_OPEN, 1, []))
                nodes(node["block"], depth + 1)
                close_index = len(insts)
                insts.append(Inst(BLOCK_CLOSE, 1, [(T_INT, depth), (T_INT, open_index + 1)]))
                insts[open_index].args = [(T_INT, depth), (T_INT, close_index + 1)]
            else:
                statement(node)

    nodes(tree, 0)
    return insts, message.link(insts, texts)


# tree -> text

def format_fixed(value: float) -> str:
    text = repr(float(value))
    return text if "." in text or "e" in text or "inf" in text else text + ".0"


def format_arg(arg: dict) -> str:
    kind, value = next(iter(arg.items()))
    if kind == "int":
        return str(value)
    if kind == "fixed":
        return format_fixed(value)
    if kind == "str":
        if "size" not in arg:
            return json.dumps(value, ensure_ascii=False)
        tail = f', "{arg["tail"]}"' if "tail" in arg else ""
        return f"{json.dumps(value, ensure_ascii=False)}[{arg['size']}{tail}]"
    if kind == "msg":
        flags = ([message.FIT_FLAGS[arg["fit"]]] if "fit" in arg else []) + ([message.ZERO_FLAG] if arg.get("zero") else [])
        return message.format_message(value) + (f"[{','.join(flags)}]" if flags else "")
    if kind == "var":
        return value
    if kind == "ptr":
        return "&" + value
    if kind == "expr":
        return format_call(value)
    return f"raw({value[0]}, {value[1]})"


def format_call(node: dict) -> str:
    return f"{opcodes.mnemonic(node['op'])}{'' if node['wait'] else '&'}({', '.join(map(format_arg, node['args']))})"


# Argument index of the function number in function headers and call_external, written in hex by event scripts.
FUNCTION_NUMBER_ARGS = {0x3001: 1, 0x3003: 2}


def format_statement(node: dict, hex_functions: bool = False, map_records: bool = False) -> str:
    text = f"op_{node['op']:04x}" if map_records and 0x4000 <= node["op"] < 0x5000 else opcodes.mnemonic(node["op"])
    if node["args"]:
        args = list(map(format_arg, node["args"]))
        index = FUNCTION_NUMBER_ARGS.get(node["op"])
        if hex_functions and index is not None and index < len(args) and node["args"][index].get("int", -1) >= 0:
            args[index] = f"0x{node['args'][index]['int']:04X}"
        text += " " + ", ".join(args)
    if node["wait"] == 0:
        text += " &"
    elif node["wait"] != 1:
        text += f" &{node['wait']}"
    return text


def format_tree(tree: list, header: str = "", hex_functions: bool = False, map_records: bool = False) -> str:
    lines = [f"; {line}" for line in header.splitlines()]

    def emit(items: list, depth: int):
        for node in items:
            if "text" in node:
                lines.append(INDENT * depth + ".text " + message.format_message(node["text"]))
            elif "block" in node:
                if lines and not lines[-1].endswith(("{", "}")) and not lines[-1].lstrip().startswith(";") and lines[-1].startswith(INDENT * depth) and len(lines[-1]) > len(INDENT * depth) and lines[-1][len(INDENT * depth)] != " ":
                    lines[-1] += " {"
                else:
                    lines.append(INDENT * depth + "{")
                emit(node["block"], depth + 1)
                lines.append(INDENT * depth + "}")
            else:
                lines.append(INDENT * depth + format_statement(node, hex_functions, map_records))

    emit(tree, 0)
    return "\n".join(lines) + "\n"


# text -> tree

TOKEN = re.compile(r"""
    (?P<ws>[ \t]+)
  | (?P<comment>;.*)
  | (?P<str>"(?:[^"\\]|\\.)*")
  | (?P<msg>@"(?:[^"\\]|\\.)*")
  | (?P<msglist>@\[)
  | (?P<directive>\.[a-z_]+)
  | (?P<fixed>-?\d+\.\d*(?:[eE][-+]?\d+)?|-?\d+[eE][-+]?\d+)
  | (?P<int>-?(?:0[xX][0-9a-fA-F]+|\d+))
  | (?P<var>[LGF]\d+\b)
  | (?P<name>[a-z_][a-z0-9_]*)
  | (?P<punct>[(),{}&\[\]])
""", re.VERBOSE)


def tokenize(line: str, number: int) -> list[tuple[str, str]]:
    tokens, pos = [], 0
    while pos < len(line):
        match = TOKEN.match(line, pos)
        if not match:
            raise ScriptSyntaxError(number, f"unexpected text {line[pos:pos + 12]!r}")
        kind = match.lastgroup
        if kind == "comment":
            break
        if kind != "ws":
            tokens.append((kind, match.group()))
        pos = match.end()
    return tokens


class LineParser:
    def __init__(self, tokens, number):
        self.tokens, self.pos, self.number = tokens, 0, number

    def peek(self, offset=0):
        index = self.pos + offset
        return self.tokens[index] if index < len(self.tokens) else (None, None)

    def take(self, kind=None, text=None):
        token = self.peek()
        if token[0] is None or (kind and token[0] != kind) or (text and token[1] != text):
            want = text or kind or "more"
            raise ScriptSyntaxError(self.number, f"expected {want}, found {token[1] or 'end of line'}")
        self.pos += 1
        return token

    def error(self, text):
        return ScriptSyntaxError(self.number, text)

    def sjis(self, value: str, text: str) -> str:
        try:
            value.encode(ENCODING)
        except UnicodeEncodeError:
            raise self.error(f"{text} has characters outside Shift-JIS")
        return value

    def message_entries(self, kind, text) -> list[str]:
        if kind == "msg":
            try:
                return [self.sjis(entry, text) for entry in message.from_markup(text[2:-1])]
            except ValueError as error:
                raise self.error(str(error))
        entries = []
        while self.peek() != ("punct", "]"):
            if entries:
                self.take("punct", ",")
            entries.append(self.sjis(json.loads(self.take("str")[1]), text))
        self.take("punct", "]")
        return entries

    def message(self, kind, text) -> dict:
        node = {"msg": self.message_entries(kind, text)}
        if not node["msg"]:
            raise self.error("a message needs a main text")
        if self.peek() == ("punct", "["):
            self.take()
            while True:
                flag = self.take("name")[1]
                if flag in message.FLAG_FITS:
                    node["fit"] = message.FLAG_FITS[flag]
                elif flag == message.ZERO_FLAG:
                    node["zero"] = True
                else:
                    raise self.error(f"unknown message flag {flag}")
                if self.peek() != ("punct", ","):
                    break
                self.take()
            self.take("punct", "]")
        return node

    def op_of(self, name):
        op = opcodes.opcode_of(name)
        if op is None:
            raise self.error(f"unknown op {name}")
        return op

    def wait_marker_next(self) -> bool:
        return self.peek() == ("punct", "&") and self.peek(1)[0] in (None, "int") or self.peek(1) == ("punct", "{") and self.peek() == ("punct", "&")

    def statement(self) -> dict:
        _, name = self.take("name")
        node = {"op": self.op_of(name), "wait": 1, "args": []}
        if self.peek()[0] is not None and self.peek() != ("punct", "{") and not self.wait_marker_next():
            node["args"].append(self.arg())
            while self.peek() == ("punct", ","):
                self.take()
                node["args"].append(self.arg())
        if self.wait_marker_next():
            self.take()
            node["wait"] = int(self.take("int")[1]) if self.peek()[0] == "int" else 0
        return node

    def call(self, name) -> dict:
        node = {"op": self.op_of(name), "wait": 1, "args": []}
        if self.peek() == ("punct", "&"):
            self.take()
            node["wait"] = 0
        self.take("punct", "(")
        if self.peek() != ("punct", ")"):
            node["args"].append(self.arg())
            while self.peek() == ("punct", ","):
                self.take()
                node["args"].append(self.arg())
        self.take("punct", ")")
        return node

    def arg(self) -> dict:
        kind, text = self.take()
        if kind == "int":
            value = int(text, 0)
            if not -0x80000000 <= value <= 0xFFFFFFFF:
                raise self.error(f"{text} does not fit in 32 bits")
            return {"int": value - (1 << 32) if value > 0x7FFFFFFF else value}
        if kind == "fixed":
            value = float(text)
            if round(value * FX_ONE) / FX_ONE != value:
                raise self.error(f"{text} is not a multiple of 1/4096")
            if not -0x80000000 <= round(value * FX_ONE) <= 0x7FFFFFFF:
                raise self.error(f"{text} is out of fx32 range")
            return {"fixed": value}
        if kind == "str":
            node = {"str": self.sjis(json.loads(text), text)}
            if self.peek() == ("punct", "["):
                self.take()
                node["size"] = int(self.take("int")[1], 0)
                if self.peek() == ("punct", ","):
                    self.take()
                    tail = json.loads(self.take("str")[1])
                    try:
                        bytes.fromhex(tail)
                    except ValueError:
                        raise self.error(f"string tail {tail!r} is not hex")
                    node["tail"] = tail
                self.take("punct", "]")
            return node
        if kind in ("msg", "msglist"):
            return self.message(kind, text)
        if kind == "var":
            if int(text[1:]) > 0xFFFF:
                raise self.error(f"variable index {text} is too large")
            return {"var": text}
        if (kind, text) == ("punct", "&"):
            return {"ptr": self.take("var")[1]}
        if kind == "name" and text == "raw" and self.peek() == ("punct", "("):
            self.take()
            arg_type = int(self.take("int")[1], 0)
            self.take("punct", ",")
            value = int(self.take("int")[1], 0)
            self.take("punct", ")")
            return {"raw": [arg_type, value]}
        if kind == "name":
            return {"expr": self.call(text)}
        raise self.error(f"unexpected {text}")


def parse_text(source: str) -> list:
    root: list = []
    stack = [root]
    open_lines = []
    for number, line in enumerate(source.splitlines(), 1):
        tokens = tokenize(line, number)
        while tokens:
            if tokens[0] == ("punct", "{"):
                block = {"block": []}
                stack[-1].append(block)
                stack.append(block["block"])
                open_lines.append(number)
                tokens = tokens[1:]
                continue
            if tokens[0] == ("punct", "}"):
                if len(stack) == 1:
                    raise ScriptSyntaxError(number, "} without {")
                stack.pop()
                open_lines.pop()
                tokens = tokens[1:]
                continue
            parser = LineParser(tokens, number)
            if tokens[0] == ("directive", ".text"):
                parser.take()
                kind, text = parser.take()
                if kind not in ("msg", "msglist"):
                    raise ScriptSyntaxError(number, ".text needs a message literal")
                stack[-1].append({"text": parser.message_entries(kind, text)})
            elif tokens[0][0] == "directive":
                raise ScriptSyntaxError(number, f"unknown directive {tokens[0][1]}")
            else:
                stack[-1].append(parser.statement())
            tokens = tokens[parser.pos:]
            if tokens and tokens[0] not in (("punct", "{"), ("punct", "}")):
                raise ScriptSyntaxError(number, f"unexpected {tokens[0][1]} after the statement")
    if len(stack) != 1:
        raise ScriptSyntaxError(open_lines[-1], "{ is never closed")
    return root
