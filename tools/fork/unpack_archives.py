#!/usr/bin/env python3
# One-time conversion of committed PKB/PKH and SPD/SPL archives and loose LZ files into the editable
# layout that tools/ie3tools/pack rebuilds; each result is repacked and compared before removal.

import argparse
import contextlib
import functools
import importlib.util
import io
import json
import struct
import subprocess
import sys
import tempfile
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
IE3TOOLS = ROOT / "tools" / "ie3tools"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lz_uncompress = load_module("ie3_compression", IE3TOOLS / "compression.py").lz_uncompress


@functools.cache
def image_module():
    return load_module("ie3_image", IE3TOOLS / "image.py")

PACKNUM = b"PackNum 20080626"
PACK_HEADER = struct.Struct("<16sHHHHIIIHH8x")
HASHED_RECORD = struct.Struct("<IIII")
SFP_RECORD = struct.Struct("<IIII")
TYPE_CODE_OFFSET_SIZE = 0
TYPE_CODE_SIZE = 2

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

# Digits of the game's sprintf names, e.g. "p%cb%02d%02d%02d.nsbmd_", "io%04d.pac_" and "pcb%08d.pac_".
CODE_DIGITS = {"pbb": 6, "psb": 6, "pbs": 6, "pss": 6, "ptb": 6, "ih": 4, "io": 4}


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


def claim(path: Path) -> Path:
    if path.exists():
        raise FileExistsError(f"{path} already exists (names that differ only in case or extension)")
    return path


def write_texture_png(base: Path, data: bytes, image_exe: Path) -> str | None:
    """Writes a texture pac (bitmap, palette, cells) as PNG if image -c rebuilds it exactly."""
    image = image_module()
    png = claim(base.with_name(base.name + ".png"))
    with tempfile.TemporaryDirectory() as temp:
        raw = Path(temp) / "in.pac"
        rebuilt = Path(temp) / "out.pac"
        raw.write_bytes(data)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                if image.find_PAC_type(raw) != "BPM":
                    return None
                image.convert_PAC_BPM_to_image(raw, png)
        except Exception:
            pass
        if png.exists():
            subprocess.run([image_exe, "-c", png, rebuilt, "--type", "BPM"], capture_output=True)
            if rebuilt.exists() and rebuilt.read_bytes() == data:
                return png.name
    png.unlink(missing_ok=True)
    png.with_suffix(".json").unlink(missing_ok=True)
    return None


def write_payload(base: Path, data: bytes, image_exe: Path | None) -> str:
    """Writes a payload as PNG, as a pac directory of numbered slots, or as one file; returns the name."""
    slots = split_pac(data)
    if slots is None:
        path = claim(base.with_name(base.name + extension_of(data)))
        path.write_bytes(data)
        return path.name

    if image_exe and len(slots) == 3:
        with_png = write_texture_png(base, data, image_exe)
        if with_png:
            return with_png

    directory = claim(base.with_name(base.name + ".pac"))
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


def name_candidates(extra: list[str]):
    model_suffixes = ["a"] + [f"dt{i}" for i in range(10)] + [f"mdt{i}" for i in range(10)]
    model_suffixes += [f"m{i:02d}" for i in range(100)]
    bases = [f"mo{i:04d}" for i in range(10000)]
    for area in range(100):
        for kind in "bdi":
            for number in range(100):
                bases += [f"mr{area:02d}{kind}{number:02d}{suffix}" for suffix in model_suffixes]
    bases += [f"mbd_g0{number}" for number in range(10)]
    for number in range(1000):
        bases += [f"mbv_c{number:03d}", f"tcv_c{number:03d}"]
        bases += [f"mbd_s{number:03d}{side}{part}" for side in "lr" for part in ("", "p1", "p2", "p3")]
    for area in range(100):
        bases += [f"mf{area:02d}gm{number:02d}" for number in range(100)]

    for base in bases:
        for extension in (".nsbmd_", ".nsbtx_", ".bcd", ".pac_"):
            yield base + extension
    yield from extra


def resolve_hashed_names(codes: set[int], candidates) -> dict[int, str]:
    names = {}
    for name in candidates:
        code = zlib.crc32(name.lower().encode())
        if code in codes and code not in names:
            names[code] = name
    return names


def write_manifest(path: Path, header: dict, entries: list[dict]):
    lines = ["{"]
    lines += [f'    "{key}": {json.dumps(value)},' for key, value in header.items()]
    lines.append('    "entries": [')
    lines += [f"        {json.dumps(entry)}," for entry in entries]
    lines[-1] = lines[-1].rstrip(",")
    lines += ["    ]", "}", ""]
    path.write_text("\n".join(lines))


def code_name(prefix: str, code: int, mask: int, name_size: int) -> str:
    if name_size:
        return prefix + decode_map_name(code, mask, name_size)
    return f"{prefix}{code:0{CODE_DIGITS.get(prefix, 8)}d}"


def unpack_code_indexed(pkh: bytes, pkb: bytes, stem: str, out: Path, image_exe: Path | None):
    _, _, kind, unused_header_value, count, _, entry_size, mask, name_size, _ = PACK_HEADER.unpack_from(pkh)
    records = []
    for i in range(count):
        if kind == TYPE_CODE_OFFSET_SIZE:
            code, offset, size = struct.unpack_from("<III", pkh, PACK_HEADER.size + 12 * i)
        elif kind == TYPE_CODE_SIZE:
            code, size = struct.unpack_from("<II", pkh, PACK_HEADER.size + 8 * i)
            offset = i * entry_size
        else:
            raise ValueError(f"{stem}: unsupported pack type {kind}")
        records.append((code, pkb[offset : offset + size]))

    compressed = {data[:1] == b"\x10" for _, data in records}
    if len(compressed) != 1:
        raise ValueError(f"{stem}: mixed compressed and raw entries")

    if kind == TYPE_CODE_OFFSET_SIZE:
        header = {"format": "code_offset_size"}
    else:
        header = {"format": "code_size", "entry_size": entry_size}
    if mask or name_size:
        header |= {"name_mask": mask, "name_size": name_size}
    if unused_header_value != 1:
        header["unused_header_value"] = unused_header_value
    header["compress"] = compressed.pop()

    prefix = stem.split("_")[0]
    entries = []
    for code, data in records:
        if header["compress"]:
            data = lz_uncompress(data)
        name = code_name(prefix, code, mask, name_size)
        entries.append({"code": code, "file": write_payload(out / name, data, image_exe)})
    return header, entries


def unpack_hashed(pkh: bytes, pkb: bytes, out: Path, image_exe: Path | None, extra_names: list[str]):
    records = sorted((HASHED_RECORD.unpack_from(pkh, i) for i in range(0, len(pkh), HASHED_RECORD.size)),
                     key=lambda record: record[1])
    names = resolve_hashed_names({record[0] for record in records}, name_candidates(extra_names))

    entries = []
    for code, offset, size, compression in records:
        data = pkb[offset : offset + size]
        if compression:
            data = lz_uncompress(data)
        if code in names:
            name = names[code]
            base = name.rstrip("_").rsplit(".", 1)[0]
            entries.append({"name": name, "file": write_payload(out / base, data, image_exe)})
        else:
            file = write_payload(out / f"{code:08x}", data, image_exe)
            entries.append({"code": code, "file": file, "compress": bool(compression)})
    return {"format": "hashed_names"}, entries


def unpack_sfp_pair(spl: bytes, spd: bytes, out: Path, image_exe: Path | None):
    first_name = struct.unpack_from("<I", spl, 0x20)[0]
    entries = []
    for record in range(0x20, first_name, SFP_RECORD.size):
        name_offset, size, chunk, _ = SFP_RECORD.unpack_from(spl, record)
        if name_offset == 0:
            entries.append({"name": ""})
            continue
        name = spl[name_offset : spl.index(0, name_offset)].decode("shift-jis")
        data = spd[chunk * 0x20 : chunk * 0x20 + size]
        if name.endswith("_"):
            data = lz_uncompress(data)
        base = name.rstrip("_").rsplit(".", 1)[0]
        entries.append({"name": name, "file": write_payload(out / base, data, image_exe)})
    return {"format": "sfp_pair"}, entries


def archive_pair(path: Path) -> tuple[Path, Path]:
    if path.suffix in (".SPD", ".SPL"):
        return path.with_suffix(".SPD"), path.with_suffix(".SPL")
    return path.with_suffix(".pkb"), path.with_suffix(".pkh")


def unpack_archive(path: Path, image_exe: Path | None, extra_names: list[str]) -> Path:
    first, second = archive_pair(path)
    out = path.with_suffix("")
    out.mkdir()

    if path.suffix in (".SPD", ".SPL"):
        header, entries = unpack_sfp_pair(second.read_bytes(), first.read_bytes(), out, image_exe)
    elif second.read_bytes()[:16] == PACKNUM:
        header, entries = unpack_code_indexed(second.read_bytes(), first.read_bytes(), path.stem, out, image_exe)
    else:
        header, entries = unpack_hashed(second.read_bytes(), first.read_bytes(), out, image_exe, extra_names)

    write_manifest(out / "pack.json", header, entries)
    return out


def unpack_loose(path: Path, image_exe: Path | None) -> Path:
    data = lz_uncompress(path.read_bytes())
    name = write_payload(path.with_name(path.name.rstrip("_").rsplit(".", 1)[0]), data, image_exe)
    return path.with_name(name)


def is_archive(path: Path) -> bool:
    return path.suffix in (".pkb", ".SPD", ".SPL")


def verify(original: Path, unpacked: Path, pack_exe: Path) -> bool:
    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)
        if is_archive(original):
            command = [pack_exe, "archive", unpacked / "pack.json", temp / "first", temp / "second"]
            first, second = archive_pair(original)
            pairs = [(first, temp / "first"), (second, temp / "second")]
        elif unpacked.suffix == ".png":
            texture = temp / "texture.pac"
            subprocess.run([pack_exe.with_name("image"), "-c", unpacked, texture, "--type", "BPM"],
                           check=True, capture_output=True)
            command = [pack_exe, "file", texture, temp / "out", "--compress"]
            pairs = [(original, temp / "out")]
        else:
            command = [pack_exe, "file", unpacked, temp / "out", "--compress"]
            pairs = [(original, temp / "out")]
        subprocess.run(command, check=True)
        return all(a.read_bytes() == b.read_bytes() for a, b in pairs)


def convert(path: Path, pack_exe: Path, remove: bool, png: bool, extra_names: list[str]) -> str:
    image_exe = pack_exe.with_name("image") if png else None
    if is_archive(path):
        unpacked = unpack_archive(path, image_exe, extra_names)
    else:
        unpacked = unpack_loose(path, image_exe)
    if not verify(path, unpacked, pack_exe):
        return f"MISMATCH {path} (unpacked to {unpacked}, original kept)"
    if remove:
        for original in archive_pair(path) if is_archive(path) else (path,):
            original.unlink()
    return f"ok {path} -> {unpacked.name}"


def main():
    parser = argparse.ArgumentParser(description="Unpack archives and loose LZ files to editable form.")
    parser.add_argument("paths", nargs="+", type=Path,
                        help=".pkb or .SPD archives, or loose LZ files such as foo.nsbmd_")
    parser.add_argument("--pack", type=Path, default=ROOT / "build" / "tools" / "ie3tools" / "pack")
    parser.add_argument("--remove", action="store_true", help="delete originals that repack byte for byte")
    parser.add_argument("--png", action="store_true", help="store texture pacs as PNG where exact")
    parser.add_argument("--names", type=Path, help="extra candidate entry names for hashed archives, one per line")
    args = parser.parse_args()

    extra_names = args.names.read_text().split() if args.names else []
    paths = [path for path in args.paths if path.suffix != ".SPL" or not path.with_suffix(".SPD").exists()]
    count = len(paths)
    with ProcessPoolExecutor() as pool:
        results = pool.map(convert, paths, [args.pack] * count, [args.remove] * count, [args.png] * count,
                           [extra_names] * count)
        failed = False
        for result in results:
            print(result)
            failed |= result.startswith("MISMATCH")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
