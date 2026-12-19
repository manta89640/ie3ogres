#!/usr/bin/env python3
"""Checks that the editor round-trips the repo's data unchanged and that edits still compile."""

import copy
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EDITOR = Path(__file__).resolve().parent
sys.path.insert(0, str(EDITOR))

import animation  # noqa: E402
from nitro import api as nitro_api, author, motion, nitro, nsbca  # noqa: E402
from actscript import build as act_build, ssd, text  # noqa: E402
from actscript.store import Store  # noqa: E402
from gamedata import ROOT, GameData  # noqa: E402

TABLE_PY = ROOT / "tools" / "ie3tools" / "table.py"
STRTABLE_PY = ROOT / "tools" / "ie3tools" / "strtable.py"


def copy_logic(dest: Path) -> Path:
    logic = dest / "files" / "data_iz" / "logic"
    logic.mkdir(parents=True)
    for path in (ROOT / "files" / "data_iz" / "logic").glob("*.json"):
        shutil.copy(path, logic / path.name)
    return logic


def compile_all(logic: Path, out: Path):
    for path in sorted(logic.glob("*.json")):
        if path.name.endswith(".str.json"):
            subprocess.run([sys.executable, STRTABLE_PY, "-c", path, out / path.name.replace(".str.json", ".STR")], check=True)
        elif path.name == "team.json":
            subprocess.run([sys.executable, TABLE_PY, "-c", "--pkh", out / "team.pkh", path, out / "team.pkb"], check=True)
        else:
            subprocess.run([sys.executable, TABLE_PY, "-c", path, out / path.name.replace(".json", ".dat")], check=True)


def check_roundtrip(temp: Path):
    copy_logic(temp)
    data = GameData(temp)
    written = data.save(json.loads(json.dumps(data.load())))
    assert written == [], f"unchanged save rewrote {written}"
    print("ok: load + save without edits leaves every JSON file byte-identical")


def check_edits(temp: Path):
    logic = copy_logic(temp)
    data = GameData(temp)
    model = data.load()

    newcomer = copy.deepcopy(model["players"][1])
    newcomer["unitNo"] = 4000
    newcomer["fullname"] = "テスト　選手"
    newcomer["description"] = "とても長い説明文です。" * 6
    model["players"].append(newcomer)
    model["players"][2]["description"] = "短い"
    model["players"][3] = copy.deepcopy(model["emptyPlayer"])

    free = next(c for c in model["commands"] if c["id"] and not c["name"] and not c["category"])
    free |= copy.deepcopy({k: v for k, v in model["commands"][259].items() if k != "id"})
    free["name"] = "テスト技"
    model["commands"][5] |= {"description": "説明を書きかえた。\n二行目もある。"}

    team = copy.deepcopy(model["teams"][1])
    team["code"] = team["teamNo"] = max(t["code"] for t in model["teams"]) + 1
    team["members"][16]["unitNo"] = 4000
    model["teams"].append(team)
    del model["teams"][5]

    data.save(model)
    out = temp / "out"
    out.mkdir()
    compile_all(logic, out)

    reloaded = GameData(temp).load()
    players = reloaded["players"]
    numbers = [p["unitNo"] for p in players if p["unitNo"]]
    assert numbers == sorted(numbers), "unitno is not sorted"
    assert players[0]["unitNo"] == 0
    hit = next(p for p in players if p["unitNo"] == 4000)
    assert hit["description"] == newcomer["description"] and hit["fullname"] == newcomer["fullname"]
    assert next(p for p in players if p["unitNo"] == model["players"][2]["unitNo"])["description"] == "短い"
    assert len(players) == len(model["players"])
    assert reloaded["commands"][free["id"]]["name"] == "テスト技"
    assert reloaded["commands"][5]["description"].startswith("説明を書きかえた")
    assert len(reloaded["teams"]) == len(model["teams"])
    print("ok: added/removed players, hissatsu and teams save, reload and compile")


def check_ctb():
    count = animation.verify_all_ctb()
    print(f"ok: {count} CTB files parse and re-serialize byte-identically")


def check_nsbca():
    count = nsbca.verify_tree(ROOT / "files" / "data_iz")
    print(f"ok: {count} NSBCA files parse to JSON and re-serialize byte-identically")


def check_nitro_dicts():
    import struct

    count = 0
    for path in sorted((ROOT / "files" / "data_iz" / "model").rglob("*.nsbtx")):
        data = path.read_bytes()
        for block in nitro.read_header(data, b"BTX0")["blocks"]:
            for offset in (struct.unpack_from("<H", data, block + 0xE)[0], struct.unpack_from("<I", data, block + 0x34)[0]):
                pos = block + offset
                entries = nitro.read_dict_raw(data, pos)
                size = struct.unpack_from("<H", data, pos + 2)[0]
                if nitro.build_dict([n for n, _ in entries], [e for _, e in entries]) != data[pos : pos + size]:
                    raise AssertionError(f"{path}: dictionary at {pos:#x} does not rebuild")
                count += 1
    print(f"ok: {count} NSBTX resource dictionaries rebuild byte-identically")


ORIGINAL_ACT_SHA1 = {"act.pkb": "46dd0cbbdca61897a902032ec70e458a7d3615bc", "act.pkh": "9ef52d89934926b6098ec7a356142e2d04f314e0"}


def check_act_scripts(temp: Path):
    store = Store()
    for code in store.codes():
        source = store.source(code)
        data = act_build.compile_source(source)
        if act_build.decompile_binary(data) != source:
            raise AssertionError(f"act {code}: text -> SSD -> text changes the source")
        if ssd.serialize(ssd.parse(data)) != data:
            raise AssertionError(f"act {code}: SSD does not re-serialize identically")
    print(f"ok: {len(store.codes())} act scripts compile and decompile back to the same text")

    tree = text.parse_text(store.source(104270))
    tree[0:0] = [{"op": 0x3005, "wait": 0, "args": [{"int": 3}]}, {"block": [{"op": 0x6014, "wait": 1, "args": [{"expr": {"op": 0x7003, "wait": 1, "args": [{"var": "L1"}, {"fixed": -1.5}]}}]}]}]
    edited = text.format_tree(tree)
    if text.parse_text(edited) != tree or act_build.decompile_binary(act_build.compile_source(edited)) != edited:
        raise AssertionError("an edited act script does not round-trip")
    print("ok: an edited act script (new statement, block, expression) compiles and round-trips")

    pack = ROOT / "build" / "tools" / "ie3tools" / "pack"
    if not pack.exists():
        print("skip: build/tools/ie3tools/pack not built, act.pkb repack not checked")
        return
    out = {name: temp / name for name in ORIGINAL_ACT_SHA1}
    act_build.compile_archive(store.manifest_path, out["act.pkb"], out["act.pkh"], pack, None)
    for name, path in out.items():
        digest = hashlib.sha1(path.read_bytes()).hexdigest()
        if digest != ORIGINAL_ACT_SHA1[name]:
            print(f"note: {name} differs from the original game file (expected after script edits)")
            return
    print("ok: act.pkb and act.pkh rebuild byte-identical to the original game files (LZ10 included)")


def check_models():
    """A sample of models and effects rebuild byte for byte; a new effect model decodes back."""
    from nitro import effectmodel, model

    paths = sorted((ROOT / "files" / "data_iz" / "effect3d" / "eff").glob("*.pac/01.nsbmd"))[::25]
    paths += sorted((ROOT / "files" / "data_iz" / "model").rglob("*.nsbmd"))[::250]
    for path in paths:
        data = path.read_bytes()
        assert model.build(model.decode(data)) == data, path
    quad = [((-1, -1, 0), (0, 1), (1, 1, 1)), ((1, -1, 0), (1, 1), (1, 1, 1)), ((1, 1, 0), (1, 0), (1, 1, 1)), ((-1, 1, 0), (0, 0), (1, 1, 1))]
    tex = effectmodel.texture("t", 8, 8, [0] * 64, [31] * 64, [(255, 255, 255)])
    built = effectmodel.build("e", [{"name": "p", "texture": "t", "polygons": [quad]}], [tex])
    assert [m["name"] for m in model.decode(built)["models"]] == ["e"]
    print(f"ok: {len(paths)} models rebuild byte-identical; a new effect model builds")


def check_authored_scales():
    scales = [[1.0, 0.5, 0.0], [1.0, 2.0, 1.0]]
    data = author.build_nsbca("scale", 2, [{"s": scales}])
    x, y, z = nsbca.parse(data)["anims"][0]["nodes"][0]["s"]
    assert x["const"] == [4096, 4096]
    assert y["values"] == [[2048, 8192], [8192, 2048]]
    assert z["values"] == [[0, 0], [4096, 4096]]


def check_motion_editing():
    """Every stored rotation decodes to a rotation matrix and re-encodes to it; a re-encoded motion keeps its poses."""
    worst, count = 0.0, 0
    for path in sorted((ROOT / "files" / "data_iz" / "model").rglob("*.nsbca")):
        for anim in nsbca.parse(path.read_bytes())["anims"]:
            for node in anim["nodes"]:
                r = node.get("r")
                for raw in ([r["const"]] if r and "const" in r else r["values"] if r else []):
                    m = motion.rotation_matrix(raw)
                    back = motion.rotation_matrix(motion.encode_rotation(m))
                    rows = [m[0:3], m[3:6], m[6:9]]
                    ortho = max(abs(sum(a * b for a, b in zip(rows[i], rows[j])) - (i == j)) for i in range(3) for j in range(3))
                    worst = max(worst, ortho, max(abs(a - b) for a, b in zip(m, back)))
                    count += 1
    if worst > 0.003:
        raise AssertionError(f"rotation decode/encode error {worst}")
    print(f"ok: {count} NSBCA rotations decode to orthonormal matrices and re-encode within {worst:.4f}")

    data = (ROOT / "files" / "data_iz" / "model" / "char" / "pcm" / "pcm01000002.pac" / "02.nsbca").read_bytes()
    anim = motion.decode(data)["anims"][0]
    edits = {i: {"t": j["t"], "r": j["r"]} for i, j in enumerate(anim["joints"])}
    for frames in (anim["frames"], anim["frames"] + 5):
        again = motion.decode(motion.apply_edits(data, 0, frames, dict(edits)))["anims"][0]
        for a, b in zip(anim["joints"], again["joints"]):
            for key in ("t", "r"):
                if isinstance(a[key], list):
                    err = max(abs(x - y) for fa, fb in zip(a[key], b[key]) for x, y in zip(fa, fb))
                    if err > 0.002 or len(b[key]) != frames:
                        raise AssertionError(f"re-encoded motion drifts by {err} ({frames} frames)")
    print("ok: a motion re-encoded from its decoded poses (same and longer length) keeps every pose")

    player = nitro_api.player_parts(5)
    for part in player["parts"]:
        model = nitro_api.model_json(part["path"], [player["kit"]])
        if not model["meshes"] or any(m["material"] is not None and not model["materials"][m["material"]]["texture"] for m in model["meshes"]):
            raise AssertionError(f"{part['path']}: missing meshes or textures")
    print(f"ok: player 5's {len(player['parts'])} model parts load with textures")

    effects = sorted((ROOT / "files" / "data_iz" / "effect3d" / "eff").glob("*.pac"))
    for pac in effects:
        nitro_api.effect_json(str(pac.relative_to(ROOT / "files" / "data_iz")))
    print(f"ok: {len(effects)} effect pacs decode (model, motion, material, texture SRT and pattern animations)")


def main():
    with tempfile.TemporaryDirectory() as temp:
        check_roundtrip(Path(temp) / "a")
        check_edits(Path(temp) / "b")
    check_ctb()
    check_nsbca()
    check_nitro_dicts()
    check_authored_scales()
    check_models()
    check_motion_editing()
    with tempfile.TemporaryDirectory() as temp:
        check_act_scripts(Path(temp))


if __name__ == "__main__":
    main()
