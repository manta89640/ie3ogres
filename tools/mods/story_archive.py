"""Read and repack the game’s story and match scripts."""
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
