"""NSBCA (BCA0/JNT0) joint animations: decode to a JSON model and encode back byte-identically."""

import struct

from .g3d import align, block, read_dict, read_file_header, s16, s32, u16, u32, write_dict, write_file

IDENTITY = 0x1
T_IDENTITY, T_BASE = 0x2, 0x4
T_CONST = (0x8, 0x10, 0x20)
R_IDENTITY, R_BASE, R_CONST = 0x40, 0x80, 0x100
S_IDENTITY, S_BASE = 0x200, 0x400
S_CONST = (0x800, 0x1000, 0x2000)


def info_fields(info):
    return {"start": info & 0xFFFF, "last": (info >> 16) & 0xFFF, "fx16": (info >> 29) & 1, "step": 1 << (info >> 30)}


def info_word(track):
    shift = {1: 0, 2: 1, 4: 2}[track["step"]]
    return track["start"] | (track["last"] << 16) | (track.get("bit28", 0) << 28) | (track["fx16"] << 29) | (shift << 30)


def track_count(frames, track):
    step, last = track["step"], track["last"]
    if step == 1:
        return last - track["start"]
    return last // step + 1 + (frames - 1 - last)


class _AnimReader:
    def __init__(self, data, anim, frames):
        self.data, self.anim, self.frames = data, anim, frames
        self.tracks = []

    def track(self, kind, pos):
        info, offset = u32(self.data, pos), u32(self.data, pos + 4)
        track = info_fields(info)
        if info & 0x10000000:
            track["bit28"] = 1
        count = track_count(self.frames, track)
        at = self.anim + offset
        if kind == "r":
            track["data"] = list(struct.unpack_from(f"<{count}H", self.data, at))
        elif kind == "t":
            fmt = "h" if track["fx16"] else "i"
            track["data"] = list(struct.unpack_from(f"<{count}{fmt}", self.data, at))
        else:
            fmt = "h" if track["fx16"] else "i"
            flat = struct.unpack_from(f"<{2 * count}{fmt}", self.data, at)
            track["data"] = [list(flat[i : i + 2]) for i in range(0, 2 * count, 2)]
        self.tracks.append((offset, kind, track))
        return track

    def pad_stepped_tracks(self, end):
        """Some stepped tracks carry one extra value; keep it so the layout is reproduced."""
        starts = sorted({offset for offset, _, _ in self.tracks} | {end})
        for offset, kind, track in self.tracks:
            if track["step"] == 1 or "extra" in track:
                continue
            size = 2 if kind == "r" else (2 if track["fx16"] else 4) * (2 if kind == "s" else 1)
            data_end = offset + size * len(track["data"])
            following = starts[starts.index(offset) + 1]
            if following == data_end + size or following == align(data_end + size) != align(data_end):
                at = self.anim + data_end
                if kind == "r":
                    track["data"].append(u16(self.data, at))
                elif kind == "t":
                    track["data"].append(s16(self.data, at) if track["fx16"] else s32(self.data, at))
                else:
                    track["data"].append([s16(self.data, at), s16(self.data, at + 2)] if track["fx16"] else [s32(self.data, at), s32(self.data, at + 4)])
                track["extra"] = 1


def decode_anim(data, anim, end):
    magic, frames, node_count, flag, rot3_off, rot5_off = struct.unpack_from("<4sHHIII", data, anim)
    if magic != b"J\0AC":
        raise ValueError("not a joint animation")
    reader = _AnimReader(data, anim, frames)
    tags = [u16(data, anim + 0x14 + 2 * i) for i in range(node_count)]
    nodes = []
    for tag in tags:
        pos = anim + tag
        flags = u32(data, pos)
        pos += 4
        node = {"flags": flags}
        if not flags & IDENTITY:
            if not flags & (T_IDENTITY | T_BASE):
                node["t"] = []
                for axis in range(3):
                    if flags & T_CONST[axis]:
                        node["t"].append({"const": s32(data, pos)})
                        pos += 4
                    else:
                        node["t"].append(reader.track("t", pos))
                        pos += 8
            if not flags & (R_IDENTITY | R_BASE):
                if flags & R_CONST:
                    node["r"] = {"const": u32(data, pos)}
                    pos += 4
                else:
                    node["r"] = reader.track("r", pos)
                    pos += 8
            if not flags & (S_IDENTITY | S_BASE):
                node["s"] = []
                for axis in range(3):
                    if flags & S_CONST[axis]:
                        node["s"].append({"const": [s32(data, pos), s32(data, pos + 4)]})
                        pos += 8
                    else:
                        node["s"].append(reader.track("s", pos))
                        pos += 8
        nodes.append(node)
    reader.pad_stepped_tracks(end)
    rot3 = [list(struct.unpack_from("<3h", data, anim + rot3_off + 6 * i)) for i in range((rot5_off - rot3_off) // 6)]
    rot5_end = min([offset for offset, _, _ in reader.tracks] + [end])
    rot5 = [list(struct.unpack_from("<5h", data, anim + rot5_off + 10 * i)) for i in range((rot5_end - rot5_off) // 10)]
    result = {"frames": frames, "flag": flag, "nodes": nodes, "rot3": rot3, "rot5": rot5}
    tail = data[anim + rot5_off + 10 * len(rot5) : anim + rot5_end]
    if tail != bytes(len(tail)) or len(tail) >= 4:
        result["tail"] = tail.hex()
    return result


def decode(data):
    version, size, blocks = read_file_header(data, b"BCA0")
    base = blocks[0]
    if data[base : base + 4] != b"JNT0":
        raise ValueError("missing JNT0 block")
    block_size = u32(data, base + 4)
    entries, unit = read_dict(data, base + 8)
    anims = []
    offsets = sorted(u32(e, 0) for _, e in entries) + [block_size]
    for name, entry in entries:
        off = u32(entry, 0)
        anim = {"name": name}
        anim.update(decode_anim(data, base + off, offsets[offsets.index(off) + 1] - off))
        anims.append(anim)
    return {"format": "nsbca", "version": version, "anims": anims}


def _pack_track(kind, track):
    if kind == "r":
        return struct.pack(f"<{len(track['data'])}H", *track["data"])
    fmt = "h" if track["fx16"] else "i"
    if kind == "t":
        return struct.pack(f"<{len(track['data'])}{fmt}", *track["data"])
    flat = [v for pair in track["data"] for v in pair]
    return struct.pack(f"<{len(flat)}{fmt}", *flat)


def encode_anim(anim):
    nodes = anim["nodes"]
    header_size = 0x14 + 2 * len(nodes)
    tag_parts, tag_offsets, pos = [], [], align(header_size)
    pending = []
    for node in nodes:
        flags = node["flags"]
        tag_offsets.append(pos)
        part = bytearray(struct.pack("<I", flags))
        components = []
        for axis, comp in enumerate(node.get("t", [])):
            components.append(("t", comp))
        if "r" in node:
            components.append(("r", node["r"]))
        for comp in node.get("s", []):
            components.append(("s", comp))
        for kind, comp in components:
            if "const" in comp:
                value = comp["const"]
                part += struct.pack("<2i", *value) if kind == "s" else struct.pack("<I" if kind == "r" else "<i", value)
            else:
                pending.append((len(tag_parts), len(part) + 4, kind, comp))
                part += struct.pack("<II", info_word(comp), 0)
        tag_parts.append(part)
        pos += len(part)
    rot3_off = pos
    rot3 = b"".join(struct.pack("<3h", *r) for r in anim["rot3"])
    rot3 += bytes(align(len(rot3)) - len(rot3))
    rot5_off = rot3_off + len(rot3)
    rot5 = b"".join(struct.pack("<5h", *r) for r in anim["rot5"])
    rot5 = rot5 + bytes.fromhex(anim["tail"]) if "tail" in anim else rot5 + bytes(align(len(rot5)) - len(rot5))
    blobs, seen, pos = [], {}, rot5_off + len(rot5)
    patches = []
    order = {"r": 0, "s": 1, "t": 2}
    group = None
    for part_index, field, kind, comp in sorted(pending, key=lambda p: order[p[2]] + 2 * (p[2] != "r" and not p[3]["fx16"])):
        blob = _pack_track(kind, comp)
        if blob in seen:
            offset = seen[blob]
        else:
            if (kind, comp["fx16"]) != group or (kind != "r" and not comp["fx16"]):
                pos = align(pos)
                group = (kind, comp["fx16"])
            offset = pos
            seen[blob] = offset
            blobs.append((offset, blob))
            pos += len(blob)
        patches.append((part_index, field, offset))
    for part_index, field, offset in patches:
        struct.pack_into("<I", tag_parts[part_index], field, offset)
    out = bytearray(struct.pack("<4sHHIII", b"J\0AC", anim["frames"], len(nodes), anim["flag"], rot3_off, rot5_off))
    out += struct.pack(f"<{len(nodes)}H", *tag_offsets)
    out += bytes(align(len(out)) - len(out))
    for part in tag_parts:
        out += part
    out += rot3 + rot5
    for offset, blob in blobs:
        out += bytes(offset - len(out))
        out += blob
    out += bytes(align(len(out)) - len(out))
    return bytes(out)


def encode(model):
    anims = model["anims"]
    names = [a["name"] for a in anims]
    dict_len = len(write_dict(names, [bytes(4)] * len(anims), 4))
    bodies, offsets, pos = [], [], 8 + dict_len
    for anim in anims:
        pos = align(pos)
        offsets.append(pos)
        body = encode_anim(anim)
        bodies.append(body)
        pos += len(body)
    out = bytearray(write_dict(names, [struct.pack("<I", o) for o in offsets], 4))
    for off, body in zip(offsets, bodies):
        out += bytes(off - 8 - len(out))
        out += body
    return write_file(b"BCA0", model["version"], [block(b"JNT0", bytes(out))])
