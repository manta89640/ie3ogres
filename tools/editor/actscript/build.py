#!/usr/bin/env python3
"""Builds a script archive (act, eve, mch, help, mr) from its text files, or unpacks one into text files.

  build.py compile MANIFEST PKB PKH --pack PACK_EXE [--text-pkb PKB --text-pkh PKH] [--depfile PATH]
  build.py reformat MANIFEST    (rewrite sources after opcode renames)
  build.py unpack PKB PKH OUTDIR --pack PACK_EXE [--prefix eve --ext .eve] [--text-pkb PKB --text-pkh PKH]
                  [--name-suffix .mdjd,.mbld]

Event and match scripts also build their message bank (evet, mcht): the manifest's "text_archive" says how it is
packed, and each script's message literals become the bank entry with the script's code.
"""

import argparse
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from actscript import ssd, text  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
SOURCE_SUFFIX = ".act"
PACKNUM = b"PackNum 20080626"
PKH_HEADER_SIZE = 0x30
PKH_RECORD = struct.Struct("<III")
HASHED_RECORD = struct.Struct("<IIII")


def load_compression():
    import importlib.util

    spec = importlib.util.spec_from_file_location("ie3_compression", ROOT / "tools" / "ie3tools" / "compression.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def file_name(code: int, prefix: str = "act", suffix: str = SOURCE_SUFFIX) -> str:
    return f"{prefix}{code:08d}{suffix}"


def compile_script(source: str) -> tuple[bytes, bytes | None]:
    insts, bank = text.insts_and_bank(text.parse_text(source))
    return ssd.serialize(insts), bank


def compile_source(source: str) -> bytes:
    data, bank = compile_script(source)
    if bank is not None:
        raise ValueError("message literals need a message bank (event and match scripts only)")
    return data


def decompile_script(data: bytes, bank: bytes | None = None, hex_functions: bool = True, map_records: bool = False) -> str:
    return text.format_tree(text.tree_from_insts(ssd.parse(data, strict=False), bank), hex_functions=hex_functions, map_records=map_records)


def decompile_binary(data: bytes) -> str:
    return text.format_tree(text.tree_from_insts(ssd.parse(data)))


def read_manifest(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_manifest(path: Path, manifest: dict):
    entries = ",\n".join("        " + json.dumps(e, ensure_ascii=False) for e in manifest["entries"])
    head = {k: v for k, v in manifest.items() if k != "entries"}
    lines = ["{"] + [f"    {json.dumps(k)}: {json.dumps(v)}," for k, v in head.items()]
    path.write_text("\n".join(lines) + '\n    "entries": [\n' + entries + "\n    ]\n}\n", encoding="utf-8")


def compile_entry(job: tuple[str, bool]) -> tuple[bytes | None, bytes | None, str | None]:
    source_path, with_bank = job
    try:
        data, bank = compile_script(Path(source_path).read_text(encoding="utf-8"))
    except ValueError as error:
        return None, None, f"{source_path}: {error}"
    if bank is not None and not with_bank:
        return None, None, f"{source_path}: message literals need a \"text_archive\" in the manifest"
    return data, bank, None


def pool_map(function, jobs: list, chunk: int = 16) -> list:
    if len(jobs) < 64:
        return [function(job) for job in jobs]
    with ProcessPoolExecutor(max_workers=min(os.cpu_count() or 4, 16)) as pool:
        return list(pool.map(function, jobs, chunksize=chunk))


def compile_archive(manifest_path: Path, pkb: Path, pkh: Path, pack_exe: Path, depfile: Path | None,
                    text_pkb: Path | None = None, text_pkh: Path | None = None):
    manifest = read_manifest(manifest_path)
    text_archive = manifest.get("text_archive")
    if (text_archive is None) != (text_pkb is None):
        raise SystemExit(f"{manifest_path}: --text-pkb/--text-pkh go with a \"text_archive\" in the manifest")
    source_dir = manifest_path.parent
    stage = pkb.parent / (pkb.name + ".stage")
    shutil.rmtree(stage, ignore_errors=True)
    (stage / "text").mkdir(parents=True)
    sources = [source_dir / entry["file"] for entry in manifest["entries"]]
    results = pool_map(compile_entry, [(str(path), text_archive is not None) for path in sources])
    errors = [error for _, _, error in results if error]
    if errors:
        raise SystemExit("\n".join(errors))
    staged_entries, text_entries = [], []
    for entry, (data, bank, _) in zip(manifest["entries"], results):
        name = Path(entry["file"]).with_suffix(".ssd").name
        (stage / name).write_bytes(data)
        staged_entries.append({**entry, "file": name})
        if bank is not None:
            (stage / "text" / name).write_bytes(bank)
            text_entries.append({"code": entry["code"], "file": name})
    head = {k: v for k, v in manifest.items() if k not in ("entries", "text_archive")}
    write_manifest(stage / "pack.json", {**head, "entries": staged_entries})
    subprocess.run([str(pack_exe), "archive", str(stage / "pack.json"), str(pkb), str(pkh)], check=True)
    if text_archive is not None:
        text_entries.sort(key=lambda e: e["code"])
        write_manifest(stage / "text" / "pack.json", {"format": "code_offset_size", **text_archive, "entries": text_entries})
        subprocess.run([str(pack_exe), "archive", str(stage / "text" / "pack.json"), str(text_pkb), str(text_pkh)],
                       check=True)
    shutil.rmtree(stage)
    if depfile:
        inputs = [manifest_path] + sources
        depfile.write_text(f"{pkb}: " + " ".join(str(p).replace(" ", "\\ ") for p in inputs) + "\n")


def read_archive(pkb: Path, pkh: Path) -> tuple[dict, list[tuple[int, bytes]]]:
    """The manifest header and (code, data) of every entry, in pkb order."""
    lz_uncompress = load_compression().lz_uncompress
    index, blob = pkh.read_bytes(), pkb.read_bytes()
    if index[:16] == PACKNUM:
        kind, unused, count = struct.unpack_from("<HHH", index, 0x12)
        if kind != 0 or unused != 1:
            raise SystemExit(f"{pkh}: unsupported pack header")
        records = [PKH_RECORD.unpack_from(index, PKH_HEADER_SIZE + PKH_RECORD.size * i) for i in range(count)]
        raws = [(code, blob[offset : offset + size]) for code, offset, size in records]
        compressed = {raw[:1] == b"\x10" for _, raw in raws}
        if len(compressed) > 1:
            raise SystemExit(f"{pkb}: mixed compressed and raw entries")
        compress = compressed.pop() if compressed else False
        entries = [(code, lz_uncompress(raw) if compress else raw) for code, raw in raws]
        return {"format": "code_offset_size", "compress": compress}, entries
    records = sorted((HASHED_RECORD.unpack_from(index, i) for i in range(0, len(index), HASHED_RECORD.size)),
                     key=lambda record: record[1])
    if any(record[3] for record in records):
        raise SystemExit(f"{pkb}: compressed hashed entries are not supported")
    return {"format": "hashed_names"}, [(code, blob[offset : offset + size]) for code, offset, size, _ in records]


def strings_of(data: bytes) -> list[str]:
    found = []
    for inst in ssd.parse(data, strict=False):
        for arg_type, value in inst.args:
            if arg_type == ssd.T_STRING:
                found.append(value.text if isinstance(value, ssd.StrEntry) else value)
    return found


def hashed_name(code: int, data: bytes, suffixes: list[str]) -> str | None:
    """The entry name whose crc32 is code, tried from prefixes of the script's own strings plus each suffix."""
    for string in strings_of(data):
        stem = re.split(r"[^0-9A-Za-z_]", string, maxsplit=1)[0]
        for end in range(len(stem), 0, -1):
            for suffix in suffixes:
                name = stem[:end] + suffix
                if zlib.crc32(name.encode()) == code:
                    return name
    return None


def unpack_entry(job: tuple[str, bytes, bytes | None, bool]) -> tuple[str, str | None]:
    label, data, bank, hex_functions = job
    source = decompile_script(data, bank, hex_functions, map_records=label.endswith(".mr"))
    if compile_script(source) != (data, bank):
        return label, None
    return label, source


def unpack_archive(pkb: Path, pkh: Path, out: Path, pack_exe: Path | None, prefix: str = "act",
                   suffix: str = SOURCE_SUFFIX, text_pkb: Path | None = None, text_pkh: Path | None = None,
                   name_suffix: str | None = None):
    header, entries = read_archive(pkb, pkh)
    banks = {}
    if text_pkb:
        text_header, text_entries = read_archive(text_pkb, text_pkh)
        banks = dict(text_entries)
        header["text_archive"] = {"compress": text_header["compress"]}
        missing = set(banks) - {code for code, _ in entries}
        if missing:
            raise SystemExit(f"message banks without a script: {sorted(missing)}")
    manifest_entries, jobs = [], []
    for code, data in entries:
        if header["format"] == "hashed_names":
            name = hashed_name(code, data, name_suffix.split(",")) if name_suffix else None
            stem = name.replace(".", "_") if name else f"{code:08x}"
            entry = {"name": name} if name else {"code": code, "compress": False}
        else:
            stem, entry = file_name(code, prefix, ""), {"code": code}
        manifest_entries.append({**entry, "file": stem + suffix})
        jobs.append((stem + suffix, data, banks.get(code), prefix != "act"))
    out.mkdir(parents=True, exist_ok=True)
    failed = []
    for label, source in pool_map(unpack_entry, jobs, 8):
        if source is None:
            failed.append(label)
        else:
            (out / label).write_text(source, encoding="utf-8")
    if failed:
        raise SystemExit(f"{len(failed)} scripts do not round-trip: {failed[:10]}")
    write_manifest(out / "pack.json", {**header, "entries": manifest_entries})
    if pack_exe:
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            pairs = [(pkb, temp / "a.pkb"), (pkh, temp / "a.pkh")]
            if text_pkb:
                pairs += [(text_pkb, temp / "t.pkb"), (text_pkh, temp / "t.pkh")]
            rebuilt = [new for _, new in pairs]
            compile_archive(out / "pack.json", rebuilt[0], rebuilt[1], pack_exe, None, *rebuilt[2:])
            for original, new in pairs:
                if original.read_bytes() != new.read_bytes():
                    raise SystemExit(f"the repacked {original.name} differs from the original")
    print(f"{len(manifest_entries)} scripts written to {out}")


def reformat_entry(path: str) -> str | None:
    source = Path(path).read_text(encoding="utf-8")
    data, bank = compile_script(source)
    formatted = decompile_script(data, bank, hex_functions=not path.endswith(SOURCE_SUFFIX), map_records=path.endswith(".mr"))
    if compile_script(formatted) != (data, bank):
        return f"{path}: reformatted text does not compile to the same bytes"
    if formatted != source:
        Path(path).write_text(formatted, encoding="utf-8")
    return None


def reformat_archive(manifest_path: Path):
    """Rewrites every source with the current opcode names (comments and layout are regenerated)."""
    manifest = read_manifest(manifest_path)
    errors = [e for e in pool_map(reformat_entry, [str(manifest_path.parent / e["file"]) for e in manifest["entries"]]) if e]
    if errors:
        raise SystemExit("\n".join(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("compile")
    build.add_argument("manifest", type=Path)
    build.add_argument("pkb", type=Path)
    build.add_argument("pkh", type=Path)
    build.add_argument("--pack", type=Path, required=True)
    build.add_argument("--depfile", type=Path)
    build.add_argument("--text-pkb", type=Path)
    build.add_argument("--text-pkh", type=Path)
    reformat = sub.add_parser("reformat")
    reformat.add_argument("manifest", type=Path)
    unpack = sub.add_parser("unpack")
    unpack.add_argument("pkb", type=Path)
    unpack.add_argument("pkh", type=Path)
    unpack.add_argument("out", type=Path)
    unpack.add_argument("--pack", type=Path)
    unpack.add_argument("--prefix", default="act")
    unpack.add_argument("--ext", default=SOURCE_SUFFIX)
    unpack.add_argument("--text-pkb", type=Path)
    unpack.add_argument("--text-pkh", type=Path)
    unpack.add_argument("--name-suffix")
    args = parser.parse_args()
    if args.command == "compile":
        compile_archive(args.manifest, args.pkb, args.pkh, args.pack, args.depfile, args.text_pkb, args.text_pkh)
    elif args.command == "reformat":
        reformat_archive(args.manifest)
    else:
        unpack_archive(args.pkb, args.pkh, args.out, args.pack, args.prefix, args.ext, args.text_pkb, args.text_pkh,
                       args.name_suffix)


if __name__ == "__main__":
    main()
