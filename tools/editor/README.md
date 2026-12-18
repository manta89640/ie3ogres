# IE3 data editor

A local web editor for players, hissatsu (special moves), teams and hissatsu animation clip tables.
It reads and writes the repo's editable files in place. The pages are plain HTML/JS and the backend
is Python's standard library.

```sh
python3 tools/editor/serve.py            # opens http://127.0.0.1:8642/
python3 tools/editor/serve.py --port 9000 --no-browser
python3 tools/editor/selftest.py         # round-trip and edit checks
```

## What it edits

**Players.** Search and filter by element, position and gender. Every field is editable:

- the names and the description, with Shift-JIS checks;
- school, appearance, position, trait and element;
- GP, TP and the 7 stats at Lv1 and Lv99 with their curves;
- AI rates;
- the 4 learned hissatsu, with level and start grade.

Files: `unitbase.json`, `unitstat.json` (re-encrypted on save), `uschool.json`, `unitno.json` and
`unitbase.str.json`.

- **Add** fills the first free row with a new unitNo (max + 1), so existing rows don't move.
- **Delete** turns the row into a free slot at the end. It clears roster and captain references, and lists every reference before it does.
- **Changing a unitNo** updates the team rosters too.

**Hissatsu.** All 512 slots: category, element, TP/GP cost, power, growth, flags, partner
conditions, use condition, act script code, name and description (`command.json`,
`command.str.json`). The page also shows which players learn the move and which other moves or
conditions name it.

- The game caps IDs at 512, so **Add** takes a free slot.
- **Delete** resets the slot and clears learn slots that point to it.

**Teams.** Header fields (formation, kit, captain, equipment, AI corrections), the 32-entry roster and
the 8 hissatsu tactics (`team.json`, built into `team.pkb`/`team.pkh`).

- In the roster you can add or remove players, and set the slot, shirt number, level offset and hissatsu AI mode.
- **Add** and **Duplicate** create a new team code. **Delete** lists the `games.json` and `TournamentTeam*.dat` references first.

**In-game mockup.** The DS pane beside the Teams form draws the pre-match formation intro (players placed by
`pintro.json` for the team's formation) and the VS card. Beside the Players form it draws the match pause menu's status screen and hissatsu
list with the game's own graphics and font, at the level chosen in the pane, and redraws on every edit. Click a
part of a screen to jump to its field. Hissatsu names come from the game's pre-rendered plates
(`pic2d/cmd/mbd_c`); moves without a plate are drawn with the font.

**Animation.** Pick a hissatsu to see the archives of its act script (`actCode`):

- the camera rig, effects, ball and player motions, shown as a timeline of their CTB clips;
- drag a clip to move it, drag an edge to resize it, or edit the name, start, end and speed exactly;
- add or delete clips; **Save clip tables** writes the `.ctb` files;
- a 3D preview runs the act script: its timelines start each player's, the ball's, the effects' and the camera's clips,
  with the script's effect slots (position, rotation, scale, screen-space effects), the hissatsu name banner sprite
  and fades, on a 4:3 screen through the game camera or a free orbit camera. The main player is one who learns the
  move (or any unitNo); partners come from the move's partner conditions, other learners, or the Partners field.
  **Edit player motion** opens that motion in the Motion tab;
- the act script that sequences the clips is editable: a structured view (op menu with search, typed argument
  fields checked against the clip names, wait flags, insert, block, move, duplicate and delete) and a text view.
  Clip statements jump to their clip on the timeline. **New script...** creates a script for a new act code.
  Scripts are the text files in `files/data_iz/script/act/`, built into `act.pkb` by meson.

**Motion.** A pose and keyframe editor for NSBCA joint animations: player motions (`pcm`, shown on any
player's model), the camera rig (`cmr`), the ball (`bal`) and hissatsu effects (`effect3d/eff`).

- The 3D view draws the player's textured body, hair, face and shoes with the kit the game picks, and the skeleton.
- Select a joint in the list or click it in the view. Set its rotation (Euler degrees) and position at the current frame,
  or Shift-drag in the view to rotate it. Edits apply to this frame, a smooth falloff around it, the rest of the
  motion, or every frame. Copy and paste poses, or reset a joint to its bind pose.
- The curves show the joint's rotation and position over time; drag a curve to reshape it.
- Keys: mark key frames, pose them, then **Interpolate between keys** regenerates the frames in between. Keys can be
  moved a frame at a time and deleted.
- Insert or delete frames to change the length.
- Effects: each part of an effect is a joint, so parts are moved, turned and timed like player joints. The
  **Effect materials** panel edits a material's fade (alpha 0-31, or draw it on the curve), colour, and texture
  scroll and scale per frame (`.nsbma` and `.nsbta` in the effect pac).
- **Save motion** rewrites only the edited joints' and materials' tracks; files you don't edit stay byte-identical.

The formats are described in `docs/fork/hissatsu-animation.md`, `docs/fork/game-data.md` and `docs/fork/nitro-3d.md`.

### Scene3D API

`static/scene3d/scene3d.js` defines `window.Scene3D`, a WebGL scene of Nitro models:

- `new Scene3D(canvas)`, `await scene.addEntity(id, [nsbmdPaths], [extraTexturePaths])`, `await scene.addPlayer(id, unitNo)`.
- `scene.setMotion(id, anim)` with an animation from `await Scene3D.loadMotion(nsbcaPath)`, then `scene.setFrame(f)` or
  `scene.setEntityFrame(id, f)`.
- `scene.jointWorld(id, joint)` returns a joint's world matrix (4x3 row-vector, translation in elements 9-11).
- `await scene.addEffect(id, pacPath)` loads an effect pac with its material, texture SRT and pattern animations.
- `scene.setGameCamera(eye, target)`, or `null` for the orbit camera; `scene.frameEntity(id)` aims the orbit camera.
- Effect hook: `scene.addObject({ draw(scene, viewProj) })` draws after the models each frame. The Animation tab's
  scene is `ANIM.scene`.

## Saving and building

- **Save** validates the whole model: ranges, enums, unique unitNo and team codes, Shift-JIS byte limits, roster rules, the 512-command cap and the row limits.
- Save rewrites only the files whose content changed, in exactly the format the converters write. Saving without edits leaves every file byte-identical, and `make` still reports `Ok: 3 / Fail: 0`.
- String tables are re-laid out on save, and every slot reference (`descriptionIdx`, `nameStrIdx`, `descStrIdx`) is renumbered.
- **Build ROM** (or `make mod`) builds `build/ie3ogre.jp.nds` without the ROM and filesystem checksum tests. It only checks that the code (SBIN) still matches. A modded ROM is expected to differ.
- Don't commit edited data JSON unless you mean to ship the mod.

## Limits

- The preview interprets the flow, timeline, clip, effect, sprite and fade ops; others (sounds, nameplates, unnamed
  `op_XXXX` such as camera settings) are skipped, and players wear their first team's home kit (keeper kit for GKs). 102 opcodes are still
  unnamed; see `docs/fork/editor-research.md`.
- The 3D preview doesn't draw the stadium and shows one player per hissatsu. Effects sit at the kick point;
  act-script placement ops (0x3033) are not applied yet.
- Motion editing bakes poses per frame (every edited joint is saved at one sample per frame), so edited files grow a little.
- References inside scripts and other binary tables (`ScoutData.dat`, `usearch.dat`, save data) are not scanned or updated. New players are not added to the `usearch.dat` search index.
- Moving player rows (deleting, or renumbering a unitNo across others) shifts per-row flags in existing save files.
