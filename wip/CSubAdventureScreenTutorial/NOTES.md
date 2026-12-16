# CSubAdventureScreenTutorial (`overlay106/overlay106.s`, SCENE_ADVENTURE_TUTORIAL sub screen, ov0 factory)

## Status
- Every function except `loadSprite` builds green, using asm fallbacks for `uploadSprite`, `setupSpritePlane`, `updateSprites`.
- Weak order D0, updateTP, updateKeys, D1 comes out right with inline `updateKeys`/`updateTP` `{}` in the class.
- `releaseAllSprites` matches only with `#pragma optimization_level 2` (loop entered by `b` to the bottom test).
- Blocker: `loadSprite` schedules the five zero stack args before loading `g3DPlaneCtrl`; the original loads
  `g3DPlaneCtrl` first. Tried `1/0` vs `TRUE/false/NULL`, a local `C3DSprFile *`, a local plane pointer, and a local key.
  It cannot take an asm fallback: its `"/data_iz/pic3d/script/%s.pac_"` literal must stay in C to land after the vtable.
- `uploadSprite` and `setupSpritePlane` have the same kind of difference: key and `g3DPlaneCtrl` loads swapped.
- `updateSprites`: the original tests `1 <= state <= 3` as `sub; cmp #2; bhi` and puts `i` in r8. Tried if/else,
  switch, and a switch in the else branch.
