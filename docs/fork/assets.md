# Editable assets

Assets under `files/` are stored in their natural, uncompressed form and rebuilt into the original
NitroFS bytes at build time. The "Filesystem Checksums" test verifies every rebuilt file.

## Formats

| Container | Layout | Built by |
|---|---|---|
| PKB/PKH, code-indexed (`PackNum 20080626`, type 0) | 0x30-byte header, `(code, offset, size)` sorted by code; entries 0xFF-padded to 16; header field 0x1C = largest packed entry rounded to 16 | `pack archive` |
| PKB/PKH, hashed names (no header) | `(crc32(lowercase name), offset, size, LZ header or 0)` sorted by CRC; pkb holds entries in case-insensitive name order | `pack archive` |
| pac | `count`, `count` x `(offset, size)`, then total minus header size; header 0xFF-padded to 0x20; each file starts at the next 0x20 boundary, the last one is not padded | `pack` (directory source) |
| LZ10 (`0x10`) | Nintendo LZ77: 4096-byte window, matches 3..18 bytes | `CompressLZ` |

The original LZ10 encoder is a greedy forward search: at each position it takes the longest
match (capped at 18), ties go to the farthest offset, and offset 1 is never used (minimum
distance 2). The output is zero-padded to 4 bytes. `tools/ie3tools/compression.cpp` reproduces
it exactly with hash chains. Every LZ entry in model and effect3d round-trips byte for byte.

## Layout in the repo

An archive `dir/name.pkb` + `name.pkh` becomes the directory `dir/name/` with:

- `pack.json`: `"format"` (`code_offset_size` or `hashed_names`), `"compress"` (code-indexed
  archives) or a trailing `_` on each name (hashed archives, as in the game's `foo.nsbmd_`), the
  map-name hash parameters `name_mask`/`name_size` when the header has them, and one entry per
  line: `{"code": ..., "file": ...}` or `{"name": ..., "file": ...}`.
- one uncompressed file per entry, named after the game's own pattern (`pcm%06d%02d`,
  `p%cb%02d%02d%02d`, `mo%04d`, ...), with an extension from its magic: `.nsbmd`, `.nsbtx`,
  `.nsbca`, `.nsbma`, `.nsbta`, `.nsbtp`, `.ctb`, `.efct`, `.bcd`.
- a pac entry is a directory `foo.pac/` of numbered slots `00.ctb`, `01.nsbca`, ...; empty slots
  are zero-length `NN.bin` files and must be kept, because the slot index is what the game reads.

A loose compressed file (`body_no.pac_`, `ball0010.nsbmd_`) is stored the same way without the
trailing `_` and built with `pack file SOURCE OUTPUT --compress`.

Converted so far: `files/data_iz/model/{char,obj,pac}` and `files/data_iz/effect3d`.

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

`tools/fork/unpack_archives.py PATH... [--remove]` unpacks `.pkb` archives and loose LZ files,
repacks each with `build/tools/ie3tools/pack` and only deletes the original (`--remove`) when the
repacked bytes are identical. Then write the `meson.build` and run `make`.
