# DS and DSi support on custom-moves

Run `make` and use **`build/ie3ogre.jp.enhanced.nds`** on either console. The original DS and DS Lite always use DS mode. On a DSi, select DSi mode in a compatible loader. In melonDS, select the console type and enable direct boot. The enhanced image is an unsigned mod for compatible loaders and emulators. A stock DSi menu requires a signed title.

For loaders that only accept DS headers, use `build/ie3ogre.jp.nds`. Both builds use the same save format and game ID. If a loader names saves after the ROM, back up the save and copy it under the new basename before launching. Transfer cartridge saves between modes, never emulator states.

## What changes in DSi mode

The same ARM9 and ARM7 programs run in both modes. A DSi-mode boot provides the faster ARM9 clock. The existing two-refresh update schedule, player data and gameplay rules stay the same. The DS heap and overlay layout stay within the original memory budget.

[The packer](../../tools/mods/dsi_enhanced.py) reads the finished DS image and writes two data sections into unused cartridge space. The ARM9i section loads match graphics at `0x02400000`. The ARM7i section loads their directory into shared main RAM at `0x02600000`. These are read-only data for the common program. The directory records offsets into the original NitroFS and into the cache. Editing assets and rebuilding regenerates both copies.

[DSiCache](../../src/DSiCache.cpp) checks the boot header and SCFG_EXT memory setting before accessing extended RAM. The runtime validates both sections with CRC32. File reads use the normal DS path if either section is missing or damaged, or if the requested range is outside a cached asset. The ordinary decompression and resource ownership paths still run on cache hits.

## Verification

Run `.venv/bin/python tools/mods/test_dsi_enhanced.py` after building to compare both images, verify their layout and check each cached file against NitroFS.

The optional `--replay ds` test uses the local ndscore wrapper from the other mod tests. For `--replay dsi` and `--replay damaged`, pass `--library PATH` to a DSi-configured build of the same wrapper with DSi BIOS and firmware and direct boot. The default replay plays the normal prologue and saves chapter 1. Add `--match` for a temporary opening-match fixture that runs six command battles. It requires the historical event archive from `a658a47eb`. The damaged case flips one cache byte in a temporary ROM and requires the DS read path.

### Emulator coverage

With the January 1 build, melonDS direct boot reported 4 MiB in DS mode and 16 MiB with the fast ARM9 clock in DSi mode. Both runs used the same enhanced image. The prologue read 54,448 bytes from the cache in DSi mode and zero in DS mode. A separate run with a damaged graphics section reached the first save with zero cache reads.

A fresh DS instance loaded the DSi save and a fresh DSi instance loaded the DS save. Both could save again. The checks covered the two cartridge copies, chapter, team, inventory and event state. No physical console, flashcart, wireless session or stock system menu was tested.

The [DSi cartridge header](https://dsibrew.org/wiki/DSi_cartridge_header) describes the dual-mode unit code and load addresses. The [BlocksDS memory map](https://blocksds.skylyrac.net/docs/internal/memory_map/) explains main RAM and memory protection on each console.
