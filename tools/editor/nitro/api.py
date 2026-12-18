"""HTTP routes for the 3D viewer and motion editor: models, textures, players and NSBCA motions."""

import json
from functools import lru_cache
from pathlib import Path

from . import matanim, motion, nsbmd, nsbtx

DATA = Path(__file__).resolve().parents[3] / "files" / "data_iz"
CHAR = DATA / "model" / "char"
DEFAULT_SHOES_ROW = 1


def data_file(rel: str) -> Path:
    path = (DATA / rel).resolve()
    if not path.is_relative_to(DATA.resolve()) or not path.is_file():
        raise ValueError(f"no such data file: {rel}")
    return path


def rel_path(path: Path) -> str:
    return str(path.relative_to(DATA))


@lru_cache(maxsize=64)
def read_cached(path: Path, mtime: float) -> bytes:
    return path.read_bytes()


def read(rel: str) -> bytes:
    path = data_file(rel)
    return read_cached(path, path.stat().st_mtime)


def texture_sources(rels):
    sources = {}
    for rel in rels:
        data = read(rel)
        block = nsbtx.find_tex0(data)
        if block is None:
            continue
        tex0 = nsbtx.read_tex0(data, block)
        for name in tex0["textures"]:
            sources.setdefault(name, (rel, tex0))
    return sources


def model_json(rel: str, extra_textures=()):
    doc = nsbmd.parse(read(rel))
    model = doc["models"][0]
    parents, _, draws = nsbmd.run_sbc(model)
    sources = texture_sources([rel, *extra_textures])
    materials = []
    for mat in model["materials"]:
        tex = mat["texture"]
        entry = {"name": mat["name"], "polyAttr": mat["polyAttr"], "texParam": mat["texParam"], "texture": None}
        if tex in sources:
            src_rel, tex0 = sources[tex]
            info = tex0["textures"][tex]
            pal = mat["palette"] if mat["palette"] in tex0["palettes"] else None
            entry["texture"] = {"path": src_rel, "name": tex, "palette": pal, "width": info["width"], "height": info["height"], "format": info["format"]}
        materials.append(entry)
    bindings, binding_index = [], {}
    meshes = []
    for draw in draws:
        shape = model["shapes"][draw["shape"]]
        mat = materials[draw["material"]] if draw["material"] is not None else None
        size = (mat["texture"]["width"], mat["texture"]["height"]) if mat and mat["texture"] else (1, 1)
        mesh = {"material": draw["material"], "positions": [], "uvs": [], "colors": [], "normals": [], "bind": []}
        for tri in nsbmd.run_display_list(shape["dl"], model["posScale"], draw["slot"]):
            for pos, uv, color, normal, slot in tri:
                target = draw["slots"].get(slot) if slot is not None else None
                if target is None:
                    target = {"node": draw["node"] if draw["node"] is not None else 0}
                key = json.dumps(target, sort_keys=True)
                if key not in binding_index:
                    binding_index[key] = len(bindings)
                    bindings.append(target)
                mesh["positions"].extend(round(v, 5) for v in pos)
                mesh["uvs"].extend((round(uv[0] / size[0], 6), round(uv[1] / size[1], 6)))
                mesh["colors"].extend(round(c, 3) for c in color)
                mesh["normals"].extend(round(n, 4) for n in normal)
                mesh["bind"].append(binding_index[key])
        meshes.append(mesh)
    return {
        "name": model["name"],
        "path": rel,
        "nodes": model["nodes"],
        "parents": parents,
        "invBind": {str(k): v for k, v in model["invBind"].items()},
        "materials": materials,
        "bindings": bindings,
        "meshes": meshes,
    }


def texture_png(rel: str, name: str, palette):
    data = read(rel)
    tex0 = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    return nsbtx.png(*nsbtx.decode(tex0, name, palette or None))


def logic_rows(name):
    return json.loads((DATA / "logic" / f"{name}.json").read_text(encoding="utf-8"))["entries"]


def player_parts(unit_no: int, quality: str = "b", wear_type: int = 0, wear_no=None):
    """The body, hair, face and shoes models and the kit texture file of a player, as the game picks them.
    wear_no is a team's kit (team.json wearNo), wear_type 0/1 home field/keeper, 2/3 away; default: the unit's own."""
    unit = next((u for u in logic_rows("unitbase") if u["unitNo"] == unit_no), None)
    if unit is None:
        raise ValueError(f"no player with unitNo {unit_no}")
    wear = logic_rows("wearset")[(unit["defaultWearNo"] if wear_no is None else wear_no) + wear_type]
    body_type, body_no = unit["bodyType"], unit["bodyNo"]
    shoes = logic_rows("shoesinfo")[DEFAULT_SHOES_ROW]
    names = {
        "body": f"p{quality}b/p{quality}b{wear['param8']:02}{body_type:02}{body_no:02}.nsbmd",
        "hair": f"p{quality}h/p{quality}h00{unit['faceNo']:04}00.nsbmd",
        "face": f"p{quality}f/p{quality}f00{unit['faceNo']:04}00.nsbmd",
        "shoes": f"p{quality}s/p{quality}s{shoes['modelNo']:02}{body_type:02}{shoes['variant']:02}.nsbmd",
    }
    kit = CHAR / "ptb" / f"ptb00{wear['teamNo']:02}{wear['param9']:02}.nsbtx"
    parts = []
    for part, name in names.items():
        path = CHAR / name
        if path.exists():
            parts.append({"part": part, "path": rel_path(path)})
    return {
        "unitNo": unit_no,
        "name": unit["nickname"],
        "bodyType": body_type,
        "kit": rel_path(kit) if kit.exists() else None,
        "parts": parts,
    }


def rounded(value):
    if isinstance(value, float):
        return round(value, 5)
    if isinstance(value, list):
        return [rounded(v) for v in value]
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    return value


def motion_json(rel: str):
    data = read(rel)
    out = rounded(motion.decode(data))
    out["path"] = rel
    return out


def save_motion(body):
    rel = body["path"]
    path = data_file(rel)
    if path.suffix != ".nsbca":
        raise ValueError("only .nsbca files can be written")
    joints = {int(k): v for k, v in body["joints"].items()}
    data = motion.apply_edits(path.read_bytes(), int(body.get("anim", 0)), int(body["frames"]), joints)
    motion.decode(data)
    if data == path.read_bytes():
        return []
    path.write_bytes(data)
    return [rel]


def list_motions(kind: str, body_type=None):
    folders = {
        "player": CHAR / "pcm",
        "camera": DATA / "model" / "pac" / "cmr",
        "ball": DATA / "model" / "pac" / "bal_pac",
        "effect": DATA / "effect3d" / "eff",
    }
    out = []
    for pac in sorted(folders[kind].glob("*.pac")):
        if kind == "player" and body_type is not None and not pac.stem.endswith(f"{int(body_type):02}"):
            continue
        for slot in sorted(pac.glob("*.nsbca")):
            out.append(rel_path(slot))
    return out


def effect_json(pac_rel: str):
    """An effect pac's model, joint motion and material/texture animations, by slot extension."""
    pac = (DATA / pac_rel).resolve()
    if not pac.is_relative_to(DATA.resolve()) or not pac.is_dir():
        raise ValueError(f"no such pac: {pac_rel}")
    slots = {p.suffix: rel_path(p) for p in sorted(pac.iterdir()) if p.stat().st_size}
    if ".nsbmd" not in slots:
        raise ValueError(f"{pac_rel} has no model")
    out = {"model": slots[".nsbmd"], "motion": slots.get(".nsbca")}
    readers = {".nsbma": ("material", matanim.material_tracks), ".nsbta": ("srt", matanim.srt_tracks), ".nsbtp": ("pattern", matanim.pattern_tracks)}
    for suffix, (key, reader) in readers.items():
        if suffix in slots:
            out[key] = rounded(reader(read(slots[suffix])))
    return out


def bgr555(rgb):
    r, g, b = (max(0, min(31, round(c * 31))) for c in rgb)
    return r | g << 5 | b << 10


def colour_track(values, frames):
    if len(set(values)) == 1:
        return {"info": 0x2000 | frames, "const": values[0]}
    return {"info": frames, "data": list(values)}


def srt_track(values, frames):
    if len(set(values)) == 1:
        return {"last": frames, "flags": 0x20, "const": values[0] & 0xFFFFFFFF}
    return {"last": frames, "flags": 0, "data": list(values)}


def save_effect(body):
    """Writes edited material alpha/colour (NSBMA) and texture scroll (NSBTA) tracks of an effect pac."""
    from effects import nsbma, nsbta

    pac = body["pac"]
    written = []
    for suffix, key, codec in ((".nsbma", "material", nsbma), (".nsbta", "srt", nsbta)):
        edits = body.get(key) or {}
        if not edits:
            continue
        path = next((p for p in data_file(pac + "/01.nsbmd").parent.iterdir() if p.suffix == suffix), None)
        if path is None:
            raise ValueError(f"{pac} has no {suffix}")
        doc = codec.decode(path.read_bytes())
        anim = doc["anims"][0]
        frames = anim["frames"]
        for mat in anim["materials"]:
            edit = edits.get(mat["name"])
            if not edit:
                continue
            if key == "material":
                mat["alpha"] = colour_track([max(0, min(31, round(a * 31))) for a in edit["alpha"]][:frames], frames)
                mat["diffuse"] = colour_track([bgr555(c) for c in edit["diffuse"]][:frames], frames)
            else:
                for index, channel in ((4, "transS"), (5, "transT"), (0, "scaleS"), (1, "scaleT")):
                    mat[channel] = srt_track([round(row[index] * 4096) for row in edit][:frames], frames)
        data = codec.encode(doc)
        codec.decode(data)
        if data != path.read_bytes():
            path.write_bytes(data)
            written.append(rel_path(path))
    return written


def sprite_png(rel: str) -> bytes:
    """A 2D sprite PNG with palette index 0 made transparent, as the DS draws it."""
    import struct
    import zlib

    data = read(rel)
    if not rel.endswith(".png") or b"PLTE" not in data or b"tRNS" in data:
        return data
    at = data.index(b"PLTE") - 4
    end = at + 12 + struct.unpack(">I", data[at : at + 4])[0]
    trns = struct.pack(">I", 1) + b"tRNS" + b"\0" + struct.pack(">I", zlib.crc32(b"tRNS\0"))
    return data[:end] + trns + data[end:]


def handle_get(route: str, query):
    """Returns (content type, body bytes) for /api/nitro/<route>."""
    if route == "model":
        extra = [t for t in query.get("tex", "").split(",") if t]
        return "application/json", json.dumps(model_json(query["path"], extra)).encode()
    if route == "texture":
        return "image/png", texture_png(query["path"], query["name"], query.get("pal"))
    if route == "player":
        wear_no = int(query["wear"]) if query.get("wear") else None
        parts = player_parts(int(query["unit"]), query.get("quality", "b"), int(query.get("wearType", 0)), wear_no)
        return "application/json", json.dumps(parts).encode()
    if route == "motion":
        return "application/json", json.dumps(motion_json(query["path"])).encode()
    if route == "effect":
        return "application/json", json.dumps(effect_json(query["pac"])).encode()
    if route == "sprite":
        return "image/png", sprite_png(query["path"])
    if route == "motions":
        return "application/json", json.dumps(list_motions(query["kind"], query.get("bodyType"))).encode()
    raise ValueError(f"unknown endpoint {route}")


def handle_post(route: str, body):
    if route == "motion":
        return {"written": save_motion(body)}
    if route == "effect":
        return {"written": save_effect(body)}
    raise ValueError(f"unknown endpoint {route}")
