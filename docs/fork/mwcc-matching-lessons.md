# MWCC matching lessons (condensed from pokebw2 and tomocolle)

A practical reference for matching ie3ogres' C++ (mwccarm 4.0-1027, `-wrap:sdk dsi/1.2p1`, ARM, `-O4,p -ipa file
-inline on,noauto -enum int -char signed -str noreuse -RTTI off -Cpp_exceptions off`, linked by mwld through an
LSF/LCF). It is organized by what a diff shows, then by lever. Every lesson is tagged with where it was proven:

| Tag | Project | Compiler | Language / mode | Closeness to ie3ogres |
| --- | --- | --- | --- | --- |
| [P] | pokebw2 (`docs/matching.md`, `.claude/skills/match-function/levers.md`) | `dsi/1.1p1` = mwccarm **4.0 build 1024** (`mwcc_40_1024` on decomp.me) | C, mostly Thumb, `-O4,p -ipa file -inline on,noauto` | Same compiler generation and flags; pokebw2 found `dsi/1.1p1` to `dsi/1.3p1` give identical code on every game function tried, so its codegen rules should carry over. Thumb-only details (`movs`, `lsls`/`asrs` pairs) translate to ARM `mov`/`lsl`/`asr`. |
| [T] | tomocolle (`docs/decompiling.md`, `docs/binary.md`) | `2.0/sp2p3` = mwccarm **3.0 build 138** | **C++**, ARM, the same flag set plus `-ipa file` | Older compiler, but the only C++ evidence: vtables, C1/C2, D0/D1/D2, `.sinit`, weak inline emission. |
| [P-lib] | pokebw2 library code | `2.0/sp2p2`, `1.2/base` | C | Only for version-specific notes. |
| [S] | sm64ds catalogue quoted by pokebw2 | another mwccarm | - | Untested hypotheses. |

A rule from [T] is a hypothesis here until it moves 4.0-1027's output. Check it on a scratch file with
`tools/fork/mwcc.sh` first.

---

## 0. Triage first, then fix in this order

Classify the difference before touching code ([P] match-function skill):

| Class | Looks like | Work on |
| --- | --- | --- |
| Structural | sizes differ by more than a few instructions; branches, loops, blocks differ | loop form, switch vs `if` chain, early returns, merged tails, inline helpers |
| Extra or missing instruction | ±1 to 3 instructions: a narrowing shift, a reload, a `mov`, a recomputed address | types (`u8`/`u16`/`int`, signedness, enum), `const`, a value in a local or not |
| Scheduling | same instructions in another order | `const` pointees, statement order, where locals are initialized, inline helpers |
| Registers | same instructions, registers swapped | where a variable is first defined, declaration order, split or merged variables |
| Stack | same code, other `sp` offsets or frame size | declaration order, block scope, by-value temporaries |
| Bytes match, link or ROM fails | relocations, wrong callee, wrong C1/C2/D0/D1 variant, data in the wrong section | symbols, vtables, weak functions (section 10) |

Fix structural first, then extra instructions, scheduling, registers and stack last: registers and stack slots move
with every structural change. Before blaming registers, check every literal argument, mask and field offset against
the asm. In pokebw2, 11 of 18 "register" leftovers of one file were a swapped argument pair, a wrong mask width, a
struct 4 bytes too small, a `?:` that was two calls or a missing `case 0: break;` [P].

objdiff-style comparison masks relocations, so a call to the wrong function or wrong ctor/dtor variant scores 100%.
Check relocation targets too: `objcmp.py`'s `~` lines here, `check_relocs.py` in [T].

---

## 1. Registers swapped (same instructions)

How the allocator decides ([T], read out of the 2.0 compiler's allocator and confirmed against the decompiled
GameCube MWCC `Coloring.c`; [P] measured the same on 4.0):

- Chaitin colouring over virtual registers numbered in creation order. Nodes removed in the first simplify pass are
  coloured in reverse, so **the value defined last gets the lowest free register first**. Each takes the lowest free
  scratch register, then callee-saved from r4 up.
  `a = g(); b = g(); c = g(); h(); use(a,b,c);` gives c=r4, b=r5, a=r6.
- So to move a value to a lower register, define it later, or define the value that holds that register earlier.
  Declaration order, use count and range length matter much less than people think (measured in C on test files
  [T]); in pokebw2's larger functions declaration order and use counts did move things [P]. Try both.
- An indexed load creates its index register before the index's operands, so in `table[k][1]` the product `k * 20`
  gets a lower number than `k` [T].
- A local survives coalescing (keeps its own virtual register) only if it has another use [T].

Levers, roughly in order of how often they paid off:

- **Sweep the declaration order by script**, not by hand: move one declaration line to every position, keep the
  best, repeat. Took NFL mesh functions from 18 differing instructions to 0 in four rounds; a brute-force over
  permutations of `int x, endY, endX, dy, dx, px, y;` took `KeyboardCore_MoveCursor` from 153 differing lines to 0
  [T]. Keep arrays and address-taken structs where they are, since they decide stack slots.
- **Variables, not values, get colours.** A second loop with its own counter (`for (int i...)` per loop) colours
  differently from reusing the first loop's counter. One counter reused across two loops keeps a callee-saved
  register in a loop that calls nothing [T][P].
- **Write the value at each use vs keep it in a local**: `(u16)(i * 2)` in both calls rather than
  `int seq = i * 2;`; `mScene->x` at each use rather than a local copy of the pointer; `aid - 1` at each of three
  uses rather than `int index = aid - 1;` [T][P]. Usually it is the reverse of what you first wrote.
- **A pointer local vs indexing in place.** A pointer to an element (`T *e = &arr[i];`) costs a callee-saved
  register; indexing each time does not. Either direction can be the fix [P][T].
- **Split a variable that two exclusive paths share**, or merge two that should be one. A register per group of
  assignments that reach the same uses [P].
- **`MATH_CLAMP` / `MATH_MIN` / `MATH_MAX`** (a conditional expression yielding a fresh temporary) colours
  differently from an if/else on the variable: try the SDK macros before permuting declarations [T].
- **Signedness and width**: two offsets stepped alike swap registers between `u32` and `int`; an `int` index vs
  `u32` index changes strength reduction and the hoisted zeros' registers [P][T].
- **A cast in an initializer**: `NFLWork *work = (NFLWork *)sNFLWork;` took r4 where the plain initializer left it
  last [T].
- **Chained stores** `a = b = TRUE;` share one register; separate statements may not [P]. But see "block scheduled
  twice" in section 3: chained assignment can also be the cause of a mismatch [T].
- **A ternary vs default-then-override**: `x = k != 0 ? TRUE : FALSE;` allocates differently from
  `x = FALSE; if (k) x = TRUE;` [P].
- **Move code into a `static inline` helper** (or out of one), especially when a sibling function's shape is
  already known: the helper's parameters are fresh variables [P][T].
- **`const` on a pointer parameter of an inline or callee** changes which loads are reused and therefore which
  values live in callee-saved registers [P].
- When instructions are right but registers rotate in a clamp or a loop of inlined ctors and nothing moves it,
  record it and move on (tomocolle's `AlbumScene` ctor stayed at 97.9%) [T].

---

## 2. An extra or missing instruction (`mov`, narrowing, reload, recomputed address)

- **Narrowings** (`lsl #16; lsr #16`, `lsl #24; asr #24`) come from a `u8`/`u16`/`s16` local, parameter or return
  type. A caller narrows arguments for narrow parameters, so an argument passed without them is for a wider one
  [P]. A `u16` field set from an `int` needs the cast written: `mId = (u16)mChosenId` [T].
- **An extra `mov` into a fresh register**: a product or shift assigned to its own variable goes to a new register
  with its operand copied (`mov r2, r1; mul r2, r0`), while a product used in place multiplies into the operand's
  register [P]. Same for `x <<= n` (in place) vs an inline returning `x << n` (new register) [P].
- **A `mov` of a value into an argument register before a call and never used**: the prototype is missing a
  parameter. A caller that leaves an argument register untouched across a call is passing it [P][T]. Read the
  callee's prologue for `mov rN, r3`.
- **A tail call (`ldr ip, =f; bx ip`) where ours saves lr and `bl`s**: the call has four register arguments, or the
  result was kept in a local (`result = f(); return result;` kept a tail call out of the shared epilogue) [P][T].
- **A reload after a store** that ours does not have: dsi/1.1 reused the stored register where later 4.0 builds
  reload, so on 4.0-1027 that reload is the compiler, not `volatile` [P]. A field written then reused:
  `mPrev = mHeld; mTrig = (mPrev ^ held) & held;` forwards the store; using `mHeld` twice loads it again [T].
- **`const` table reads**: reads at a constant index are folded into immediates; reads inside a loop (even an
  unrolled one) and reads through a pointer to the entry are not. `sTable[K].f` vs `const T *e = &sTable[K]; e->f`
  differs by tens of bytes [P].
- **A local `const` aggregate** is copied from `.rodata` with `ldm`/`stm`; a file `static const` of the same value
  is folded into immediates [T].
- **Two literals for one object** in a function: the object is a `static` of the file (one literal for the access,
  one for the address passed on); an `extern` shares one literal [P].
- **Address offsets folded into the literal** (`ldr r0, =table+0x2`): mwcc folds `&table[1]` and `table + 1`, but
  not after a pointer cast (`(const u16 *)wide + 1`) or through an inline accessor returning `&arr[i]` [T].
  `&this->mMember` is rematerialised at each use; `(u8 *)this + 0x2A49C` is kept in a register [T].
- **A null check that the original has and ours does not** (`adds; addne`) is a pointer conversion to a base class.
  Converting a reference instead (`Base &b = *d; return &b;`) has no test [T].
- **Booleans materialised again and again** (`moveq #1; movne #0; cmp #0`) are nested inline functions returning
  `BOOL`, each `&&` inside one [T]. `return (BOOL)(a >= b);` vs `if (a >= b) return TRUE; return FALSE;` changes
  whether the 0/1 is materialised [P].
- **Masks**: `x &= ~FLAG` gives `bic`; `x &= mask` on a narrow field narrows the mask, `x = x & mask` does not [P].
- **Division**: read the shift after the magic multiply (`smull` by 0x2AAAAAAB then `asr #2` is `/ 24`, not `/ 6`)
  [T]. Division and modulo call `_s32_div_f` / `_u32_div_f` by signedness; `u8`/`u16` promote to signed `int` [P].

---

## 3. Instructions in another order (scheduling)

The scheduler ([T], read from the 2.0 binary, replayed cycle-exactly on >99% of blocks of several files):

- Unit is the basic block; **a call does not end a block**, it is a barrier. A function without branches is one
  block, and every call in it affects scheduling of every statement after it.
- Ready instructions are taken in **source evaluation order**, overridden by, in order: critical path, "frees more
  successors", longer latency path, then (pre-RA only) rank: copies < stores/compares/branches < ALU and calls <
  loads < constants and addresses.
- **Pressure mode**: once a running register-pressure counter reaches 14, the rules flip and ties go to source
  order. Each call's argument set-up adds to the counter, so a long block with many calls flips mode part way
  through. That is why a schedule changes with unrelated code earlier in the function.
- Memory dependences come from alias analysis: two accesses through the same base at disjoint offsets are
  independent; through different base expressions (even two different globals) they may alias and keep order.
  **Writing a field through another pointer, or the global instead of a local pointer, adds ordering edges.**
- Latencies (ARM9 model): `ldr` 2, `ldrb/ldrh/ldrsb/ldrsh` 3, `mul`/`mla` 6, long multiplies 7, branches/calls 3.

Levers:

- **A load moves above stores only when the pointee is `const`.** A load scheduled early in the original points to a
  `const` parameter or a `const T *` in an inline [P]. mwcc silently accepts passing `const void *` to `T *`, so
  hunt dropped `const`s with clang `-fsyntax-only` [P].
- **Statement order is the first thing to try** for independent stores and loads; in initialization code the
  original's store order is usually the source order. Brute-force all orders of 3 to 4 independent statements if
  needed [P][T].
- **Initializations are scheduled where they are written**: `int i = 0;` declared after a call vs `for (i = 0; ...)`
  [P]. `int next; BOOL go; go = FALSE; next = 0x44;` orders differently from initialized declarations [T].
- **Arithmetic in its own statement before the call** vs inside the argument list: `hour -= tens * 10; f(hour);`
  rather than `f(hour - tens * 10)` [T].
- **Operand order**: an addition generates its left operand first unless the right contains a call. `f(b) == f(a)`
  calls in that order but compares the other way; assign both to locals to fix the `cmp` order. `value += step`
  gives `add r5, r0, r5` where `get() + step` does not [T]. The operand order of `*` decides which is loaded first
  [P].
- **Inlined calls bind their arguments last to first, and a member call binds `this` last** [T]. So moving a pointer
  from `this` to the last parameter of a static inline changes when it is read.
- **A block scheduled twice**: a chained assignment (`mHAlign = mVAlign = 1;`) creates a copy that coalescing
  removes, which makes the block get rescheduled after register allocation. Writing two statements matched four
  scene `Init`s at once [T]. When the first-pass order is right but the output is not, look for a deletable copy.
- **A nested call in another call's arguments** is made after the outer call's other arguments; if the original
  makes it first, its result was a local [P].
- A store before an argument load in a function full of calls: compare the pressure counter, not the source
  [T]. That one has no fix yet.

---

## 4. Stack slots or frame size

- Stack locals are laid out by declaration order, **the first declared at the highest address** [T][P]. Locals of
  different sizes do not follow declaration order alone; by-value temporaries and inline locals sit below the
  caller's own locals [T].
- **Block-scoped locals sit below (in [T]) / above (in [P]) the function-scope ones**. Moving a declaration into or
  out of a block is a strong slot lever either way.
- **Dead copies of a by-value struct** (vectors, points) are the natural source of extra slots: `SetPos(FxVec(x, y))`
  leaves two dead copies on the caller's stack; a by-value setter that copies its parameter into a local gives
  three [T]. An inline that takes the struct by value gives fresh slots per call [T][P]. Pass `const T &` to remove
  them, or by value to add them.
- **A struct local whose address does not survive the optimizer is split into one variable per member** and its
  members land in the lowest slots. An initializer, a real call with `&s`, or a pointer live across blocks keeps it
  whole [P].
- Spilled variables get slots in the order they are first assigned (small functions); in big switches declarations
  count too [P].
- A struct local keeps its slot even when it only passes through, so a frame bigger than the locals explain holds one
  [P].
- `ATTRIBUTE_ALIGN(32)` on a large static changes how functions address it [T].

---

## 5. Loops

- **`while (cond)` is rotated**: a copy of the test before the loop, the test at the bottom. A loop that tests once
  at its top is `for (;;)` / `while (TRUE)` with a `break` [P].
- **A loop entered with a `b` to its bottom test** (not rotated) at `-O4`: the function was compiled at a lower
  optimization level. In pokebw2 `#pragma optimization_level 1` reproduced the whole shape; in tomocolle
  `#pragma optimization_level 2` around the function (then `#pragma optimization_level reset`) matched several
  functions that no `volatile`, counter type or loop form could [P][T]. At `-O2,p` no loop is rotated [P].
- **A one-iteration `for (i = 0; i < 1; i++)` kept as a loop** (`b` to the test, `blt` back): `-O4` peels it even
  with `opt_unroll_loops off`; `#pragma optimization_level 2` plus one counter declared at the top and reused by both
  loops matched (a `for (int i...)` per loop rotated the registers) [ie3ogres ov66].
- **Strength reduction**: mwcc does not turn indexed loops into stepped pointers unless it can; when the original
  recomputes `mla i, #10` per use but ours steps a pointer, index with `u32` (`arr[(u32)i]`) or through a static
  inline taking `u32` [T]. A row pointer recomputed per pass: index as a 2D array `((u16 (*)[32])p)[y][x]` [T].
- **A loop that runs once is unrolled** when counter and bound have the same signedness;
  `int i < NELEMS(x)` (unsigned bound) keeps the loop [P]. A loop of one is often an array of one in C++
  (`MessageWindow mWindow[1];`) [T].
- **Bounds**: `i <= N - 1` computes the bound once and tests `ble`; `i < N` tests `blt`. `!=` gives `beq` before
  and `bne` after [P]. A bound written in the `for` condition allocates differently from one in a local [P].
- **Enum-typed counters**: mwcc does not propagate constants into enum-typed variables, so a constant-bound loop that
  still tests before the first pass has an enum counter [P].
- **Invariants**: a value an inner loop computes from the outer counter alone is hoisted into the inner preheader; a
  load hoisted one level only was written in the middle loop's body [P]. A sum written into one local before the
  loop schedules differently from two locals added inside it [T].
- **Predicated search loops**: `while (x < t[i] && ++i < 7) {}` gives the original's `addlt; cmplt; blt` where
  `while (x < t[i]) { if (++i >= 7) break; }` does not [T].
- A count reloaded at the bottom of every pass but not before the first: the only form found was a `volatile`
  read in the bottom test, accepted in [T] as a last resort with a comment.

---

## 6. Switches and branch layout

- **Cases are laid out in source order**, compares stay sorted by value. A switch whose `default:` code comes first
  had `default:` written first [P].
- **Jump table vs compare tree depends on every case value, including empty cases.** A sparse switch needs its
  empty case to keep the jump table: cases 0, 1, 3 compile to compares; add `case 2: break;` for the four-entry
  table [T][P]. MWCC 2.0 emits a table only when every value of the range has a label [P-lib].
- Tree builder ([P], 4.0): ranges built left to right while density (cases/span) > 0.4; a range of four or more is a
  jump table; the tree is balanced with pivot at `(n - 1) / 2`.
- **The density test runs in x87 floating point.** Under wibo 1.2.0 (64-bit precision) a range of density exactly
  0.4 failed where the real compiler (53-bit, Win32 default) passed. ie3ogres runs mwccarm under **wine**, which
  should start at the Win32 default; if a "gap of 4" switch refuses to match, suspect the host before the source
  [P].
- A jump table that takes `-1` in (`add r0, #1; cmp`) switches on a signed value; a `u32` switch tests `-1` apart
  [P].
- A case that ends in the same code as another is merged into it (its end moves); listing empty cases keeps a table
  where identical bodies would merge [P].
- `if/else if` chain vs `switch`: all the tests first (`cmp; beq` each) is a switch; a test before each body (`cmp;
  bne`) is an `if` chain. `cmp #0; beq A; cmp #1; beq B` over a step counter is a two-case switch [P][T].
- **A switch gives branches where if/else gives conditional moves** for small value-assigning cases [T].
- **Blocks are laid out in source order.** `bne` over a `b` to the end at the top: the body is in an `if`, not after
  an early return [P]. Two branches each ending with the same store and return: a `return;` in the first branch
  keeps them apart, a shared tail merges them [T].
- Identical statements in different branches are merged (cross-jumping), so a jump into the middle of another block
  means the same code was written there [P].
- A `default:` that holds a lone `b end` block (the IR chained jumps through it): `#pragma opt_dead_assignments off`
  with a dead assignment in the default reproduced it [T].
- A redundant `else if (x >= N)` after `if (x < N)` makes a conditional return (`poplt`) by reusing the first
  compare [T].
- **Bitmask-shift membership test** (`sub r3, r1, #min; cmp r3, #span; mov r0, #0; bxhi lr; ldr r1, =mask; mov r2, #1; tst r1, r2, lsl r3; movne r0, r2; bx lr`): mwcc generates this exact sequence from a direct boolean `||` return (`return (x == a || x == b || ...);`), NOT from a `switch` or `if (...) return TRUE; return FALSE;` [ie3ogres ov126/ov132].

---

## 7. Literal pool and address formation

- Literal pool entries follow the order of first use in the scheduled code. Two pool entries for one address: one is
  an object's end (`&keys[N]` = object + size) or the object is a file `static` (see section 2) [T][P].
- A global's address loaded at entry into a callee-saved register and used across cases: a local pointer at the top
  (`Camera *camera = &gCamera;`). A plain local pointer to a global may be propagated away;
  `T *const p = &gGlobal;` keeps it, `T *p = &gGlobal;` is propagated [T].
- Under `-ipa file`, a file's own statics of one section are reached from a shared anchor
  (`ldr r0, =base; ldr r1, [r0, #0xc]`), another file's global by its own address. That tells file boundaries
  [P][P-lib]. A static's base reloaded from the pool at each use means every callee-saved register was taken [P].
- `#pragma opt_propagation off` around a function keeps constants and addresses in callee-saved registers across
  calls [T].
- Literal pools dumped mid-function go after an unconditional branch [P].
- **`rsb rN, rK, #imm` for a constant that is not an immediate** (`rsb r1, r6, #0x480` for `0x47F`, with `r6 = 1`):
  mwcc derives the constant from a register that already holds a nearby constant, but only when that register's
  value is defined before the call's arguments. With `#pragma opt_propagation off`, a local initialised first
  (`BOOL loadCharacters = TRUE;` at the top, passed as the argument) does it and also gives the original colours
  (0 in r5, 1 in r6). Without the pragma the local is folded and a literal load is emitted [ie3ogres ov30].
- **A constant materialised before a call that does not use it** (`mov r6, #1` before `bl setEventCameraMode(0)`):
  a `BOOL` local defined just before the call under `opt_propagation off`; the CSE'd literal constants take their
  registers by first use instead [ie3ogres ov30].
- **`ldm` load order of a global struct** (`ldr r3, [r1, #0xc]; ldmia r1, {r0, r2, r5}`): a
  `const T *p = &gGlobal;` local plus `opt_propagation off`; reading the global directly gave other loads [ie3ogres ov30].
- Constants: `(position.y + i * 20) << FX32_SHIFT` recomputed per pass vs `y += 20` strength-reduced [T].

---

## 8. Struct copies and by-value objects

- **A struct assignment loads every field before storing any** (`ldr; ldr; str; str`), and copies with
  `ldm`/`stm` when large enough. Separate `ldr`/`str` pairs per field are separate assignments; loads of z, y, x
  first and then three stores is NitroSDK's `VEC_Set` [P].
- A class's implicit assignment copies a base class field by field and a member struct as one block. A copy that
  moves a prefix as a block then a few fields is a class holding the record as a member [T].
- `mEye = GetEye();` copies from the call's return slot field by field; `VecFx32 eye = GetEye(); mEye = eye;` adds a
  copy and a larger frame [T].
- A struct argument split between r2/r3 and the stack is always copied through a temporary below `sp` first
  (`sub r3, sp, #8; ldm; stm`). If the original loads it straight into r2/r3, the callee takes a smaller struct
  plus a word [T].
- Byte-by-byte `ldrb`/`strb` copies of a literal are `memcpy(p, "inf", 4)`; `strcpy` stays a call [T].
- Bit fields are allocated from the low bit [T].
- Pitfall: a zero-length padding array in a class made mwcc silently drop a member array's `__cxa_vec_cleanup` from
  the implicit destructor [T].

---

## 9. Inline decisions (`-inline on,noauto`)

- Only functions marked `inline` (or defined in the class body) are inlined; nothing is auto-inlined. An inline
  constructor defined in the class **is always inlined into its caller**, however large. If the original calls a
  constructor out of line, define it out of line in the `.cpp` [T].
- An inline that the original calls out of line from one place (a static initializer) but inlines elsewhere:
  `__attribute__((never_inline))` on the inline definition. The out-of-line copy is then emitted after the file's
  implicit destructors, where a non-inline definition would come before them as C1 and C2 [T].
- **An inline's argument is substituted at its uses when it has no side effects** (constants, addresses, reads of a
  local whose address is never taken); other arguments are bound to temporaries, last argument first [T]. So
  passing a local vs an expression into an inline changes evaluation order.
- Static inline helpers are a natural lever, not a hack: the original code used many [P][T]. Typical signs of one:
  a value spilled at the inline's entry, an argument loaded among the arguments of a call the inline makes, a field
  read before a call that could change it, a load hoisted in one branch only [P].
- **Inline accessors stop offset folding**: `GetText(1)->mName` is base + element size + field (three `add`s) where
  `mTexts[1].mName` folds into one offset [T]. Keep an accessor wherever the original's offsets are not folded.
- mwcc does not devirtualise calls through a direct member object: `mObj.Virt()` still goes through the table [T].
- Look for an SDK inline the code was copied from: `NFLi_CopyToTexBank` matched as soon as it was written like
  NitroSDK's `GX_LoadTexEx`, line for line [T]. SDK inlines take enums, which changes when arguments are loaded and
  shifted [P].

---

## 10. C++: function order, weak functions, vtables, ctors, dtors, static init

This is the area where [T]'s findings matter most. ie3ogres' own AGENTS.md already notes: functions are emitted in
source order, one section per function; a vtable is emitted GLOBAL in the TU defining the class's first non-inline
virtual; inline D0/D1/D2 are weak (binding 13, `STB_LOPROC`) after the strong functions; mwld keeps the first copy
in object order and dead-strips unreferenced weak ones.

### Function emission order

- Strong functions come out in source order [ie3ogres]. The C++ file holds its functions in address order.
  (pokebw2's SPL library, built with `1.2/base`, emits a file's functions in **reverse** source order [P-lib]: a
  version-dependent behaviour, so do not assume order is universal.)
- **Inline functions** (in-class members, implicit or inline ctors/dtors, template instances) are emitted by every
  TU that needs an out-of-line copy, **after the file's last strong function**, with binding 13 [T].
- But [T] also measured inline/implicit ctors and dtors coming out **right after the function that needed them**:
  in tomocolle's scene factory each out-of-line scene constructor is followed by the implicit ctors and dtors of the
  member classes it passes to `__cxa_vec_ctor`, and several model classes have their **D1 right after the scene
  constructor, but their D0 and vtable at the end of the file**. Out-of-line template instances (a clamp template
  for `s16` and `u8`) follow the last function of the file that uses them [T]. So "weak functions all at the end" is
  not the whole rule: when something is first needed seems to matter.
- **The linker keeps the copy from the first object in link order**, and drops the rest, so the ROM's copy of a
  weak function sits at the end of (or inside) the earliest TU that emitted it, not in the class's own TU [T]. The
  ROM can therefore have a class's D1 in one TU and its D0 in another: tomocolle's `TestDrawMiiAnimModel` has D1 at
  `0x0203E2E4` (right after a constructor in `SceneManager.cpp`) and D0 at `0x0204AD88` (the same file's end, with
  the table), and overlay classes whose D1 is the main program's copy while the overlay keeps only D0 [T].
- How mwld orders several multidef (binding 13) sections of one object is **an open question in [T] too**: four
  weak vtables linked as InventoryItem, ClothesItem, Item, ItemModel where the ROM has Item, ClothesItem,
  InventoryItem, ItemModel, and the object had a third order.

### Destructors (D0 deleting, D1 complete, D2 base)

- **A virtual destructor written in the class (inline)** comes out as **D0 then D1**, the derived class's pair
  before its base's, with the base body inlined into D1 and **no D2**, after the file's last function [T].
  That is what an inline destructor looks like in the ROM.
- **A non-inline destructor** (`X::~X() {}` in the `.cpp`) is emitted once, global, at its place among the file's
  functions, as **D1, D0, D2** (ie3ogres saw D1, D2, D0), and a derived class's destructor then calls the base's
  D2 instead of inlining it. So making an inline destructor non-inline to stop TUs emitting it changes every derived
  destructor: not the original's source [T].
- An implicit destructor that destroys a member array of a class with a destructor calls `__cxa_vec_cleanup`;
  an implicit destructor of a class holding an array member is itself emitted after the file's last function [T].
- Deleting destructors (D0) found at the end of a file are a good file-boundary marker [T].

### Constructors (C1 complete, C2 base)

- Two byte-identical constructors in a row are **C2 then C1** [T].
- Members, array elements, locals, `new` and static objects always call **C1**. A C2 call where the layout has a
  member means a class derived from that one with an implicit constructor (whose inlined ctor calls the base's
  C2). A C2 call at offset 0 of a part with fields before it is a second base [T].
- An array of a class **with** a destructor is constructed by `__cxa_vec_ctor`; without one, by an inline loop. An
  array of one compiles as a single object (several builds) unless it is a member array [T].
- Members addressed from the end pointer of the previous loop (`add r0, r5, #0x174` with r5 the loop's end) form a
  sub-object of their own; as plain members they would be addressed from `this` [T]. **An implicit constructor is a
  probe of the member nesting**: introduce a wrapper class over a range of members and see if the inlined loops
  recolour [T].
- A class whose constructor stores only another class's tables holds that class as a member rather than deriving:
  deriving makes the compiler emit its own table and destructors [T].
- With RTTI off, MW writes 0 for a secondary vtable's offset-to-top [T].

### Vtables

- **Key function rule**: a class's vtable goes to the TU with its first non-inline virtual. A class without one
  (all virtuals inline, or nothing virtual of its own, e.g. only a virtual base) gets its vtable **emitted weak in
  every TU that constructs it**, and the ROM keeps the first in link order [T][ie3ogres].
- A stand-in class that derives from a polymorphic class, where the real one holds it as a member, makes the TU emit
  a weak vtable the original does not have, which shifts the size-sorted data layout of the whole file [T].
- Weak vtables, VTTs and construction tables are emitted in **reverse order of the classes' declarations** [T]
  (declare `ObjTextCanvas` before `BgTextCanvas` to get `BgTextCanvas`'s table first).
- Objects point at a vtable +8 (after offset-to-top and the null type), or +0xC for virtual-base triples; a reloc to
  `table + 8` is normal, a symbol placed at that address names the wrong thing [T].

### Static initializers

- A TU's dynamic initialization is `__sinit_<file>.cpp` in `.init`, with a pointer in `.ctor`; both local [T]. In
  ie3ogres, `asm/init/arm9_init_*.s` are these per-TU initializers; remove the TU's init file when decompiling it.
- An array of objects with a destructor is constructed through `__cxa_vec_ctor`; a single global object is registered
  with `__register_global_object` (destructor + object + a chain record) [T].
- A global of an empty class with an empty inline constructor gives an initializer that is a lone `bx lr` [T].
- **The static initializer is compiled with the pragma settings in effect at the end of the file**: a
  `#pragma opt_foldconstants off` as the file's last line made one match, while at the definition it did nothing [T].
- A `const` aggregate whose initializer reads another constant is filled at run time by the initializer and stays in
  `.data` as zeros; a non-`const` one goes to `.bss` [T].
- A function-local static with a dynamic initializer gets a guard variable in `.bss`, and goes on the data list where
  its declaration is parsed [T].

### `-ipa file` effects

- Without `-ipa file`, every object carried the static counter of an SDK inline in its own `.bss`; the game's C++
  needs `-ipa file` [T]. C code (speech engine) matched only without it, so check per library [T].
- With `-ipa file`, a TU's `.data`, `.rodata` and `.bss` objects are pooled into one section each, reached from one
  base, and **unreferenced statics are dropped**; with `-ipa function` each object has its own literal and is kept,
  laid out in reverse declaration order [P].
- With `-ipa file` the functions are compiled at the end of the file, which is why local `const` scalars come after
  all statics and the vtable in the data list [T].

### Data layout (applies to every TU with statics)

- One list of the TU's data objects (`.rodata`, `.data`, `.bss` alike), created where declared (C++: every static
  where declared; an `int` scalar where first referenced), then the vtable of the class whose key function is in the
  file, then local `const` objects. The list is **heap-sorted by size** (plain max-heap, ascending). The permutation
  depends only on the sequence of sizes, so same-size objects can be reassigned by one compile: read where each
  declaration landed, give each slot the declaration the ROM has there [T][P].
- Four-byte-aligned objects are pooled; `u8`/`s8`/`char` arrays are never pooled. Build 138 keeps objects of 64
  bytes or more out of the pool [T]; [P] saw the same 64-byte rule on 4.0.
- String literals in function bodies follow the list in `.data`, in order of use [T]; `-str noreuse` keeps equal
  literals apart.
- An object nothing references in the ROM was referenced by a function the link stripped: keep it with an uncalled
  stand-in function (which the link drops again) [T].
- Adding one referenced object reorders the whole sort: re-solve same-size permutations after any change [T].
- The six `init/arm9_init.hpp` fx32 statics are declared in a shared header, so their slots can only move through
  the other objects' sizes and positions. When no placement of the TU's own tables gives the ROM order (ov30: tables
  before or after the include, 48+32 or 16+32+32 bytes), keep the tables, `.init`, `.sinit` and the 0x18-byte fx32
  block in `asm/overlayNN/ovNN_data.s`, linked before the C object, and leave the include out [ie3ogres ov30].
- Judge data layout only with the build's own compile: the same compiler under another host (wibo vs wine) gave
  another order of same-size objects [T].

### Link-level checks before calling a TU done

- `readelf -s` the object for binding-13 functions. For each that the ROM keeps elsewhere (an earlier TU), the
  delinked or asm copy must also be weak, or the link fails with "multiply-defined", or keeps the wrong copy [T].
  ie3ogres' `objcmp.py --with-weak` shows those sections.
- Name C1/C2 and D0/D1/D2 correctly in the asm that references them: one copy survives in the ROM, and the call shows
  which variant it is [T].
- A file's `.text`, `.data`, `.rodata` and `.bss` are each one contiguous range, and TUs come in the same order in
  every section [P]. Use the order of data to test proposed TU boundaries.

---

## 11. Pragmas that help (and how to use them)

Evidence first, fix second: a pragma that is the only way to match is evidence of how the original was compiled,
but [T] committed several when they were the only form that matched and a whole family of functions agreed.

| Pragma | Effect seen | Where |
| --- | --- | --- |
| `#pragma optimization_level 2` (then `#pragma optimization_level reset`) | loops neither rotated nor strength-reduced, inside an `-O4` file | [T] several overlays; [P] level 1 reproduced a whole function |
| `#pragma opt_rebuildconditionals off` | keeps `moveq #0` before `movne #1` for the final readiness check after an early return | CMainPlayScreenEvent3D::isWirelessSyncActive |
| `#pragma opt_common_subs off` (reset after; `optimization_level reset` does not reset it) | reloads a list link or a clamp's limits after calls instead of hoisting them | [T] `NFL_MakeFace`, `SetParameter` (72% to 99.3% with level 2) |
| `#pragma opt_propagation off` | keeps constants and addresses in callee-saved registers across calls | [T] |
| `#pragma opt_dead_assignments off` | keeps a dead local/assignment through the IR (local `zero` kept, a `default:` block with a lone `b`, stores into a never-read local array without `volatile`); also binds inline forwarder args last-to-first | [T] |
| `#pragma opt_strength_reduction off` | gives per-use `mla`, but disables reduction the original did elsewhere | [T][S] |
| `#pragma opt_foldconstants off` at the end of the file | changes the static initializer only | [T] |
| `#pragma push` / `#pragma pop` | wrap a group of `opt_*` settings for one function | [T] |
| `__attribute__((never_inline))` on an inline definition | out-of-line copy where the original calls it, still emitted after implicit dtors | [T] |

- **`-w off` hides unknown pragmas**: a misspelt pragma is ignored without a word. Test on a scratch file with
  `-w all`; `strings mwccarm.exe | grep ^opt_` lists the names the build knows [T].
- **A family needs one setting**: tomocolle's seven NFL expression functions, first matched with three different
  pragma sets, all still matched under the union. Try the union before contorting one member [T].
- Diagnostic only: an empty `if (a && b && c) {}` (three or more operands) splits a basic block where it stands and
  emits nothing; slide it through statements to find where the original had a block boundary (e.g. a compiled-out
  debug print). Document, don't commit [P].

---

## 12. Open question from ie3ogres: CommonSubScreen's D0 at the start, D1 at the end

Problem (`wip/CommonScreen/NOTES.md`): the ROM has `CommonSubScreen` D0 at `0x0202B210`, the first function of
`asm/commonsubscreen.s`, and D1 (`bx lr`) at `0x0202B2AC`, its last. Our compile emits all methods strong in source
order and then D0, D1 weak at the end. Out-of-line destructors at top or bottom give D1, D2, D0 together.

### Evidence from the asm here (read for this doc, not yet tested)

1. **Every function of the three ranges is in descending vtable-slot order.** The `CommonSubScreen` vtable
   (`asm/gamemodes_0.s`, `unk_0208F904`) is, by slot: 0x00 D1, 0x04 D0, 0x08 `updateKeys`, 0x0C `updateTP`, 0x10
   pure, 0x14 `vFUN_14`, 0x18-0x20 pure, 0x24..0x38 `startWirelessSync`..`writeWirelessData`, 0x3C..0x5C `fadeReset` ..
   `isBrightAdjusted`, 0x60 `transfer`, 0x64 `signal`, 0x68 `state`. The ROM order is:
   - CommonScreen: `state` (0x68), `signal` (0x64), `transfer` (0x60), `writeWirelessData` (0x38) .. `startWirelessSync` (0x24),
     `vFUN_14`: strictly descending.
   - CommonSubScreen: **D0 (0x04)**, `isBrightAdjusted` (0x5C) .. `updateKeys` (0x08) descending, **D1 (0x00)**.
   - CommonMainScreen: `isBrightAdjusted` .. `fadeReset` (0x5C..0x3C) descending, and no destructors at all.

   So the only function out of the "reverse declaration order" pattern is D0. Whatever explains that pattern (the
   original `.cpp` written in reverse declaration order, or the compiler emitting in reverse) probably explains the
   destructors as well. The fact that it is the same in three TUs makes a compiler mechanism more likely than three
   source files written backwards.
2. **The vtable is probably not CommonSubScreen.cpp's.** `unk_0208F904` sits in `.data` between `unk_0208F898`
   (used by `gamemodes_1.s`) and `unk_0208F978` / `unk_0208FA10` (used by `gamemain.s`). Its only code reference
   is in `gamemodes_1.s` (`_0202A34C: .word unk_0208F904+0x8`), an inlined `CommonSubScreen` constructor that stores
   the table and then overwrites it with an overlay 0 derived table. Link order is `gamemodes.cpp`,
   `gamemodes_1.s`, `gamemain.s`, `commonscreen.s`, `commonsubscreen.s`, `commonmainscreen.s`. If TUs keep the same
   order in every section [P], the kept vtable belongs to a TU **before** gamemain, i.e. a weak copy emitted by the
   constructing TU. That fits a class with **no key function in CommonSubScreen.cpp**, which under MW's rule means
   its virtuals there are inline, or the key-function rule differs in 4.0. (Caveat: the asm splitter's data
   attribution is not authoritative.)
3. Prior evidence that a class's D0 and D1 can be separated [T]: D1 comes right after the first function that needs
   it, while D0 (needed only by the vtable) comes with the vtable at the end of the TU, and the linker keeps the
   first copy in link order. tomocolle's `TestDrawMiiAnimModel` (D1 `0x0203E2E4`, D0 `0x0204AD88`) and the overlay
   classes whose D1 is main's copy but D0 is the overlay's.

### Hypotheses, cheapest test first

- **H1, deferred-inline emission order.** If the virtuals were defined inline in the class body, the TU that emits
  the vtable emits every referenced inline as weak, and the order may be the reverse of the vtable walk. That
  matches everything except D0. Test: a scratch TU with a copy of the class hierarchy, all virtuals inline, and one
  function that constructs a `CommonSubScreen` (or one non-inline key function). Compile with `mwcc.sh`, then list
  weak sections in order with `readelf -S`/`objdump -h`. Then vary where the destructor is declared (first or last
  in the class) and where the class's first use is. If the weak order is reversed slot order, the original source
  had these methods inline. Also check whether such weak copies could still end up kept at 0x0202B1C8+, i.e. whether
  a TU between gamemain and audioplayer is what really emits them.
- **H2, D0 is the previous TU's weak copy** (the NOTES hypothesis). CommonScreen.cpp, linked first, would emit
  `CommonSubScreen` D0 at its end only if it emits the CommonSubScreen vtable (constructing one, or having its key
  function), and then it should also emit D1 unless D1 was already emitted (or inlined) elsewhere. Test: compile a
  scratch CommonScreen.cpp that includes the header and references the derived class (e.g. a function that
  `new`s or constructs a `CommonSubScreen`) and see which weak destructors it emits. Then link-order test: move D0
  to the end of CommonScreen.cpp's object by renaming in asm and check the ROM.
- **H3, first-need placement.** By [T]'s "D1 after the function that needs it", D0 would land first if its first
  requester is before every strong function: e.g. the vtable is generated at the class definition or at the first
  function of the TU in 4.0, while D1 is requested later or by something at the end. Test: in a scratch TU, put a
  function at the top that forces the vtable (an inline ctor call, `new CommonSubScreen`) and one at the bottom that
  calls D1 directly (`p->CommonSubScreen::~CommonSubScreen()`, or a local/member `CommonSubScreen`), and watch where
  D0 and D1 go.
- **H4, different compiler.** pokebw2's `1.2/base` emits in reverse source order [P-lib]. If 4.0-1027 under
  `-ipa file` never reverses, but the original shows reverse order in three TUs, try these TUs with other mwccarm
  builds (pokesxf's metroskrew has 2.0 builds 72-87, 3.0 builds 114-139, 4.0 builds 1018-1051 under wibo [T]).
  Judge only with the real build, because wibo vs wine changed jump-table splits and data order in [T] and [P].

Whatever the outcome, record the rule here and in `AGENTS.md`'s "mwcc facts" after confirming it on a second class.

---

## 13. Workflow practices that paid off

- **Stop rules** [P]: stop and document when three scored batches in a row did not improve the best score; when only
  a register swap or slot rotation is left and a declaration-order sweep did not move it; after about 20 minutes on
  one function or 45 on one file's leftovers; or when the only matching spelling is unnatural. The next pass often
  brings a new lever.
- **Scored batches** [P]: write 3 to 10 respellings at once, one idea per variant, and score them by differing
  aligned lines. Keep the best natural one. [T] scripted declaration-order and statement-order sweeps the same way.
- **Natural C/C++ only** [P][T]: reject inline asm, `volatile` without a hardware reason, unused or uninitialized
  variables, address-taken temporaries for no reason, `do {} while (0)`, casts the types don't call for, splitting
  one expression into pointless temporaries, code moved into the wrong branch, a type that clips a value. `goto` for
  one shared exit and static inline helpers are fine. Pragmas count as evidence; commit one only when it is the only
  match and a family agrees.
- **The permuter is a hint generator, never source** [P]: run it in the background, time-boxed (check at 10-15 min,
  stop after ~30 without a new best), and translate its winning change into what a programmer would write. **Always
  cap its memory**: an uncapped `-j8` run took 32 GB plus swap and the OOM killer took down the whole terminal,
  agent included, twice. On Linux pokebw2 forces `systemd-run --user --scope -p MemoryMax=6G -p MemorySwapMax=0
  ... permuter.py -j2`; on macOS use `-j1`/`-j2` and watch memory. Redirect its output to a file and read only the
  tail: progress lines are full of backspaces. Stop it by its unit or PID, never `pkill -f` (it matches its own
  shell).
- **Document every non-match** [P]: keep the closest natural code in place (here: `wip/<Name>/` plus `NOTES.md`, and
  `TODO.md`), with both sizes, how many bytes differ, what the original does differently in asm terms, and **what
  was tried**, so the next attempt does not repeat it. "The permuter matched it only by storing X before Y" is
  useful.
- **Record a lesson only after it holds on a second function** [P]; otherwise write it as what one function needed.
  When a recorded rule turns out wrong, correct it, don't add a contradicting bullet. Put lessons in the repo docs,
  not only in memory files: pokebw2 lost most of its graphics work's lessons that way.
- **Compare against your own previous compile, not only the original**, when refactoring shared headers: compile
  before, change one thing, `objcmp` every function and `objdump -s` the data [T]. Adding inline members to a
  widely included header renumbers anonymous `@` literals and can reorder data of every complete TU that includes
  it [T].
- **The compiler and flags are a hypothesis** until a function that depends on them matches; when a function will
  not match, consider them (or another build) before contorting the source [T][P].
- **Check the host**: the same compiler under wibo and wine differed on jump-table splitting and same-size data
  order [T][P]. Use the build's own compile as the judge.
- **Delegate one source file per agent** (scripts edit files in place) and brief it with the triage class and what
  was tried [P].
- **Loops entered with `b` to the bottom test** even when the first test is known true (`mov r4, #0; b cond`):
  `#pragma opt_rotateloops off` reproduces it without `optimization_level 2` (CPlayLoader::update, and file-wide in
  overlay16 `CSprDialog.cpp`, where every loop has this shape) [ie3].
- **Varargs instruction builders**: when every store of the new record is addressed from the previous one
  (`strh r0, [r1, #0x8a]`, return `add r0, r1, #0x88`), index the previous record as an array (`raw[1].field`)
  instead of keeping a `next` pointer (CPlayLoader::appendInstruction) [ie3].
- For a split virtual destructor, a strong D1 in earlier assembly and `__declspec(weak)` on the inline
  destructor let MWLD retain the original D1 and select the compiler's D0. A weak assembly D1 left
  an extra 44 bytes in CPlayLoader. The default inline binding conflicted with a strong assembly D1.

### Script sound commands

In `scriptStopSe`, the cursor, packed sound ID and count live in r6, r7 and r8.
Declare them in that order before the switch and assign the first two in case 0.
Declaring both inside the case instead changed 11 instructions without changing the size.
In `scriptSetBgm`, passing the channel just stored in the event to `setPendingBgm`
avoids a second stack load of the original argument.

### Caller-provided record buffers

For `CLogicThink::readGameRecord`, taking the address of the output parameter for `readDirect`
spilled r0–r3. Using a typed `SGameRecord *out` and a local `void *dest = out` matched the
single stack slot. The allocator address used to load `fileIO` remains live in r3 as the third
explicit argument to `readDirect`.

### Splitting a screen around an assembly update

Overlay 104 places its deleting and complete destructors after the final panel predicates. Declaring
`updateLate` first among the non-inline overrides makes its translation unit own the vtable and
destructors. The inherited slots retain their base-class order. This lets the linker place an
assembly update between the C++ initialization and closing methods without a manual vtable.

## Local arrays in the route condition loop

In `CLogicThink::meetsRouteCondition`, `int limits[] = { 35, 50 }` inside the
player loop emits the original eight bytes in .rodata. MWCC hoists the reads
and one pair of stores outside the loop, then stores the two limits again
after the level query for the indexed lookup. Initializing the local array
from two elements of an external array produced only one stack copy and
changed the loop counter register. The literal initializer matches all 476 bytes.

## Taisen Result virtual destructor order

Overlay 48 needs D1 before D0. An empty out-of-line virtual destructor at
the end of the screen source produces D1, D0, then an unused D2 that the
linker drops. Defining it inline inside or outside the class emitted D0
before D1. Moving the constructor to another object did not change that
order. The vtable and both destructor bodies came from MWCC in both builds.

The graphics API also illustrates why caller disassembly matters. An 8-bit
graphic index and an int both compiled to identical code in C3DPlaneCtrl,
but only the int reproduced the unmasked digit register and full-width
button graphic loads in the results screen.

### Keeping adjacent read-only tables together

In `CSubAdventureScreenTaisenRoute::unpackPictures`, the first filename comes
from the picture table 36 bytes after the route text layout. MWCC split the
two constants into separate sections when the last in-file reference to the
layout disappeared. `#pragma define_section route_constants ".rodata" ".rodata"`
and `#pragma section route_constants begin` / `end` group the two constants,
restoring the load at offset 0x24. Keep the writable filename strings outside
that block so that they stay in `.data`.

### Taisen Route map link masks

In the two map access tests, MWCC emits the low and high loads together
when the u64 field is assigned to a local before the bit test. Testing
the field directly cost an extra instruction. The original sign extends
a signed 32-bit mask here. The result screen uses a different 64-bit
shift when it unlocks links.

### Loading compressed route sprites

The map, rule and result screens all prepare the archive size and offset
before writing the outgoing stack arguments. With propagation off, the inline
`LoadRouteSheet` helper matches when it receives the plane controller as
its first argument. Reading the global in the helper instead moves the load
of the controller after the stores and changes register allocation.

### Nested plane loops

In `TaisenRouteMenuColors.cpp`, declaring both loop indices at function scope and disabling
`opt_lifetimes` kept the plane index in r7 across the foreground and background loops.
With loop-scoped indices the object had the right length but swapped the counter registers.

### Keeping archive entries separate from screen templates

In CSubTitleScreenCollection, the layer array in the setupScreens fallback
stands in for a local initializer. A file-scope `static const` makes mwcc
pool it with the archive entries. The first load in unpackFiles then uses
a nonzero offset from the pool base. A separate section pragma alone still
allows this pooling.

Use `#pragma define_section screen_templates ".rodata" ".rodata"` and enclose
the fallback's `static` array in `#pragma section screen_templates begin` and
`#pragma section screen_templates end`. Omit `const` on this template so the
compiler emits a separate section. The template stays in read-only data.
Check the order of both sections and the two literal loads before linking.

### Canvas checks that retain the screen pointer

In CSubPlayScreenWc::drawMessage and setupScreens, the first screen load
survives both null checks. Assigning the conjunction of the screen and tile
tests to a local `BOOL` gives the initial zero, conditional one and final
comparison. Calling the inline validity helper here made mwcc load the
screen pointer again before passing it to the graphics routine.

### Canvas checks that reload the screen pointer

In CSubTitleScreenCollection::setupScreens, level 2 preserves the one-canvas
loop. Disabling common subexpressions and propagation reproduces the pointer
reload and the initial tile offset. The remaining difference is the order
of the boolean moves. With `#pragma opt_rebuildlogicals off`, mwcc initializes
a local `BOOL` to zero before testing the two pointers and conditionally
sets it to one. Keep the screen pointer in a local inside the final branch
so its load precedes the stack arguments to addStatic.

### Two-row HUD tiles

CSubPlayScreenAction::updateHud selects a six-column, two-row tile map.
Using `period * 12` made mwcc load 12 and 6 separately. The expression
`(period * 6 << 1)` reuses the width argument and combines the row shift
with the size of a tile in the address calculation.

### Signed fixed-point products with an unsigned factor

In `CUtilGame::calcUnitMoveStep`, `fx32 scale = (u16)FX_SinIdx(angle)` loads the
sample with `ldrh`. By default MWCC lowers `FX_Mul(moveStepBonus, scale)` to
`umull` with sign correction. With `#pragma opt_arithtransformation off` around
the function it emits the original `smull` and rounding sequence.

### Temporary save records

In `CUnitMan::addUnit`, declare the working save pointer before the original save
pointer and assign it after `getSaveData()`. With propagation and lifetimes off,
the compiler keeps both pointers in their original registers through the final
copy. Passing the full team index to `UnitSaveSetTeamIdx` avoids an extra mask.

### One-based script labels

In `CSceneScriptThread::scriptCase`, keep the lookup as `labels[arguments[0].i - 1]`
and disable `opt_treetransformation` for the function. This matches both the lookup
and the scan of case values without rearranging the label array.

### Script result stores

In `CSceneScriptAdventureProgress.cpp`, several commands write success to an optional
output pointer and return TRUE independently. If the target loads 1 before the null
check and MWCC emits a conditional move after it, declare `BOOL success = TRUE;`
immediately before the check and assign `*result = success;` inside it. Wrap just
that handler in `#pragma opt_propagation off` and reset the pragma afterwards.
This matched `scriptPrepareMapWarp` and `scriptWaitEventMovement` among others.

### Party trail copies and place ranges

In `scriptAttachCompanion`, direct initialization of the three-word party trail
from the return value emits an LDM/STM copy. Declare the local first, then assign
the return value with `#pragma opt_scalarize off` around the handler. This retains
the individual loads and stores and the angle reload after positioning the actor.

In `scriptAdvanceRegionalPlaces`, selecting a single place and then dividing it
by 21 lost two branches. Keep the three cases for assigning a place, clearing a
range and clearing a single place. Compute the region and index within each case
in that order. MWCC shares the division and remainder code in the output.

### Waypoint vectors

In `calcRemainingPathCost`, an `SVec2Fx32` displacement keeps the waypoint and
difference pairs in their expected registers with common subexpressions disabled.
Two independent scalars reverse the register pairs. In `getUnitMoveTargetPos`,
take the address of the selected waypoint once before copying its two coordinates.

### Screen-edge intersections

In `findBallOwnerScreenEdge`, inline getters for the owner coordinates keep two
loads of the owner's field pointer while the other unit uses a cached pointer.
Direct expressions share a load even with common subexpressions and propagation
disabled. With loop rotation disabled, use a strict comparison with the exclusive
edge limit to avoid a second comparison before the switch.

### Interception candidates

In `assignPassInterceptor`, declare the slot before the best distance and initialize
it at the loop. With propagation and loop rotation disabled, this puts the slot
in r6 and the best distance in r7. Saving the unit index before the distance
also lets MWCC overlap the index load with the distance update.

### Stun timer updates

In `setUnitStun`, the duration compares unsigned against the state lock and
signed against the freeze timer. A `u16` duration and a signed freeze timer
give both conditions. A local think-state pointer for the final speed reset
with propagation disabled keeps the load in r1 and zero in r0.

### Sorting unit slots

In `sortUnitsByBallDistance`, read the first slot and its distance, then the
second slot and its distance. Separate counters scoped to each loop keep the
distance array in r3 under optimization level 2 with propagation disabled.
Reusing the counter from the initialization loop changes register allocation.

### Period boundaries

A separate zero-based index in `shouldEndPeriod` keeps the clock in r4 and
the index in r5 with common subexpressions, propagation and conditional
rebuilding disabled. In `getNextMatchPhase`, a chain of equality tests on
an unsigned phase emits the 0x1249 bit test for the five period ends.
For `isMatchEnding`, store the logical result in a BOOL and test it against
zero with logical rebuilding disabled to preserve the final normalization.

### CPU formation adjustments

The four CPU action rolls share an inline helper after the player and team
rates have been loaded. A constant action enum folds to a single signed field
load. Declaring the loop limit before the slot preserves r7 for the limit.
The separate labels at offsets 1 through 4 are fields of the formation slots.

### Field coordinate conversions

In `getFieldCoordinatePercent`, computing the span in each branch before the
origin keeps the divisor in r2 with common subexpressions and propagation
disabled. In `scriptToFieldPos`, assigning the converted coordinates back to
the parameters in the centered case preserves both inputs in saved registers.
In the inverse conversion compute both offsets before writing either result.

### Ball target selection

In `canSelectBallTarget`, list the unrestricted zones as explicit cases
with a shared break. Omitting them makes MWCC replace the original full
jump table with a smaller dispatch for the three restricted zones.

### Field camera updates

Cache both lead offsets before choosing the ball or a fixed target in
`updateFieldCamera`. With common subexpressions disabled this lets MWCC
schedule both fixed-point conversions together. In `setFieldScroll`, put
the stores in the changed-coordinate branch to retain the early return.

### Nearest player search

In `findNearestUnitMatching`, declare the best distance first, followed by
the current player and the nearest player. Declare the slot index in the
loop. Moving the current player into the loop changes the registers used
for the best distance and both player pointers.

### Shot stun branches

In `applyShootStunToUnits`, keep the teammate test and the goalkeeper test
in separate branches. With loop rotation disabled, MWCC merges the two
calls that clear the timer while retaining the original branch order.

### Optional script act codes

For player and ball motion and the magic camera, call the loader once in
each branch. MWCC merges the calls but retains the jump over the default
act code load. An inline resolver or ternary produces a conditional load
and shortens each function by eight bytes.

### Match snapshot loops

Advance the goal pointer alongside the loop counter. Disabling loop rotation
and common subexpressions preserves the three separate multiplies for the
six-byte away-player records. Cache the saved roster before the restore loop.

### Field position stores

In `updateUnitMovementMotion`, cache the field presence and load z before x
from the output position. Disabling common subexpressions and propagation
produces the original `stmia` for the pair.

### File-scope globals and `arm9_init.hpp`

Defining any file-scope variable in `.data` or `.bss` (including `static`
arrays or a vtable) switches `arm9_init.hpp`'s `.init` routine from its
`0x50`-byte `stmib` layout to the `0x54`-byte layout. Keeping fallback string
tables in a companion `*_data.s` file (referenced via `extern`) preserves the
`0x50`-byte `.init` in the C++ TU.

### Non-const `char *` aliasing in MWCC

When MWCC hoists a `ldrsb` from a `const char *` parameter above an earlier
pointer store (`slot->motionPacRes = NULL`), changing the parameter to
non-const `char *` prevents hoisting across the store and matches the original
register allocation (`C3DGameMap::loadMotionFromDir`).
