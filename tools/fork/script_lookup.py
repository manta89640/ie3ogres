#!/usr/bin/env python3
"""Find an event opcode's editor syntax, dispatch target and stock script examples."""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/editor"))
from actscript import opcodes


def command_handlers():
    data = (ROOT / "asm/overlay16/scenescriptthread_data.s").read_text()
    handlers = {}
    for name, start in (("gSceneCommandHandlers", 0x3001), ("gGameCommandHandlers", 0x4001)):
        table = data.split(name + ":\n", 1)[1].split(".global", 1)[0]
        offset = 0
        for line in table.strip().splitlines():
            directive, values = line.split(";", 1)[0].split(None, 1)
            if directive == ".word" and offset % 8 == 0 and values.strip() != "0":
                handlers[start + offset // 8] = values.strip()
            offset += {".word": 4, ".byte": 1}[directive] * len(values.split(","))
    extra = (ROOT / "src/script/CSceneScriptGameEvents.cpp").read_text()
    for number, method in re.findall(r"case (0x[34][\dA-F]{3}):\s+ok = this->(\w+)\(", extra):
        handlers.setdefault(int(number, 16), method)
    dispatcher = (ROOT / "asm/overlay16/scenescriptthread_1.s").read_text()
    branch = dispatcher.split("arm_func_start _ZN18CSceneScriptThread10event_3xxx", 1)[1]
    handlers[0x30F0], handlers[0x30F1] = re.findall(r"^\s*bl (\w+)", branch, re.M)[:2]
    handlers[0x3FFF] = "scriptLoadItemMapObject"
    return handlers


def location(target):
    method = re.fullmatch(r"_ZN18CSceneScriptThread\d+(\w+)EP12SScriptEventPl(?:i)?", target)
    name = method[1] if method else target
    if name.startswith("script"):
        pattern = re.compile(r"CSceneScriptThread::" + re.escape(name) + r"\(")
        for source in sorted((ROOT / "src").rglob("*.cpp")):
            text = source.read_text(errors="replace")
            match = pattern.search(text)
            if match:
                line = text.count("\n", 0, match.start()) + 1
                fallback = " (assembly fallback)" if "asm BOOL CSceneScriptThread::" + name + "(" in text else ""
                return f"{name}  {source.relative_to(ROOT)}:{line}{fallback}"
    return target


def examples(code, limit):
    if limit <= 0:
        return
    name = opcodes.mnemonic(code)
    pattern = re.compile(r"\b(?:" + re.escape(name) + f"|op_{code:04x})\\b")
    for kind in ("eve", "mch", "act", "help"):
        for path in sorted((ROOT / "files/data_iz/script" / kind).glob("*." + kind)):
            text = path.read_text(encoding="utf-8")
            match = pattern.search(text)
            if match:
                index = text.count("\n", 0, match.start())
                yield f"{path.relative_to(ROOT)}:{index + 1}  {text.splitlines()[index].strip()}"
                limit -= 1
                if limit == 0:
                    return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", nargs="+", help="mnemonic, op_XXXX or hexadecimal opcode")
    parser.add_argument("--examples", type=int, default=2, help="maximum distinct source files per command")
    args = parser.parse_args()
    handlers = command_handlers()
    for key in args.command:
        code = opcodes.opcode_of(key.lower())
        if code is None and re.fullmatch(r"(?:0[xX])?[\da-fA-F]{4}", key):
            code = int(key, 16)
        if code is None or code >> 12 not in (3, 4):
            parser.error(f"expected a 3xxx or 4xxx command, got {key!r}")
        entry = opcodes.OPCODES.get(code, {})
        arguments = ", ".join(entry.get("args", []))
        print(f"0x{code:04X}  {opcodes.mnemonic(code)} {arguments}".rstrip())
        if entry.get("doc"):
            print(entry["doc"])
        print(location(handlers[code]) if code in handlers else "No mapped dispatch target")
        for example in examples(code, args.examples):
            print(example)


if __name__ == "__main__":
    main()
