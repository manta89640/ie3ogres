#!/usr/bin/env python3
"""Write an objdiff-format progress report (report.json) for ByteMatch (https://bytematch.dev).

This project has no objdiff target objects: the build is checked as a whole, by the
SHA1 of every module and of the ROM.  So the report is derived from the link map of
a build whose ROM matches:

- a unit is one object of the link (one line of ogre.jp/main.lsf), named after its
  source path without extension (src/CMotion, asm/overlay16/cmodel, lib/TwlSDK/asm/os/libos);
- the code and data of a unit compiled from C/C++ count as matched, because the ROM
  matches; functions that are still an `asm` fallback inside `#ifdef NONMATCHING ...
  #else` count as unmatched;
- units still in assembly count as unmatched.

Usage: tools/fork/bytematch_report.py [-o build/report.json] [--allow-mismatch]
Refuses to run unless build/ie3ogre.jp.nds has the expected SHA1.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BUILD = os.path.join(ROOT, "build")
ROM_SHA1 = "9380f1d7ee75e7c6ef24f1b76c88ecdc85088957"

CODE_SECTIONS = {".text", ".init", ".itcm", ".vectors"}
SECTION_LINE = re.compile(r"^\s+([0-9A-F]{8}) ([0-9A-F]{8}) (\.\S+)\s+(.*?)\t\((.*)\)\s*$")

LIBRARIES = [  # (object-name prefix, category id, category name)
    ("lib_TwlSDK_", "twlsdk", "TwlSDK"),
    ("libsyscall", "twlsdk", "TwlSDK"),
    ("lib_TwlSystem_", "twlsystem", "TwlSystem (NitroSystem)"),
    ("lib_TwlWiFi_", "twlwifi", "TwlWiFi"),
    ("lib_TwlDWC_dl_", "twldwc", "TwlDWC"),
    ("lib_libmsl_", "msl", "C/C++ library (MSL)"),
    ("lib_DSE_", "dse", "Sound engine (DSE)"),
    ("lib_libMobiclip_", "mobiclip", "Mobiclip video"),
    ("libMobiclip.a:", "mobiclip", "Mobiclip video"),
    ("libdsprot", "dsprot", "Anti-piracy (DS Protect)"),
    ("dsprot", "dsprot", "Anti-piracy (DS Protect)"),
]


def source_index():
    """Meson object basename -> repo-relative source path, for every source file in the tree."""
    idx = {}
    for top in ("src", "asm", "lib", "sub", "subprojects"):
        for dirpath, dirs, files in os.walk(os.path.join(ROOT, top)):
            dirs[:] = [d for d in dirs if not d.startswith(".") and d != "include"]
            for f in files:
                if f.endswith((".c", ".cpp", ".s")):
                    rel = os.path.relpath(os.path.join(dirpath, f), ROOT)
                    idx.setdefault(rel.replace("/", "_") + ".o", rel)
    return idx


def nonmatching_asm_functions():
    """Qualified names (Class::method or func) of `asm` fallbacks inside #ifdef NONMATCHING / #else."""
    names = set()
    for dirpath, _, files in os.walk(os.path.join(ROOT, "src")):
        for f in files:
            if not f.endswith((".c", ".cpp")):
                continue
            depth = 0
            state = None  # None, "nm" (in NONMATCHING), "else" (in its #else)
            for line in open(os.path.join(dirpath, f), errors="replace"):
                s = line.strip()
                if re.match(r"#\s*if(def)?\s+NONMATCHING", s):
                    state, depth = "nm", 0
                    continue
                if state is None:
                    continue
                if re.match(r"#\s*if", s):
                    depth += 1
                elif re.match(r"#\s*else", s) and depth == 0:
                    state = "else"
                elif re.match(r"#\s*endif", s):
                    if depth == 0:
                        state = None
                    else:
                        depth -= 1
                elif state == "else":
                    m = re.match(r"asm\s+.*?([A-Za-z_][\w:~]*)\s*\(", s)
                    if m:
                        names.add(m.group(1))
    return names


def parse_map(path):
    """-> list of modules: {name, units: {obj: {sections: {sec: size}, functions: [(addr, size, name, sec)]}}}"""
    modules = []
    cur = None
    order = []
    with open(path, errors="replace") as f:
        for line in f:
            m = re.match(r"^# \.(\S+)\s*$", line)
            if m:
                name = m.group(1)
                base = re.sub(r"_bss$", "", name)
                cur = next((x for x in modules if x["name"] == base), None)
                if cur is None:
                    cur = {"name": base, "units": {}}
                    modules.append(cur)
                continue
            if cur is None:
                continue
            m = SECTION_LINE.match(line)
            if not m:
                continue
            addr, size, sec, sym, obj = int(m.group(1), 16), int(m.group(2), 16), m.group(3), m.group(4), m.group(5)
            parts = obj.split()
            obj = parts[-1] if len(parts) == 1 else f"{parts[0]}:{parts[-1]}"  # archive:member
            u = cur["units"].setdefault(obj, {"sections": {}, "functions": [], "order": len(cur["units"])})
            if sym == sec:
                u["sections"][sec] = u["sections"].get(sec, 0) + size
            elif sec in CODE_SECTIONS and size > 0 and sym not in ("$a", "$d", "$t"):
                u["functions"].append((addr, size, sym, sec))
    return modules


def mangled_names():
    """address -> list of (mangled name, size) from the linked ELF, to report mangled names."""
    out = {}
    nef = os.path.join(BUILD, "main.nef")
    try:
        res = subprocess.run(["arm-none-eabi-nm", "-S", "--defined-only", nef], capture_output=True, text=True, check=True)
    except Exception:
        return out
    for line in res.stdout.splitlines():
        p = line.split()
        if len(p) == 4 and p[2].lower() in ("t", "w", "v") or (len(p) == 4 and p[2] in ("T", "W")):
            out.setdefault(int(p[0], 16), []).append((p[3], int(p[1], 16)))
    return out


def demangle(names):
    if not names:
        return {}
    try:
        res = subprocess.run(["arm-none-eabi-c++filt"], input="\n".join(names), capture_output=True, text=True, check=True)
        return dict(zip(names, res.stdout.splitlines()))
    except Exception:
        return {}


def norm(n):
    n = n.replace("[virtual]", "")
    n = re.sub(r"\s+", "", n)
    n = n.replace("(void)", "()")
    return n


def measures(units):
    m = {k: 0 for k in ("total_code", "matched_code", "total_data", "matched_data", "total_functions",
                        "matched_functions", "complete_code", "complete_data", "total_units", "complete_units")}
    for u in units:
        um = u["measures"]
        for k in m:
            m[k] += int(um.get(k, 0))
    return finish(m)


def finish(m):
    pct = lambda a, b: (100.0 * a / b) if b else 100.0
    out = {
        "fuzzy_match_percent": pct(m["matched_code"], m["total_code"]),
        "total_code": str(m["total_code"]),
        "matched_code": str(m["matched_code"]),
        "matched_code_percent": pct(m["matched_code"], m["total_code"]),
        "total_data": str(m["total_data"]),
        "matched_data": str(m["matched_data"]),
        "matched_data_percent": pct(m["matched_data"], m["total_data"]),
        "total_functions": m["total_functions"],
        "matched_functions": m["matched_functions"],
        "matched_functions_percent": pct(m["matched_functions"], m["total_functions"]),
        "complete_code": str(m["complete_code"]),
        "complete_code_percent": pct(m["complete_code"], m["total_code"]),
        "complete_data": str(m["complete_data"]),
        "complete_data_percent": pct(m["complete_data"], m["total_data"]),
        "total_units": m["total_units"],
        "complete_units": m["complete_units"],
    }
    return out


def main():
    global BUILD
    ap = argparse.ArgumentParser()
    ap.add_argument("-o", "--output", default=None)
    ap.add_argument("--dir", default=BUILD, help="directory with ie3ogre.jp.nds, main.nef.xMAP and main.nef")
    ap.add_argument("--allow-mismatch", action="store_true", help="write a report even if the ROM does not match")
    a = ap.parse_args()

    BUILD = a.dir
    rom = os.path.join(BUILD, "ie3ogre.jp.nds")
    if not a.allow_mismatch:
        digest = hashlib.sha1(open(rom, "rb").read()).hexdigest() if os.path.exists(rom) else None
        if digest != ROM_SHA1:
            sys.exit(f"bytematch_report: {rom} does not match (sha1 {digest}); run `make` first")

    srcidx = source_index()
    nonmatching = nonmatching_asm_functions()
    modules = parse_map(os.path.join(BUILD, "main.nef.xMAP"))
    mangled = mangled_names()
    dm = demangle(sorted({n for lst in mangled.values() for n, _ in lst}))

    report_units = []
    used_libs = {}
    for mod in modules:
        modname = mod["name"]
        if modname.startswith("overlay"):
            mod_cat = "overlays"
        elif modname == "main":
            mod_cat = "main"
        elif modname in ("ITCM", "DTCM"):
            mod_cat = modname.lower()
        else:
            continue
        for obj, u in sorted(mod["units"].items(), key=lambda kv: kv[1]["order"]):
            if not u["sections"] and not u["functions"]:
                continue
            archive, _, member = obj.rpartition(":")
            src = srcidx.get(member)
            if src is None and archive:
                # archive members are named relative to the library and may be truncated (ar's 16 chars)
                pre = f"lib_{os.path.splitext(archive)[0]}_{re.sub(r'[.]o$', '', member)}"
                cands = [v for k, v in srcidx.items() if k.startswith(pre)]
                src = cands[0] if len(cands) == 1 else None
            if src is None and archive:
                src = f"{os.path.splitext(archive)[0]}/{member[:-2]}"
            elif src is None:
                src = obj[:-2] if obj.endswith(".o") else obj
            compiled = src.endswith((".c", ".cpp"))
            unit_name = os.path.splitext(src)[0]
            if modname not in ("main",):
                unit_name = f"{unit_name}" if unit_name.startswith(("src/", "asm/", "lib/")) else f"{modname}/{unit_name}"
            lib = next(((cid, cname) for pre, cid, cname in LIBRARIES if obj.startswith(pre)), None)
            cats = [mod_cat, "libs" if lib or archive or src.startswith("lib/") else "game"]
            if lib:
                cats.append(lib[0])
                used_libs[lib[0]] = lib[1]

            funcs = []
            fstart = min((f[0] for f in u["functions"]), default=0)
            total_code = matched_code = nfunc = mfunc = 0
            for addr, size, sym, sec in sorted(u["functions"]):
                name, demangled = sym, None
                for cand, csize in mangled.get(addr, []):
                    d = dm.get(cand, cand)
                    if norm(d) == norm(sym) or cand == sym:
                        name, demangled = cand, d
                        break
                qual = (demangled or sym).split("(")[0]
                ok = compiled and qual not in nonmatching
                f = {"name": name, "size": str(size), "fuzzy_match_percent": 100.0 if ok else 0.0,
                     "metadata": {}, "address": str(addr - fstart)}
                if demangled and demangled != name:
                    f["metadata"]["demangled_name"] = demangled
                if not ok:
                    del f["fuzzy_match_percent"]
                funcs.append(f)
                nfunc += 1
                total_code += size
                if ok:
                    mfunc += 1
                    matched_code += size
            code_secs = sum(s for n, s in u["sections"].items() if n in CODE_SECTIONS)
            # code bytes not covered by function symbols (literal pools, padding) follow the unit's status
            extra = max(0, code_secs - total_code)
            total_code += extra
            all_ok = compiled and mfunc == nfunc
            if compiled and all_ok:
                matched_code += extra
            data = sum(s for n, s in u["sections"].items() if n not in CODE_SECTIONS)
            m = {"total_code": total_code, "matched_code": matched_code, "total_data": data,
                 "matched_data": data if compiled else 0, "total_functions": nfunc, "matched_functions": mfunc,
                 "complete_code": total_code if all_ok else 0, "complete_data": data if all_ok else 0,
                 "total_units": 1, "complete_units": 1 if all_ok else 0}
            sections = [{"name": n, "size": str(s), "metadata": {}} for n, s in sorted(u["sections"].items())]
            if compiled:
                for s in sections:
                    s["fuzzy_match_percent"] = 100.0 if all_ok or s["name"] not in CODE_SECTIONS else \
                        (100.0 * matched_code / total_code if total_code else 100.0)
            meta = {"complete": all_ok, "progress_categories": cats, "auto_generated": not compiled}
            if compiled or src.endswith(".s"):
                meta["source_path"] = src
            report_units.append({"name": unit_name, "measures": finish(m), "sections": sections,
                                 "functions": funcs, "metadata": meta, "_raw": m})

    for u in report_units:
        u["measures"] = u["measures"]
    raw = [{"measures": u.pop("_raw")} for u in report_units]
    total = measures(raw)

    cat_defs = [("main", "Main program"), ("itcm", "ITCM"), ("dtcm", "DTCM"), ("overlays", "Overlays"),
                ("game", "Game"), ("libs", "Libraries")] + sorted(used_libs.items())
    categories = []
    for cid, cname in cat_defs:
        members = [{"measures": r["measures"] and None} for r in []]
        sel = [i for i, u in enumerate(report_units) if cid in u["metadata"]["progress_categories"]]
        if not sel:
            continue
        categories.append({"id": cid, "name": cname, "measures": measures([raw[i] for i in sel])})

    # objdiff omits zero-valued fields; keep the output close to its shape
    def prune(d):
        return {k: v for k, v in d.items() if v not in (0, "0")}
    for u in report_units:
        u["measures"] = prune(u["measures"])
    for c in categories:
        c["measures"] = prune(c["measures"])
    report = {"measures": prune(total), "units": report_units, "version": 2, "categories": categories}
    a.output = a.output or os.path.join(BUILD, "report.json")
    os.makedirs(os.path.dirname(a.output), exist_ok=True)
    with open(a.output, "w") as f:
        json.dump(report, f, indent=1)
    t = report["measures"]
    print(f"{a.output}: {t.get('matched_functions', 0)}/{t['total_functions']} functions, "
          f"{t.get('matched_code', 0)}/{t['total_code']} code bytes ({t['matched_code_percent']:.2f}%), "
          f"{len(report_units)} units")


if __name__ == "__main__":
    main()
