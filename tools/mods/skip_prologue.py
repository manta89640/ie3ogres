#!/usr/bin/env python3
"""Mod recipe: New Game skips the opening and drops straight into a match (event script 31120000 becomes the chapter 1
script whose start trigger first calls the match starter for QUICK_MATCH). Usage: skip_prologue.py; then make mod."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))

from actscript import ssd  # noqa: E402
from actscript.build import read_archive  # noqa: E402

SCRIPTS = ROOT / "files" / "data_iz" / "script"
PACK = ROOT / "build" / "tools" / "ie3tools" / "pack"
PROLOGUE, CHAPTER_1 = 31120000, 31010000
QUICK_MATCH = 1
ORIGINAL = "cb735369"
START_MATCH = 0x2026
WAIT = 0x3002
CHAPTER_START_MARK = (0x7001, [65543, 35080000])


def quick_match_script(chapter_script: bytes) -> bytes:
    """The chapter 1 script whose start trigger calls the match starter (0x2026) and waits, as story events do, before
    the chapter setup; it replaces the redundant re-adds of units 1 and 2 so jump targets stay valid."""
    insts = ssd.parse(chapter_script, strict=False)
    mark = next(i for i, ins in enumerate(insts) if (ins.op, [v for _, v in ins.args]) == CHAPTER_START_MARK)
    slot = next(i for i in range(mark, len(insts)) if insts[i].op == 0x403F and [v for _, v in insts[i].args] == [1, 1])
    if insts[slot + 1].op != 0x403F or [v for _, v in insts[slot + 1].args] != [2, 1]:
        raise SystemExit("unexpected chapter start trigger layout")
    insts[slot] = ssd.Inst(START_MATCH, 1, [(ssd.T_INT, QUICK_MATCH)])
    insts[slot + 1] = ssd.Inst(WAIT, 1, [(ssd.T_INT, 60)])
    return ssd.serialize(insts)


def pack(entries, out_pkb: Path, out_pkh: Path):
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        manifest = []
        for code, data in entries:
            name = f"{code:08d}.ssd"
            (stage / name).write_bytes(data)
            manifest.append({"code": code, "file": name})
        (stage / "pack.json").write_text(json.dumps({"format": "code_offset_size", "compress": True, "entries": manifest}))
        subprocess.run([str(PACK), "archive", str(stage / "pack.json"), str(out_pkb), str(out_pkh)], check=True)


def git_archive(name):
    """The game's original archive files (from the upstream commit), so reruns always start from unmodified data."""
    out = Path(tempfile.gettempdir()) / "ie3-original-scripts"
    out.mkdir(exist_ok=True)
    paths = []
    for ext in ("pkb", "pkh"):
        path = out / f"{name}.{ext}"
        if not path.exists():
            data = subprocess.run(["git", "show", f"{ORIGINAL}:files/data_iz/script/{name}.{ext}"], cwd=ROOT,
                                  check=True, capture_output=True).stdout
            path.write_bytes(data)
        paths.append(path)
    return paths


def patch(name):
    pkb, pkh = SCRIPTS / f"{name}.pkb", SCRIPTS / f"{name}.pkh"
    entries = read_archive(pkb, pkh)
    scripts = dict(entries)
    original = dict(read_archive(*git_archive(name)))
    new_game = quick_match_script(original[CHAPTER_1]) if name == "eve" else original[CHAPTER_1]
    if scripts[PROLOGUE] == new_game:
        print(f"{name}.pkb already patched")
        return
    with tempfile.TemporaryDirectory() as temp:
        check_pkb, check_pkh = Path(temp) / f"{name}.pkb", Path(temp) / f"{name}.pkh"
        pack(read_archive(*git_archive(name)), check_pkb, check_pkh)
        if check_pkb.read_bytes() != git_archive(name)[0].read_bytes():
            raise SystemExit(f"repacking the original {name} archive does not reproduce it; refusing to patch")
    entries = list(read_archive(*git_archive(name)))
    patched = [(code, new_game if code == PROLOGUE else data) for code, data in entries]
    pack(patched, pkb, pkh)
    print(f"{name}.pkb: New Game now loads the chapter 1 script ({CHAPTER_1}) in place of the prologue ({PROLOGUE})")


def main():
    for name in ("eve", "evet"):
        patch(name)


if __name__ == "__main__":
    main()
