# Editor research notes (unfinished work)

Findings from the editor agents that are not in code yet. Move each part into the code or the
format docs once it is built.

## 3D models and motion (`tools/editor/nitro/`)

Player model lookup (from `src/archive.cpp`): `q` is `s` or `b` (two quality sets); `wearset` is
the `defaultWearNo` row of `wearset.json`.
- Body `p{q}b{wearset.param8:02}{bodyType:02}{bodyNo:02}`; female players in some kits use bodyNo 6
  (body type L) or 7 (S).
- Hair `p{q}h00{faceNo:04}00`, face `p{q}f00{faceNo:04}00`.
- Kit textures `ptb00{teamNo:02}{param9:02}.nsbtx` (uni00/01, pants00, socks00, no00, sch00). Body
  models carry no textures.
- Shoes `p{q}s{modelNo:02}{bodyType:02}{variant:02}` from a `shoesinfo.json` row; which row a
  player uses is still unknown.

Player motions: each pcm pac `NN` (NN = body type) holds one 22-joint NSBCA matching the body
skeleton. CTB clips `NN_at_s0` / `NN_at_b0` / `NN_at_b1`; camera clips `NN_cm`, ball `NN_bl`, same
clip numbers.

Compressed NSBCA rotations:
- 3-value: low 4 bits of the first value = pivot index; 0x10 negates the pivot, 0x20/0x40 negate the
  third/fourth entries (SDK pivot table; all ~288k samples give determinant +1).
- 5-value: the five values `>> 3` give matrix row 0 and two entries of row 1; how the sixth entry is
  packed in the low 3 bits is unsolved.

Bug: `static/animation.js` misreads the camera track info word. The low 16 bits are always 0;
bits 16..28 are the last interpolated frame.

`tools/editor/nitro/nsbca.py` (canonical) and `tools/editor/effects/nsbca.py` duplicate each other;
the effects copy fails on 8 model `mr_pac` files. Merge them into the nitro one.

## Effects (`tools/editor/effects/`)

There is no particle (SPL/`.spa`) data in the ROM: every hissatsu effect is an animated 3D model.
Every effect pac (742) has 7 slots: 00 `.efct` (always the same 32 bytes, `EFCT_20070702` + zeros),
01 nsbmd (one model + TEX0), 02 ctb clips, 03 nsbca, 04 nsbma (638 pacs), 05 nsbta (542),
06 nsbtp (9); unused slots are an empty `.bin`. Round trips: NSBTA 733/733, NSBTP 81/81,
NSBMA 763/763.

Placement and timing come from act script ops (meanings partly guessed):

| op | args | role |
|---|---|---|
| 0x3031 | slot, n[, base] | load effect |
| 0x3032 | slot | release (probably) |
| 0x3033 | slot, x, y, z fx32 | place effect |
| 0x3035 | slot, x, y, z | unknown |
| 0x3037 | slot, fx32 | unknown |
| 0x3038 | slot, clip name, end mode | play effect clip |
| 0x303B | slot, int | unknown |

`files/data_iz/spr/efct` 2D sprite effects belong to `asm/eventscreenmanager.s`, not hissatsu.

## Screen mockups (`tools/editor/static/mockup/`)

Full raw layout notes, including the hissatsu and team screens: `screen-layouts.md`.

Status screen: drawn by overlay 105; overlays 109, 94 and 95 have their own copies of the header.
Top background `pic2d/menu/msup_bg02.png`, parts from `SMStat.SPF`. Static tiles: PNG tile k
(row-major, source stride = width) = screen entry k.
- ov105 file table (this+0x84, 12-byte entries): 3 f00, 4 f03, 5 f04, 6 f01, 7 f02, 8 f11, 9 f06,
  10 f07, 11 f08, 12 f09, 13 f10, 14 f12, 15-18 z01-z04, 19/20 portrait (8x8 tiles, palette 4/5).
- Name canvas tile (9,1) palette 0 bg1. Shirt-number plate f07 (entries (no-1)*6, 3x2) at (23,4)
  palette 3. LV f08 2x2 at (22,2); level digits f10, right edge x=25 y=2. Gender f12 2x2 at (21,2)
  (+8 bytes for female).
- Element z01..z04 4x2 at (27,4), palette 8 (wind/wood) or 9 (fire/earth). Position plate: use
  ov109's (26,0), 4x2 (ov105's 4x3 at a 24-byte step does not fit the asset).
- GP/TP labels f11 3x2 at (9,6) and (20,6). Digits are 1x2 tiles (entries 2d, 2d+1) drawn leftward
  from a right edge, max 999, entry 10 = '/': GP current x=14, '/' x=15, max x=18; TP current x=25,
  '/' x=26, max x=29; y=6; files f04 / f03.
- Bonus: sign f06 1x1 at (x, y+1), digits at x+3 from f01 (+) / f02 (-).
- Stats grid not decoded (ov105 function at 0x0212633c; 22 getUnitParam calls, 999 / 999999 caps).

Hissatsu list background `SMSpCmd/SCUP_BG00.png`. Team names and emblems are pre-rendered PNGs per
team in `pic2d/team/{po_e,po_n,po_s,po_t,...}/<kind>%08d.png`, keyed by teamNo.

## 2D sprites (`files/data_iz/spr`)

`tools/fork/names/spr_char.txt` lists every hashed name in spr/char (pcb 263, pch 1665, ppb 588,
pph 2570: `pcb%08d.pac_`, `pch%08d.pac_`, `ppb%04d.PLT`, `pph%04d.PLT`). With it pcb, pch and ppb
repack byte-identical; pph needs `unpack_archives.py` to try `--names` before its model patterns
(one pph hash collides with `mr91i15m28`).

Sprite pac (all 1933 pcb/pch/efct): slot 1 is 4bpp tiles in 1D order. Slot 0:
- Header u32 `{16, cellsOffset, size, size+32}`.
- At 0x10: u32 animation count, absolute u32 offsets; animation `{u32 frameCount, u32 flags
  (0 or 0x10000000), frames {u16 cell, u16 next, u32 duration}}`.
- At cellsOffset: `{u16 count, u16 3}`, absolute u32 offsets; cell `{u16 originX (16), u16 originY
  (31), u16 width, u16 height, u16 objCount, u16 0}` + 16-byte objects `{s16 x, s16 y, u16 attr0,
  u16 attr1, u16 log2(w/8), u16 log2(h/8), u32 tile byte offset (32-aligned)}`; attr0/1 hold only
  shape and size bits.
- Sections are back to back, so slot 0 can be fully described in JSON.

ppu is a fixed-record pack (type 3) of 532 32-byte palettes (no palette uses bit 15).

## Act scripts (`tools/editor/actscript/`)

About 75 opcodes are named in `actscript/opcodes.py`; 102 used opcodes are still `op_XXXX` (camera
0x3043-0x3056, 0x306A-0x309D, 0x3100-0x310F, about 70 0x40xx queries). Interpreter:
`asm/overlay16/scenescriptthread.s`. Opcode 0x3001+k uses entry k of the table at `ov16_02118A3C`,
0x4001+k entry k of `ov16_021192C4`; 0x30F2 and up go through an extra switch in the function at
0x0210c820. A guard byte (`ov16_021179BC`) says whether a 0x4xxx query needs overlay 131 or 132.
`tools/fork/names/act_opcode_handlers.txt` maps the unnamed opcodes to their handlers.

After renaming opcodes, regenerate the text files from the original archive
(`git show 0d20db9f:files/data_iz/script/act.pkb`, and `.pkh`) with
`python3 tools/editor/actscript/build.py unpack <act.pkb> <act.pkh> files/data_iz/script/act --pack build/tools/ie3tools/pack`.
The drafted JS script editor (structured view, opcode palette, new-script dialog) was not finished.
