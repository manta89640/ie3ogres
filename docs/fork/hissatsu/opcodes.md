# Act Script Opcode Reference

Complete reference for the SSD bytecode opcodes used by hissatsu, tactics, and match cutscenes (`files/data_iz/script/act/*.act`), decoded from `asm/overlay16/scenescriptthread.s`, `asm/overlay132/*.s`, and `asm/scenedirection.s`.

> **Wait flag (`&`):** In `.act` text files, a trailing `&` means **non-blocking** (do not wait for the op to finish before executing the next statement in the same `at_frame` block). Omitting `&` blocks until the clip, fade, move, or load finishes.

## 1. Control Flow & Timelines

| Hex | Mnemonic | Args | Behavior |
|---|---|---|---|
| `3001` | `function` | `index:int, number:int, param:int...` | Function header: `4097` (`0x1001`) is the act entry point; `0x2000+n` is a subroutine. |
| `6001`/`6002` | `block_begin`/`end` | `{ ... }` | Block delimiters. |
| `6008` | `if` | `cond:cond` | Runs next block if `cond != 0`. |
| `6009` | `while` | `cond:cond` | Loops while `cond != 0`. |
| `600A` | `for` | `var:ptr, init:int, limit:int, step:int` | Inclusive `for` loop. |
| `600B`/`600D`/`6011` | `switch`/`case`/`default` | `value:int` | Switch statement (fall-through until `break`). |
| `600C` | `else` | `depth:int` | Else branch. |
| `600E`/`600F`/`6010` | `break`/`continue`/`return` | `depth` / `value` | Loop/switch/function control. |
| `6012` | `guard` | `value:int...` | Overload guard right after `function`. |
| `6013` | `timeline` | `start:frames` | **Cut/scene container:** starts a local clock at `start` and runs all `at_frame` children in parallel; blocks until every child finishes. |
| `6014` | `at_frame` | `frame:frames` | Runs its block once the enclosing `timeline` clock reaches `frame` (1/60 s screen ticks). |
| `3002` | `wait` | `frames:frames, keys:int?` | Waits `frames` ticks (1/60 s); key mask ends early; negative waits for key. |
| `3003` | `call_external` | `type:int, code:code, function:int, arg:any...` | Loads another script and calls a function. |
| `30F0`/`30F1` | `setup_begin`/`setup_end` | *(none)* | Brackets HUD/banner setup (sets/clears `thread+0x290`). |

## 2. Expressions (`0x70xx`)

`7001 set(&var, val)`, `7002 not`, `7003 eq`, `7004 ne`, `7005 lt`, `7006 le`, `7007 gt`, `7008 ge`, `7009 add`, `700A sub`, `700B mul`, `700C div`, `700D mod`, `700E or`, `700F and`, `7010 rand(min, max)`, `7011 streq(a, b)`, `7012 int_to_fx(a)` (`a << 12`), `7013 fx_to_int(a)` (`a >> 12`).

## 3. Cutscene Stage, Camera & Field Map

| Hex | Name | Args | Behavior |
|---|---|---|---|
| `304A` | `begin_cutscene` | `act:code` | Sets default asset base code `act`, loads field map (`g3DGameMap`), encounter HUD, and replay HUD. |
| `304C` | `end_cutscene` | *(none)* | Releases cutscene field map, goal object (slot 16), encounter HUD, TP gauge, and replay HUD. |
| `304B` | `set_stage_at_ball` | `scaleX:fixed?, scaleZ:fixed?, dirOverride:int?` | Positions cutscene field map at `gBall` XZ (clamped to field bounds) and orients to the actor. |
| `3056` | `set_stage_at_goal` | `side:int, goalType:int` | Positions stage at goal (`1`=user, `2`=opponent). If `goalType != 1`, hides static goal mesh and loads animated goal net into `g3DGameMapObject` slot `16`. |
| `3043` | `play_map_obj_clip` | `slot:slot, clip:str, loop:int?` | Plays CTB clip on `g3DGameMapObject` (e.g. slot `16`, `"goal00"` for goal net). |
| `3071` | `move_stage` | `dx:fixed, dy:fixed, dz:fixed, speed:fixed, relative:int?` | Shifts field map to/by `(-dx, dy, -dz)` (`speed=0` snaps). Commonly used with `dy=2000.0` to hide the pitch during sky cuts, then `0.0, 0.0, 0.0` to restore it. |
| `3074` | `set_stage_dir` | `dir:int` | Rotates field map to 8-way direction `(dir + 1) & 7` (e.g. `5` when opponent team attacks). |
| `3047` | `load_camera` | `act:code?` | Loads `cmr<act*100>.pac_` (`act` defaults to `begin_cutscene` code). |
| `3048` | `play_camera_clip` | `clip:clip_camera` | Clears camera clip queue and plays `clip` (e.g. `"00_cm"`). |
| `3073` | `rotate_camera` | `axis:int, angleDeg:fixed, mode:int, frames:fixed` | Rotates `gCameraCtrl` around `axis` (`1`=X, `2`=Y, `3`=Z) by `angleDeg` over `frames`. |

## 4. Players (`pcm`)

| Hex | Name | Args | Behavior |
|---|---|---|---|
| `301F` | `create_player` | `unit:unit, sub:int, quality:int` | Creates player model slot (`quality=1` = high-detail `ps*`, `2` = partner/secondary). |
| `3020` | `free_player` | `unit:unit, sub:int` | Releases player model slot. |
| `3021` | `set_player_pos` | `unit:unit, sub:int, x:fixed, y:fixed, z:fixed` | Places player in world space. |
| `3022` | `move_player` | `unit:unit, sub:int, x:fixed, y:fixed, z:fixed, frames:frames` | Linearly moves player over `frames` ticks. |
| `3023` | `set_player_rot_y` | `unit:unit, sub:int, angle:fixed, frames:frames?` | Rotates player Y angle (degrees), tweened over `frames`. |
| `3025` | `load_player_motion` | `unit:unit, sub:int, unused:int?, act:code?` | Loads `pcm<act><bodyType>` (body type 0=M, 1=L, 2=S automatically picked from `unitbase`). |
| `3026` | `play_player_clip` | `unit:unit, sub:int, clip:clip_player, end:int?` | Plays CTB clip (`00_at_s0`, `00_at_b0`, `00_df_s0`, etc.). `end=0` holds/chains, `1` loops. |
| `3083` | `set_player_shadow` | `unit:unit, sub:int, enable:int` | Toggles player ground shadow (`0` = hide during aerial/sky cuts, `1` = show). |
| `30F3` | `wait_chars_loaded` | *(none)* | Waits until all active player models finish async loading. |

## 5. Ball (`bal_pac`)

| Hex | Name | Args | Behavior |
|---|---|---|---|
| `3029` | `load_ball` | `slot:slot, model:int?` | Loads ball model `ball%04d` into `slot`. |
| `302A` | `free_ball` | `slot:slot` | Releases ball slot. |
| `302B` | `set_ball_pos` | `slot:slot, x:fixed, y:fixed, z:fixed` | Places ball in world space. |
| `302D` | `load_ball_motion` | `slot:slot, unused:int?, act:code?` | Loads `bal<act><model>.pac`. |
| `302E` | `play_ball_clip` | `slot:slot, clip:clip_ball, end:int?` | Plays ball CTB clip (`00_bl`, etc.). |
| `3081` | `set_ball_shadow` | `slot:slot, enable:int` | Toggles ball ground shadow (`0` = hide, `1` = show). |

## 6. 3D Effects (`effect3d/eff`)

| Hex | Name | Args | Behavior |
|---|---|---|---|
| `3031` | `load_effect` | `slot:slot, n:int, act:code?` | Loads `eff<act*100+n>.pac` (`act` defaults to `begin_cutscene` code; `n=0, act=1..6` loads shared `eff00000100..600`). |
| `3032` | `free_effect` | `slot:slot` | Releases effect slot. |
| `3033` | `set_effect_pos` | `slot:slot, x:fixed, y:fixed, z:fixed, frames:frames?` | Position (world units, or screen pixels in mode 4), optionally tweened over `frames`. |
| `3035` | `set_effect_rot` | `slot:slot, rx:fixed, ry:fixed, rz:fixed, frames:frames?` | Rotation in degrees, optionally tweened. |
| `3037` | `set_effect_scale` | `slot:slot, scale:fixed, sy:fixed?, sz:fixed?` | Scale (uniform if 1 value, non-uniform if 3). |
| `3038` | `play_effect_clip` | `slot:slot, clip:clip_effect, end:int?` | Plays effect CTB clip (`00_ef`, etc.). `end=2` plays once and holds, `1` loops. |
| `303B` | `set_effect_mode` | `slot:slot, mode:int, unit:unit?, sub:int?, own_rot:int?, flip:int?` | Coordinate space: `0` hidden, `1` world, `2` camera-relative, `3` attached to player `(unit, sub)`, `4` screen pixels (2D overlay, e.g. `128, 96, -150`). |

## 7. Screen Fades, 2D Sprites, Nameplate & HUD

| Hex | Name | Args | Behavior |
|---|---|---|---|
| `3004` | `fade_in` | `mode:int, duration:frames?` | Fades in (`mode`: `0` both, `1` main, `2` sub; `+0x10` black, `+0x20` white). Default 8 frames. |
| `3005` | `fade_out` | `mode:int, duration:frames?` | Fades out (same mode bits; e.g. `0x21` = white flash on main screen). |
| `3008` | `load_sprite` | `slot:slot, file:str, cell:int?, vram:int?` | Loads 2D sprite into slot `0..7` (`mbv_c*` banner, `tcv_c*` tactics, or `pic3d/script/<file>.pac_`). |
| `3009` | `free_sprite` | `slot:slot` | Frees sprite slot. |
| `300A` | `set_sprite_pos` | `slot:slot, x:int, y:int` | Places sprite at screen pixels `(x, y)` (DS screen is 256×192). |
| `300B` | `move_sprite` | `slot:slot, x:int, y:int, frames:frames` | Moves sprite linearly to `(x, y)` over `frames` ticks. |
| `300C` | `set_sprite_scale` | `slot:slot, sx:int, sy:int` | Sets sprite scale in percent. |
| `300E` | `show_sprite` | `slot:slot, visible:int` | Shows (`1`) or hides (`0`) sprite. |
| `300F` | `sprite_fullscreen` | `slot:slot` | Makes sprite a 256×192 fullscreen background. |
| `306A` | `fade_sprite_alpha` | `slot:slot, from:fixed, to:fixed, frames:frames` | Tweens sprite alpha (`0.0..1.0` -> `0..31`) over `frames`. |
| `3087` | `set_sprite_anchor` | `slot:slot, ax:int, ay:int` | Sets sprite anchor/pivot in percent (e.g. `50, 0` = top-center). |
| `30FB`/`30FC`/`30FD` | `nameplate_create`/`show`/`destroy` | `style, unit, cmd` / `visible` | Creates/shows/frees the hissatsu name & grade plate HUD. |
| `3078`/`3079`/`3077` | `create_tp_gauge`/`show_tp_gauge`/`consume_tp_gauge` | `unit` / `delay` / `type, delay?` | Creates/shows/drains TP or TTP gauge (`type`: `1`=encounter, `2`=GK, `3`=shooter, `4`=tactics). |
| `304E`/`304F` | `show_encount_power`/`advance_encount_power` | `delay?, param?` | Shows/advances the 2-team encounter power comparison HUD. |
| `3051`–`3054` | `create/show/update/destroy_pk_scoreboard` | `delay?` | PK shootout scoreboard overlay (`goalImg.pac_`). |

## 8. Sound (`SEW` & `SAD`)

| Hex | Name | Args | Behavior |
|---|---|---|---|
| `3013` | `stop_bgm` | `channel:int, delay:frames, fade:int` | Fades out BGM channel `0`/`1`. |
| `3014` | `load_se_bank` | `bank:int, name:str` | Loads `<name>.SEW` from `sound.pkb` into bank (`2` = hissatsu bank). |
| `3015` | `play_se` | `bank:int, index:int, delay:frames?, interval:frames?, count:int?` | Plays SE `index` from `bank` (`0` = common, `2` = hissatsu bank), optionally repeated `count` times every `interval` ticks. |
| `3018` | `stop_stream` | `slot:int, delay:frames, fade:int` | Stops the SAD stream after the delay, with a fade in milliseconds. |
| `3075` | `resume_bgm` | `channel:int, delay:frames, fade:int` | Resumes the channel saved by `stop_bgm` with a fade in milliseconds. |
| `30F2` | `play_result_jingle` | *(none)* | Plays J06, J18 or J19 on stream 0. Use `stop_bgm` and `resume_bgm` around the reaction. The shared gain (`409F`) also affects the jingle. End it with `stop_stream 0, 0, 500` before dialogue. |

## 9. Hissatsu Tactics Field Ops (`0x309D`, `0x310x`)

| Hex | Name | Args | Behavior |
|---|---|---|---|
| `309D` | `sync_tactics_units` | *(none)* | Snaps all 22 field sprites to `gLogicThink` positions. |
| `3100` | `fade_tactics_unit` | `unit, dir, frames` | Fades field sprite (`-1`=user team, `-2`=opponent; `dir=1` in, `-1` out). |
| `3101` | `move_tactics_unit` | `unit, x, z, coordMode` | Runs field sprite to `(x, z)`. |
| `3102`/`3103` | `pass_tactics_ball_unit`/`pos` | `from, to/pos, mode` | Passes field ball between units or to `(x, z)`. |
| `3104` | `fade_tactics_ball` | `dir, frames` | Fades field ball alpha in/out. |
| `310D` | `spin_tactics_unit` | `unit, angleDeg, frames, relative` | Spins field sprite(s) over `frames`. |
| `310E` | `set_tactics_unit_motion` | `unit, motion, frames` | Sets field sprite motion `0..9` (`frames=-1` indefinite). |
| `310F` | `jump_tactics_unit` | `unit, height, frames, count?` | Parabolic jump on field sprite(s). |

## 10. Match Queries (`0x40xx`)

| Hex | Name | Args | Return Value |
|---|---|---|---|
| `4003` | `get_unit_side` | `unit` | `1` = user team, `2` = opponent team, `0` = not found. |
| `4005` | `get_camera_clip_frames` | `clip...` | Total duration in screen frames (1/60 s) of the listed camera clips. |
| `4009` | `get_shooter_unit` | *(none)* | Raw unit ID of the current shooter. |
| `400B` | `get_shooter_cmd` | *(none)* | Command ID of the current shoot move. |
| `400C` | `get_keeper_cmd` | *(none)* | Command ID of the keeper's catch move. |
| `400D` | `get_shoot_result` | *(none)* | `0` = goal, `1` = deflect/punch, `2` = catch/save. |
| `400E` | `get_nearby_unit` | `unit, index, teamFilter, excludeGk?` | `index`-th nearest unit (`teamFilter`: `1`=same, `2`=opposing). |
| `4010`/`4011` | `get_encount_count`/`unit` | `side?, index` | Participant count / raw unit ID (`side`: `1`=attacker, `2`=defender). |
| `4012` | `get_encount_cmd` | `side` | Command ID used by attacker (`1`) or defender (`2`). |
| `4013`/`4014` | `get_encount_winner_side`/`winner` | *(none)* | Winning team side / `1`=attacker won, `2`=defender won. |
| `401A` | `get_relative_dir` | `unitA?, unitB?` | 8-way direction (`1..8`) from `unitA` to `unitB`. |
| `401B` | `get_goalkeeper_unit` | `side?` | Raw unit ID of GK (`0`=defending ball half, `1`=user, `2`=opponent). |
| `401C` | `get_ball_holder_unit` | *(none)* | Raw unit ID of current ball holder. |
| `4060` | `give_ball_to_unit` | `unit` | Transfers ball possession to `unit`. |
| `4071` | `get_rpg_event_unit` | *(none)* | Unit ID for RPG/training hissatsu cutscene. |
| `408B` | `get_partner_unit` | `unit, command, index` | Raw unit ID of co-op partner `index` (`0` or `1`) for `command`. |
| `40E6` | `set_field_unit_dir` | `unit, dir` | Sets field sprite facing direction (`1..8`). |
| `40F0` | `get_tactics_user_side` | *(none)* | `1` = user team tactics, `2` = opponent team tactics. |
| `40F5` | `orbit_tactics_unit` | `leader, follower, radius, angleDeg, rotMode, instant` | Orbits `follower` around `leader` (`rotMode`: `0`=fixed, `1`=CW, `2`=CCW). |
| `40F7` | `set_tactics_unit_speed` | `unit, speedPct` | Sets tactics movement speed percentage. |
| `40FC` | `set_tactics_ball_physics` | `enable` | Enables/disables field ball physics during tactics. |
| `40FD` | `set_tactics_camera` | `mode, x, z, speed?` | `mode=1` pans sub-screen camera to `(x, z)`; `0` tracks ball. |
| `4105` | `set_tactics_unit_pos` | `unit, x, z, coordMode` | Teleports field unit to `(x, z)`. |
| `4119` | `get_anti_shoot_outcome` | *(none)* | `0` = fail/none, `1` = shoot block, `2` = shoot chain/deflect. |
| `304D` | `separate_encounter_units` | `unitA, unitB` | Pushes overlapping encounter players apart on the field. |
| `3070` | `debug_print` | `fmt, arg...` | No-op debug printf. |
