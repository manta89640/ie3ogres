#!/usr/bin/env python3
# One-time conversion of committed PKB/PKH archives and loose LZ files into the editable layout that
# tools/ie3tools/pack rebuilds; each result is repacked and compared before the original is removed.

import argparse
import importlib.util
import json
import struct
import subprocess
import sys
import tempfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("ie3_compression", ROOT / "tools" / "ie3tools" / "compression.py")
_compression = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_compression)
lz_uncompress = _compression.lz_uncompress

PACKNUM = b"PackNum 20080626"
PACK_HEADER = struct.Struct("<16sHHHHIIIHH8x")
CODE_OFFSET_SIZE = struct.Struct("<III")
HASHED_NAME = struct.Struct("<IIII")

MAGIC_EXTENSIONS = {
    b"BMD0": ".nsbmd",
    b"BTX0": ".nsbtx",
    b"BCA0": ".nsbca",
    b"BMA0": ".nsbma",
    b"BTA0": ".nsbta",
    b"BTP0": ".nsbtp",
    b"BVA0": ".nsbva",
    b"CTB\0": ".ctb",
    b"EFCT": ".efct",
    b"BCD\0": ".bcd",
}

# Digits of the game's sprintf names, e.g. "p%cb%02d%02d%02d.nsbmd_" and "pcb%08d.pac_".
CODE_DIGITS = {"pbb": 6, "psb": 6, "pbs": 6, "pss": 6, "ptb": 6}


def align(size: int, alignment: int) -> int:
    return (size + alignment - 1) & ~(alignment - 1)


def split_pac(data: bytes) -> list[bytes] | None:
    if len(data) < 8:
        return None
    count = struct.unpack_from("<I", data)[0]
    if not 1 <= count <= 64 or len(data) < align(8 + 8 * count, 0x20):
        return None

    slots = []
    for i in range(count):
        offset, size = struct.unpack_from("<II", data, 4 + 8 * i)
        if offset + size > len(data):
            return None
        slots.append(data[offset : offset + size])
    return slots if build_pac(slots) == data else None


def build_pac(slots: list[bytes]) -> bytes:
    header_size = align(8 + 8 * len(slots), 0x20)
    pac = bytearray(b"\xff" * header_size)
    struct.pack_into("<I", pac, 0, len(slots))
    for i, slot in enumerate(slots):
        pac += b"\xff" * (align(len(pac), 0x20) - len(pac))
        struct.pack_into("<II", pac, 4 + 8 * i, len(pac), len(slot))
        pac += slot
    struct.pack_into("<I", pac, 4 + 8 * len(slots), len(pac) - header_size)
    return bytes(pac)


def extension_of(data: bytes) -> str:
    return MAGIC_EXTENSIONS.get(data[:4], ".bin")


def write_payload(path_without_extension: Path, data: bytes) -> str:
    """Writes a pac as a directory of numbered slots, anything else as one file; returns the name used."""
    slots = split_pac(data)
    if slots is None:
        path = path_without_extension.with_name(path_without_extension.name + extension_of(data))
        path.write_bytes(data)
        return path.name

    directory = path_without_extension.with_name(path_without_extension.name + ".pac")
    directory.mkdir()
    for i, slot in enumerate(slots):
        (directory / f"{i:02d}{extension_of(slot) if slot else '.bin'}").write_bytes(slot)
    return directory.name


def decode_map_name(code: int, mask: int, size: int) -> str:
    bases = [36 if (mask >> i) & 1 else 10 for i in range(size)]
    chars = []
    for base in reversed(bases):
        code, digit = divmod(code, base)
        chars.append("0123456789abcdefghijklmnopqrstuvwxyz"[digit])
    if code:
        raise ValueError("map name code out of range")
    return "".join(reversed(chars))


def map_name_candidates() -> list[str]:
    suffixes = ["a"] + [f"dt{i}" for i in range(10)] + [f"mdt{i}" for i in range(10)] + [f"m{i:02d}" for i in range(100)]
    names = [f"mo{i:04d}" for i in range(10000)]
    for area in range(100):
        for kind in "bdi":
            for number in range(100):
                base = f"mr{area:02d}{kind}{number:02d}"
                names += [base + suffix for suffix in suffixes]
    return names


def hashed_entry_extension(stem: str) -> str:
    kind = stem.rsplit("_", 1)[-1]
    return {"nsbmd": ".nsbmd_", "nsbtx": ".nsbtx_", "bcd": ".bcd", "pac": ".pac_"}[kind]


def resolve_hashed_names(stem: str, codes: set[int]) -> dict[int, str]:
    extension = hashed_entry_extension(stem)
    names = {}
    for base in map_name_candidates():
        name = base + extension
        code = zlib.crc32(name.lower().encode())
        if code in codes:
            names[code] = name
    missing = codes - names.keys()
    if missing:
        raise ValueError(f"{stem}: {len(missing)} unresolved names, e.g. {hex(min(missing))}")
    return names


def read_entries(pkh: bytes, pkb: bytes):
    if pkh[:16] == PACKNUM:
        _, _, kind, _, count, _, _, mask, name_size, _ = PACK_HEADER.unpack_from(pkh)
        if kind != 0:
            raise ValueError(f"unsupported pack type {kind}")
        for i in range(count):
            code, offset, size = CODE_OFFSET_SIZE.unpack_from(pkh, PACK_HEADER.size + i * CODE_OFFSET_SIZE.size)
            yield code, pkb[offset : offset + size], None
    else:
        for i in range(len(pkh) // HASHED_NAME.size):
            code, offset, size, compression = HASHED_NAME.unpack_from(pkh, i * HASHED_NAME.size)
            yield code, pkb[offset : offset + size], compression


def write_manifest(path: Path, header: dict, entries: list[dict]):
    lines = ["{"]
    lines += [f'    "{key}": {json.dumps(value)},' for key, value in header.items()]
    lines.append('    "entries": [')
    lines += [f"        {json.dumps(entry)}," for entry in entries]
    lines[-1] = lines[-1].rstrip(",")
    lines += ["    ]", "}", ""]
    path.write_text("\n".join(lines))


def unpack_archive(pkb_path: Path) -> Path:
    pkh = pkb_path.with_suffix(".pkh").read_bytes()
    pkb = pkb_path.read_bytes()
    stem = pkb_path.stem
    out = pkb_path.with_suffix("")
    out.mkdir()

    if pkh[:16] == PACKNUM:
        _, _, _, _, _, _, _, mask, name_size, _ = PACK_HEADER.unpack_from(pkh)
        prefix = stem.split("_")[0]
        header = {"format": "code_offset_size"}
        if mask or name_size:
            header |= {"name_mask": mask, "name_size": name_size}
        compressed = {data[:1] == b"\x10" for _, data, _ in read_entries(pkh, pkb)}
        if len(compressed) != 1:
            raise ValueError(f"{stem}: mixed compressed and raw entries")
        header["compress"] = compressed.pop()

        entries = []
        for code, data, _ in read_entries(pkh, pkb):
            if header["compress"]:
                data = lz_uncompress(data)
            if name_size:
                name = prefix + decode_map_name(code, mask, name_size)
            else:
                name = f"{prefix}{code:0{CODE_DIGITS.get(prefix, 8)}d}"
            entries.append({"code": code, "file": write_payload(out / name, data)})
    else:
        header = {"format": "hashed_names"}
        names = resolve_hashed_names(stem, {code for code, _, _ in read_entries(pkh, pkb)})
        entries = []
        for code, data, compression in read_entries(pkh, pkb):
            name = names[code]
            if compression:
                data = lz_uncompress(data)
            base = name.rstrip("_").rsplit(".", 1)[0]
            entries.append({"name": name, "file": write_payload(out / base, data)})
        entries.sort(key=lambda entry: entry["name"].lower())

    write_manifest(out / "pack.json", header, entries)
    return out


def unpack_loose(path: Path) -> Path:
    data = lz_uncompress(path.read_bytes())
    name = write_payload(path.with_name(path.name.rstrip("_").rsplit(".", 1)[0]), data)
    return path.with_name(name)


def texture_png(path: Path, pack_exe: Path) -> Path | None:
    """Converts a loose texture pac (bitmap, palette, cells) to PNG if image -c rebuilds it exactly."""
    image_exe = pack_exe.with_name("image")
    png = path.with_name(path.name.rstrip("_").rsplit(".", 1)[0] + ".png")
    with tempfile.TemporaryDirectory() as temp:
        raw = Path(temp) / "in.pac"
        rebuilt = Path(temp) / "out.pac"
        raw.write_bytes(lz_uncompress(path.read_bytes()))
        decoded = subprocess.run([sys.executable, ROOT / "tools" / "ie3tools" / "image.py", "-d", raw, png],
                                 capture_output=True)
        if decoded.returncode == 0:
            subprocess.run([image_exe, "-c", png, rebuilt, "--type", "BPM"], capture_output=True)
            if rebuilt.exists() and rebuilt.read_bytes() == raw.read_bytes():
                return png
    png.unlink(missing_ok=True)
    png.with_suffix(".json").unlink(missing_ok=True)
    return None


def verify(original: Path, unpacked: Path, pack_exe: Path) -> bool:
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        if unpacked.suffix == ".png":
            image_exe = pack_exe.with_name("image")
            subprocess.run([image_exe, "-c", unpacked, temp / "out.pac", "--type", "BPM"], check=True, capture_output=True)
            command = [pack_exe, "file", temp / "out.pac", temp / "out", "--compress"]
            pairs = [(original, temp / "out")]
        elif original.suffix == ".pkb":
            command = [pack_exe, "archive", unpacked / "pack.json", temp / "out.pkb", temp / "out.pkh"]
            pairs = [(original, temp / "out.pkb"), (original.with_suffix(".pkh"), temp / "out.pkh")]
        else:
            command = [pack_exe, "file", unpacked, temp / "out", "--compress"]
            pairs = [(original, temp / "out")]
        subprocess.run(command, check=True)
        return all(a.read_bytes() == b.read_bytes() for a, b in pairs)


def convert(path: Path, pack_exe: Path, remove: bool, png: bool) -> str:
    unpacked = texture_png(path, pack_exe) if png and path.suffix != ".pkb" else None
    if unpacked is None:
        unpacked = unpack_archive(path) if path.suffix == ".pkb" else unpack_loose(path)
    if not verify(path, unpacked, pack_exe):
        return f"MISMATCH {path} (unpacked to {unpacked}, original kept)"
    if remove:
        path.unlink()
        if path.suffix == ".pkb":
            path.with_suffix(".pkh").unlink()
    return f"ok {path} -> {unpacked.name}"


def main():
    parser = argparse.ArgumentParser(description="Unpack PKB archives and loose LZ files to editable form.")
    parser.add_argument("paths", nargs="+", type=Path, help=".pkb archives or loose LZ files such as foo.nsbmd_")
    parser.add_argument("--pack", type=Path, default=ROOT / "build" / "tools" / "ie3tools" / "pack")
    parser.add_argument("--remove", action="store_true", help="delete originals that repack byte for byte")
    parser.add_argument("--png", action="store_true", help="convert loose texture pacs to PNG where exact")
    args = parser.parse_args()

    with ProcessPoolExecutor() as pool:
        count = len(args.paths)
        results = pool.map(convert, args.paths, [args.pack] * count, [args.remove] * count, [args.png] * count)
        failed = False
        for result in results:
            print(result)
            failed |= result.startswith("MISMATCH")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
