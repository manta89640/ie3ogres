# Editable assets

Assets under `files/` are stored in their natural, uncompressed form and rebuilt into the original
NitroFS bytes at build time. The "Filesystem Checksums" test verifies every rebuilt file.

## Formats

| Container | Layout | Built by |
|---|---|---|
| PKB/PKH, code-indexed (`PackNum 20080626`, type 0) | 0x30-byte header, `(code, offset, size)` sorted by code; entries 0xFF-padded to 16; header field 0x1C = largest packed entry rounded to 16 | `pack archive` |
| PKB/PKH, code + size (type 2) | same header with a fixed `entry_size` stride: entry `i` sits at `i * entry_size`, 0xFF-padded | `pack archive` |
| PKB/PKH, hashed names (no header) | `(crc32(lowercase name), offset, size, LZ header or 0)` sorted by CRC; the pkb holds entries in manifest order | `pack archive` |
| SFP pair (`.SPD` data + `.SPL` names) | SPL: 0x20 header, `(name offset, size, offset / 0x20, 0)` records, NUL-terminated names, unpadded; SPD: zeros up to 0x400, entries 0x20-aligned with zero padding | `pack archive` |
| texture pac (bitmap, palette, cells) | pac of 3: 4bpp or 8bpp texels, BGR555 palette, cell metadata (`count, s, t, format`, `x, y, w, h` per cell, optional trailer) | PNG + optional `.json`, `image -c --type BPM` |
| pac | `count`, `count` x `(offset, size)`, then total minus header size; header 0xFF-padded to 0x20; each file starts at the next 0x20 boundary, the last one is not padded | `pack` (directory source) |
| LZ10 (`0x10`) | Nintendo LZ77: 4096-byte window, matches 3..18 bytes | `CompressLZ` |

The original LZ10 encoder is a greedy forward search: at each position it takes the longest
match (capped at 18), ties go to the farthest offset, and offset 1 is never used (minimum
distance 2). The output is zero-padded to 4 bytes. `tools/ie3tools/compression.cpp` reproduces
it exactly with hash chains. Every LZ entry in model and effect3d round-trips byte for byte.

## Layout in the repo

An archive `dir/name.pkb` + `name.pkh` becomes the directory `dir/name/` with:

- `pack.json`: `"format"` (`code_offset_size`, `code_size`, `hashed_names` or `sfp_pair`),
  `"compress"` (code-indexed archives) or a trailing `_` on each name (named archives, as in the
  game's `foo.nsbmd_`), the header values the game does not derive (`entry_size`, `name_mask`,
  `name_size`, `unused_header_value`), and one entry per line: `{"code": ..., "file": ...}` or
  `{"name": ..., "file": ...}`. Hashed entries whose name could not be recovered are stored as
  `{"code": ..., "file": "<crc>.png", "compress": true}`; an SFP record with no data is
  `{"name": ""}`.
- one uncompressed file per entry, named after the game's own pattern (`pcm%06d%02d`,
  `p%cb%02d%02d%02d`, `mo%04d`, ...), with an extension from its magic: `.nsbmd`, `.nsbtx`,
  `.nsbca`, `.nsbma`, `.nsbta`, `.nsbtp`, `.ctb`, `.efct`, `.bcd`; texture pacs are `.png`.
- a pac entry is a directory `foo.pac/` of numbered slots `00.ctb`, `01.nsbca`, ...; empty slots
  are zero-length `NN.bin` files and must be kept, because the slot index is what the game reads.

A loose compressed file (`body_no.pac_`, `ball0010.nsbmd_`) is stored the same way without the
trailing `_` and built with `pack file SOURCE OUTPUT --compress`; a loose texture pac is a PNG
built by `image -c --type BPM`, then `compression -c`.

Textures are indexed PNGs whose palette is the texture's palette, entry for entry. A `.json` next
to the PNG holds the cell metadata (`GXTexSizeS/T`, `GXTexFmt`, `Cells`, optional `Trailer`) and is
only written when it differs from what the encoder infers (one cell covering the whole image, 8bpp
when the palette has more than 16 colors). Keep the palette size and format when editing.

Scripts (`files/data_iz/script/{act,eve,mch,help,mr}`, with the `evet`/`mcht` message banks) are SSD text:
see `docs/fork/events.md`.

Converted so far: `files/data_iz/model/{char,obj,pac}`, `files/data_iz/effect3d` and
`files/data_iz/pic3d` (with `pic3d/script`).

Kept as raw pac directories because no PNG reproduces them: `pic3d/script/pdn_b03.pac` (32 bytes of
texels under a 256x256 header), four `pic3d/gmap01|gmap02` entries with an empty metadata slot,
`explain/EXDN_B00`, `menu_equip/SBD_N05`, `phone/KLDN_F01` and `replaceunit/fb8951e9`. 29 hashed
entries (all 27 of `pic3d/replaceunit`, one each in `pic3d/common` and `pic3d/script/mbv_c`) keep
CRC names because no name reproduces their hash yet.

## Adding or editing an asset

- Edit a file in place: the next `make` repacks only the archives whose files changed (the
  pack tool writes a depfile).
- New entry in a code-indexed archive: add the file and a `{"code": N, "file": "..."}` line.
  New entry in a hashed archive: add the file and `{"name": "foo.nsbmd_", "file": "foo.nsbmd"}`;
  the game looks it up by `crc32` of the lowercased name.
- New pac: create `foo.pac/` with `00.xxx`, `01.xxx`, ... in slot order.
- New archive: add its directory and list it in the `archives` array of that folder's
  `meson.build`.

## Converting more archives

`tools/fork/unpack_archives.py PATH... [--png] [--names FILE] [--remove]` unpacks `.pkb` and
`.SPD` archives and loose LZ files, writes texture pacs as PNG where that is exact (`--png`),
repacks each with `build/tools/ie3tools/pack` and only deletes the original (`--remove`) when the
repacked bytes are identical. Hashed names come from built-in patterns plus `--names`. Then write
the `meson.build` and run `make`.

## Logic tables

`files/data_iz/logic/*.json` are fixed-record tables built by `tools/ie3tools/table.py` (`*.str.json`
string tables by `strtable.py`). Each JSON holds a `schema` (field name and type: `u8`..`s32`,
arrays like `u16[4]`, `sjis[N]` Shift-JIS text, or `struct[N]` with nested `fields`) and the
`entries`. The `.dat` is the records back to back, so adding or removing entries changes the file
size; whether the game accepts a new count depends on the reader (see `docs/fork/game-data.md`).

Fixed-record packs (PackNum type 3, `PACK_TYPE_C`: every record has the same size and the PKH
holds only the sorted codes) are converted the same way with `--pkh`: the JSON adds
`record_size`, `alignment` and a `code` per entry. `team.json` is built into `team.pkb` + `team.pkh`
this way.

A `.STR` table is its strings back to back, each NUL-terminated and zero-padded to `align` bytes;
tables reference a string by slot (offset / align). The `slot` values in `*.str.json` are
informational: the compiler lays the strings out in order, so a string that grows past its slots
moves every later slot and the referencing fields (`descriptionIdx`, `nameStrIdx`, ...) must be
renumbered. `tools/editor` does this on save.
