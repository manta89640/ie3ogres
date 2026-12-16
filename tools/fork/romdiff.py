#!/usr/bin/env python3
"""Diff the freshly built .sbin files against baseline/ (a known-matching build).

Usage: tools/fork/romdiff.py [-n N] [--map]

Prints, for every module (main / overlayNN) that differs, the first N differing
regions with the symbol + object they fall in according to build/main.nef.xMAP
(the *new* layout) and baseline/main.nef.xMAP (the original layout).

Create the baseline once from a matching tree:
    make && mkdir -p baseline && cp build/*.sbin build/main.nef.xMAP baseline/
"""
import argparse
import bisect
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
BUILD = os.path.join(ROOT, "build")
BASE = os.path.join(ROOT, "baseline")

LINE = re.compile(r"^\s+([0-9A-F]{8}) ([0-9A-F]{8}) (\S+)\s+(.*?)\t\((.*)\)\s*$")


def load_map(path):
    """-> {module: sorted list of (addr, size, section, name, obj)} ; module start addrs."""
    syms = []
    if not os.path.exists(path):
        return syms
    with open(path, errors="replace") as f:
        for line in f:
            m = LINE.match(line)
            if not m:
                continue
            addr, size, sec, name, obj = int(m.group(1), 16), int(m.group(2), 16), m.group(3), m.group(4), m.group(5)
            if name in ("$a", "$d", "$t") or name == sec:
                continue
            syms.append((addr, size, sec, name, obj))
    syms.sort()
    return syms


def lookup(syms, addrs, addr):
    i = bisect.bisect_right(addrs, addr) - 1
    while i >= 0:
        a, s, sec, n, o = syms[i]
        if a <= addr < a + max(s, 1) or s == 0:
            return f"{n}+{addr - a:#x} ({o})"
        if a + s <= addr:
            return f"after {n} ({o})"
        i -= 1
    return "?"


def module_base(name):
    # main.sbin loads at 0x02000000; overlays' load address from overlay table is
    # not needed here: we report offsets and resolve via symbols of that module.
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=5, help="diff regions per module")
    ap.add_argument("-m", type=int, default=3, help="max modules to detail (rest are just listed)")
    a = ap.parse_args()
    if not os.path.isdir(BASE):
        sys.exit("romdiff: no baseline/ directory (see --help)")
    newmap = load_map(os.path.join(BUILD, "main.nef.xMAP"))
    oldmap = load_map(os.path.join(BASE, "main.nef.xMAP"))
    new_by_obj = {}
    for s in newmap:
        new_by_obj.setdefault(s[3], s[0])
    any_diff = 0
    for basef in sorted(glob.glob(os.path.join(BASE, "*.sbin"))):
        name = os.path.basename(basef)
        newf = os.path.join(BUILD, name)
        old = open(basef, "rb").read()
        new = open(newf, "rb").read() if os.path.exists(newf) else b""
        if old == new:
            continue
        any_diff += 1
        if any_diff > a.m:
            print(f"== {name}: differs")
            continue
        print(f"== {name}: base {len(old):#x} bytes, new {len(new):#x} bytes")
        # find load address via first symbol of that module in old map
        mod = name[:-5]
        diffs = []
        i = 0
        n = min(len(old), len(new))
        while i < n and len(diffs) < a.n:
            if old[i] != new[i]:
                j = i
                while j < n and old[j] != new[j] and j - i < 64:
                    j += 1
                diffs.append((i, j))
                i = j + 16
            else:
                i += 1
        if not diffs and len(old) != len(new):
            diffs.append((n, n))
        base_addr = guess_base(mod, oldmap)
        oaddrs = [s[0] for s in oldmap]
        naddrs = [s[0] for s in newmap]
        for s, e in diffs:
            loc = ""
            if base_addr is not None:
                addr = base_addr + s
                loc = f"@{addr:08X}  orig: {lookup(oldmap, oaddrs, addr)}  |  new: {lookup(newmap, naddrs, addr)}"
            print(f"  +{s:#08x}..{e:#x} {loc}")
            print(f"     base: {old[s:s+16].hex(' ')}")
            print(f"     new : {new[s:s+16].hex(' ')}")
    if not any_diff:
        print("all sbins match baseline")
    sys.exit(1 if any_diff else 0)


_OVL_BASES = None


def guess_base(mod, syms):
    """Load address of a module, from the LCF-generated overlay defs if available."""
    global _OVL_BASES
    if mod == "main":
        return 0x02000000
    if _OVL_BASES is None:
        _OVL_BASES = {}
        # overlay table: 32-byte entries: id, ram_addr, ram_size, bss_size, sinit_start, sinit_end, file_id, reserved
        p = os.path.join(BASE, "main_table.sbin")
        if os.path.exists(p):
            d = open(p, "rb").read()
            for k in range(0, len(d) - 31, 32):
                ovid = int.from_bytes(d[k:k+4], "little")
                ram = int.from_bytes(d[k+4:k+8], "little")
                _OVL_BASES[f"overlay{ovid}"] = ram
    return _OVL_BASES.get(mod)


if __name__ == "__main__":
    main()
