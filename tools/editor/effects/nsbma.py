"""NSBMA (BMA0/MAT0) material color and alpha animations: JSON model and byte-identical encoder."""

import struct

from .g3d import align, block, read_dict, read_file_header, u16, u32, write_dict, write_file

CHANNELS = ("diffuse", "ambient", "specular", "emission", "alpha")
CONST = 0x2000


def track_count(frames, info):
    step = 1 << (info >> 14)
    last = info & 0x1FFF
    if step == 1:
        return last
    return last // step + 1 + (frames - 1 - last)


def decode_anim(data, anim, end):
    magic, frames, flag = struct.unpack_from("<4sHH", data, anim)
    if magic != b"M\0AM":
        raise ValueError("not a material color animation")
    entries, unit = read_dict(data, anim + 8)
    if unit != 20:
        raise ValueError("unexpected material color entry size")
    materials, starts = [], []
    for name, entry in entries:
        material = {"name": name}
        for index, channel in enumerate(CHANNELS):
            value, info = struct.unpack_from("<HH", entry, 4 * index)
            if info & CONST:
                material[channel] = {"info": info, "const": value}
            else:
                count = track_count(frames, info)
                if channel == "alpha":
                    values = list(data[anim + value : anim + value + count])
                else:
                    values = list(struct.unpack_from(f"<{count}H", data, anim + value))
                material[channel] = {"info": info, "data": values}
                starts.append((value, material[channel], channel))
        materials.append(material)
    result = {"frames": frames, "flag": flag, "materials": materials}
    _keep_extra(data, anim, end, starts)
    return result


def _keep_extra(data, anim, end, starts):
    offsets = sorted({s[0] for s in starts} | {end})
    for offset, track, channel in starts:
        size = 1 if channel == "alpha" else 2
        data_end = offset + size * len(track["data"])
        following = offsets[offsets.index(offset) + 1]
        if following > data_end and following not in (align(data_end), align(data_end, 2)):
            extra = (following - data_end) // size
            at = anim + data_end
            track["data"] += list(data[at : at + extra]) if size == 1 else list(struct.unpack_from(f"<{extra}H", data, at))
            track["extra"] = extra


def _pack(channel, track):
    return bytes(track["data"]) if channel == "alpha" else struct.pack(f"<{len(track['data'])}H", *track["data"])


def encode_anim(anim):
    materials = anim["materials"]
    names = [m["name"] for m in materials]
    pos = 8 + len(write_dict(names, [bytes(20)] * len(materials), 20))
    blobs = []
    pending = [(m, c) for m in materials for c in CHANNELS]
    offsets = {}
    for material, channel in pending:
        track = material[channel]
        if "const" in track:
            continue
        blob = _pack(channel, track)
        if channel != "alpha":
            pos = align(pos, 2)
        offsets[(id(material), channel)] = pos
        blobs.append((pos, blob))
        pos += len(blob)
    entries = []
    for material in materials:
        words = b""
        for channel in CHANNELS:
            track = material[channel]
            value = track["const"] if "const" in track else offsets[(id(material), channel)]
            words += struct.pack("<HH", value, track["info"])
        entries.append(words)
    out = bytearray(struct.pack("<4sHH", b"M\0AM", anim["frames"], anim["flag"]))
    out += write_dict(names, entries, 20)
    for offset, blob in blobs:
        out += bytes(offset - len(out))
        out += blob
    out += bytes(align(len(out)) - len(out))
    return bytes(out)


def decode(data):
    version, size, blocks = read_file_header(data, b"BMA0")
    base = blocks[0]
    if data[base : base + 4] != b"MAT0":
        raise ValueError("missing MAT0 block")
    block_size = u32(data, base + 4)
    entries, unit = read_dict(data, base + 8)
    offsets = sorted(u32(e, 0) for _, e in entries) + [block_size]
    anims = []
    for name, entry in entries:
        off = u32(entry, 0)
        anim = {"name": name}
        anim.update(decode_anim(data, base + off, offsets[offsets.index(off) + 1] - off))
        anims.append(anim)
    return {"format": "nsbma", "version": version, "anims": anims}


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
    return write_file(b"BMA0", model["version"], [block(b"MAT0", bytes(out))])
