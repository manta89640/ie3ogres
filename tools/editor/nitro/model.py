"""NSBMD model files as editable documents: decode every block and build them back byte for byte.

`decode` keeps what the renderer needs (node SRT records, render commands, materials, shapes, textures);
`build` lays the blocks out the way the game's converter did, so unedited models rebuild identically.
"""

import struct

from . import nitro

FX = 4096
NO_STACK_SLOT = 31 << 11
NODE_TRANS_ZERO, NODE_ROT_ZERO, NODE_SCALE_ONE = 1, 2, 4
MAT_TEXMTX_SCALEONE, MAT_TEXMTX_ROTZERO, MAT_TEXMTX_TRANSZERO = 2, 4, 8
MAT_EFFECTMTX = 0x2000
SHAPE_NORMAL, SHAPE_COLOR, SHAPE_TEXCOORD = 1, 2, 4
GX_ARGS = {
    0x00: 0, 0x10: 1, 0x11: 0, 0x12: 1, 0x13: 1, 0x14: 1, 0x15: 0, 0x16: 16, 0x17: 12, 0x18: 16, 0x19: 12, 0x1A: 9,
    0x1B: 3, 0x1C: 3, 0x20: 1, 0x21: 1, 0x22: 1, 0x23: 2, 0x24: 1, 0x25: 1, 0x26: 1, 0x27: 1, 0x28: 1, 0x29: 1,
    0x2A: 1, 0x2B: 1, 0x30: 1, 0x31: 1, 0x32: 1, 0x33: 1, 0x34: 32, 0x40: 1, 0x41: 0, 0x50: 1, 0x60: 1, 0x70: 3,
    0x71: 2, 0x72: 1,
}
TEX_BYTES_PER_PIXEL = {1: 1, 2: 0.25, 3: 0.5, 4: 1, 6: 1, 7: 2}


def node_record_size(flags):
    size = 4
    if not flags & NODE_TRANS_ZERO:
        size += 12
    if not flags & NODE_ROT_ZERO:
        size += 4 if flags & 8 else 16
    if not flags & NODE_SCALE_ONE:
        size += 24
    return size


def material_extra_size(flags):
    size = 0
    if not flags & MAT_TEXMTX_SCALEONE:
        size += 8
    if not flags & MAT_TEXMTX_ROTZERO:
        size += 4
    if not flags & MAT_TEXMTX_TRANSZERO:
        size += 8
    if flags & MAT_EFFECTMTX:
        size += 64
    return size


def decode_model(data, base, name):
    size, sbc_off, mat_off, shp_off, evp_off = struct.unpack_from("<5I", data, base)
    info = data[base + 0x14 : base + 0x40]
    nodes = []
    for node_name, offset in nitro.read_dict(data, base + 0x40):
        at = base + 0x40 + offset
        flags = struct.unpack_from("<H", data, at)[0]
        nodes.append({"name": node_name, "record": data[at : at + node_record_size(flags)]})

    mat_base = base + mat_off
    tex_off, pal_off = struct.unpack_from("<HH", data, mat_base)
    materials = []
    for mat_name, offset in nitro.read_dict(data, mat_base + 4):
        at = mat_base + offset
        record = data[at : at + struct.unpack_from("<H", data, at + 2)[0]]
        materials.append({"name": mat_name, "record": record})
    pairs = {}
    for key, off in (("texturePairs", tex_off), ("palettePairs", pal_off)):
        pairs[key] = []
        for pair_name, entry in nitro.read_dict_raw(data, mat_base + off):
            list_off, count, bound = struct.unpack_from("<HBB", entry)
            pairs[key].append({"name": pair_name, "materials": list(data[mat_base + list_off : mat_base + list_off + count]),
                               "bound": bound})

    shapes = []
    for shape_name, offset in nitro.read_dict(data, base + shp_off):
        at = base + shp_off + offset
        tag, record_size, flags, dl_off, dl_size = struct.unpack_from("<HHIII", data, at)
        shapes.append({"name": shape_name, "tag": tag, "flags": flags, "dl": data[at + dl_off : at + dl_off + dl_size]})
    return {
        "name": name,
        "info": info,
        "nodes": nodes,
        "sbc": data[base + sbc_off : base + mat_off],
        "materials": materials,
        **pairs,
        "shapes": shapes,
        "envelopes": data[base + evp_off : base + size] if evp_off else None,
    }


def decode_tex0(data, base):
    head = data[base : base + 0x3C]
    tex_size = struct.unpack_from("<H", head, 0x0C)[0] << 3
    tex_dict, tex_data = struct.unpack_from("<H", head, 0x0E)[0], struct.unpack_from("<I", head, 0x14)[0]
    c4_size = struct.unpack_from("<H", head, 0x1C)[0] << 3
    c4_data, c4_index = struct.unpack_from("<II", head, 0x24)
    pal_info = struct.unpack_from("<I", head, 0x30)[0]
    pal_size = (pal_info & 0xFFFF) << 3
    pal_dict, pal_data = struct.unpack_from("<II", head, 0x34)
    textures = []
    for name, entry in nitro.read_dict_raw(data, base + tex_dict):
        param, extra = struct.unpack_from("<II", entry)
        textures.append({"name": name, "param": param, "extra": extra})
    palettes = []
    for name, entry in nitro.read_dict_raw(data, base + pal_dict):
        offset, flag = struct.unpack_from("<HH", entry)
        palettes.append({"name": name, "offset": offset << 3, "flag": flag})
    return {
        "texData": data[base + tex_data : base + tex_data + tex_size],
        "c4Data": data[base + c4_data : base + c4_data + c4_size],
        "c4Index": data[base + c4_index : base + c4_index + c4_size // 2],
        "palData": data[base + pal_data : base + pal_data + pal_size],
        "palFlags": pal_info >> 16,
        "textures": textures,
        "palettes": palettes,
    }


def decode(data: bytes):
    header = nitro.read_header(data, b"BMD0")
    doc = {"version": header["version"], "models": [], "tex0": None}
    for block in header["blocks"]:
        magic = data[block : block + 4]
        if magic == b"MDL0":
            for name, offset in nitro.read_dict(data, block + 8):
                doc["models"].append(decode_model(data, block + offset, name))
        elif magic == b"TEX0":
            doc["tex0"] = decode_tex0(data, block)
        else:
            raise ValueError(f"unknown block {magic!r}")
    return doc


def build_dict(names, entries):
    return nitro.build_dict(names, entries)


def build_material_block(model):
    materials = model["materials"]
    mat_dict_size = len(build_dict([m["name"] for m in materials], [b"\0" * 4] * len(materials)))
    pair_kinds = ("texturePairs", "palettePairs")
    pair_sizes = [len(build_dict([p["name"] for p in model[k]], [b"\0" * 4] * len(model[k]))) for k in pair_kinds]
    tex_off = 4 + mat_dict_size
    pal_off = tex_off + pair_sizes[0]
    lists_off = pal_off + pair_sizes[1]
    lists = b""
    pair_dicts = []
    for kind in pair_kinds:
        entries = []
        for pair in model[kind]:
            entries.append(struct.pack("<HBB", lists_off + len(lists), len(pair["materials"]), pair["bound"]))
            lists += bytes(pair["materials"])
        pair_dicts.append(build_dict([p["name"] for p in model[kind]], entries))
    records_off = nitro.align(lists_off + len(lists), 4)
    offsets, records = [], b""
    for material in materials:
        offsets.append(struct.pack("<I", records_off + len(records)))
        records += material["record"]
    mat_dict = build_dict([m["name"] for m in materials], offsets)
    block = struct.pack("<HH", tex_off, pal_off) + mat_dict + pair_dicts[0] + pair_dicts[1] + lists
    return nitro.pad(block, 4) + records


def build_shape_block(shapes):
    dict_size = len(build_dict([s["name"] for s in shapes], [b"\0" * 4] * len(shapes)))
    headers, lists = b"", b""
    offsets = []
    dl_base = dict_size + 16 * len(shapes)
    for i, shape in enumerate(shapes):
        offsets.append(struct.pack("<I", dict_size + 16 * i))
        dl_off = dl_base + len(lists) - (dict_size + 16 * i)
        headers += struct.pack("<HHIII", shape.get("tag", 0), 16, shape["flags"], dl_off, len(shape["dl"]))
        lists += shape["dl"]
    return build_dict([s["name"] for s in shapes], offsets) + headers + lists


def build_model(model):
    node_offsets, node_records = [], b""
    node_dict_size = len(build_dict([n["name"] for n in model["nodes"]], [b"\0" * 4] * len(model["nodes"])))
    for node in model["nodes"]:
        node_offsets.append(struct.pack("<I", node_dict_size + len(node_records)))
        node_records += node["record"]
    nodes = build_dict([n["name"] for n in model["nodes"]], node_offsets) + node_records
    sbc_off = 0x40 + len(nodes)
    sbc = nitro.pad(model["sbc"], 4)
    mat_off = sbc_off + len(sbc)
    materials = build_material_block(model)
    shp_off = mat_off + len(materials)
    shapes = build_shape_block(model["shapes"])
    evp_off = shp_off + len(shapes)
    envelopes = model["envelopes"] or b""
    size = evp_off + len(envelopes)
    head = struct.pack("<5I", size, sbc_off, mat_off, shp_off, evp_off) + model["info"]
    return head + nodes + sbc + materials + shapes + envelopes


def build_tex0(tex0):
    textures, palettes = tex0["textures"], tex0["palettes"]
    tex_dict = build_dict([t["name"] for t in textures], [struct.pack("<II", t["param"], t["extra"]) for t in textures])
    pal_dict = build_dict([p["name"] for p in palettes], [struct.pack("<HH", p["offset"] >> 3, p["flag"]) for p in palettes])
    tex_dict_off = 0x3C
    pal_dict_off = tex_dict_off + len(tex_dict)
    tex_data_off = pal_dict_off + len(pal_dict)
    c4_data_off = tex_data_off + len(tex0["texData"])
    c4_index_off = c4_data_off + len(tex0["c4Data"])
    pal_data_off = c4_index_off + len(tex0["c4Index"])
    size = pal_data_off + len(tex0["palData"])
    head = b"TEX0" + struct.pack("<II", size, 0)
    head += struct.pack("<HHII", len(tex0["texData"]) >> 3, tex_dict_off, 0, tex_data_off)
    head += struct.pack("<IHHII", 0, len(tex0["c4Data"]) >> 3, tex_dict_off, 0, c4_data_off)
    head += struct.pack("<IIIII", c4_index_off, 0, len(tex0["palData"]) >> 3 | tex0.get("palFlags", 0) << 16, pal_dict_off, pal_data_off)
    return head + tex_dict + pal_dict + tex0["texData"] + tex0["c4Data"] + tex0["c4Index"] + tex0["palData"]


def build(doc) -> bytes:
    models = [build_model(m) for m in doc["models"]]
    dict_size = len(build_dict([m["name"] for m in doc["models"]], [b"\0" * 4] * len(models)))
    offsets, body = [], b""
    for model in models:
        offsets.append(struct.pack("<I", 8 + dict_size + len(body)))
        body += model
    mdl0 = build_dict([m["name"] for m in doc["models"]], offsets) + body
    blocks = [b"MDL0" + struct.pack("<I", 8 + len(mdl0)) + mdl0]
    if doc["tex0"]:
        blocks.append(build_tex0(doc["tex0"]))
    return nitro.write_file(b"BMD0", doc["version"], blocks)
