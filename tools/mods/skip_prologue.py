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

from actscript import ssd, text  # noqa: E402
from actscript.build import read_archive  # noqa: E402

SCRIPTS = ROOT / "files" / "data_iz" / "script"
PACK = ROOT / "build" / "tools" / "ie3tools" / "pack"
CHAPTER_1 = 31010000
ORIGINAL = "cb735369"
STORY_FLAG, CHANGE_MAP = 0x201B, 0x4019
CHAPTER_START_MARK = (0x7001, [65543, 35080000])
OPENING = (10010, "mr88b41")
MATCH_1_EVENT = (11100, "mr02b09")
SHOW_CARD, HIDE_CARD = 0x202F, 0x2030
NOTICE_CARDS = ("atdn_02", "mpd_m00")


# Formation and field party from chapter 1 event 32011000, function 0x2036.
MATCH_LINEUP = (1, 2, 3, 2472, 2404, 3006, 3002, 30, 3004, 3001, 10, 2338, 2352, 5, 3005, 2381)
FIELD_PARTY = (1, 3, 30, 10)


def initial_team():
    def command(op, *values):
        return ssd.Inst(op, 1, [(ssd.T_INT, value) for value in values])

    commands = [command(0x40D3, 0), command(0x40F3, 1, 1)]
    for slot, player in enumerate(MATCH_LINEUP, 1):
        commands.append(command(0x403E, player, 1, slot))
        commands.append(command(0x4073, player, slot))
        commands.append(command(0x40D1, player, 1))
    for player in FIELD_PARTY:
        commands.append(command(0x4022, player, 0))
    commands.extend([command(0x4021, FIELD_PARTY[0], 0), command(0x40CF, FIELD_PARTY[0], 1)])
    for slot, player in enumerate(FIELD_PARTY, 1):
        commands.append(command(0x408A, player, slot))
    commands.append(command(0x40F4, FIELD_PARTY[0]))
    return text.tree_from_insts(commands)


def quick_match_script(chapter_script: bytes) -> bytes:
    tree = text.tree_from_insts(ssd.parse(chapter_script, strict=False))
    marker = {"op": CHAPTER_START_MARK[0], "wait": 1, "args": [{"ptr": "G7"}, {"int": CHAPTER_START_MARK[1][1]}]}
    start, = (node["block"] for node in tree if marker in node.get("block", []))
    flag, = (node for node in start if node.get("op") == STORY_FLAG and node["args"] == [{"int": OPENING[0]}])
    flag["args"] = [{"int": MATCH_1_EVENT[0]}]
    for card in NOTICE_CARDS:
        first, = (i for i, node in enumerate(start) if node.get("op") == SHOW_CARD and {"str": card} in node["args"])
        last = next(i for i in range(first + 1, len(start)) if start[i].get("op") == HIDE_CARD)
        del start[first:last + 1]

    move, = (i for i, node in enumerate(start) if node.get("op") == CHANGE_MAP and node["args"] == [{"str": OPENING[1]}])
    # Drop the opening-only Kanon setup immediately after the map change.
    if [node.get("op") for node in start[move + 1:move + 8]] != [0x40D3, 0x403E, 0x4077, 0x40D1, 0x40CD, 0x411C, 0x40F3]:
        raise ValueError("unexpected opening party setup")
    start[move]["args"] = [{"str": MATCH_1_EVENT[1]}]
    start[move:move + 8] = initial_team() + [start[move]]
    return ssd.serialize(text.insts_from_tree(tree))


def pack(entries, out_pkb: Path, out_pkh: Path, *, compress=True):
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        manifest = []
        for code, data in entries:
            name = f"{code:08d}.ssd"
            (stage / name).write_bytes(data)
            manifest.append({"code": code, "file": name})
        (stage / "pack.json").write_text(json.dumps({"format": "code_offset_size", "compress": compress, "entries": manifest}))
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
