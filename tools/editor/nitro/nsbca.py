"""NSBCA (BCA0/JNT0 joint animation) reader and writer with a lossless JSON model."""

import struct

from . import nitro

IDENTITY = 0x1
IDENTITY_T = 0x2
BASE_T = 0x4
CONST_T = (0x8, 0x10, 0x20)
IDENTITY_R = 0x40
BASE_R = 0x80
CONST_R = 0x100
IDENTITY_S = 0x200
BASE_S = 0x400
CONST_S = (0x800, 0x1000, 0x2000)

STEP_SHIFT = 30
FX16_ARRAY = 0x20000000
ROT3_FLAG = 0x8000


def sample_count(frames, step, last_interp, rotation=False):
    if step == 1:
        return frames
    if rotation:
        return (last_interp >> (step >> 1)) + step
    if step == 2:
        return (last_interp >> 1) + 1 + (1 if last_interp < frames - 1 else 0)
    return (last_interp >> 2) + 1 + (frames - 1 - last_interp)


def parse(data: bytes):
    header = nitro.read_header(data, b"BCA0")
    (block,) = header["blocks"]
    if data[block : block + 4] != b"JNT0":
        raise ValueError("NSBCA without a JNT0 block")
    entries = nitro.read_dict(data, block + 8)
    anims = [parse_anim(data, block + offset, name) for name, offset in entries]
    return {"version": header["version"], "anims": anims}


def parse_anim(data, base, name):
    magic, frames, node_count, flags, rot3_off, rot5_off = struct.unpack_from("<4sHHIII", data, base)
    if magic != b"J\0AC":
        raise ValueError(f"unexpected joint animation magic {magic!r}")
    tag_offsets = struct.unpack_from(f"<{node_count}H", data, base + 0x14)

    def rotation(index):
        if index & ROT3_FLAG:
            return list(struct.unpack_from("<Hhh", data, base + rot3_off + 6 * (index & 0x7FFF)))
        return list(struct.unpack_from("<5H", data, base + rot5_off + 10 * index))

    def track(pos, kind):
        info, offset = struct.unpack_from("<II", data, pos)
        step = 1 << (info >> STEP_SHIFT)
        last_interp = (info >> 16) & 0x1FFF
        fx16 = bool(info & FX16_ARRAY)
        if info & 0xFFFF or step == 8:
            raise ValueError(f"unsupported track info {info:#x}")
        count = sample_count(frames, step, last_interp, kind == "r")
        at = base + offset
        if kind == "r":
            values = [rotation(i) for i in struct.unpack_from(f"<{count}H", data, at)]
        elif kind == "s":
            flat = struct.unpack_from(f"<{2 * count}{'h' if fx16 else 'i'}", data, at)
            values = [list(flat[i : i + 2]) for i in range(0, len(flat), 2)]
        else:
            values = list(struct.unpack_from(f"<{count}{'h' if fx16 else 'i'}", data, at))
        chan = {"step": step, "lastInterp": last_interp, "values": values}
        if kind != "r":
            chan["fx16"] = fx16
        return chan

    nodes = []
    for tag_off in tag_offsets:
        pos = base + tag_off
        (tag,) = struct.unpack_from("<I", data, pos)
        pos += 4
        node = {"tag": tag}
        if not tag & IDENTITY:
            if not tag & IDENTITY_T:
                node["t"] = []
                for bit in CONST_T:
                    if tag & bit:
                        node["t"].append({"const": struct.unpack_from("<i", data, pos)[0]})
                        pos += 4
                    else:
                        node["t"].append(track(pos, "t"))
                        pos += 8
            if not tag & IDENTITY_R:
                if tag & CONST_R:
                    (index,) = struct.unpack_from("<I", data, pos)
                    node["r"] = {"const": rotation(index)}
                    pos += 4
                else:
                    node["r"] = track(pos, "r")
                    pos += 8
            if not tag & IDENTITY_S:
                node["s"] = []
                for bit in CONST_S:
                    if tag & bit:
                        node["s"].append({"const": list(struct.unpack_from("<ii", data, pos))})
                        pos += 8
                    else:
                        node["s"].append(track(pos, "s"))
                        pos += 8
        nodes.append(node)
    return {"name": name, "frames": frames, "flags": flags, "nodes": nodes}


class Pool:
    """Array storage that stores identical arrays once."""

    def __init__(self, fmt, size):
        self.fmt, self.size, self.items, self.where = fmt, size, [], {}

    def add(self, values):
        key = tuple(values)
        if key in self.where:
            return self.where[key]
        pos = len(self.items)
        self.items.extend(key)
        self.where[key] = pos
        return pos

    def pack(self):
        return struct.pack(f"<{len(self.items)}{self.fmt}", *self.items)


def build(doc) -> bytes:
    blocks = []
    names, payloads = [], []
    for anim in doc["anims"]:
        names.append(anim["name"])
        payloads.append(build_anim(anim))
    dict_bytes = nitro.build_dict(names, [0] * len(names))
    offset = nitro.align(8 + len(dict_bytes), 4)
    offsets = []
    body = b""
    for payload in payloads:
        offsets.append(offset + len(body))
        body += payload
    dict_bytes = nitro.build_dict(names, [struct.pack("<I", o) for o in offsets])
    block = b"JNT0" + struct.pack("<I", 8 + len(dict_bytes) + len(body)) + dict_bytes
    block += b"\0" * (offset - len(block)) + body
    blocks.append(block)
    return nitro.write_file(b"BCA0", doc.get("version", 1), blocks)


def build_anim(anim) -> bytes:
    frames = anim["frames"]
    nodes = anim["nodes"]
    rot3, rot5 = {}, {}

    def rot_index(value):
        key = tuple(value)
        if len(key) == 3:
            return rot3.setdefault(key, len(rot3)) | ROT3_FLAG
        return rot5.setdefault(key, len(rot5))

    rot_pool = Pool("H", 2)
    pools = {("s", True): Pool("h", 2), ("t", True): Pool("h", 2), ("s", False): Pool("i", 4), ("t", False): Pool("i", 4)}
    pending = []
    records = []

    def info_word(chan, kind):
        step_bits = {1: 0, 2: 1, 4: 2}[chan["step"]]
        info = (step_bits << STEP_SHIFT) | (chan["lastInterp"] << 16)
        if kind != "r" and chan["fx16"]:
            info |= FX16_ARRAY
        count = sample_count(frames, chan["step"], chan["lastInterp"], kind == "r")
        if len(chan["values"]) != count:
            raise ValueError(f"track has {len(chan['values'])} samples, expected {count}")
        return info

    for node in nodes:
        rec = [("I", node["tag"])]
        for chan in node.get("t", ()):
            if "const" in chan:
                rec.append(("i", chan["const"]))
            else:
                rec.append(("I", info_word(chan, "t")))
                rec.append(("ref", ("t", chan["fx16"]), list(chan["values"])))
        r = node.get("r")
        if r is not None:
            if "const" in r:
                rec.append(("I", rot_index(r["const"])))
            else:
                rec.append(("I", info_word(r, "r")))
                rec.append(("ref", "r", [rot_index(v) for v in r["values"]]))
        for chan in node.get("s", ()):
            if "const" in chan:
                rec.append(("i", chan["const"][0]))
                rec.append(("i", chan["const"][1]))
            else:
                rec.append(("I", info_word(chan, "s")))
                rec.append(("ref", ("s", chan["fx16"]), [x for pair in chan["values"] for x in pair]))
        records.append(rec)

    for rec in records:
        for item in rec:
            if item[0] == "ref":
                pool = rot_pool if item[1] == "r" else pools[item[1]]
                pending.append((item, pool, pool.add(item[2])))
    rot3_bytes = nitro.pad(b"".join(struct.pack("<Hhh", *k) for k in rot3), 4)
    rot5_bytes = nitro.pad(b"".join(struct.pack("<5H", *k) for k in rot5), 4)

    header_size = nitro.align(0x14 + 2 * len(nodes), 4)
    tag_offsets, pos = [], header_size
    for rec in records:
        tag_offsets.append(pos)
        pos += 4 * len(rec)
    rot3_off = pos
    rot5_off = rot3_off + len(rot3_bytes)
    layout = {}
    pos = rot5_off + len(rot5_bytes)
    order = [rot_pool, pools[("s", True)], pools[("t", True)], pools[("s", False)], pools[("t", False)]]
    chunks = []
    for pool in order:
        pad = nitro.align(pos, 4) - pos
        chunks.append(b"\0" * pad)
        pos += pad
        layout[id(pool)] = pos
        packed = pool.pack()
        chunks.append(packed)
        pos += len(packed)

    out = bytearray(struct.pack("<4sHHIII", b"J\0AC", frames, len(nodes), anim["flags"], rot3_off, rot5_off))
    out += struct.pack(f"<{len(nodes)}H", *tag_offsets)
    out += b"\0" * (header_size - len(out))
    refs = iter(pending)
    for rec in records:
        for item in rec:
            if item[0] == "ref":
                _, pool, index = next(refs)
                out += struct.pack("<I", layout[id(pool)] + index * pool.size)
            else:
                out += struct.pack("<" + item[0], item[1])
    out += rot3_bytes + rot5_bytes
    for chunk in chunks:
        out += chunk
    return bytes(out)


def verify_tree(root) -> int:
    """Re-serializes every NSBCA under root (through JSON) and raises on the first byte difference."""
    import json

    count = 0
    for path in sorted(root.rglob("*.nsbca")):
        data = path.read_bytes()
        if build(json.loads(json.dumps(parse(data)))) != data:
            raise AssertionError(f"{path} does not round-trip")
        count += 1
    return count
