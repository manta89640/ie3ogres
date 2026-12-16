#!/usr/bin/env python3
import argparse
import json
import re
import struct
from pathlib import Path

SCALAR_FMTS = {
    "u8": "B",
    "s8": "b",
    "u16": "H",
    "s16": "h",
    "u32": "I",
    "s32": "i",
}

ARRAY_RE = re.compile(r"^([us](?:8|16|32))\[(\d+)\]$")
SJIS_RE = re.compile(r"^sjis\[(\d+)\]$")


def parse_field(field):
    name = field["name"]
    ftype = field["type"]
    if ftype in SCALAR_FMTS:
        return name, "scalar", "<" + SCALAR_FMTS[ftype], 1
    m = ARRAY_RE.match(ftype)
    if m:
        base, count = m.group(1), int(m.group(2))
        return name, "array", "<" + str(count) + SCALAR_FMTS[base], count
    m = SJIS_RE.match(ftype)
    if m:
        size = int(m.group(1))
        return name, "sjis", f"{size}s", size
    raise ValueError(f"Unsupported field type: {ftype}")


def compile_json(in_path: Path, out_path: Path):
    doc = json.loads(in_path.read_text(encoding="utf-8"))
    fields = [parse_field(f) for f in doc["schema"]]
    out = bytearray()
    for row in doc["entries"]:
        for name, kind, fmt, count in fields:
            val = row[name]
            if kind == "scalar":
                out += struct.pack(fmt, val)
            elif kind == "array":
                if len(val) != count:
                    raise ValueError(f"Field {name} expects {count} elements, got {len(val)}")
                out += struct.pack(fmt, *val)
            else:
                enc = val.encode("cp932")
                if len(enc) > count:
                    raise ValueError(f"Field {name} exceeds {count} bytes: {val!r}")
                out += enc + b"\x00" * (count - len(enc))
    out_path.write_bytes(out)


def extract_dat(in_path: Path, out_path: Path, schema):
    data = in_path.read_bytes()
    fields = [parse_field(f) for f in schema]
    rec_size = sum(struct.calcsize(fmt) for _, _, fmt, _ in fields)
    if len(data) % rec_size != 0:
        raise ValueError(f"{in_path}: size {len(data)} is not a multiple of record size {rec_size}")
    entries = []
    for off in range(0, len(data), rec_size):
        row = {}
        cur = off
        for name, kind, fmt, count in fields:
            if kind == "sjis":
                raw = data[cur : cur + count]
                cur += count
                row[name] = raw.split(b"\x00", 1)[0].decode("cp932")
            else:
                vals = struct.unpack_from(fmt, data, cur)
                cur += struct.calcsize(fmt)
                row[name] = vals[0] if kind == "scalar" else list(vals)
        entries.append(row)
    doc = {"schema": schema, "entries": entries}
    out_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    p = argparse.ArgumentParser(description="Convert fixed-record .dat tables to/from JSON")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("-c", "--compile", action="store_true", help="Compile JSON to .dat")
    mode.add_argument("-d", "--decode", action="store_true", help="Decode .dat to JSON")
    p.add_argument("--schema", help="JSON schema list string (for -d)")
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()

    if args.compile:
        compile_json(args.input, args.output)
    else:
        extract_dat(args.input, args.output, json.loads(args.schema))


if __name__ == "__main__":
    main()
