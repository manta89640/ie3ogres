# CModelCfg (`asm/overlay16/cmodelcfg.s`)

## Status
- **20 of 22 functions + `.data` + vtable `_ZTV9CModelCfg` + `.init` + `.ctor` match 100% byte-for-byte** in `CModelCfg.cpp`.
- `loadFromPath` and `loadFromMemory` have exact natural C++ under `#ifdef NONMATCHING` with `asm` fallback (single `moveq r0, #0 / movne r0, #1` vs `movne r0, #1 / moveq r0, #0` scheduling difference, same as `CMainPlayScreenEvent3D::isWirelessSyncActive`).
- `findClipIndex` matches 100% with `#pragma optimization_level 2`.

## Why it is in `wip/` (link blocker)
`CModelCfg::~CModelCfg()` (D1 complete destructor, `FUN_020525e8`) lives in `asm/arm9_0205244c.s` (`C3DMagicCamera.cpp`).
Because `CModelCfg.cpp` defines `CModelCfg`'s key function (`reset`), mwcc emits `_ZTV9CModelCfg`, `_ZN9CModelCfgD0Ev`, and `_ZN9CModelCfgD1Ev` (`STB_LOPROC=13` multidef) in `src_CModelCfg.cpp.o`:
- Keeping `arm_func_start _ZN9CModelCfgD1Ev` (`STB_GLOBAL`) in `asm/arm9_0205244c.s` causes `mwld` to fail with `Multiply-defined: CModelCfg::~CModelCfg()`.
- Changing it to `.weak _ZN9CModelCfgD1Ev` (`STB_WEAK`) causes `mwld` to prefer `src_CModelCfg.cpp.o`'s `STB_LOPROC` copy, placing D1 in `overlay16.sbin` (+0x40 bytes) instead of `arm9`.

**Next step:** Once `asm/arm9_0205244c.s` (`C3DMagicCamera.cpp`) is decompiled to C++, both objects emit `_ZN9CModelCfgD1Ev` with `STB_LOPROC=13`, and `mwld` will automatically keep the first copy in `arm9` and drop the overlay16 copy, making `CModelCfg.cpp` drop straight in with zero diff.
