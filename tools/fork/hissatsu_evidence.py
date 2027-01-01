"""Reproduce the static counts in docs/fork/hissatsu/performance.md from a mod build."""

import re
import struct
import sys
from collections import Counter
from pathlib import Path

from capstone import CS_ARCH_ARM, CS_MODE_ARM, Cs
from elftools.elf.elffile import ELFFile

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "files/data_iz"
BUILD = ROOT / "build"
sys.path.insert(0, str(ROOT / "tools/editor"))

import ctb
from nitro import nsbca, nsbmd


def check_dispatch():
    with (BUILD / "main.nef").open("rb") as stream:
        elf = ELFFile(stream)
        dispatch, = (s for s in elf.get_section_by_name(".symtab").iter_symbols()
                     if "CSceneScriptThread10event_3xxx" in s.name)
        actions = elf.get_section_by_name(".symtab").get_symbol_by_name("gSceneActions")
        section = elf.get_section(dispatch["st_shndx"])
        base = section["sh_addr"]
        image = (BUILD / (section.name + ".sbin")).read_bytes()
        offset = dispatch["st_value"] - base
        code = image[offset:offset + dispatch["st_size"]]
    decoder = Cs(CS_ARCH_ARM, CS_MODE_ARM)
    decoder.detail = True
    instructions = list(decoder.disasm(code, offset))
    if actions:
        table = actions[0]["st_value"] - base
        entries = list(struct.iter_unpack("<II", image[table:table+273*8]))
        assert len(entries) == 273 and all(adjustment == 0 for _, adjustment in entries)
        assert sum(target == 0 for target, _ in entries) == 97
        assert len(code) < 512 and not any(op.op_str.startswith("r7!") and op.mnemonic == "ldm"
                                           for op in instructions)
        print(f"Category 3 dispatch: {len(code)} bytes of code, 273 shared entries, 97 null")
        return
    copy = next(i for i, op in enumerate(instructions) if op.mnemonic == "ldm" and op.op_str.startswith("r7!"))
    source, destination, count = instructions[copy-3:copy]
    assert source.op_str.startswith("r7, [pc,") and destination.op_str.startswith("r6, sp,")
    assert count.mnemonic == "mov" and count.op_str.startswith("r5,")
    assert [op.mnemonic for op in instructions[copy:copy+6]] == ["ldm", "stm", "subs", "bne", "ldm", "stm"]
    assert instructions[copy+3].operands[0].imm == instructions[copy].address
    literal = source.address + 8 + source.operands[1].mem.disp
    table = struct.unpack_from("<I", image, literal)[0] - base
    size = 4 * (count.operands[1].imm * (len(instructions[copy].operands) - 1)
                + len(instructions[copy+4].operands) - 1)
    assert 0 <= table <= len(image) - size
    zero_load = instructions[copy+6]
    assert zero_load.op_str.startswith("r2, [pc,")
    pointer = zero_load.address + 8 + zero_load.operands[1].mem.disp
    main_base = 0x02000000
    zeros = struct.unpack_from("<I", image, pointer)[0] - main_base
    main = (BUILD / "main.sbin").read_bytes()
    assert 0 <= zeros <= len(main) - 8 and main[zeros:zeros+8] == bytes(8)
    stores = []
    for op in instructions[copy+6:]:
        if op.mnemonic == "str" and op.op_str.startswith(("r2, [sp,", "r3, [sp,")):
            relative = op.operands[1].mem.disp - destination.operands[2].imm
            if 0 <= relative < size:
                stores.append(relative)
    assert len(stores) == len(set(stores)) == 194
    assert all(i ^ 4 in stores for i in stores)
    assert all(image[table+i:table+i+4] == bytes(4) for i in stores)
    print(f"Category 3 dispatch: {size} bytes copied, {len(stores)} already-zero words overwritten")
    print(f"Table initialization writes per ordinary dispatch: {size + 4*len(stores)} bytes")


def count_positions():
    scripts = sorted((DATA / "script/act").glob("act0010[0-9][0-9][0-9][0-9].act"))
    print(f"Act scripts in 100000–109999: {len(scripts)}")
    for kind in ("player", "effect"):
        count = Counter()
        for script in scripts:
            for line in script.read_text().splitlines():
                words = line.replace(",", " ").split()
                if words[:1] != [f"set_{kind}_pos"]:
                    continue
                coordinates = words[3:6] if kind == "player" else words[2:5]
                if coordinates[0] == coordinates[2] == "0.0" and re.fullmatch(r"-[1-9]\d\d\.0", coordinates[1]):
                    count[script.stem] += 1
        print(f"{kind}: {count.total()} position commands across {len(count)} scripts")
        print("  " + " ".join(f"{name}={n}" for name, n in count.most_common()))


def inspect_assets():
    for act in (104270, 109780, 109690, 109980):
        counts = {}
        for pack in sorted((DATA / "effect3d/eff").glob(f"eff{act}??.pac")):
            model, = nsbmd.parse((pack / "01.nsbmd").read_bytes())["models"]
            counts[pack.stem] = len(model["materials"])
        print(f"{counts} → {2*sum(counts.values())} setters if each model reaches drawGeometry once")
    for pack in sorted((DATA / "model/char/pcm").glob("pcm104270??.pac")):
        animation, = nsbca.parse((pack / "02.nsbca").read_bytes())["anims"]
        nodes = animation["nodes"]
        rotations = sum("r" in node and "const" not in node["r"] for node in nodes)
        records = ctb.parse((pack / "01.ctb").read_bytes())["records"]
        clips = {r["args"][0]: r["args"][1:] for r in records if r["id"] == ctb.ID_CLIP}
        print(pack.stem, "flags", animation["flags"], "nodes", len(nodes), "rotation tracks", rotations,
              "opening clips", {n: v for n, v in clips.items() if n.startswith("00_")})


if __name__ == "__main__":
    check_dispatch()
    count_positions()
    inspect_assets()
