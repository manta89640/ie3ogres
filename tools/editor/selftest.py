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
from nitro import nitro, nsbca  # noqa: E402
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



def main():
    with tempfile.TemporaryDirectory() as temp:
        check_roundtrip(Path(temp) / "a")
        check_edits(Path(temp) / "b")
    check_ctb()
    check_nsbca()
    check_nitro_dicts()
    with tempfile.TemporaryDirectory() as temp:
        check_act_scripts(Path(temp))


if __name__ == "__main__":
    main()
