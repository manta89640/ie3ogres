#!/usr/bin/env python3
"""Compare a compiled C/C++ object against the original asm object(s) it replaces.

Usage (run with the project venv: .venv/bin/python tools/fork/objcmp.py ...):
    objcmp.py NEW.o ORIG1.s.o [ORIG2.s.o ...] [-k text] [-v] [--strict-names]

Object paths may be given relative to build/main.nef.p/ (e.g. src_Foo.cpp.o).

mwcc puts every function / variable in its own section, while the asm objects
have one big section per kind.  Both are normalised into one byte stream per
section *kind* (.text, .rodata, .data, .bss, .init, .ctor, .sinit, ...) by
concatenating the object's sections of that name in file order (with alignment
padding), which is what mwld does for an Object line in the LSF.

Weak / COMDAT sections (inline functions, vtables of classes without key funcs,
template instances) are listed separately because the linker keeps only the
first copy it sees; they are excluded from the main stream unless --with-weak.

Relocations are compared by type and by target *name*; name differences
(FUN_xxx vs. a mangled name) are reported as soft diffs ("~"), byte or reloc
type differences as hard diffs ("!").  Exit 0 iff every kind matches with no
hard diffs and identical sizes.
"""
import argparse
import os
import sys

from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection

try:
    import capstone
    CS = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_ARM)
    CS_T = capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB)
except Exception:  # pragma: no cover
    CS = CS_T = None

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "..", "..", "build", "main.nef.p")

RELTYPES = {2: "ABS32", 1: "PC24", 3: "REL32", 10: "THM_CALL", 28: "CALL", 29: "JUMP24",
            40: "V4BX", 5: "ABS16", 8: "ABS8", 25: "BASE_PREL", 20: "COPY"}


def resolve(p):
    for q in (p, os.path.join(BUILD, p)):
        if os.path.exists(q):
            return q
    sys.exit(f"objcmp: cannot find object {p}")


class Unit:
    def __init__(self, sec, kind, data, align, weak, size, nobits):
        self.sec, self.kind, self.data, self.align = sec, kind, data, align
        self.weak, self.size, self.nobits = weak, size, nobits
        self.relocs = {}   # offset -> (type, symname)
        self.syms = []     # (offset, name, is_thumb)


def load(path):
    f = open(path, "rb")
    elf = ELFFile(f)
    symtab = elf.get_section_by_name(".symtab")
    secs = list(elf.iter_sections())
    units = {}
    for idx, s in enumerate(secs):
        if not (s["sh_flags"] & 2):  # SHF_ALLOC
            continue
        name = s.name
        if name.startswith((".debug", ".mwcats", ".comment")):
            continue
        nobits = s["sh_type"] == "SHT_NOBITS"
        data = b"" if nobits else s.data()
        weak = bool(s["sh_flags"] & 0x200)  # SHF_GROUP
        u = Unit(name, name, data, max(1, s["sh_addralign"]), weak, s["sh_size"], nobits)
        units[idx] = u
    # symbols
    for sym in symtab.iter_symbols():
        sh = sym["st_shndx"]
        if isinstance(sh, int) and sh in units and sym.name and sym["st_info"]["type"] in ("STT_FUNC", "STT_OBJECT", "STT_NOTYPE"):
            if sym.name.startswith(("$", "_0", ".")) and sym["st_info"]["type"] == "STT_NOTYPE" and not sym.name.startswith(("unk_", "FUN_", "data_", "_Z")):
                continue
            u = units[sh]
            if sym.name.startswith("$"):
                continue
            if sym["st_info"]["bind"] in ("STB_WEAK", "STB_LOPROC", 13):  # 13: mwcc multi-def (inline/vtable)
                u.weak = True
            u.syms.append((sym["st_value"] & ~1, sym.name, bool(sym["st_value"] & 1)))
    for s in secs:
        if isinstance(s, RelocationSection):
            tgt = s["sh_info"]
            if tgt not in units:
                continue
            for r in s.iter_relocations():
                sym = symtab.get_symbol(r["r_info_sym"])
                name = sym.name
                if not name and isinstance(sym["st_shndx"], int):
                    name = secs[sym["st_shndx"]].name
                units[tgt].relocs[r["r_offset"]] = (RELTYPES.get(r["r_info_type"], str(r["r_info_type"])), name)
    for u in units.values():
        u.syms.sort()
    return list(units.values())


def stream(units, kind, with_weak):
    """Concatenate units of one kind -> (bytes, relocs, syms, size)."""
    buf = bytearray()
    relocs, syms = {}, []
    size = 0
    for u in units:
        if u.kind != kind or (u.weak and not with_weak):
            continue
        pad = (-size) % u.align
        size += pad
        buf += b"\0" * pad
        base = size
        buf += u.data if not u.nobits else b"\0" * u.size
        size += u.size
        for off, r in u.relocs.items():
            relocs[base + off] = r
        for off, n, t in u.syms:
            syms.append((base + off, n, t))
    syms.sort()
    return bytes(buf), relocs, syms, size


def disasm(word_bytes, thumb=False):
    if CS is None:
        return word_bytes.hex()
    cs = CS_T if thumb else CS
    for i in cs.disasm(word_bytes, 0):
        return f"{i.mnemonic} {i.op_str}".strip()
    return ".word 0x" + word_bytes[::-1].hex()


def label_at(syms, off):
    best = None
    for o, n, t in syms:
        if o <= off:
            best = (o, n, t)
        else:
            break
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("new")
    ap.add_argument("orig", nargs="+")
    ap.add_argument("-k", "--kind", action="append", help="only compare these section kinds (e.g. .text)")
    ap.add_argument("-v", "--verbose", action="store_true", help="print matching lines too")
    ap.add_argument("--strict-names", action="store_true")
    ap.add_argument("--with-weak", action="store_true", help="include weak/COMDAT sections in the stream")
    ap.add_argument("-n", "--max-lines", type=int, default=200)
    a = ap.parse_args()

    new_units = load(resolve(a.new))
    orig_units = []
    for o in a.orig:
        orig_units += load(resolve(o))

    weak = [u for u in new_units if u.weak]
    if weak and not a.with_weak:
        print("weak/COMDAT sections in new object (excluded; linker keeps first copy):")
        for u in weak:
            print(f"   {u.kind:8s} {u.size:#6x}  {', '.join(n for _, n, _ in u.syms)}")

    kinds = []
    for u in orig_units + new_units:
        if u.kind not in kinds:
            kinds.append(u.kind)
    if a.kind:
        kinds = [k for k in kinds if k in a.kind]

    all_ok = True
    for kind in kinds:
        ob, orl, osy, osz = stream(orig_units, kind, True)
        nb, nrl, nsy, nsz = stream(new_units, kind, a.with_weak)
        if osz == 0 and nsz == 0:
            continue
        is_code = kind.startswith((".text", ".init", ".itcm", ".sinit")) and kind != ".sinit" or kind in (".text", ".init")
        hard = soft = 0
        out = []
        last_label = None
        for off in range(0, max(len(ob), len(nb)), 4):
            ow, nw = ob[off:off + 4], nb[off:off + 4]
            orr, nrr = orl.get(off), nrl.get(off)
            lab = label_at(osy, off)
            thumb = lab[2] if lab else False
            if lab and lab != last_label and lab[0] == off:
                out.append(f"      <{lab[1]}>")
            last_label = lab
            o_txt = (disasm(ow, thumb) if is_code and not orr else ow.hex()) if ow else "<missing>"
            n_txt = (disasm(nw, thumb) if is_code and not nrr else nw.hex()) if nw else "<missing>"
            if orr:
                o_txt += f" [{orr[0]} {orr[1]}]"
            if nrr:
                n_txt += f" [{nrr[0]} {nrr[1]}]"
            same_bytes = ow == nw
            same_rtype = (orr is None) == (nrr is None) and (orr is None or orr[0] == nrr[0])
            same_name = orr is None or nrr is None or orr[1] == nrr[1]
            if same_bytes and same_rtype and same_name:
                if a.verbose:
                    out.append(f"  {off:5x}  {o_txt}")
                continue
            if same_bytes and same_rtype:
                soft += 1
                out.append(f"~ {off:5x}  {o_txt:52s} | {n_txt}")
            else:
                hard += 1
                out.append(f"! {off:5x}  {o_txt:52s} | {n_txt}")
        if a.strict_names:
            hard += soft
        ok = hard == 0 and osz == nsz
        all_ok &= ok
        st = "OK" if ok else "MISMATCH"
        if ok and soft:
            st += f" ({soft} reloc-name diffs)"
        print(f"[{kind}] orig={osz:#x} new={nsz:#x}  {st}")
        if not ok or soft or a.verbose:
            shown = [l for l in out if a.verbose or not l.startswith("      <") or True]
            for l in shown[:a.max_lines]:
                print(l)
            if len(shown) > a.max_lines:
                print(f"  ... {len(shown) - a.max_lines} more lines")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
