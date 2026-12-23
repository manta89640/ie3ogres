"""Textured effect meshes with optional joints shared between vertices."""

import math
import struct

from . import model, nitro

FX = 4096
FORMAT_A3I5, FORMAT_A5I3 = 1, 6
CULL = {"none": 3, "front": 2, "back": 1}
IDENTITY_NODE = struct.pack("<Hh", 0xF807, FX)


def pack_texels(fmt, indices, alphas):
    if fmt == FORMAT_A5I3:
        return bytes((i & 7) | (min(31, max(0, a)) << 3) for i, a in zip(indices, alphas))
    if fmt == FORMAT_A3I5:
        return bytes((i & 31) | (min(7, max(0, a)) << 5) for i, a in zip(indices, alphas))
    raise ValueError(f"unsupported texture format {fmt}")


def texture(name, width, height, indices, alphas, palette, fmt=FORMAT_A5I3):
    """palette: [(r, g, b)] in 0..255; indices/alphas: row-major per texel."""
    colours = [(r * 31 + 127) // 255 | ((g * 31 + 127) // 255) << 5 | ((b * 31 + 127) // 255) << 10 for r, g, b in palette]
    size = 8 if fmt == FORMAT_A5I3 else 32
    colours = (colours + [0] * size)[:size]
    return {"name": name, "width": width, "height": height, "format": fmt,
            "texels": pack_texels(fmt, indices, alphas), "palette": struct.pack(f"<{size}H", *colours)}


def gx_words(commands):
    """commands: [(op, [u32 args])] -> display list packed four ops per word."""
    out = b""
    for at in range(0, len(commands), 4):
        group = commands[at : at + 4]
        ops = [op for op, _ in group] + [0] * (4 - len(group))
        out += bytes(ops)
        for _, args in group:
            out += struct.pack(f"<{len(args)}I", *args)
    return out


def fx16(value):
    v = round(value * FX)
    if not -0x8000 <= v <= 0x7FFF:
        raise ValueError(f"vertex coordinate {value} out of range")
    return v & 0xFFFF


def primitives(polygons, strips):
    for kind in (3, 4):
        group = [p for p in polygons if len(p) == kind]
        if not group:
            continue
        if kind == 3 or not strips:
            yield kind - 3, group
            continue
        strip = []
        for a, b, c, d in group:
            if strip and strip[-1] != (a, b):
                yield 3, strip
                strip = []
            if not strip:
                strip.append((a, b))
            strip.append((d, c))
        yield 3, strip


def display_list(polygons, pos_scale, tex_size, strips=False, compact=False, slots=None):
    """Vertices are (pos, uv, rgb) or (pos, uv, rgb, joint name)."""
    commands = []
    for mode, group in primitives(polygons, strips):
        commands.append((0x40, [mode]))
        colour = None
        previous = None
        for polygon in group:
            for vertex in polygon:
                pos, uv, rgb = vertex[:3]
                if len(vertex) == 4:
                    commands.append((0x14, [slots[vertex[3]]]))
                packed = sum(max(0, min(31, round(c * 31))) << (5 * k) for k, c in enumerate(rgb))
                if packed != colour:
                    commands.append((0x20, [packed]))
                    colour = packed
                s = round(uv[0] * tex_size[0] * 16) & 0xFFFF
                t = round(uv[1] * tex_size[1] * 16) & 0xFFFF
                commands.append((0x22, [s | t << 16]))
                x, y, z = (fx16(c / pos_scale) for c in pos)
                if compact and previous is not None and z == previous[2]:
                    commands.append((0x25, [x | y << 16]))
                elif compact and previous is not None and y == previous[1]:
                    commands.append((0x26, [x | z << 16]))
                elif compact and previous is not None and x == previous[0]:
                    commands.append((0x27, [y | z << 16]))
                else:
                    commands.append((0x23, [x | y << 16, z]))
                previous = (x, y, z)
        commands.append((0x41, []))
    return gx_words(commands)


def material_record(part, texture_size):
    alpha = part.get("alpha", 31)
    poly = CULL[part.get("cull", "none")] << 6 | alpha << 16 | (part.get("polyId", 0) & 63) << 24
    if part.get("depthUpdate"):
        poly |= 1 << 11
    tex_param = 0
    if part.get("repeat", (False, False))[0]:
        tex_param |= 1 << 16
    if part.get("repeat", (False, False))[1]:
        tex_param |= 1 << 17
    diffuse = 0x7FFF | 0x8000
    emission = part.get("emission", 0)
    flags = 0x1FCE
    w, h = texture_size
    return struct.pack("<HHIIIIIIHHHHii", 0, 0x2C, diffuse, emission << 16, poly, 0x3F1FF8FF, tex_param, 0xFFFFFFFF, 0,
                       flags, w, h, FX, FX)


def render_commands(count, slots=()):
    sbc = bytes([0x26, 0, 0, 0, 0])
    for slot in range(1, len(slots)+1):
        sbc += bytes([0x66, count+slot, 0, 0, slot, 0])
    for i in range(count):
        node = i + 1
        sbc += bytes([0x06, node, 0, 0]) if i == 0 and not slots else bytes([0x46, node, 0, 0, 0])
        sbc += bytes([0x02, node, 1, 0x0B, 0x04, i, 0x05, i, 0x2B])
    return sbc + b"\x01"


def build(name, parts, textures, *, joint_names=()):
    """parts: [{name, texture, polygons, alpha, cull, polyId, repeat}]; textures: from texture()."""
    by_name = {t["name"]: t for t in textures}
    slots = {joint: i for i, joint in enumerate(joint_names, 1)}
    if len(slots) > 30 or len(slots) != len(joint_names):
        raise ValueError("Effect joints require unique matrix slots 1 through 30")
    extent = max(abs(c) for p in parts for poly in p["polygons"] for vertex in poly for c in vertex[0])
    pos_scale = 1 << max(0, math.ceil(math.log2(max(extent, 1e-6) / 7.9)))
    if slots and pos_scale != 1:
        raise ValueError("Stored joint matrices require unit position scale")
    shapes, materials, counts = [], [], [0, 0, 0]
    lows, highs = [1e9] * 3, [-1e9] * 3
    for part in parts:
        tex = by_name[part["texture"]]
        size = (tex["width"], tex["height"])
        strips = part.get("quadStrips", False)
        dl = display_list(part["polygons"], pos_scale, size, strips, part.get("compactVertices", False), slots)
        shapes.append({"name": part["name"], "flags": 0x6, "dl": dl})
        materials.append({"name": part["name"], "record": material_record(part, size)})
        counts[0] += sum(len(row) for _, group in primitives(part["polygons"], strips) for row in group)
        for poly in part["polygons"]:
            counts[1 if len(poly) == 3 else 2] += 1
            for vertex in poly:
                pos = vertex[0]
                lows = [min(a, b) for a, b in zip(lows, pos)]
                highs = [max(a, b) for a, b in zip(highs, pos)]
    box_extent = max(max(abs(v) for v in lows + highs), max(h - l for l, h in zip(lows, highs)))
    box_scale = 1 << max(0, math.ceil(math.log2(max(box_extent, 1e-6) / 7.9)))
    box = [fx16(v / box_scale) for v in lows] + [fx16((h - l) / box_scale) for l, h in zip(lows, highs)]
    info = struct.pack("<8B", 0, 2, 3, len(parts) + 1 + len(slots), len(parts), len(parts), 1 + len(slots), 0)
    info += struct.pack("<ii4H6Hii", pos_scale * FX, FX // pos_scale, counts[0], counts[1] + counts[2], counts[1],
                        counts[2], *box, box_scale * FX, FX // box_scale)
    pairs = {}
    for index, part in enumerate(parts):
        pairs.setdefault(part["texture"], []).append(index)
    texture_pairs = [{"name": n, "materials": pairs[n], "bound": 0} for n in sorted(pairs)]
    palette_pairs = [{"name": n, "materials": pairs[n], "bound": 0} for n in sorted(pairs)]
    nodes = [{"name": "out", "record": IDENTITY_NODE}] + [{"name": p["name"], "record": IDENTITY_NODE} for p in parts]
    nodes.extend({"name": joint, "record": IDENTITY_NODE} for joint in slots)
    mdl = {"name": name, "info": info, "nodes": nodes, "sbc": render_commands(len(parts), slots), "materials": materials,
           "texturePairs": texture_pairs, "palettePairs": palette_pairs, "shapes": shapes, "envelopes": None}

    tex_data, pal_data, tex_entries, pal_entries = b"", b"", [], []
    for tex in textures:
        w, h = tex["width"], tex["height"]
        param = len(tex_data) >> 3 | (int(math.log2(w)) - 3) << 20 | (int(math.log2(h)) - 3) << 23 | tex["format"] << 26
        if tex.get("transparent0"):
            param |= 1 << 29
        tex_entries.append({"name": tex["name"], "param": param, "extra": w | h << 11 | 0x80000000})
        tex_data += nitro.pad(tex["texels"], 8)
        pal_entries.append({"name": tex["name"], "offset": len(pal_data), "flag": 0})
        pal_data += nitro.pad(tex["palette"], 8)
    tex0 = {"texData": tex_data, "c4Data": b"", "c4Index": b"", "palData": pal_data, "palFlags": 0,
            "textures": tex_entries, "palettes": pal_entries}
    data = model.build({"version": 2, "models": [mdl], "tex0": tex0})
    model.decode(data)
    return data
