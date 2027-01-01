# Hissatsu Animation System — Master Guide & Asset Catalog

This directory documents the complete Inazuma Eleven 3 hissatsu (special move) animation system so that agents and modders can interpret design documents into new, authentic DS animations by either **picking & remixing existing parts** or **authoring custom procedural animations**.

## Catalog Index

| File | What's Inside |
|---|---|
| [performance.md](performance.md) | Source review of player drawing, effects and script dispatch, with [emulator measurements](performance-measurements.md) and hardware checks. |
| [opcodes.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/opcodes.md) | Complete Act Script bytecode reference (flow, timelines, camera, stage, players, ball, effects, fades, sprites, sound, tactics, queries). |
| [moves.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/moves.md) | All 360+ hissatsu moves, 21 tactics, and basic actions mapped to `actCode`, cut count, duration, SE bank, and effect pacs. |
| [effects-by-tag.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/effects-by-tag.md) | **Start here when picking VFX/particles:** all 748 3D effect pacs organized by visual motif (Shared, Creatures, Fire, Lightning, Wind, Ice/Water, Earth, Cosmic, Light/Dark, Shockwaves, Trails/Speed Lines, Impacts, Auras, Slashes, Shields, Smoke/Debris). |
| [effects.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/effects.md) | Full reference table for all 748 effect pacs with meaningful names, palette colors, animation channels (`AMTP`), clips, and translated part/node names. |
| [motions.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/motions.md) | All 399 player motion acts (`pcm`) grouped by athletic archetype (sky-leap, overhead flip, spin, dash, slide, multi-player) + per-clip kinematic names. |
| [cameras-and-balls.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/cameras-and-balls.md) | All 440 camera rigs (`cmr`) and 388 ball animations (`bal_pac`) with shot/trajectory tags and per-clip descriptions. |
| [sounds-and-sprites.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/sounds-and-sprites.md) | All 394 `.SEW` sound banks, common bank-0 SE indices, and 2D cut-in/banner sprites. |
| [catalog.json](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/catalog.json) | Machine-readable JSON index of moves, tactics, effects (with tags, colors, parts), and player motion clips for programmatic search. |

---

## 1. How a Hissatsu Works

A hissatsu cutscene is orchestrated by an **Act Script** (`files/data_iz/script/act/act00<actCode>.act`, compiled to SSD bytecode in `act.pkb`). Each move in `files/data_iz/logic/command.json` points to `actCode` (and `actCodeAlt = actCode + 9` for shoot-block / shoot-chain variants).

The script sets the base code with `begin_cutscene <actCode>` (`0x304A`), loads the cutscene's assets, and plays synchronized clips cut-by-cut inside `timeline 0 { at_frame 0 { ... } }` blocks:

| Asset | Directory | Naming Pattern | Pac Slots |
|---|---|---|---|
| **Camera Rig** | `model/pac/cmr/` | `cmr<act*100>.pac` | `00.nsbmd` (`eye`, `roll`, `lookat`), `01.nsbca`, `02.ctb` |
| **3D Effects / "Particles"** | `effect3d/eff/` | `eff<act*100+n>.pac` | `00.efct` (32B header), `01.nsbmd` (+TEX0), `02.ctb`, `03.nsbca`, `04.nsbma`, `05.nsbta`, `06.nsbtp` |
| **Player Motion** | `model/char/pcm/` | `pcm<act><00\|01\|02>.pac` | `00.bin` (empty), `01.ctb`, `02.nsbca`, `03-05.bin` (empty) — 3 body types: `00`=M, `01`=L, `02`=S |
| **Ball Motion** | `model/pac/bal_pac/` | `bal<act>01.pac` | `00.bin` (empty), `01.ctb`, `02.nsbca`, `03-05.bin` (empty) |
| **Sound Bank** | `sound/sound.pkb` | `<name>.SEW` (e.g. `3D_4270`) | Loaded into bank `2` via `load_se_bank 2, "<name>"` |
| **Name Banner / Plate** | `pic2d/cmd/` | `mbv_c<id>` / `mbd_c<id>` | Cut-scene banner (white w/ 5×5 black outline) & menu plate (red w/ white outline + shadow + optional B mark) |

> **No `.spa` particles:** Every "particle", burst, aura, trail, shockwave, weather effect, and spirit creature in IE3 is a 3D effect pac (`effect3d/eff/`). Each part is a joint in the NSBMD animated by NSBCA (scale `0` hides a part), faded/tinted by NSBMA (alpha `0..31`), UV-scrolled by NSBTA, or texture-swapped by NSBTP.

---

## 2. World Coordinates, Scale & Timing

- **Axes:** Player starts at `(0, 0, 0)` facing **+Z** (toward the goal). Player's **left is +X**; **+Y is up**.
- **Player scale:** ~25 units tall, waist ~12.5 units off the ground, legs ~9 units long.
- **Exaggeration:** Game moves are huge — sky leaps reach `y = 200..1850`, shots travel `z = 400..800`, joints swing `100°–170°`.
- **Timing & Pacing:**
  - The game ticks at **60 fps** (screen frames).
  - CTB clip `speed` is animation frames per screen frame:
    - `speed = 0.25` (most vanilla moves): 1 keyed frame = **4 screen frames** (15 keyed fps).
    - `speed = 0.50` (higher fidelity, e.g. `the_crest.py`): 1 keyed frame = **2 screen frames** (30 keyed fps).
  - Typical shoot hissatsu runs **4.5–11 seconds** across **2–11 cuts** (`00`, `01`, `02`, ...), with dramatic holds/hit-stops on impact (3–6 keyed frames) and fast snaps on actions.
  - Use `move_stage 0.0, 2000.0, 0.0, 0.0` (`op_3071`) + `set_player_shadow L1, 0, 0` (`op_3083`) + `set_ball_shadow 0, 0` (`op_3081`) during sky/space cuts so the stadium pitch drops out of sight.

---

## 3. Player 22-Joint Skeleton & Euler Conventions

Rotations are Euler degrees `[x, y, z]` applied in **X, then Y, then Z** order on row vectors (`author.euler([x, y, z])`).

| Index | Joint | Role & Euler Convention (from T-pose) |
|---:|---|---|
| `0` | `root` | Whole-body world translation & Y-turn (`root_height`, `root_turn`). |
| `1` | `psb*` | Body mesh root (usually identity). |
| `2` | `waist` | Pelvis/torso base. **+X leans forward**, **-X leans back** (overhead flip: `-100°..-140°`), **Y twists hips**. |
| `3` | `chest` | Upper torso. Same axes as `waist`. |
| `4, 5, 6` | `arm1L`, `arm2L`, `arm3L` | Left shoulder/elbow/hand. **-Z lowers** `arm1L` from T-pose; **-Y swings forward**; `arm2L` **-Y bends elbow**. |
| `7, 8, 9` | `arm1R`, `arm2R`, `arm3R` | Right shoulder/elbow/hand. **+Z lowers** `arm1R` from T-pose; **+Y swings forward**; `arm2R` **+Y bends elbow**. |
| `10` | `head` | **-X looks up**, **+X looks down**, **Y turns left/right**. |
| `11, 12, 13` | `hailL`, `hairR`, `hair_buck` | Hair physics joints (note Level-5 spellings `hailL` and `hair_buck`). |
| `14, 15` | `mant1`, `mant2` | Cape/collar secondary motion. |
| `16, 17, 18` | `leg1L`, `leg2L`, `leg3L` | Left thigh/knee/foot. **-X swings thigh forward/up**; **+X on `leg2L` bends knee**. |
| `19, 20, 21` | `leg1R`, `leg2R`, `leg3R` | Right thigh/knee/foot. Same axes as left leg. |

**Multi-player moves:** All attackers share one `pcm` NSBCA in separate frame ranges: `NN_at_s0` for main player (`L1`), `NN_at_s1` or `NN_at_b0` for partner 1 (`L2`), `NN_at_s2` or `NN_at_b1` for partner 2 (`L3`). Partners are fetched via `set &L2, get_partner_unit(L1, <cmdId>, 0)` (`op_408b`).

---

## 4. Authoring a New Hissatsu (Python Workflow)

Reference recipes: [the_crest.py](file:///Users/user/Projects/ie3ogres/tools/mods/the_crest.py) (procedural custom effects + 2-player IK) and [waza_test1.py](file:///Users/user/Projects/ie3ogres/tools/mods/waza_test1.py) (borrowing existing dragon/meteor/penguin meshes).

### Key Reusable Libraries

- **`tools/mods/hissatsu_kit.py`**:
  - Easing & envelopes: `smooth`, `ease_in`, `ease_out`, `span`, `lerp`, `lerp3`, `pulse`, `shake`.
  - Poses & IK: `pose_track(keys, frames)`, `world_point(joints, chain, f)`, `place_foot(joints, side, f, target, weight, foot_frame)` (two-bone leg IK!), `pointed_foot(shin_down, facing, deg)`.
  - Cameras & orientation: `camera_nsbca(rig_nodes, cuts, camera_at, roll_degrees)`, `billboard(pos, eye, spin)`, `ribbon(origin, end, eye)`, `aim(direction)`.
  - Files & banners: `write_pac`, `add_pack_entries`, `clip_table`, `cut_glyph`, `banner_png` (`mbv_c`), `plate_png` (`mbd_c`).
  - Sound: `install_cue_bank(bank, notes, source_bank="3D_034")` to synthesize custom `.SEW` cues in `sound.pkb`.
- **`tools/editor/nitro/author.py`**:
  - `track`, `rot_track`, `euler`, `mul3`, `build_nsbca(name, frames, joints)`, `build_ctb(clips)`.
- **`tools/editor/nitro/effectmodel.py`**:
  - Build brand-new NSBMD effect meshes from scratch: `texture(name, w, h, indices, alphas, palette, fmt=FORMAT_A5I3)` + `build(name, parts, textures)`. One joint + one material per part under a root node.
- **`tools/editor/nitro/matanim.py`**:
  - Build NSBMA alpha/color fade tracks for effect materials.

### Two Ways to Pick & Compose Effects

1. **Borrow & Re-Animate Existing Meshes** (fast, high detail — e.g. dragons, penguins, meteors, fireballs, lightning, wings):
   - Browse [effects-by-tag.md](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/effects-by-tag.md) or query [catalog.json](file:///Users/user/Projects/ie3ogres/docs/fork/hissatsu/catalog.json).
   - Copy `01.nsbmd` (and `00.efct`) from the chosen `effXXXXXXXX.pac` into your new `eff<act*100+n>.pac`.
   - Write your own `03.nsbca` (moving/scaling/hiding individual named joints — scale `0` hides unused parts!), `04.nsbma` (fades), and `02.ctb` (matching your cuts).
2. **Build Procedural Effects** (custom emblems, trails, beams, shockwaves, geometric crests):
   - Use `effectmodel.build()` to generate `01.nsbmd` with custom `A5I3`/`A3I5` textures, then animate with `author.build_nsbca()` and `matanim`.

### Always-Available Shared Effects (`eff00000100`..`eff00000600`)

Drop these into any act script with `load_effect <slot>, 0, <1..6>`:
- `load_effect 0, 0, 4` (`eff00000400`): **Fullscreen Anime Speed Lines** (`set_effect_mode 0, 4`, `set_effect_pos 0, 128.0, 96.0, -150.0`, `set_effect_scale 0, 8.0`, `play_effect_clip 0, "00", 1`).
- `load_effect <slot>, 0, 6` (`eff00000600`): **Activation Cut-In Shine** (`play_effect_clip <slot>, "00"`).
- `load_effect <slot>, 0, 5` (`eff00000500`): **Kick Impact Burst** (`play_effect_clip <slot>, "0"`).
- `load_effect <slot>, 0, 1` (`eff00000100`): **Keeper / Inazuma Hit Flash**.
- `load_effect <slot>, 0, 2` (`eff00000200`): **Common Hit Spark**.
- `load_effect <slot>, 0, 3` (`eff00000300`): **Sliding Tackle Dust**.

### Build & Preview

- Preview live in the web editor: `python3 tools/editor/serve.py` -> **Animation** / **Motion** tabs.
- Build modded ROM: `make mod` (verifies SBIN code checksum; skips ROM/filesystem checksums).
