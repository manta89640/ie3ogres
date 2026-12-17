"""Finds a hissatsu's animation archives, reads/writes their CTB clip tables and lists its act script."""

from pathlib import Path

import ctb
from actscript.store import Store
from gamedata import ROOT

DATA = ROOT / "files" / "data_iz"
ASSET_DIRS = {
    "camera": ("cmr", DATA / "model" / "pac" / "cmr"),
    "effect": ("eff", DATA / "effect3d" / "eff"),
    "ball": ("bal", DATA / "model" / "pac" / "bal_pac"),
    "motion": ("pcm", DATA / "model" / "char" / "pcm"),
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


def act_index():
    return set(Store().codes())


def act_script(code: int):
    return {"act": code, "ops": Store().load(code)["flat"]}
