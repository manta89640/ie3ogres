"""CTB clip tables: the CSceneScriptData V3 container with magic "CTB\\0" and no arg-type words (docs/fork/hissatsu-animation.md)."""

import struct

MAGIC = b"CTB\0"
HEADER = struct.Struct("<4sIIhhIIII")
RECORD = struct.Struct("<HhHBB")
STRING = struct.Struct("<hBB")

ID_CLIP_LIST = 0x3E8
ID_CLIP = 0x3E9
ID_CLIP_END = 0x3EA
FX_ONE = 0x1000


def align4(n):
    return (n + 3) & ~3


def parse(data: bytes):
    magic, version, file_size, inst_count, str_count, inst_size, str_size, pad0, pad1 = HEADER.unpack_from(data, 0)
    if magic != MAGIC or file_size != len(data):
        raise ValueError("not a CTB file")
    off = HEADER.size
    records = []
    for _ in range(inst_count):
        num, size, rid, argc, wait = RECORD.unpack_from(data, off)
        if size != RECORD.size + 4 * argc:
            raise ValueError(f"record size mismatch at 0x{off:x}")
        args = list(struct.unpack_from(f"<{argc}i", data, off + RECORD.size))
        records.append({"num": num, "id": rid, "wait": wait, "args": args})
        off += size
    if off != HEADER.size + inst_size:
        raise ValueError("instSize mismatch")

    orphans = []
    by_num = {r["num"]: r for r in records}
    for _ in range(str_count):
        num, slot, size = STRING.unpack_from(data, off)
        raw = data[off + STRING.size : off + size]
        text = raw.split(b"\0", 1)[0]
        if size != align4(STRING.size + len(text) + 1):
            raise ValueError(f"non-canonical string at 0x{off:x}")
        tail = raw[len(text) :]
        tail = tail.hex() if tail.strip(b"\0") else None
        record = by_num.get(num)
        if record is not None and slot < len(record["args"]):
            if record["args"][slot] != off + STRING.size:
                raise ValueError(f"string offset mismatch at 0x{off:x}")
            record["args"][slot] = text.decode("ascii")
            if tail:
                record.setdefault("strTail", {})[str(slot)] = tail
        else:
            orphans.append({"num": num, "slot": slot, "text": text.decode("ascii"), "tail": tail,
                            "afterLast": num == inst_count})
        off += size
    if off != len(data) or off != HEADER.size + inst_size + str_size:
        raise ValueError("strSize mismatch")
    return {"version": version, "pad": [pad0, pad1], "records": records, "orphanStrings": orphans}


def serialize(ctb) -> bytes:
    records = ctb["records"]
    inst_size = sum(RECORD.size + 4 * len(r["args"]) for r in records)
    entries = []
    for index, r in enumerate(records):
        for slot, arg in enumerate(r["args"]):
            if isinstance(arg, str):
                entries.append((r["num"], slot, arg, index, r.get("strTail", {}).get(str(slot))))
    for s in ctb["orphanStrings"]:
        entries.append((s["num"], s["slot"], s["text"], None, s.get("tail")))

    text_offsets = {}
    strings = bytearray()
    cursor = HEADER.size + inst_size
    for num, slot, text, index, tail in entries:
        encoded = text.encode("ascii")
        size = align4(STRING.size + len(encoded) + 1)
        text_offsets[(index, slot)] = cursor + STRING.size
        pad = b"\0" * (size - STRING.size - len(encoded))
        if tail and len(bytes.fromhex(tail)) == len(pad):
            pad = bytes.fromhex(tail)
        strings += STRING.pack(num, slot, size) + encoded + pad
        cursor += size

    body = bytearray()
    for index, r in enumerate(records):
        values = [text_offsets[(index, k)] if isinstance(a, str) else a for k, a in enumerate(r["args"])]
        body += RECORD.pack(r["num"], RECORD.size + 4 * len(values), r["id"], len(values), r["wait"])
        body += struct.pack(f"<{len(values)}i", *values)
    total = HEADER.size + len(body) + len(strings)
    header = HEADER.pack(MAGIC, ctb["version"], total, len(records), len(entries), len(body), len(strings), *ctb["pad"])
    return header + bytes(body) + bytes(strings)


def to_json(ctb):
    return ctb


def from_json(doc):
    """Validates an edited table; renumbers records and keeps the clip count of the 0x3E8 record in step."""
    records = doc["records"]
    for i, r in enumerate(records):
        if not isinstance(r.get("args"), list) or not 0 <= r.get("id", -1) <= 0xFFFF:
            raise ValueError(f"record {i} is malformed")
        for arg in r["args"]:
            if isinstance(arg, str):
                if not arg.isascii() or not arg:
                    raise ValueError(f"record {i}: clip names must be non-empty ASCII")
            elif not isinstance(arg, int) or not -(2**31) <= arg < 2**31:
                raise ValueError(f"record {i}: argument {arg!r} is not a 32-bit integer")
        if r["id"] == ID_CLIP and r.get("edited"):
            name, start, end, speed = r["args"][:4]
            if start < 0 or end < start or speed <= 0:
                raise ValueError(f"clip {name}: needs 0 <= start <= end and speed > 0")
        r["num"] = i
        r.pop("edited", None)
    for s in doc["orphanStrings"]:
        if s.get("afterLast"):
            s["num"] = len(records)
    if doc.get("clipsEdited"):
        start = next(i for i, r in enumerate(records) if r["id"] == ID_CLIP_LIST)
        count = 0
        while start + 1 + count < len(records) and records[start + 1 + count]["id"] == ID_CLIP:
            count += 1
        records[start]["args"][0] = count
    doc.pop("clipsEdited", None)
    return doc
