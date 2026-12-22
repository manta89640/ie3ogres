# ie3ogres fork: decomp workflow

Fork of https://github.com/CacaBueno64/ie3ogres (remote `upstream`), forked at
upstream `faade08d`; published as https://github.com/manta89640/ie3ogres (remote `origin`).
This is a true divergence: no PRs to upstream and no merging from it. All code,
upstream's included, is ours to rename, restructure and rewrite. Goal: keep the ROM **bytematching**
(`sha1 9380f1d7ee75e7c6ef24f1b76c88ecdc85088957`) while steadily replacing
`asm/*.s` translation units with matching C++ in `src/`.

## Autonomy & workflow preferences
- **Keep going autonomously:** continue to the obvious next step and commit as each unit is
  done. Don't end a turn with a menu of options when the next step is obvious; ask only real
  decisions (such as scope changes or placement with no evidence). Always answer any mid-turn
  messages from the user.
- **Commit & push:** commit and push to `origin` (the fork) autonomously once verified; never
  force-push, and never push to or open anything on `upstream`. Subagents commit only; the
  coordinating session verifies `make` (3/3 checksums), reviews diffs, runs
  `tools/fork/check_names.sh`, and pushes to `origin`.
- **Context discipline:** never dump whole `.s` files or long logs into context; run long jobs
  in the background.
- **Current priorities:** focus decompilation on match/football-related code (play screens, match
  logic, AI/physics) and convert binary game assets into freely editable formats (`.png`, `.json`,
  `.csv`) built bytematching via meson. After every matching push to `origin/main`, regenerate and
  upload `build/report.json` to ByteMatch (`bytematch_report.py` + `upload_report.py`).

## Hard rules
- Never commit a tree where `make` doesn't report `Ok: 3 / Fail: 0` (SBIN, ROM and
  filesystem checksums). "Done" means the build check passes, not that the code looks right.
- One TU (or one tightly coupled group of TUs) per commit. Message: `decompile <Name>.cpp`.
- If a TU can't be fully matched, don't commit a non-matching build. Put the attempt in
  `wip/<Name>/` with a `NOTES.md` (what matches, what doesn't, hypotheses), revert the
  tree (`git checkout -- asm ogre.jp src include`, remove new src files) and commit
  only the `wip/` folder plus a progress-log line.
- **Natural C/C++ only:** no inline asm, permuter noise, unexplained `volatile`, pointer tricks,
  or meaningless temporaries. A function that won't match keeps the closest natural code with
  `#ifdef NONMATCHING` + `asm` fallback, plus a `TODO.md` row documenting what differs and what
  was tried.
- **Model real C++:** use proper classes, inline virtual dtors, compiler-emitted vtables, and
  member functions. Never write deleting dtors by hand (`_ZdlPv` + `return p`), never call
  mangled runtime names, and never declare members as `extern "C"` free-function shims.
- **Proper names only (user rule).** Every symbol you write or touch gets a descriptive
  name: functions, globals, types, struct fields, virtuals, data labels. No address-based
  names (`FUN_xxx`, `unk_xxx`, `ovNNN_xxx`, `UnkStruct_xxx`, `vFUN_xx`, `unk_4c`). Derive
  the name from behavior: callers and callees, strings, SDK calls, how data is used. When
  the evidence is thin, still choose the best descriptive name.
  Rename every reference: asm `.s`, `asm/include/*.inc` `.public` lists, data files,
  headers. Renames don't change the ROM, but a missed reference breaks the link. Also clean up
  address names you touch in surrounding asm or headers.
- **Comments are extremely rare and never more than 2 lines (user rule).** Default to none:
  names carry the meaning. Comment only what's genuinely non-obvious, e.g. a compiler pragma
  needed to match or a weak naming guess (1 short line at most). Trim long comments in code we
  touch.
- **Clean room & original work:** write from the asm. Other decomps are references for names
  and structure only, never code to copy. Never read or draw on `~/Projects/wbsvn`.
- **Record lessons:** when a new matching trick works, record it in
  `docs/fork/mwcc-matching-lessons.md` and in the "mwcc facts" section below.
- Log every attempt in `tools/fork/PROGRESS.md` (date, TU, result, commit or wip path).

## ByteMatch progress
"bytematch" refers to **ByteMatch** (https://bytematch.dev), the decomp progress site.
`tools/fork/bytematch_report.py` writes an objdiff-format `build/report.json` from the
link map of a matching build. Units compiled from C/C++ count as matched, except `asm`
fallbacks inside `#ifdef NONMATCHING ... #else`; asm units count as unmatched. CI
(`.github/workflows/build.yml`) builds without a ROM and uploads the `jp_report`
artifact that ByteMatch reads. `tools/fork/upload_report.py build/report.json` sends a
local report instead (gzipped body, `Authorization: Bearer <token>`, non-default User-Agent);
it needs a token in `.bytematch-token` (gitignored). Keep the `NONMATCHING` convention, so the
report stays honest.

## Environment (macOS, already set up)
- `make` builds `build/ie3ogre.jp.nds` and runs the checksum tests. Incremental build ≈ 50 s.
- Toolchain: `tools/metroskrew` (mwccarm 4.0-1027 via wine, `-wrap:sdk dsi/1.2p1`).
- SDK headers are copied into `lib/Twl*/include` (gitignored); `tools/fork/get_sdk_headers.sh`
  reinstalls them.
- Python helpers need the venv: `.venv/bin/python` (pyelftools + capstone).
- `baseline/` (gitignored) holds the matching `*.sbin` and `main.nef.xMAP` from a clean
  build: the reference for `romdiff.py`. If it goes missing, rebuild it from a clean,
  matching tree.

## Editable assets
Binary assets in `files/` are committed uncompressed and unpacked, and meson rebuilds the original
bytes (details and how to add an asset: `docs/fork/assets.md`).
- 2D graphics: PNGs built by `tools/ie3tools/image` (+ `compression`, `archive.py`); tables: JSON.
- 3D models, effects and textures (`files/data_iz/model`, `effect3d`, `pic3d`): each PKB/PKH or
  SPD/SPL archive is a directory with a `pack.json` manifest and one NSBMD/NSBTX/NSBCA/... file or
  texture PNG per entry; pac containers are directories of numbered slots. `tools/ie3tools/pack`
  repacks them and LZ10-compresses with the game's exact encoder choices.
- Player, hissatsu and team tables (`files/data_iz/logic`, team.pkb as `team.json`) are edited with
  `python3 tools/editor/serve.py`; formats in `docs/fork/game-data.md` and `hissatsu-animation.md`.
  `make mod` builds a modded ROM without the ROM/filesystem checksum tests.
- Scripts (`files/data_iz/script/{act,eve,mch,help,mr}`) are SSD text with event/match messages inline
  (`@"...{base|ruby}"`); built by `tools/editor/actscript/build.py`, documented in `docs/fork/events.md`.
- Convert more with `tools/fork/unpack_archives.py` (verifies byte-identical repacking before it
  removes anything).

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
- `check_names.sh` verifies no address-based names or >2-line comment blocks were added
  in `src/` or `include/`.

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
6. Final check: `make`, then `romdiff.py` if anything fails, then `tools/fork/check_names.sh`
   (names and comment length). All must pass before committing.

## mwcc facts learned so far
- In scriptAttachCompanion, assigning the returned party trail to an existing local
  under `#pragma opt_scalarize off` keeps three scalar loads and stores. Initializing
  it directly from the call emits a block copy instead.
- For the regional place command, computing quotient and remainder inside each
  argument selection branch lets MWCC merge the identical arithmetic tails.
- For a script result store with `mov r0, #1` before the null check, declare
  `BOOL success = TRUE;` just before the check under `opt_propagation off`.
  Store that local through the result pointer and return TRUE separately.
- Check the destructor order before converting a screen. In TaisenResult an empty virtual
  destructor defined after close emits D1 then D0. Defining it inline reversed the order.
  Both use a compiler-generated vtable and deleting destructor.
- A two-int literal array declared inside a loop can produce two stack copies and an
  8-byte .rodata initializer. In TaisenRouteLogic.cpp, a separate external array lost
  the first copy and shifted the register allocation.
See also `docs/fork/mwcc-matching-lessons.md` for deeper MWCC matching notes.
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
- A constant-initialised local that the original keeps in a callee-saved register
  (`mov r4, #0x1000` before the first call, then `add r3, r5, r4` instead of an
  immediate add) means copy propagation was off: wrap the function in
  `#pragma opt_propagation off` / `#pragma opt_propagation reset`. Literal-folding
  tricks (inline fns, FX_Mul, static const, address-free copies) all get folded;
  taking `&var` keeps the register but adds a stack slot.
- String literals are emitted as one `.data` section each with align 1; mwld pads them
  to 4, so objcmp's `.data` size/tail mismatch on lumped strings is not real. The same
  literal used N times is emitted N times (no pooling): 3 copies of one string next to
  each other usually means `FX32_CONST(gConfig.getParam("X"))` (macro expands x 3 times).
- Removing an asm file from `asm/meson.build` makes ninja delete its `.s.o` on the next
  reconfigure. For objcmp, re-assemble it into a scratch dir with the command from
  `ninja -C build -t commands main.nef.p/asm_<other>.s.o` (swap input/output paths).
- When a TU owns an `asm/init/arm9_init_*.s` that sits at the head of a group of init
  objects listed before it in `main.lsf`, put the new `src_<Name>.cpp.o` at that init
  file's slot (init objects have no .text, so .text order is unchanged and .init/.ctor
  order is kept).
- Screen overlays (`overlayNNN.s`: a few functions, a vtable, `.init`/`.sinit`, e.g. ov102,
  ov107, ov116, ov117) are one `CommonSubScreen`/`CommonMainScreen` subclass each. Write the
  class in a header (`CSub<Mode>Screen<Scene>`, named from the scene table that maps the
  `SceneType` to the overlay; title sub screens: `ov4_020D95C4`, 16-byte rows {scene, 0, 1, overlay}) with an inline `virtual ~X() {}` and the overrides, and define
  the overrides in `src/<mode>screen/<Class>.cpp` with `#include "init/arm9_init.hpp"`.
  The first non-inline virtual is the key function, so the TU emits the vtable (with its
  8-byte header) and D0, D1 itself, in the original order: functions, D0, D1; the header's
  six static fx32 constants land just before the vtable in `.data`, and string literals
  just after it. No `asm/ovNNN_data.s` is needed; the zeros after the last string are overlay
  alignment that mwld adds. Factories that `new` the screen reference
  `_ZTV<len><Class>+8` in asm.
- A subclass of a screen that lives in another overlay (e.g. `CSubPlayScreenShoot` of
  overlay 1's `CSubPlayScreenEncount`) declares the base class with its real members and
  virtuals; the base's methods get mangled names in the asm that still holds them.
- objcmp's `bl` words differ in the addend (`feffffeb` asm vs `000000eb` C); with the same
  reloc target that is fine. The first argument is the single new object and the rest are
  originals, so when part of a TU moves to a new `*_data.s`, objcmp shows the data as
  mismatched; check `.text` with objcmp and let `make` verify the data.
- A constant built as `rsb rN, rK, #imm` from a register holding 1 (or `mov rK, #1` hoisted above a call that
  doesn't use it) means a `BOOL x = TRUE;` local under `#pragma opt_propagation off`, defined before the first call.
  An `ldm` of a global struct in an odd order: `const T *p = &gGlobal;` under the same pragma.
- A `for (i = 0; i < 1; i++)` loop the original keeps (mwcc -O4 peels it even with `opt_unroll_loops off`):
  `#pragma optimization_level 2` around the function, one counter declared at the top.
- If the `arm9_init.hpp` fx32 statics land in another order than the ROM and moving the TU's own tables doesn't
  fix it, keep tables, `.init`/`.sinit` and the fx32 block in `asm/overlayNN/ovNN_data.s` before the C object.
- Loops that enter with `b` to the bottom test although the first test is known true: `#pragma opt_rotateloops off`
  (whole file for overlay16 `CSprDialog.cpp`, single function for `CPlayLoader::update`).
- When a complete destructor already lives in earlier asm, use a strong D1 there and
  `__declspec(weak)` on the inline virtual destructor. MWLD keeps the earlier D1 and emits D0 with the vtable.
- The tree is shared with other sessions: don't `git rm` (it stages into the shared index,
  and another session's commit can pick it up). Use plain `rm` and stage by name at commit.

- In `scriptStopSe`, declaring the event cursor and packed sound ID before the zeroed counter
  assigns r6, r7 and r8 in order. Moving only the declarations into case 0 swapped those registers.

- For a read into a caller's supplied buffer, use a typed parameter and copy it to a local
  `void *dest`. Taking the parameter's address directly spills all four argument registers
  in `CLogicThink::readGameRecord`.
- For a screen split across objects, the first declared non-inline override selects the vtable and destructor TU.
  In overlay 104, declaring updateLate before init keeps the inherited slots intact and the destructors last.

- When a final boolean test emits the two conditional moves in reverse order, try
  `#pragma opt_rebuildconditionals off` around the function (see CMainPlayScreenEvent3D).

- If a read-only table lookup must use a preceding constant as its base, put both in a named
  `#pragma define_section` with `".rodata" ".rodata"` and bracket them with `#pragma section`
  begin/end. Keep writable arrays outside. See `CSubAdventureScreenTaisenRoute::unpackPictures`.

- In TaisenRouteAccess, loading the u64 link field into a local before testing
  `(1 << index) & links` matches both the signed mask and the paired loads.

- For the compressed sprite loads in overlays 47–49, pass the plane controller,
  path, async flag, offset and size into an inline helper under `opt_propagation off`.
  Reading the global inside the helper schedules the offset and size loads too late.

- For nested plane loops with swapped counter registers, declare both indices at function scope and try
  `#pragma opt_lifetimes off`. See `TaisenRouteMenuColors.cpp`.

- When a fallback for a local screen template makes mwcc pool the archive table with it,
  place the fallback static in a named `.rodata` section without the `const` qualifier.
  This preserves the original table order and the two literals in `unpackFiles`.

- For a canvas check that keeps its screen pointer across the null tests, assign the two
  tests joined by `&&` directly to a `BOOL` local and branch on that local. See CSubPlayScreenWc.

- `#pragma opt_rebuildlogicals off` keeps the initial false value and conditional true move
  for `BOOL ready = screen != NULL && tile != NULL` in CSubTitleScreenCollection::setupScreens.

- For a two-row HUD graphic, `(period * 6 << 1)` keeps the width available for ScreenCopy
  and combines the row shift with the 16-bit tile stride. See CSubPlayScreenAction::updateHud.

- For an unsigned sine sample multiplied by a signed fx32 bonus, `#pragma opt_arithtransformation off`
  keeps the signed long multiply (`smull`) after `ldrh` in `calcUnitMoveStep`.

- When a save pointer changes temporarily, declare the working pointer before the original,
  initialize it after the getter, and try disabling propagation and lifetimes. See CUnitMan::addUnit.

- For a one-based script label index, `#pragma opt_treetransformation off` preserves the
  index calculation and register allocation in CSceneScriptThread::scriptCase.

- In calcRemainingPathCost, a two-component vector for the displacement keeps the waypoint
  pair in r6/r7 and the two deltas in r8/r9 with common subexpressions disabled.

- In findBallOwnerScreenEdge, inline getters for the owner coordinates preserve separate
  pointer loads with common subexpressions and propagation disabled. Turning off loop
  rotation keeps the edge test at the start of the loop.

- In assignPassInterceptor, declaring the slot before the best distance but initializing it
  in the loop keeps the slot in r6. Store the winning unit index before its distance.

- In setUnitStun, a local think-state pointer for the final display speed reset with
  propagation disabled preserves the register order of the load and zero store.

- In sortUnitsByBallDistance, read each slot and its distance together. Declare each loop
  counter in its own for statement under optimization level 2 with propagation disabled.

- In shouldEndPeriod, keep the zero-based period index separate with propagation, common
  subexpressions and conditional rebuilding disabled. In getNextMatchPhase, comparing an
  unsigned phase to the five period ends with logical OR generates a bit mask test.

- In the four CPU action rolls, pass an enum to an inline helper after reading the player
  and team rates. MWCC folds the formation adjustment selection to the correct byte.

- In getFieldCoordinatePercent, compute the span inside each axis branch before reading
  the origin. Disable common subexpressions and propagation to keep division setup intact.

- In canSelectBallTarget, listing all nine ball zones, including unrestricted zones,
  produces the original nine-entry switch table.

- In updateFieldCamera, cache the two camera offsets before selecting the focus position.
  In setFieldScroll, test for changed coordinates before the stores with common subexpressions off.

- In findNearestUnitMatching, declare the current player before the nearest player and use a
  loop-local slot index. This preserves register allocation for the best distance and both players.

- In applyShootStunToUnits, separate the teammate and goalkeeper checks. MWCC shares the
  zero-duration assignment but keeps the two branches when loop rotation is disabled.

- For optional script act codes, branch around the whole load call. MWCC merges the call
  and retains the branch over the default code load. A shared resolver removes eight bytes.

- For match snapshots, iterate goal records with a pointer and count. Disable loop rotation
  and common subexpressions to retain the three player-record address calculations.

- When applying a field position, cache the destination and then load z before x. With common
  subexpressions and propagation off, MWCC uses a single two-register store.

## Picking work
Run `tools/fork/candidates.sh` to rank remaining asm TUs by size. Prefer small
`.text`-only TUs whose function names/classes are already known in `include/`. Skip
anything listed as wip/failed in `PROGRESS.md` unless you have a new idea for it.
