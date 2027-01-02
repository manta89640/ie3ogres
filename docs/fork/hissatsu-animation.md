# Hissatsu animation data

> **Full Documentation & Named Asset Catalogs:** See [`docs/fork/hissatsu/README.md`](hissatsu/README.md) for the complete authoring guide, [act script opcodes](hissatsu/opcodes.md), [all moves & tactics](hissatsu/moves.md), [3D effects by visual motif](hissatsu/effects-by-tag.md), [all 748 effects](hissatsu/effects.md), [player motions](hissatsu/motions.md), [cameras & balls](hissatsu/cameras-and-balls.md), [sounds & sprites](hissatsu/sounds-and-sprites.md), and the machine-readable [catalog.json](hissatsu/catalog.json).

A hissatsu cutscene is directed by an **act script** (SSD bytecode in `files/data_iz/script/act.pkb`,
LZ10-packed, code-indexed). The script loads a camera rig, effects, the ball and the players'
motions from pac archives, then plays named clips on each of them step by step. Each archive has a
**CTB clip table** that cuts named frame ranges out of its single NSBCA animation.

## IDs

- A command's act script is `command.json` `actCode` (0x1C; `actCodeAlt` 0x20 for the shoot-block /
  chain version). All 363 non-zero codes exist in act.pkb.
  - Example: グランドファイア (259) uses act 104270.
  - The code is not derived from the ID: act 102590 belongs to グレイブストーン (221).
  - The last digit is a variant: the scripts `act..act+9` (e.g. block outcomes) reuse the assets of the base code.
- Asset names are derived from the act code set by op `0x304A`:

| asset | dir | name | loaded by |
|---|---|---|---|
| camera | `model/pac/cmr` | `cmr` + act*100 (`cmr10427000`) | op 0x3047, `FUN_020529d8` |
| effect | `effect3d/eff` | `eff` + act*100 + n (`eff10427001`) | op 0x3031 (slot, n, base), `loadEffect` |
| ball | `model/pac/bal_pac` | `bal%06d%02d` act, ball no. | op 0x302D, `FUN_0203681c` |
| player motion | `model/char/pcm` | `pcm%06d%02d` act, body type 0/1/2 | op 0x3025, `GetCharacterMotionSizeAndOffset` |

- `eff00000100`..`eff00000600` are shared effects, loaded with base 1..6.
- Other prefixes belong to non-hissatsu acts: tactics are `40`, goals `12`.

## Pac contents

| kind | slots |
|---|---|
| eff | 00 `.efct`: 32 bytes, `"EFCT_20070702"` and zeros, never read. 01 nsbmd, 02 ctb, 03 nsbca, then nsbma/nsbta/nsbtp or empty |
| cmr | 00 nsbmd: camera rig, nodes `eye`, `roll`, `lookat`. 01 nsbca, 02 ctb |
| bal / pcm | 00 empty, 01 ctb, 02 nsbca, 03-05 empty |

## CTB

CTB uses the `CSceneScriptData` V3 container (`src/script/CSceneScriptData.cpp`) with the magic `"CTB\0"`.
Unlike SSD, its records have no argument-type words. All values are little-endian.

Header (0x20 bytes):

| off | field |
|---|---|
| 0x00 | `"CTB\0"` |
| 0x04 | version 0x00030001 (the game checks the high half is 3) |
| 0x08 | file size |
| 0x0C | s16 record count, s16 string count |
| 0x10 | u32 records size, u32 strings size, 8 zero bytes |

- **Record:** u16 index, s16 size (8 + 4*argc), u16 id, u8 argc, u8 wait, s32 args[argc].
- **String entry:** s16 record index, u8 arg slot, u8 entry size (align4(4 + len + 1)), text, NUL, padding.
  - In the file, a string argument holds the file offset of its text. `initFile` turns it into a pointer.
  - Some files have stale bytes in the padding; the editor keeps them.

| id | args | meaning |
|---|---|---|
| 0x3E8 | count | clip list header |
| 0x3E9 | name, start fx32, end fx32, speed fx32 | clip |
| 0x3EA | - | end of clips |
| 0x3EB / 0x3EC | 0 / - | sound group block; never read by the game |

- `CModelCfg` (overlay 16) reads `count` clips **by position** after the 0x3E8 record. Clip ids are never checked.
- Lookup is by name (`FUN_ov16_020fb110`).
- Each tick adds `vblanks * speed` to the frame, so speed is animation frames per 1/60 s. 0.25 is typical.
- At the end frame the clip holds, loops or chains, depending on the end mode passed by the script.
- An orphan string `SE_GROUP_ID` (record index = record count) appears in most files and is never bound.

## Act script ops used by hissatsu

| op | args | action |
|---|---|---|
| 0x3048 | name | camera: clear the clip queue and play `NN_cm` |
| 0x3038 | slot, name, end mode | effect clip `NN_ef` |
| 0x302E | slot, name | ball clip `NN_bl` |
| 0x3026 | unit, ?, name | player clip `NN_at_sK` (attacker) / `NN_df_sK` (defender) |

A script plays clip `00` on every object, waits with 0x6xxx ops, then plays `01`, and so on. Renaming
a clip therefore needs the act script to change too. `tools/editor` shows the act script but
does not edit it yet. SSD records carry argument-type nibbles (1 int, 2 fx32, 3 string, 4 label,
5 variable, 6 pointer), and their string slot is typeWords + argIndex.

## Camera rig animation (NSBCA)

The JNT0 block holds one animation: `"J\0AC"`, u16 frames, u16 nodes, u32 flags, the rotation table
offsets, then a u16 offset per node. Each node track starts with u16 flags:

| bit | meaning |
|---|---|
| 0 | the node is not animated |
| 1 | identity translation |
| 3-5 | constant x/y/z |
| 6 | identity rotation |
| 9 | identity scale |

- A constant axis is one fx32.
- An animated axis is `info` + a data offset. `info` packs: start frame (bits 0..15), end frame (16..27), fx16 data (29), step 1/2/4 (30..31).
- The editor's preview reads the `eye` (node 1) and `lookat` (node 3) translations.

## Two-player moves

- `op_408b(L1, command, k)` returns partner k of the move; the script creates it as `L2` (and `L3`).
- One pcm pac holds every attacker's motion in one NSBCA: `NN_at_s0` clips for L1 and `NN_at_s1` (`_s2`) clips
  for the partners, in their own frame ranges. Each player loads the pac of its own body type.

## Shoot block, descriptions and name images

- A shoot move with flag 4 (shoot block) also needs `actCodeAlt` = act+9: the same script with the name banner at
  y 135 and the `mbv_c004` sprite (the red 「ブロック!!」 tag) sliding in under it. `mbv_c000`..`004` are shared tags,
  so command slots 0..4 must not get banners of their own.
- Hissatsu descriptions are a stat line, not flavour text: element, TP, player count and the SB mark on line 1,
  the category on line 2, e.g. `[風/かぜ]　ＴＰ４０　[２人/ふたり]　ＳＢ` / `シュート[技/わざ]`.
- `mbv_c<id>` (cut-scene banner): white lettering with a 5x5 black outline. `mbd_c<id>` (list plate): red lettering
  (index 9), 5x5 white outline, grey shadow one pixel right and down, and a superscript B (index 5) on shoot-block moves.
  `tools/mods/hissatsu_kit.py` cuts glyphs from existing names and redraws both.
- `banner_png` writes the PNG and its cell JSON together. Keep that JSON when adding the PNG to the pack.
  The evolution icon attaches to the cell edge. If either margin exceeds 10 pixels, the generator trims both
  sides equally, leaving at least 4 pixels on the tighter side. The base lettering stays centred.
- `nameplate_show` shifts the horizontal anchor by `floor(2400 / cellWidth)` percentage points for a 48-pixel
  grade icon. A 160-pixel cell fits at x = 360 before entry and x = −104 after exit. For wider cells up to
  192 pixels use x = 380 and x = −124. Keep x = 128 on screen. Run `tools/mods/test_custom_move_staging.py`
  to check spacing and slide endpoints for both prefix and suffix icons.

## New effect models

`tools/editor/nitro/model.py` decodes and rebuilds NSBMD files byte for byte (all 13225 models in the game round-trip).
`tools/editor/nitro/effectmodel.py` builds new effect models the way the game's are laid out: a root joint whose
matrix goes to stack slot 0, then one joint, material and shape per part, A5I3/A3I5 textures with 8-colour ramps.
Parts are animated by the pac's NSBCA (one joint per part after the root; scale 0 hides a part) and faded by its
NSBMA (one material per part). `tools/mods/the_crest.py` is a complete example.
