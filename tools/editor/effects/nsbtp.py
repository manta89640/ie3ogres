"""NSBTP (BTP0/PAT0) texture pattern animations: JSON model and byte-identical encoder."""

import struct

from .g3d import align, block, decode_name, name_bytes, read_dict, read_file_header, u32, write_dict, write_file


def decode_anim(data, anim, end):
    magic, frames, tex_count, pltt_count, tex_off, pltt_off = struct.unpack_from("<4sHBBHH", data, anim)
    if magic != b"M\0PT":
        raise ValueError("not a texture pattern animation")
    entries, unit = read_dict(data, anim + 12)
    if unit != 8:
        raise ValueError("unexpected texture pattern entry size")
    materials = []
    for name, entry in entries:
        count, flag, ratio, offset = struct.unpack_from("<HHHH", entry)
        keys = [list(struct.unpack_from("<HBB", data, anim + offset + 4 * i)) for i in range(count)]
        materials.append({"name": name, "flag": flag, "ratio": ratio, "keys": keys})
    textures = [decode_name(data[anim + tex_off + 16 * i : anim + tex_off + 16 * i + 16]) for i in range(tex_count)]
    palettes = [decode_name(data[anim + pltt_off + 16 * i : anim + pltt_off + 16 * i + 16]) for i in range(pltt_count)]
    return {"frames": frames, "materials": materials, "textures": textures, "palettes": palettes}


def encode_anim(anim):
    materials = anim["materials"]
    names = [m["name"] for m in materials]
    pos = 12 + len(write_dict(names, [bytes(8)] * len(materials), 8))
    keys, entries = b"", []
    for material in materials:
        entries.append(struct.pack("<HHHH", len(material["keys"]), material["flag"], material["ratio"], pos + len(keys)))
        keys += b"".join(struct.pack("<HBB", *key) for key in material["keys"])
    tex_off = pos + len(keys)
    pltt_off = tex_off + 16 * len(anim["textures"])
    out = bytearray(struct.pack("<4sHBBHH", b"M\0PT", anim["frames"], len(anim["textures"]), len(anim["palettes"]), tex_off, pltt_off))
    out += write_dict(names, entries, 8)
    out += keys
    out += b"".join(name_bytes(n) for n in anim["textures"] + anim["palettes"])
    return bytes(out)


def decode(data):
    version, size, blocks = read_file_header(data, b"BTP0")
    base = blocks[0]
    if data[base : base + 4] != b"PAT0":
        raise ValueError("missing PAT0 block")
    block_size = u32(data, base + 4)
    entries, unit = read_dict(data, base + 8)
    offsets = sorted(u32(e, 0) for _, e in entries) + [block_size]
    anims = []
    for name, entry in entries:
        off = u32(entry, 0)
        anim = {"name": name}
        anim.update(decode_anim(data, base + off, offsets[offsets.index(off) + 1] - off))
        anims.append(anim)
    return {"format": "nsbtp", "version": version, "anims": anims}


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
    return write_file(b"BTP0", model["version"], [block(b"PAT0", bytes(out))])
