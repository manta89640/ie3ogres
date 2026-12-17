#!/usr/bin/env python3
"""Builds act.pkb/act.pkh from the act script text files, or unpacks them into text files.

  build.py compile MANIFEST PKB PKH --pack PACK_EXE [--depfile PATH]
  build.py unpack PKB PKH OUTDIR [--pack PACK_EXE]
"""

import argparse
import json
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from actscript import ssd, text  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
SOURCE_SUFFIX = ".act"
PKH_HEADER_SIZE = 0x30
PKH_RECORD = struct.Struct("<III")


def load_compression():
    import importlib.util

    spec = importlib.util.spec_from_file_location("ie3_compression", ROOT / "tools" / "ie3tools" / "compression.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def file_name(code: int) -> str:
    return f"act{code:08d}{SOURCE_SUFFIX}"


def compile_source(source: str) -> bytes:
    return ssd.serialize(text.insts_from_tree(text.parse_text(source)))


def decompile_binary(data: bytes) -> str:
    return text.format_tree(text.tree_from_insts(ssd.parse(data)))


def read_manifest(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_manifest(path: Path, manifest: dict):
    entries = ",\n".join("        " + json.dumps(e, ensure_ascii=False) for e in manifest["entries"])
    head = {k: v for k, v in manifest.items() if k != "entries"}
    lines = ["{"] + [f"    {json.dumps(k)}: {json.dumps(v)}," for k, v in head.items()]
    path.write_text("\n".join(lines) + '\n    "entries": [\n' + entries + "\n    ]\n}\n", encoding="utf-8")


def compile_archive(manifest_path: Path, pkb: Path, pkh: Path, pack_exe: Path, depfile: Path | None):
    manifest = read_manifest(manifest_path)
    source_dir = manifest_path.parent
    stage = pkb.parent / (pkb.name + ".stage")
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir(parents=True)
    staged_entries, inputs = [], [manifest_path]
    for entry in manifest["entries"]:
        source = source_dir / entry["file"]
        inputs.append(source)
        try:
            data = compile_source(source.read_text(encoding="utf-8"))
        except ValueError as error:
            raise SystemExit(f"{source}: {error}")
        name = Path(entry["file"]).with_suffix(".ssd").name
        (stage / name).write_bytes(data)
        staged_entries.append({**entry, "file": name})
    write_manifest(stage / "pack.json", {**manifest, "entries": staged_entries})
    subprocess.run([str(pack_exe), "archive", str(stage / "pack.json"), str(pkb), str(pkh)], check=True)
    if depfile:
        depfile.write_text(f"{pkb}: " + " ".join(str(p).replace(" ", "\\ ") for p in inputs) + "\n")


def read_archive(pkb: Path, pkh: Path) -> list[tuple[int, bytes]]:
    lz_uncompress = load_compression().lz_uncompress
    index, blob = pkh.read_bytes(), pkb.read_bytes()
    count = struct.unpack_from("<H", index, 0x16)[0]
    entries = []
    for i in range(count):
        code, offset, size = PKH_RECORD.unpack_from(index, PKH_HEADER_SIZE + PKH_RECORD.size * i)
        raw = blob[offset : offset + size]
        entries.append((code, lz_uncompress(raw) if raw[:1] == b"\x10" else raw))
    return entries


def unpack_archive(pkb: Path, pkh: Path, out: Path, pack_exe: Path | None):
    out.mkdir(parents=True, exist_ok=True)
    entries = []
    for code, data in read_archive(pkb, pkh):
        source = decompile_binary(data)
        if compile_source(source) != data:
            raise SystemExit(f"act {code} does not round-trip")
        (out / file_name(code)).write_text(source, encoding="utf-8")
        entries.append({"code": code, "file": file_name(code)})
    write_manifest(out / "pack.json", {"format": "code_offset_size", "compress": True, "entries": entries})
    if pack_exe:
        with tempfile.TemporaryDirectory() as temp:
            rebuilt_pkb, rebuilt_pkh = Path(temp) / "act.pkb", Path(temp) / "act.pkh"
            compile_archive(out / "pack.json", rebuilt_pkb, rebuilt_pkh, pack_exe, None)
            if rebuilt_pkb.read_bytes() != pkb.read_bytes() or rebuilt_pkh.read_bytes() != pkh.read_bytes():
                raise SystemExit("the repacked archive differs from the original")
    print(f"{len(entries)} act scripts written to {out}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("compile")
    build.add_argument("manifest", type=Path)
    build.add_argument("pkb", type=Path)
    build.add_argument("pkh", type=Path)
    build.add_argument("--pack", type=Path, required=True)
    build.add_argument("--depfile", type=Path)
    unpack = sub.add_parser("unpack")
    unpack.add_argument("pkb", type=Path)
    unpack.add_argument("pkh", type=Path)
    unpack.add_argument("out", type=Path)
    unpack.add_argument("--pack", type=Path)
    args = parser.parse_args()
    if args.command == "compile":
        compile_archive(args.manifest, args.pkb, args.pkh, args.pack, args.depfile)
    else:
        unpack_archive(args.pkb, args.pkh, args.out, args.pack)


if __name__ == "__main__":
    main()
