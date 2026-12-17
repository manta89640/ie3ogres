"""HTTP routes for the 3D viewer and motion editor: models, textures, players and NSBCA motions."""

import json
from functools import lru_cache
from pathlib import Path

from . import motion, nsbmd, nsbtx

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
            entry["texture"] = {"path": src_rel, "name": tex, "palette": pal, "width": info["width"], "height": info["height"]}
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


def player_parts(unit_no: int, quality: str = "b", wear_type: int = 0):
    """The body, hair, face and shoes models and the kit texture file of a player, as the game picks them."""
    unit = next((u for u in logic_rows("unitbase") if u["unitNo"] == unit_no), None)
    if unit is None:
        raise ValueError(f"no player with unitNo {unit_no}")
    wear = logic_rows("wearset")[unit["defaultWearNo"] + wear_type]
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
    folders = {"player": CHAR / "pcm", "camera": DATA / "model" / "pac" / "cmr", "ball": DATA / "model" / "pac" / "bal_pac"}
    out = []
    for pac in sorted(folders[kind].glob("*.pac")):
        if kind == "player" and body_type is not None and not pac.stem.endswith(f"{int(body_type):02}"):
            continue
        for slot in sorted(pac.glob("*.nsbca")):
            out.append(rel_path(slot))
    return out


def handle_get(route: str, query):
    """Returns (content type, body bytes) for /api/nitro/<route>."""
    if route == "model":
        extra = [t for t in query.get("tex", "").split(",") if t]
        return "application/json", json.dumps(model_json(query["path"], extra)).encode()
    if route == "texture":
        return "image/png", texture_png(query["path"], query["name"], query.get("pal"))
    if route == "player":
        return "application/json", json.dumps(player_parts(int(query["unit"]), query.get("quality", "b"))).encode()
    if route == "motion":
        return "application/json", json.dumps(motion_json(query["path"])).encode()
    if route == "motions":
        return "application/json", json.dumps(list_motions(query["kind"], query.get("bodyType"))).encode()
    raise ValueError(f"unknown endpoint {route}")


def handle_post(route: str, body):
    if route == "motion":
        return {"written": save_motion(body)}
    raise ValueError(f"unknown endpoint {route}")
