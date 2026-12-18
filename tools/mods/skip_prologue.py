#!/usr/bin/env python3
"""Mod recipe: New Game skips the prologue and starts chapter 1 (event script 31120000 becomes the chapter 1 script,
whose own start trigger sets the chapter, map and party). Usage: skip_prologue.py; then `make mod`."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))

from actscript.build import read_archive  # noqa: E402

SCRIPTS = ROOT / "files" / "data_iz" / "script"
PACK = ROOT / "build" / "tools" / "ie3tools" / "pack"
PROLOGUE, CHAPTER_1 = 31120000, 31010000


def pack(entries, out_pkb: Path, out_pkh: Path):
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        manifest = []
        for code, data in entries:
            name = f"eve{code:08d}.ssd"
            (stage / name).write_bytes(data)
            manifest.append({"code": code, "file": name})
        (stage / "pack.json").write_text(json.dumps({"format": "code_offset_size", "compress": True, "entries": manifest}))
        subprocess.run([str(PACK), "archive", str(stage / "pack.json"), str(out_pkb), str(out_pkh)], check=True)


def main():
    pkb, pkh = SCRIPTS / "eve.pkb", SCRIPTS / "eve.pkh"
    entries = read_archive(pkb, pkh)
    scripts = dict(entries)
    if scripts[PROLOGUE] == scripts[CHAPTER_1]:
        print("eve.pkb already starts New Game at chapter 1")
        return
    with tempfile.TemporaryDirectory() as temp:
        check_pkb, check_pkh = Path(temp) / "eve.pkb", Path(temp) / "eve.pkh"
        pack(entries, check_pkb, check_pkh)
        if check_pkb.read_bytes() != pkb.read_bytes() or check_pkh.read_bytes() != pkh.read_bytes():
            raise SystemExit("repacking the unmodified archive does not reproduce it; refusing to patch")
    patched = [(code, scripts[CHAPTER_1] if code == PROLOGUE else data) for code, data in entries]
    pack(patched, pkb, pkh)
    print(f"eve.pkb: New Game now loads the chapter 1 script ({CHAPTER_1}) in place of the prologue ({PROLOGUE})")


if __name__ == "__main__":
    main()
