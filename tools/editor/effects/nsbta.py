"""NSBTA (BTA0/SRT0) texture SRT animations: JSON model and byte-identical encoder."""

import struct

from .g3d import align, block, read_dict, read_file_header, s16, s32, u16, u32, write_dict, write_file

CHANNELS = ("scaleS", "scaleT", "rotation", "transS", "transT")
CONST, FX16 = 0x20, 0x10


def step_of(flags):
    return 1 << (flags >> 6)


def track_count(frames, track):
    step, last = step_of(track["flags"]), track["last"]
    if step == 1:
        return last
    return last // step + 1 + (frames - 1 - last)


def element_size(channel, flags):
    return 4 if channel == "rotation" else (2 if flags & FX16 else 4)


def _read_values(data, at, channel, flags, count):
    if channel == "rotation":
        flat = struct.unpack_from(f"<{2 * count}h", data, at)
        return [list(flat[i : i + 2]) for i in range(0, 2 * count, 2)]
    return list(struct.unpack_from(f"<{count}{'h' if flags & FX16 else 'i'}", data, at))


def _pack(channel, track):
    if channel == "rotation":
        flat = [v for pair in track["data"] for v in pair]
        return struct.pack(f"<{len(flat)}h", *flat)
    return struct.pack(f"<{len(track['data'])}{'h' if track['flags'] & FX16 else 'i'}", *track["data"])


def decode_anim(data, anim, end):
    magic, frames, flag, mode = struct.unpack_from("<4sHBB", data, anim)
    if magic != b"M\0AT":
        raise ValueError("not a texture SRT animation")
    entries, unit = read_dict(data, anim + 8)
    if unit != 40:
        raise ValueError("unexpected texture SRT entry size")
    materials, tracks = [], []
    for name, entry in entries:
        material = {"name": name}
        for index, channel in enumerate(CHANNELS):
            last, pad, flags, value = struct.unpack_from("<HBBI", entry, 8 * index)
            track = {"last": last, "flags": flags}
            if pad:
                track["pad"] = pad
            if flags & CONST:
                track["const"] = value
            else:
                track["data"] = _read_values(data, anim + value, channel, flags, track_count(frames, track))
                tracks.append((value, channel, track))
            material[channel] = track
        materials.append(material)
    return {"frames": frames, "flag": flag, "mode": mode, "materials": materials}


def encode_anim(anim):
    materials = anim["materials"]
    names = [m["name"] for m in materials]
    pos = 8 + len(write_dict(names, [bytes(40)] * len(materials), 40))
    blobs, offsets = [], {}
    for material in materials:
        for channel in CHANNELS:
            track = material[channel]
            if "const" in track:
                pos = align(pos)
                small = channel != "rotation" and track["flags"] & FX16
                blobs.append((pos, struct.pack("<H", track["const"] & 0xFFFF) if small else struct.pack("<I", track["const"])))
                pos += 2 if small else 4
                continue
            pos = align(pos)
            blob = _pack(channel, track)
            offsets[(id(material), channel)] = pos
            blobs.append((pos, blob))
            pos += len(blob)
    entries = []
    for material in materials:
        words = b""
        for channel in CHANNELS:
            track = material[channel]
            value = track["const"] if "const" in track else offsets[(id(material), channel)]
            words += struct.pack("<HBBI", track["last"], track.get("pad", 0), track["flags"], value)
        entries.append(words)
    out = bytearray(struct.pack("<4sHBB", b"M\0AT", anim["frames"], anim["flag"], anim["mode"]))
    out += write_dict(names, entries, 40)
    for offset, blob in blobs:
        out += bytes(offset - len(out))
        out += blob
    out += bytes(align(len(out)) - len(out))
    return bytes(out)


def decode(data):
    version, size, blocks = read_file_header(data, b"BTA0")
    base = blocks[0]
    if data[base : base + 4] != b"SRT0":
        raise ValueError("missing SRT0 block")
    block_size = u32(data, base + 4)
    entries, unit = read_dict(data, base + 8)
    offsets = sorted(u32(e, 0) for _, e in entries) + [block_size]
    anims = []
    for name, entry in entries:
        off = u32(entry, 0)
        anim = {"name": name}
        anim.update(decode_anim(data, base + off, offsets[offsets.index(off) + 1] - off))
        anims.append(anim)
    return {"format": "nsbta", "version": version, "anims": anims}


def encode(model):
    anims = model["anims"]
    names = [a["name"] for a in anims]
    pos = 8 + len(write_dict(names, [bytes(4)] * len(anims), 4))
    bodies, offsets = [], []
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
    return write_file(b"BTA0", model["version"], [block(b"SRT0", bytes(out))])
