"""NSBMD (BMD0/MDL0) reader: skeleton, render commands, materials and display lists as triangles."""

import struct

from . import nitro

FX = 4096.0

SBC_ARGS = {0x00: 0, 0x01: 0, 0x02: 2, 0x03: 1, 0x04: 1, 0x05: 1, 0x06: 3, 0x07: 1, 0x08: 1, 0x0B: 0, 0x0C: 2, 0x0D: 2}
GX_ARGS = {
    0x00: 0, 0x10: 1, 0x11: 0, 0x12: 1, 0x13: 1, 0x14: 1, 0x15: 0, 0x16: 16, 0x17: 12, 0x18: 16, 0x19: 12, 0x1A: 9,
    0x1B: 3, 0x1C: 3, 0x20: 1, 0x21: 1, 0x22: 1, 0x23: 2, 0x24: 1, 0x25: 1, 0x26: 1, 0x27: 1, 0x28: 1, 0x29: 1,
    0x2A: 1, 0x2B: 1, 0x30: 1, 0x31: 1, 0x32: 1, 0x33: 1, 0x34: 32, 0x40: 1, 0x41: 0, 0x50: 1, 0x60: 1, 0x70: 3,
    0x71: 2, 0x72: 1,
}
PIVOT_OTHERS = ((1, 2), (0, 2), (0, 1))


def sign_extend(value, bits):
    return value - (1 << bits) if value & (1 << (bits - 1)) else value


def pivot_matrix(flags, a, b):
    """3x3 row-major matrix of a pivot-compressed rotation (flags hold pivot index and sign bits)."""
    pivot, neg = (flags >> 4) & 0xF, (flags >> 8) & 0xF
    row, col = pivot // 3, pivot % 3
    one = -1.0 if neg & 1 else 1.0
    c = -b if neg & 2 else b
    d = -a if neg & 4 else a
    m = [[0.0] * 3 for _ in range(3)]
    m[row][col] = one
    (r0, r1), (c0, c1) = PIVOT_OTHERS[row], PIVOT_OTHERS[col]
    m[r0][c0], m[r0][c1], m[r1][c0], m[r1][c1] = a / FX, b / FX, c / FX, d / FX
    return [x for r in m for x in r]


def parse(data: bytes):
    header = nitro.read_header(data, b"BMD0")
    out = {"models": [], "textures": None}
    for block in header["blocks"]:
        magic = data[block : block + 4]
        if magic == b"MDL0":
            for name, offset in nitro.read_dict(data, block + 8):
                out["models"].append(parse_model(data, block + offset, name))
        elif magic == b"TEX0":
            out["textures"] = block
    return out


def parse_model(data, base, name):
    size, sbc_off, mat_off, shp_off, evp_off = struct.unpack_from("<5I", data, base)
    (sbc_type, scaling, texmtx_mode, node_count, mat_count, shp_count, first_unused) = struct.unpack_from("<7B", data, base + 0x14)
    pos_scale, inv_pos_scale = struct.unpack_from("<ii", data, base + 0x1C)
    nodes_base = base + 0x40
    nodes = []
    for node_name, offset in nitro.read_dict(data, nodes_base):
        nodes.append(parse_node(data, nodes_base + offset, node_name))
    materials = parse_materials(data, base + mat_off)
    shapes = []
    for shp_name, offset in nitro.read_dict(data, base + shp_off):
        at = base + shp_off + offset
        _tag, _size, flags, dl_off, dl_size = struct.unpack_from("<HHIII", data, at)
        shapes.append({"name": shp_name, "flags": flags, "dl": data[at + dl_off : at + dl_off + dl_size], "dlAt": at + dl_off})
    sbc = data[base + sbc_off : base + mat_off]
    inv_bind = {}
    if evp_off and evp_off != size:
        inv_bind = parse_inverse_binds(data, base + evp_off, len(nodes))
    return {
        "name": name,
        "posScale": pos_scale / FX,
        "nodes": nodes,
        "materials": materials,
        "shapes": shapes,
        "sbc": sbc,
        "invBind": inv_bind,
        "scalingRule": scaling,
    }


def parse_node(data, at, name):
    flags, m00 = struct.unpack_from("<Hh", data, at)
    pos = at + 4
    node = {"name": name, "t": [0.0, 0.0, 0.0], "r": [1.0, 0, 0, 0, 1.0, 0, 0, 0, 1.0], "s": [1.0, 1.0, 1.0]}
    if not flags & 1:
        node["t"] = [v / FX for v in struct.unpack_from("<3i", data, pos)]
        pos += 12
    if not flags & 2:
        if flags & 8:
            a, b = struct.unpack_from("<hh", data, pos)
            node["r"] = pivot_matrix(flags, a, b)
            pos += 4
        else:
            rest = struct.unpack_from("<8h", data, pos)
            node["r"] = [v / FX for v in (m00,) + rest]
            pos += 16
    if not flags & 4:
        node["s"] = [v / FX for v in struct.unpack_from("<3i", data, pos)]
    return node


def parse_inverse_binds(data, at, count):
    out = {}
    for i in range(count):
        values = struct.unpack_from("<12i", data, at + i * 0x54)
        out[i] = [v / FX for v in values]
    return out


def parse_materials(data, base):
    tex_pairs_off, pal_pairs_off = struct.unpack_from("<HH", data, base)
    materials = []
    for name, offset in nitro.read_dict(data, base + 4):
        at = base + offset
        _tag, _size, dif_amb, spe_emi, poly_attr, poly_mask, tex_param, tex_mask, pltt_base, flag, w, h = struct.unpack_from(
            "<HHIIIIIIHHHH", data, at
        )
        materials.append(
            {
                "name": name,
                "difAmb": dif_amb,
                "polyAttr": poly_attr,
                "texParam": tex_param,
                "flag": flag,
                "width": w,
                "height": h,
                "texture": None,
                "palette": None,
            }
        )
    for key, off in (("texture", tex_pairs_off), ("palette", pal_pairs_off)):
        for name, entry in nitro.read_dict_raw(data, base + off):
            list_off, num, _bound = struct.unpack_from("<HBB", entry)
            for i in range(num):
                materials[data[base + list_off + i]][key] = name
    return materials


def run_sbc(model):
    """Interprets the render commands into a joint hierarchy, matrix stack slots and per-shape draws."""
    sbc = model["sbc"]
    parents = [-1] * len(model["nodes"])
    slots = {}
    draws = []
    current_slot = None
    current_node = None
    material = None
    pos = 0
    while pos < len(sbc):
        op = sbc[pos]
        cmd = op & 0x1F
        pos += 1
        if cmd == 0x01:
            break
        if cmd == 0x02:
            pos += 2
        elif cmd == 0x03:
            current_slot = sbc[pos]
            pos += 1
        elif cmd == 0x04:
            material = sbc[pos]
            pos += 1
        elif cmd == 0x05:
            draws.append({"shape": sbc[pos], "material": material, "slot": current_slot, "node": current_node, "slots": dict(slots)})
            pos += 1
        elif cmd == 0x06:
            node, parent, _flags = sbc[pos : pos + 3]
            pos += 3
            if node != parent:
                parents[node] = parent
            current_node = node
            dest = src = None
            if op & 0x20:
                dest = sbc[pos]
                pos += 1
            if op & 0x40:
                src = sbc[pos]
                pos += 1
            if dest is not None:
                slots[dest] = {"node": node}
                current_slot = dest
            else:
                current_slot = None
        elif cmd in (0x07, 0x08):
            pos += 1 + (1 if op & 0x20 else 0) + (1 if op & 0x40 else 0)
        elif cmd == 0x09:
            dest, count = sbc[pos], sbc[pos + 1]
            pos += 2
            mix = []
            for _ in range(count):
                _src, node, weight = sbc[pos : pos + 3]
                pos += 3
                mix.append([node, weight / 256.0])
            slots[dest] = {"mix": mix}
        elif cmd == 0x0A:
            pos += 8
        elif cmd in (0x0B, 0x00):
            pass
        elif cmd in (0x0C, 0x0D):
            pos += 2
        else:
            raise ValueError(f"unknown render command {op:#x} at {pos - 1}")
    return parents, slots, draws


def run_display_list(dl: bytes, pos_scale: float, start_slot):
    """Executes a GX display list into triangles: lists of (position, uv, color, normal, slot) vertices."""
    tris = []
    prim, strip = 0, []
    vtx = [0, 0, 0]
    uv = (0.0, 0.0)
    color = (1.0, 1.0, 1.0)
    normal = (0.0, 0.0, 1.0)
    slot = start_slot
    pos = 0

    def emit():
        strip.append(((vtx[0] / FX * pos_scale, vtx[1] / FX * pos_scale, vtx[2] / FX * pos_scale), uv, color, normal, slot))
        n = len(strip)
        if prim == 0 and n == 3:
            tris.append(tuple(strip))
            strip.clear()
        elif prim == 1 and n == 4:
            tris.extend(((strip[0], strip[1], strip[2]), (strip[0], strip[2], strip[3])))
            strip.clear()
        elif prim == 2 and n >= 3:
            tris.append((strip[n - 3], strip[n - 2], strip[n - 1]) if n % 2 else (strip[n - 2], strip[n - 3], strip[n - 1]))
        elif prim == 3 and n >= 4 and n % 2 == 0:
            tris.extend(((strip[n - 4], strip[n - 3], strip[n - 1]), (strip[n - 4], strip[n - 1], strip[n - 2])))

    while pos + 4 <= len(dl):
        ops = dl[pos : pos + 4]
        pos += 4
        for op in ops:
            count = GX_ARGS.get(op)
            if count is None:
                raise ValueError(f"unknown GX command {op:#x}")
            args = struct.unpack_from(f"<{count}I", dl, pos)
            pos += 4 * count
            if op == 0x14:
                slot = args[0] & 0x1F
            elif op == 0x20:
                c = args[0]
                color = ((c & 31) / 31.0, ((c >> 5) & 31) / 31.0, ((c >> 10) & 31) / 31.0)
            elif op == 0x21:
                n = args[0]
                normal = tuple(sign_extend((n >> s) & 0x3FF, 10) / 512.0 for s in (0, 10, 20))
            elif op == 0x22:
                t = args[0]
                uv = (sign_extend(t & 0xFFFF, 16) / 16.0, sign_extend(t >> 16, 16) / 16.0)
            elif op == 0x23:
                vtx = [sign_extend(args[0] & 0xFFFF, 16), sign_extend(args[0] >> 16, 16), sign_extend(args[1] & 0xFFFF, 16)]
                emit()
            elif op == 0x24:
                vtx = [sign_extend((args[0] >> s) & 0x3FF, 10) << 6 for s in (0, 10, 20)]
                emit()
            elif op in (0x25, 0x26, 0x27):
                a, b = sign_extend(args[0] & 0xFFFF, 16), sign_extend(args[0] >> 16, 16)
                if op == 0x25:
                    vtx = [a, b, vtx[2]]
                elif op == 0x26:
                    vtx = [a, vtx[1], b]
                else:
                    vtx = [vtx[0], a, b]
                emit()
            elif op == 0x28:
                vtx = [vtx[i] + sign_extend((args[0] >> s) & 0x3FF, 10) for i, s in enumerate((0, 10, 20))]
                emit()
            elif op == 0x40:
                prim = args[0] & 3
                strip.clear()
            elif op == 0x41:
                strip.clear()
    return tris
