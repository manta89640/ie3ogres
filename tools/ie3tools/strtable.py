#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def decode_str(in_path: Path, out_path: Path, align: int, encoding: str):
    data = in_path.read_bytes()
    if len(data) % align != 0:
        raise ValueError(f"{in_path}: size {len(data)} is not a multiple of align {align}")

    entries = []
    pos = 0
    while pos < len(data):
        nul = data.find(b"\x00", pos)
        if nul == -1:
            raise ValueError(f"{in_path}: unterminated string at offset {pos}")
        end = ((nul // align) + 1) * align
        if any(b != 0 for b in data[nul:end]):
            raise ValueError(f"{in_path}: non-zero padding in [{nul}:{end}]")
        text = data[pos:nul].decode(encoding)
        entries.append({"slot": pos // align, "text": text})
        pos = end

    doc = {
        "align": align,
        "encoding": encoding,
        "entries": entries,
    }
    out_path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def compile_str(in_path: Path, out_path: Path):
    doc = json.loads(in_path.read_text(encoding="utf-8"))
    align = doc["align"]
    encoding = doc["encoding"]
    out = bytearray()

    for entry in doc["entries"]:
        raw = entry["text"].encode(encoding) + b"\x00"
        pad = (-len(raw)) % align
        out += raw + (b"\x00" * pad)

    out_path.write_bytes(out)


def main():
    p = argparse.ArgumentParser(description="Convert aligned Shift-JIS .STR tables to/from UTF-8 JSON")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("-c", "--compile", action="store_true", help="Compile JSON to .STR")
    mode.add_argument("-d", "--decode", action="store_true", help="Decode .STR to JSON")
    p.add_argument("--align", type=int, default=32, help="Slot alignment in bytes (default: 32)")
    p.add_argument("--encoding", default="cp932", help="Text encoding (default: cp932)")
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()

    if args.compile:
        compile_str(args.input, args.output)
    else:
        decode_str(args.input, args.output, args.align, args.encoding)


if __name__ == "__main__":
    main()
