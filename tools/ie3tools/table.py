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
STRUCT_RE = re.compile(r"^struct\[(\d+)\]$")

PACKNUM = b"PackNum 20080626"
PACK_TYPE_FIXED_RECORDS = 3
PACK_HEADER_SIZE = 0x30


class Field:
    def __init__(self, spec):
        self.name = spec["name"]
        ftype = spec["type"]
        self.subfields = None
        if ftype in SCALAR_FMTS:
            self.kind, self.fmt, self.count = "scalar", "<" + SCALAR_FMTS[ftype], 1
        elif m := ARRAY_RE.match(ftype):
            self.count = int(m.group(2))
            self.kind, self.fmt = "array", "<" + str(self.count) + SCALAR_FMTS[m.group(1)]
        elif m := SJIS_RE.match(ftype):
            self.count = int(m.group(1))
            self.kind, self.fmt = "sjis", f"{self.count}s"
        elif m := STRUCT_RE.match(ftype):
            self.count = int(m.group(1))
            self.kind = "struct"
            self.subfields = parse_schema(spec["fields"])
        else:
            raise ValueError(f"Unsupported field type: {ftype}")

    @property
    def size(self):
        if self.kind == "struct":
            return self.count * record_size(self.subfields)
        return struct.calcsize(self.fmt)


def parse_schema(schema):
    return [Field(f) for f in schema]


def record_size(fields):
    return sum(f.size for f in fields)


def encode_record(fields, row, out: bytearray):
    for field in fields:
        val = row[field.name]
        if field.kind == "scalar":
            out += struct.pack(field.fmt, val)
        elif field.kind == "array":
            if len(val) != field.count:
                raise ValueError(f"Field {field.name} expects {field.count} elements, got {len(val)}")
            out += struct.pack(field.fmt, *val)
        elif field.kind == "struct":
            if len(val) != field.count:
                raise ValueError(f"Field {field.name} expects {field.count} records, got {len(val)}")
            for item in val:
                encode_record(field.subfields, item, out)
        else:
            enc = val.encode("cp932")
            if len(enc) > field.count:
                raise ValueError(f"Field {field.name} exceeds {field.count} bytes: {val!r}")
            out += enc + b"\x00" * (field.count - len(enc))


def decode_record(fields, data, cur):
    row = {}
    for field in fields:
        if field.kind == "sjis":
            row[field.name] = data[cur : cur + field.count].split(b"\x00", 1)[0].decode("cp932")
        elif field.kind == "struct":
            sub_size = record_size(field.subfields)
            row[field.name] = [decode_record(field.subfields, data, cur + i * sub_size) for i in range(field.count)]
        else:
            vals = struct.unpack_from(field.fmt, data, cur)
            row[field.name] = vals[0] if field.kind == "scalar" else list(vals)
        cur += field.size
    return row


def encode_entries(schema, entries) -> bytes:
    fields = parse_schema(schema)
    out = bytearray()
    for row in entries:
        encode_record(fields, row, out)
    return bytes(out)


def build_fixed_pack(doc) -> tuple[bytes, bytes]:
    fields = parse_schema(doc["schema"])
    size = doc["record_size"]
    if record_size(fields) != size:
        raise ValueError(f"schema covers {record_size(fields)} bytes, record_size is {size}")
    entries = sorted(doc["entries"], key=lambda e: e["code"])
    codes = [e["code"] for e in entries]
    if len(set(codes)) != len(codes):
        raise ValueError("duplicate entry code")

    pkb = bytearray()
    for row in entries:
        encode_record(fields, row, pkb)

    pkh = bytearray(PACK_HEADER_SIZE)
    for code in codes:
        pkh += struct.pack("<I", code)
    pkh += b"\xff" * (-len(pkh) % 16)
    pkh[:16] = PACKNUM
    struct.pack_into("<HHHHII", pkh, 0x10, len(pkh), PACK_TYPE_FIXED_RECORDS, 0, len(codes), doc["alignment"], size)
    return bytes(pkb), bytes(pkh)


def compile_json(in_path: Path, out_path: Path, pkh_path: Path | None):
    doc = json.loads(in_path.read_text(encoding="utf-8"))
    if pkh_path is None:
        out_path.write_bytes(encode_entries(doc["schema"], doc["entries"]))
        return
    pkb, pkh = build_fixed_pack(doc)
    out_path.write_bytes(pkb)
    pkh_path.write_bytes(pkh)


def write_doc(out_path: Path, doc):
    out_path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def extract_dat(in_path: Path, out_path: Path, schema):
    data = in_path.read_bytes()
    fields = parse_schema(schema)
    rec_size = record_size(fields)
    if len(data) % rec_size != 0:
        raise ValueError(f"{in_path}: size {len(data)} is not a multiple of record size {rec_size}")
    entries = [decode_record(fields, data, off) for off in range(0, len(data), rec_size)]
    write_doc(out_path, {"schema": schema, "entries": entries})


def extract_fixed_pack(pkb_path: Path, pkh_path: Path, out_path: Path, schema):
    pkb, pkh = pkb_path.read_bytes(), pkh_path.read_bytes()
    if pkh[:16] != PACKNUM:
        raise ValueError(f"{pkh_path}: not a PackNum header")
    _, ptype, _, count, alignment, size = struct.unpack_from("<HHHHII", pkh, 0x10)
    if ptype != PACK_TYPE_FIXED_RECORDS:
        raise ValueError(f"{pkh_path}: pack type {ptype} is not fixed-size records")
    fields = parse_schema(schema)
    codes = struct.unpack_from(f"<{count}I", pkh, PACK_HEADER_SIZE)
    entries = [{"code": code} | decode_record(fields, pkb, i * size) for i, code in enumerate(codes)]
    write_doc(out_path, {"record_size": size, "alignment": alignment, "schema": schema, "entries": entries})


def main():
    p = argparse.ArgumentParser(description="Convert fixed-record .dat tables and fixed-record PKB/PKH packs to/from JSON")
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument("-c", "--compile", action="store_true", help="Compile JSON to .dat (or .pkb + .pkh)")
    mode.add_argument("-d", "--decode", action="store_true", help="Decode .dat (or .pkb + .pkh) to JSON")
    p.add_argument("--schema", help="JSON schema list string (for -d)")
    p.add_argument("--pkh", type=Path, help="PKH header of a fixed-record pack: decode reads it, compile writes it")
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()

    if args.compile:
        compile_json(args.input, args.output, args.pkh)
    elif args.pkh:
        extract_fixed_pack(args.input, args.pkh, args.output, json.loads(args.schema))
    else:
        extract_dat(args.input, args.output, json.loads(args.schema))


if __name__ == "__main__":
    main()
