#!/usr/bin/env python3
"""Mod recipe: New Game skips the opening and goes straight to the match 1 event. New Game runs the chapter 1 script
(INAZUMA.INI RPG_SCRIPT_NO); its start trigger now skips the two notice cards and starts at the story flag and map of
event 32011100 (Raimon ground, match 1). Usage: skip_prologue.py; then make mod."""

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
CHAPTER_1 = 31010000
ORIGINAL = "cb735369"
STORY_FLAG, CHANGE_MAP = 0x201B, 0x4019
CHAPTER_START_MARK = (0x7001, [65543, 35080000])
OPENING = (10010, "mr88b41")
MATCH_1_EVENT = (11100, "mr02b09")
SHOW_CARD, HIDE_CARD, WAIT = 0x202F, 0x2030, 0x3002
NOTICE_CARDS = ("atdn_02", "mpd_m00")


def quick_match_script(chapter_script: bytes) -> bytes:
    """The chapter 1 script whose start trigger skips the fiction and hissatsu notice cards and sets the story flag and
    map of the match 1 event (32011100) instead of the opening's, so arriving on the map runs the game's own match event."""
    insts = ssd.parse(chapter_script, strict=False)
    mark = next(i for i, ins in enumerate(insts) if (ins.op, [v for _, v in ins.args]) == CHAPTER_START_MARK)
    flag = next(i for i in range(mark, len(insts)) if insts[i].op == STORY_FLAG and insts[i].args == [(ssd.T_INT, OPENING[0])])
    move = next(i for i in range(mark, len(insts)) if insts[i].op == CHANGE_MAP and insts[i].args == [(ssd.T_STRING, OPENING[1])])
    cards = [i for i in range(mark, flag + 80) if insts[i].op == SHOW_CARD and insts[i].args[1][1] in NOTICE_CARDS]
    for first in cards:
        last = next(i for i in range(first, first + 6) if insts[i].op == HIDE_CARD)
        for i in range(first, last + 1):
            insts[i] = ssd.Inst(WAIT, 1, [(ssd.T_INT, 1)])
    insts[flag] = ssd.Inst(STORY_FLAG, insts[flag].wait, [(ssd.T_INT, MATCH_1_EVENT[0])])
    insts[move] = ssd.Inst(CHANGE_MAP, insts[move].wait, [(ssd.T_STRING, MATCH_1_EVENT[1])])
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


def patch_events():
    pkb, pkh = SCRIPTS / "eve.pkb", SCRIPTS / "eve.pkh"
    original = list(read_archive(*git_archive("eve")))
    with tempfile.TemporaryDirectory() as temp:
        check_pkb, check_pkh = Path(temp) / "eve.pkb", Path(temp) / "eve.pkh"
        pack(original, check_pkb, check_pkh)
        if check_pkb.read_bytes() != git_archive("eve")[0].read_bytes():
            raise SystemExit("repacking the original eve archive does not reproduce it; refusing to patch")
    patched = [(code, quick_match_script(data) if code == CHAPTER_1 else data) for code, data in original]
    if list(read_archive(pkb, pkh)) == patched:
        print("eve.pkb already patched")
        return
    pack(patched, pkb, pkh)
    print(f"eve.pkb: New Game ({CHAPTER_1}) now skips the notice cards and starts at the match 1 event")


def restore_text():
    for ext, path in zip(("pkb", "pkh"), git_archive("evet")):
        target = SCRIPTS / f"evet.{ext}"
        if target.read_bytes() != path.read_bytes():
            target.write_bytes(path.read_bytes())
            print(f"evet.{ext}: restored the original")


def main():
    patch_events()
    restore_text()


if __name__ == "__main__":
    main()
