# ie3ogres fork: decomp workflow

Fork of https://github.com/CacaBueno64/ie3ogres (remote `upstream`), forked at
upstream `faade08d`. Goal: keep the ROM **bytematching**
(`sha1 9380f1d7ee75e7c6ef24f1b76c88ecdc85088957`) while steadily replacing
`asm/*.s` translation units with matching C++ in `src/`.

## Hard rules
- Never commit a tree where `make` doesn't report `Ok: 3 / Fail: 0` (SBIN, ROM and
  filesystem checksums).
- One TU (or one tightly coupled group of TUs) per commit. Message: `decompile <Name>.cpp`.
  Commit locally only. Never push, and never touch `upstream`.
- If a TU can't be fully matched, don't commit a non-matching build. Put the attempt in
  `wip/<Name>/` with a `NOTES.md` (what matches, what doesn't, hypotheses), revert the
  tree (`git checkout -- asm ogre.jp src include`, remove new src files) and commit
  only the `wip/` folder plus a progress-log line.
- Log every attempt in `tools/fork/PROGRESS.md` (date, TU, result, commit or wip path).

## Environment (macOS, already set up)
- `make` builds `build/ie3ogre.jp.nds` and runs the checksum tests. Incremental build ≈ 50 s.
- Toolchain: `tools/metroskrew` (mwccarm 4.0-1027 via wine, `-wrap:sdk dsi/1.2p1`).
- SDK headers are copied into `lib/Twl*/include` (gitignored).
- Python helpers need the venv: `.venv/bin/python` (pyelftools + capstone).
- `baseline/` (gitignored) holds the matching `*.sbin` and `main.nef.xMAP` from a clean
  build: the reference for `romdiff.py`. If it goes missing, rebuild it from a clean,
  matching tree.

## Tools (tools/fork/)
- `mwcc.sh in.cpp out.o` compiles a scratch file with the exact project flags. Put
  scratch headers next to the scratch .cpp and use relative includes; absolute
  includes don't work under wine.
- `objcmp.py NEW.o ORIG.s.o [...]` compares a compiled object with the asm object(s)
  it replaces, per section kind, instruction by instruction, with relocations. Object
  names resolve relative to `build/main.nef.p/` (`src_Foo.cpp.o`, `asm_foo.s.o`).
  `~` lines are reloc symbol-name differences (fine), `!` lines are real mismatches.
  Weak/COMDAT (inline, vtables) sections are listed separately; add `--with-weak` to
  include them.
- `romdiff.py` diffs `build/*.sbin` against `baseline/` and maps the first differing
  bytes to symbols and objects via the xMAPs. Use it after `make` fails.
  Overlay symbol lookup can name the wrong overlay, because overlays share addresses.

## How a TU is swapped in
Upstream commit `b0e1d815` (CMotion.cpp) is a good example.
1. Write `src/<Name>.cpp`, and declarations in `include/<Name>.hpp`. Follow the style
   of existing files: `// clang-format off` include block, `nitro.h` types, `BOOL`.
2. `src/meson.build`: add the .cpp. `asm/meson.build`: remove the .s.
3. `ogre.jp/main.lsf`: replace `Object main.nef.p/asm_<x>.s.o` with
   `Object main.nef.p/src_<Name>.cpp.o` (same position; link order = address order).
4. Rename `FUN_xxxxxxxx` to mangled names wherever other asm references them
   (`grep -rn FUN_xxx asm/`, including the `asm/include/*.inc` `.public` lists).
5. Fast loop: `ninja -C build main.nef.p/src_<Name>.cpp.o` then
   `.venv/bin/python tools/fork/objcmp.py src_<Name>.cpp.o asm_<x>.s.o`
   (asm objects stay in `build/` from the last full build even after removal from meson).
6. Final check: `make`, then `romdiff.py` if anything fails.

## mwcc facts learned so far
- Functions are emitted in **source order**, one section per function.
- Vtables use a key-function rule: a vtable is emitted (GLOBAL) in the TU that defines
  the class's first non-inline virtual. Inline dtors (D0 deleting, D1 complete, D2 base)
  are emitted as weak sections (binding STB_LOPROC=13) after the strong functions, and
  mwld keeps the first copy in object order. Unreferenced ones are dead-stripped.
- `.data` of many TUs was lumped into a few asm files by the original splitter
  (e.g. `asm/gamemodes_0.s` holds the CommonSubScreen vtable). A C++ TU that emits a
  vtable or data needs that data removed from wherever it currently lives in asm.
- `asm/init/arm9_init_*.s` are per-TU static initialisers (`.init` + `.ctor` entries),
  usually produced by including `init/arm9_init.hpp`. They belong to the TU whose
  `.ctor` slot they occupy. When decompiling a TU that owns one, remove its init file too
  (see upstream commit `0d507e52`).
- Non-matching functions are tracked in `TODO.md` with decomp.me scratches.

## Picking work
Run `tools/fork/candidates.sh` to rank remaining asm TUs by size. Prefer small
`.text`-only TUs whose function names/classes are already known in `include/`. Skip
anything listed as wip/failed in `PROGRESS.md` unless you have a new idea for it.
