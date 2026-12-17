"""Finds a hissatsu's animation archives, reads/writes their CTB clip tables and lists its act script."""

import importlib.util
import struct
from pathlib import Path

import ctb
from gamedata import ROOT

_spec = importlib.util.spec_from_file_location("ie3_compression", ROOT / "tools" / "ie3tools" / "compression.py")
compression = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(compression)

DATA = ROOT / "files" / "data_iz"
ASSET_DIRS = {
    "camera": ("cmr", DATA / "model" / "pac" / "cmr"),
    "effect": ("eff", DATA / "effect3d" / "eff"),
    "ball": ("bal", DATA / "model" / "pac" / "bal_pac"),
    "motion": ("pcm", DATA / "model" / "char" / "pcm"),
}

OP_NAMES = {
    0x3025: "load player motion", 0x3026: "play player clip", 0x3029: "load ball model", 0x302D: "load ball clips",
    0x302E: "play ball clip", 0x3031: "load effect", 0x3033: "place effect", 0x3038: "play effect clip",
    0x3047: "load camera", 0x3048: "play camera clip", 0x304A: "set act code", 0x6001: "flow control",
}


def asset_path(rel: str) -> Path:
    path = (DATA / rel).resolve()
    if DATA.resolve() not in path.parents:
        raise ValueError(f"{rel} is outside files/data_iz")
    return path


def list_act_assets(act: int, command_id=None):
    """Archives of an act family: act//10 plus any variant digit, then the per-kind index digits."""
    assets = []
    family = act // 10
    for kind, (name, directory) in ASSET_DIRS.items():
        for pac in sorted(directory.glob(f"{name}{family:05d}???.pac")):
            digits = pac.stem[len(name) :]
            slots = [{"name": s.name, "size": s.stat().st_size, "path": str(s.relative_to(DATA))} for s in sorted(pac.iterdir())]
            assets.append({"kind": kind, "pac": pac.name, "act": int(digits[:-2]), "index": int(digits[-2:]), "slots": slots})
    scripts = [act_script(code) for code in range(family * 10, family * 10 + 10) if code in act_index()]
    return {"command": command_id, "act": act, "assets": assets, "scripts": scripts}


def read_ctb(rel: str):
    return ctb.to_json(ctb.parse(asset_path(rel).read_bytes()))


def write_ctb(rel: str, doc) -> list[str]:
    path = asset_path(rel)
    if path.suffix != ".ctb":
        raise ValueError("only .ctb files can be written")
    data = ctb.serialize(ctb.from_json(doc))
    ctb.parse(data)
    if path.read_bytes() == data:
        return []
    path.write_bytes(data)
    return [rel]


def verify_all_ctb() -> int:
    count = 0
    for path in sorted(DATA.rglob("*.ctb")):
        data = path.read_bytes()
        if ctb.serialize(ctb.from_json(ctb.to_json(ctb.parse(data)))) != data:
            raise AssertionError(f"{path} does not round-trip")
        count += 1
    return count


_act_index = None


def act_index():
    global _act_index
    if _act_index is None:
        pkh = (DATA / "script" / "act.pkh").read_bytes()
        count = struct.unpack_from("<H", pkh, 0x16)[0]
        _act_index = {}
        for i in range(count):
            code, offset, size = struct.unpack_from("<III", pkh, 0x30 + 12 * i)
            _act_index[code] = (offset, size)
    return _act_index


def act_script(code: int):
    offset, size = act_index()[code]
    with open(DATA / "script" / "act.pkb", "rb") as f:
        f.seek(offset)
        raw = f.read(size)
    data = compression.lz_uncompress(raw) if raw[:1] == b"\x10" else raw
    return {"act": code, "ops": parse_ssd(data)}


def parse_ssd(data: bytes):
    _, _, _, inst_count, str_count, _, _ = struct.unpack_from("<4sIIhhII", data)
    off, ops = 0x20, []
    for _ in range(inst_count):
        num, size, op, argc, wait = struct.unpack_from("<HhHBB", data, off)
        type_words = (argc + 7) // 8
        words = struct.unpack_from(f"<{type_words}I", data, off + 8)
        types = [(words[n // 8] >> ((n & 7) * 4)) & 0xF for n in range(argc)]
        values = list(struct.unpack_from(f"<{argc}i", data, off + 8 + 4 * type_words))
        ops.append({"num": num, "op": op, "name": OP_NAMES.get(op, ""), "wait": wait, "types": types, "args": values})
        off += size
    by_num = {o["num"]: o for o in ops}
    for _ in range(str_count):
        num, slot, size = struct.unpack_from("<hBB", data, off)
        text = data[off + 4 : off + size].split(b"\0", 1)[0].decode("cp932", "replace")
        op = by_num.get(num)
        if op is not None:
            index = slot - (len(op["types"]) + 7) // 8
            if 0 <= index < len(op["args"]):
                op["args"][index] = text
        off += size
    return ops
