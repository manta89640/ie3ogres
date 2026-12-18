# Nitro 3D formats as the editor reads them

Code: `tools/editor/nitro/` (`nsbmd.py`, `nsbtx.py`, `nsbca.py`, `motion.py`, `api.py`) and
`tools/editor/static/scene3d/`. Every NSBMD (13221), NSBTX (926) and NSBCA in `files/data_iz` parses.

## Matrices

Everything is a DS `MtxFx43`: a 3x3 rotation/scale stored row by row, then the translation, applied to
row vectors (`p' = p * R + T`). A joint's local matrix is `S * R` with translation `T`; its world matrix is
`local * parentWorld`.

## NSBMD (BMD0 / MDL0)

- Model header: offsets of the render commands (SBC), materials, shapes and inverse bind matrices, then
  counts and `posScale` (fx32, applied to vertices only).
- Nodes: a u16 flag word (bit 0 no translation, bit 1 no rotation, bit 2 no scale, bit 3 pivot rotation
  with pivot index in bits 4-7 and sign bits 8-11), then fx32 translation, the rotation (pivot form: two
  fx16, else eight fx16 after `_00` in the header) and fx32 scale plus inverse scale.
- SBC: `NODEDESC` (0x06 and the 0x26/0x46/0x66 forms with destination and source matrix-stack slots)
  gives each joint's parent and stores its world matrix in a slot. `NODEMIX` (0x09) builds a skinning
  matrix as the weighted sum of `inverseBind[node] * world[node]`. `MTX` (0x03) restores a slot,
  `MAT`/`SHP` draw a shape with a material.
- Vertices of a slot written by `NODEDESC` are in that joint's local space; vertices of a `NODEMIX` slot
  are in model space. Inverse bind matrices are 0x54 bytes per joint (4x3 position + 3x3 direction).
- Shapes are GX display lists: `MTX_RESTORE` switches slots inside a shape; vertices come from
  `VTX_16/10/XY/XZ/YZ/DIFF` with `TEXCOORD` in 1/16 texel units.
- Materials: polygon attribute (alpha in bits 16-20, back/front visibility bits 6/7) and texture
  parameters (repeat bits 16/17, flip bits 18/19). Texture and palette names come from the material
  pair dictionaries.

Player models: body (`p?b`), hair (`p?h`) and shoes (`p?s`) carry the full 22-joint skeleton; the face
(`p?f`) has one joint and rides on the body's `head` joint. Body textures come from the kit file
`ptb00{wearset.teamNo:02}{wearset.param9:02}.nsbtx` (`src/archive.cpp`).

## TEX0

Texture dictionary entries: the texture image parameter word (data offset >> 3, width 8 << n at bits
20-22, height at 23-25, format at 26-28, colour 0 transparent at bit 29). Palette entries: offset >> 3.
Formats: 1 A3I5, 2 4-colour, 3 16-colour, 4 256-colour, 5 4x4 compressed (texel blocks plus a palette
index table at half the offset), 6 A5I3, 7 direct colour. The repo's NSBTX files use 1, 2, 3, 4, 6 and 7.

## NSBCA (BCA0 / JNT0)

Per joint, a tag selects identity, bind-pose ("base") or animated translation, rotation and scale, and
constant or per-frame data per component. Tracks have a step of 1, 2 or 4 frames up to `lastInterp`
and one sample per frame after it; frames between samples are interpolated.

Rotations are indices into two tables:
- 3 values (flag 0x8000 in the index): `{info, a, b}`; `info` bits 0-3 are the pivot index, bit 4
  negates the pivot's 1, bits 5/6 negate the third/fourth entry (the same pivot matrix as NSBMD nodes).
- 5 values: each u16 `>> 3` (signed) gives `_00 _01 _02 _10 _11` in fx16. The low 3 bits of the five
  values, concatenated with the first value's bits highest, form 15 bits of `_12` scaled by 32768;
  the lowest of those bits is also `_12`'s sign bit 15. Row 2 is the cross product of rows 0 and 1.
  All 3.6 million rotations in the repo decode to orthonormal matrices this way.

The camera rig (`cmr` pacs) is a model with joints `eye`, `roll` and `lookat`; the camera looks from
`eye`'s world position to `lookat`'s.

## Effects

An effect pac (`effect3d/eff`) is one model whose joints are the effect's parts, with an NSBCA for them and
material animations by material name: NSBMA (diffuse, ambient, specular, emission as BGR555, alpha 0-31),
NSBTA (texture scale, rotation as sin/cos, translation per frame) and NSBTP (texture/palette keys).
Tracks are constant or per-frame with a step (info >> 14 for NSBMA, flags >> 6 for NSBTA) up to a
last frame. The viewer applies alpha (0 hides the polygon), diffuse plus emission as a tint, and
`uv * scale`, rotated, minus translation; the order of the texture matrix terms is a best guess.

## Editing

`motion.apply_edits` rewrites only the joints it is given, as step-1 tracks (constant components
stay constant), and the rest of the file through the lossless `nsbca` writer. Rotations are written
in pivot form when the matrix has one, else in the 5-value form. A new length rewrites every joint.
