"""Act script text form: one statement per line, inline expressions, `{ }` blocks, `&` for wait=0.

The tree between text and the flat instruction list is plain JSON, which the editor's structured view edits:
  statement {"op": int, "wait": 0|1, "args": [arg, ...]}      block {"block": [node, ...]}
  arg {"int": n} {"fixed": x} {"str": s} {"var": "L3"} {"ptr": "G1"} {"expr": statement} {"raw": [type, n]}
"""

import json
import re

from . import opcodes
from .ssd import FX_ONE, T_EXPR, T_FIXED, T_INT, T_PTR, T_STRING, T_VAR, VAR_FILE, VAR_GLOBAL, Inst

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

def tree_from_insts(insts: list[Inst]) -> list:
    position = 0

    def statement() -> dict:
        nonlocal position
        inst = insts[position]
        position += 1
        args = []
        for arg_type, value in inst.args:
            if arg_type == T_EXPR and value == position + 1:
                args.append({"expr": statement()})
            elif arg_type in (T_INT, T_FIXED, T_STRING):
                args.append({{T_INT: "int", T_FIXED: "fixed", T_STRING: "str"}[arg_type]: value / FX_ONE if arg_type == T_FIXED else value})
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
    return tree


def insts_from_tree(tree: list) -> list[Inst]:
    insts: list[Inst] = []

    def statement(node: dict):
        index = len(insts)
        inst = Inst(node["op"], node.get("wait", 1), [])
        insts.append(inst)
        for arg in node["args"]:
            (kind, value), = arg.items()
            if kind == "expr":
                inst.args.append((T_EXPR, len(insts) + 1))
                statement(value)
            elif kind == "int":
                inst.args.append((T_INT, int(value)))
            elif kind == "fixed":
                inst.args.append((T_FIXED, round(float(value) * FX_ONE)))
            elif kind == "str":
                inst.args.append((T_STRING, str(value)))
            elif kind in ("var", "ptr"):
                inst.args.append((T_VAR if kind == "var" else T_PTR, var_value(value)))
            elif kind == "raw":
                inst.args.append((int(value[0]), int(value[1])))
            else:
                raise ValueError(f"unknown argument kind {kind}")
        return index

    def nodes(items: list, depth: int):
        for node in items:
            if "block" in node:
                open_index = len(insts)
                insts.append(Inst(BLOCK_OPEN, 1, []))
                nodes(node["block"], depth + 1)
                close_index = len(insts)
                insts.append(Inst(BLOCK_CLOSE, 1, [(T_INT, depth), (T_INT, open_index + 1)]))
                insts[open_index].args = [(T_INT, depth), (T_INT, close_index + 1)]
            else:
                statement(node)

    nodes(tree, 0)
    return insts


# tree -> text

def format_fixed(value: float) -> str:
    text = repr(float(value))
    return text if "." in text or "e" in text or "inf" in text else text + ".0"


def format_arg(arg: dict) -> str:
    (kind, value), = arg.items()
    if kind == "int":
        return str(value)
    if kind == "fixed":
        return format_fixed(value)
    if kind == "str":
        return json.dumps(value, ensure_ascii=False)
    if kind == "var":
        return value
    if kind == "ptr":
        return "&" + value
    if kind == "expr":
        return format_call(value)
    return f"raw({value[0]}, {value[1]})"


def format_call(node: dict) -> str:
    return f"{opcodes.mnemonic(node['op'])}{'' if node['wait'] else '&'}({', '.join(map(format_arg, node['args']))})"


def format_statement(node: dict) -> str:
    text = opcodes.mnemonic(node["op"])
    if node["args"]:
        text += " " + ", ".join(map(format_arg, node["args"]))
    if node["wait"] == 0:
        text += " &"
    elif node["wait"] != 1:
        text += f" &{node['wait']}"
    return text


def format_tree(tree: list, header: str = "") -> str:
    lines = [f"; {line}" for line in header.splitlines()]

    def emit(items: list, depth: int):
        for node in items:
            if "block" in node:
                if lines and not lines[-1].endswith(("{", "}")) and not lines[-1].lstrip().startswith(";") and lines[-1].startswith(INDENT * depth) and len(lines[-1]) > len(INDENT * depth) and lines[-1][len(INDENT * depth)] != " ":
                    lines[-1] += " {"
                else:
                    lines.append(INDENT * depth + "{")
                emit(node["block"], depth + 1)
                lines.append(INDENT * depth + "}")
            else:
                lines.append(INDENT * depth + format_statement(node))

    emit(tree, 0)
    return "\n".join(lines) + "\n"


# text -> tree

TOKEN = re.compile(r"""
    (?P<ws>[ \t]+)
  | (?P<comment>;.*)
  | (?P<str>"(?:[^"\\]|\\.)*")
  | (?P<fixed>-?\d+\.\d*(?:[eE][-+]?\d+)?|-?\d+[eE][-+]?\d+)
  | (?P<int>-?(?:0[xX][0-9a-fA-F]+|\d+))
  | (?P<var>[LGF]\d+\b)
  | (?P<name>[a-z_][a-z0-9_]*)
  | (?P<punct>[(),{}&])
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

    def error(self, message):
        return ScriptSyntaxError(self.number, message)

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
            value = json.loads(text)
            try:
                value.encode("cp932")
            except UnicodeEncodeError:
                raise self.error(f"{text} has characters outside Shift-JIS")
            return {"str": value}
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
            stack[-1].append(parser.statement())
            tokens = tokens[parser.pos:]
            if tokens and tokens[0] not in (("punct", "{"), ("punct", "}")):
                raise ScriptSyntaxError(number, f"unexpected {tokens[0][1]} after the statement")
    if len(stack) != 1:
        raise ScriptSyntaxError(open_lines[-1], "{ is never closed")
    return root
