# Forensic Animation Audit of Custom Inazuma Eleven 3 Hissatsu Moves

**Authoritative Reference:** `vanilla_ie3_animation_analysis.md` (346 vanilla hissatsu moves, 32,698 animation steps)  
**Audit Subject:** All **31 active custom hissatsu moves** on branch `custom-moves` (`actCode >= 109000`: 15 Shoots, 5 Dribbles, 8 Blocks, 3 Catches including both Save and Goal branches)  
**Excluded Non-Custom / Non-Move Entries:** Vanilla-reusing commands (`cmd=471`, `cmd=472`), hissatsu tactic (`cmd=501`), story/goal cutscenes (`120010`–`120023`), and unbuilt prototype templates (`109900`, `109990`).

---

## Executive Summary

When played side by side against vanilla Inazuma Eleven 3 moves, the 31 custom moves consistently exhibit **creative concepts, inventive silhouettes, and ambitious 3D VFX**, yet the majority fail to replicate vanilla's physical weight, kinetic snap, rhythmic urgency, and visual impact. Forensic extraction of every character skeleton (22-joint exact forward kinematics against `psb000000.nsbmd`), ball NSBCA, camera `eye`/`roll`/`lookat` NSBCA, 3D VFX NSBCA, CTB clip speed table, and `.act` bytecode script reveals that this gap is **not subjective or accidental**—it is measurable and overwhelmingly structural:

1. **Less than half of vanilla's ball launch velocity:** Custom Shoots launch the ball at a median peak speed of **`22.8 u/4sf`** vs vanilla's **`49.0 u/4sf`** (p90 `141.1 u/4sf`). Even the fastest custom shoot (`Resonance`, `45.4 u/4sf`) falls below the vanilla median, and **5 of 15 custom Shoots actually decelerate the ball after impact release**.
2. **Systemic duration bloat (+20% to +33%) driven by dead space:** Custom medians exceed vanilla in every category—Shoot 1P **`6.99 s`** vs `5.80 s` (`+20.5%`), Dribble **`7.49 s`** vs `5.67 s` (`+32.1%`), Block **`6.90 s`** vs `5.60 s` (`+23.2%`), and Catch Save **`8.18 s`** vs `6.15 s` (`+33.0%`).
3. **Massive hidden body stillness masked by synthetic hair flutter:** While vanilla's near-still player rate is **`3.9%`** (total dead space `0.2%`), custom primary characters average **`28.8%` body-low inactivity** (Shoot 1P `23.5%`, Block `L1` `32.5%` with blockers `L2` often `40%–93%`, Catch **`52.8%`**). Raw strict-stillness metrics look artificially low only because `tools/mods/hissatsu_kit.py` injects a mechanical `5.4°–7.1°/4sf` hair wiggle (or `200°–406°/4sf` Catch hair loops) onto completely frozen torsos, arms, and legs.
4. **Under-engineered camera impact and framing:** Vanilla bakes **`lookat` camera shake** into **96% of Shoots** and **94% of Catches**, tilts Dutch roll to **`25.6°–35.0°`**, and cuts by **`60°–91°`** with **`1.64×–2.11×`** distance contrast. Custom Shoots bake `lookat` shake into only **40% (6/15)**, cap median Dutch roll at **`13.5°`** (Catches **`6.0°`**), cut by only **`40.2°`** (Catches **`22.9°`**), commit **`0.0°–1.4°` continuous clip splits** in 10 moves, and trigger **jarring mid-clip camera teleports** 1–16 frames *after* a cut boundary in **9 moves**.
5. **Over-smoothed 30 fps Hermite authoring (`SPEED = 0.5`) vs vanilla's 15 fps kinetic snaps (`speed = 0.25`):** Custom moves frequently lack vanilla's **4:1–7.5:1 slow-to-fast contrast**, proximal-to-distal whip lag, live hit-stop tension, and 90° squash-to-stretch flip, while **7/31 (22.6%)** vary CTB playback speeds across cuts (up to 8 different speeds in `Gindan Meteor`) vs **1/346 (0.3%)** in vanilla.

At the same time, several custom moves prove the pipeline *can* approach vanilla standards when craft is disciplined—notably **Death Bloom** (5.96 s, `131°/134°` crouch, `4.94×` squash-to-stretch flip, true whip lag and recoil), **Crown Head** (4.80 s, `0%` dead space, `144.4°` cut jump, crisp header squash-to-stretch), **Cross Slide** (5.30 s, `0%` dead space, `0.3 u` pinpoint dual-slide contact), and **Multiply Drive** (strong escalating doubling rhythm and crash-zoom/whip-zoom framing).

---

## 1. Authoritative Evaluation Framework & Methodology

### 1.1 Evaluation Framework Extracted from `vanilla_ie3_animation_analysis.md`

Every criterion below is extracted directly from `vanilla_ie3_animation_analysis.md` and referenced by section throughout this audit. All frame rates are normalized to **4 screen frames (`4 sf` = `66.7 ms` at 60 fps = 1 vanilla keyframe at `speed = 0.25`)** so 30 fps (`0.5`) and variable-speed custom animations are measured on an exact apples-to-apples physical timebase against vanilla.

#### Quantitative Vanilla Benchmarks (Executive Empirical Findings & Part 2 Tables)

| Metric | Shoot 1P (n=143) | Shoot 2P (n=29) | Shoot 3P (n=24) | Dribble (n=50) | Block (n=53) | Catch Save (n=47) | Catch Goal (n=47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Duration (median, p10–p90)** | **5.80 s** (3.2–9.8) | **6.67 s** | **9.07 s** | **5.67 s** | **5.60 s** | **6.15 s** | **5.93 s** |
| **Camera Cuts (median)** | **4.0** | **5.0** | **6.0** | **4.0** | **4.0** | **4.0** | **4.0** |
| **Avg Cut Duration (median)** | **1.36 s** | **1.27 s** | **1.17 s** | **1.27 s** | **1.20 s** | **1.27 s** | ~1.25 s |
| **Camera Moving %** | **99.5%** | **100.0%** | **98.6%** | **100.0%** | **99.5%** | **100.0%** | ~100% |
| **Dutch Tilt > 5° (% moves)** | **96%** | **100%** | **100%** | **96%** | **91%** | **94%** | ~94% |
| **Max Dutch Roll (median)** | **25.6°** | **30.6°** | **35.0°** | **19.5°** | **16.7°** | **24.5°** | ~24.5° |
| **Cut Angle Jump (median)** | **72.8°** | **82.0°** | **91.3°** | **76.7°** | **74.5°** | **59.9°** | ~60° |
| **Cut Distance Ratio (median)** | **1.64×** | **1.83×** | **2.11×** | **1.87×** | **1.89×** | **2.02×** | ~2.0× |
| **Baked Shake — Any / `lookat` / `eye`** | **99% / 96% / 42%** | **100% / 96%+** | **100% / 96%+** | **72%** | **83%** | **96% / 94%** | ~96% |
| **Speedlines (`eff00000400`)** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** | **100%** |
| **Uniform CTB Speed Across Cuts** | **99.7%** (77% `0.25`, 21% `0.30`; only 1/346 varies) | ← | ← | ← | ← | ← | ← |
| **Ball Squash > 1.05× (% / med / p90)** | **51.4% / 2.11× / 4.10×** | ← | ← | low | low | Catch impact | Breakthrough |
| **Ball Peak Launch Speed (med / p90)** | **49.0 / 141.1 u/4sf** | ← | ← | — | — | Incoming high | Fast net entry |
| **Ball Peak Spin (median)** | **90.0°/4sf** | ← | ← | — | — | — | — |
| **Active Joints / Frame (avg / 22)** | **9.85** | ← | ← | — | — | — | — |
| **Angular Share (Legs / Sec / Arms / Core)** | **37.9% / 27.0% / 24.9% / 10.2%** | ← | ← | — | — | — | — |
| **Player Near-Still / Total Dead Space** | **3.9% / 0.2%** | ← | ← | ← | ← | ← | ← |

#### Core Qualitative & Structural Pillars (with Section References)

1. **Pillar A — Momentum, Weight & Whole-Body Kinetic Chain** *(Five Structural Discoveries #4; Part 3.1; Part 4 Anti-Patterns #1, #5; Part 5.A.1 & 5.B #1–3)*
   - **Grounded Center of Gravity:** Deep athletic crouches (`95°–140°` knee bend, waist drop `3–6 u`) before leaps or strikes (`Fire Tornado`, `Tiger Drive`, `Odin Sword`). No weightless levitation from rigid straight legs.
   - **Proximal-to-Distal Whip Lag (1–2 kf / `67–133 ms`):** Waist yaw/pitch fires first → chest + thigh follow `+1 kf` → knee snaps into extension `+1–2 kf` → hair/cape drag trails `+1–3 kf`. Simultaneous joint peaks read as robotic.
   - **Whole-Body Participation:** Minimum `~9–11` active joints/frame during action; core (`waist` + `chest`) must twist and counter-rotate (`~10%` of total angular budget), arms must counter-swing (`~25%`), and secondary hair/cape must respond reactively to acceleration (`~27%`, `30°–155°/4sf`), never as constant-amplitude idle noise.
   - **Physical Recoil & Grounded Recovery:** Kicks and blocks must produce counter-recoil (waist kickback, knee compression on landing, deceleration slide). The character must look powerful *with all VFX and camera shake turned off* ("without VFX/shake" test).

2. **Pillar B — Timing, Rhythm & Slow-to-Fast Acceleration Contrast** *(Five Structural Discoveries #3; Part 3.2; Part 4 Anti-Pattern #6; Part 5.A.2 & 5.B #4–6)*
   - **4:1 to 7.5:1 Contrast Ratio:** Slow coiled anticipation (`10–20 kf` = `0.67–1.33 s`) must snap into an explosive **2–3 kf (`8–12 sf` = `0.13–0.20 s`)** strike/contact arc (`Fire Tornado`, `Bakunetsu Screw`, `Tiger Drive`).
   - **Fixed Timebase Discipline:** Vanilla uses one uniform CTB speed (`0.25` or `0.30`) across all cuts in **345 of 346 moves** (`99.7%`). Slow-motion is authored through keyframe spacing, not by mutating CTB speed per cut (which breaks rhythm and creates jerky cadence shifts).
   - **Spatial Ellipsis (Cut Over Dead Travel):** Vanilla never animates long linear ascents, empty run-ins, or long ball flights in real time (`Meteor Blade`, `Bakunetsu Screw`). It cuts directly from takeoff compression to apex strike, and from launch release to impact/goal framing.
   - **Escalating Cut Rhythm:** Cuts tighten toward the climax (e.g., `1.8 s → 1.2 s → 0.8 s → impact`), avoiding monolithic `>2.5 s` single shots unless heavily choreographed with multi-beat camera travel.

3. **Pillar C — Zero Dead Space & Layered Dramatic Holds** *(Five Structural Discoveries #1; Part 3.3; Part 4 Anti-Pattern #3; Part 5.A.3 & 5.B #7–9)*
   - **Deliberate Dramatic Pause vs Accidental Dead Space:** Vanilla *does* hold dramatic poses (`God Hand`, `Odin Sword`, `Tiger Drive`), but **never** freezes the frame. Every dramatic hold layers **at least 3 of 5 live motion channels**: (1) continuous camera drift/orbit/zoom/roll, (2) high-energy hair/cape wind (`30°–155°/4sf`), (3) creeping internal body tension (chest heave, knee coil, trembling arms), (4) ball hover/pulse/progressive squash, and (5) always-on speedlines (`eff00000400`, 100% of moves) / ambient energy VFX.
   - **No Passive Tails or Unmotivated Gaps:** Recovery animations must conclude swiftly (≤ `0.5–0.7 s` of active settling or immediate cut to ball flight). Leaving a character statue-still for `1.0–2.5 s` while a slow ball drifts or a VFX fades is a critical pacing defect.
   - **Pseudo-Moving Dead Space Detection:** A `5°–7°/4sf` synthetic hair wiggle on a `0°/0°/0°` frozen body does *not* satisfy vanilla's layered-hold standard—it reads visually as a frozen mannequin.

4. **Pillar D — Ball Contact, Live Hit-Stop & Impact Launch** *(Five Structural Discoveries #2; Part 3.4; Part 4 Anti-Patterns #2, #4; Part 5.A.4 & 5.B #10–12)*
   - **Live Hit-Stop (`5–10 kf` = `0.33–0.67 s`):** At contact, ball translational speed drops near `0` while kinetic compression visibly builds—ball squash deepens progressively (median `2.11×`, p90 `4.10×`), the kicking limb pushes through/vibrates against resistance, camera pushes/shakes, and VFX charges. Both `0-kf` zero-hit-stop taps and `>1.0 s` dead-frozen hit-stops ruin impact.
   - **90° Squash-to-Stretch Flip & Explosive Launch:** On release, the ball snaps instantly from flattened pancake (`[>1.2, >1.2, <0.8]`) to elongated missile (`[<0.9, <0.9, >1.3]`) and accelerates violently (`med 49.0 u/4sf`, spin `med 90°/4sf`). A ball that *decelerates* after release or crawls at `6–18 u/4sf` destroys all illusion of kick force.
   - **Clean Contact Geometry:** Foot/head/hand must visibly meet the ball (`minBD ≤ 3–6 u` in local contact space) without teleport pops or pre-contact ball drift.

5. **Pillar E — Camera Choreography, Shake & VFX Synchronization** *(Five Structural Discoveries #5; Part 3.5 & 3.6; Part 4 Anti-Pattern #7; Part 5.A.5 & 5.B #13–15)*
   - **Decisive Camera Cuts:** Real angle jumps (`60°–91°`) and distance ratio shifts (`1.64×–2.11×`) cleanly on `kf 0` of each timeline. Continuous `0°` clip splits waste cuts without reframing; mid-clip camera teleports (`kf 1–16` inside a clip) create harsh 1-frame visual stutters.
   - **Dutch Tilt & Continuous Motion:** Camera moves `99–100%` of frames and tilts `17°–35°` during high-energy action. Flat `0°–5°` horizon framing strips away IE3's signature anime dynamism.
   - **`lookat`-Driven Impact Shake:** Vanilla bakes high-frequency alternating shake primarily into `lookat` (**96%** of Shoots, **94%** of Catches), creating angular punch without sliding the viewer's position, synchronized within ±1–2 sf of contact/release/landings.
   - **VFX & Audio Reinforce—Never Mask—Body Motion:** Speedlines (`eff00000400`) run on 100% of vanilla moves; 3D VFX bursts trigger tightly on contact and follow-through; SE cues punctuate wind-up, contact, charge, and release.

### 1.2 Forensic Methodology & Evidence Scope

- **Observable Empirical Evidence (100% Verified from ROM Binaries):** Every duration, cut count, CTB speed, joint rotation velocity (`°/4sf`), foot/waist world-space position and speed (`u/4sf`), active joint count (`≥2°/4sf`), body-only inactivity (`BodyLow`: all major body joints `<4°/4sf` and waist speed `<0.8 u/4sf`), strict stillness (`<1.5°/4sf`, `<0.4 u/4sf`), camera `eye`/`lookat` velocity, Dutch roll angle, cut angle jump, distance ratio, baked shake flags (`≥3` alternating reversals), ball scale aspect ratio, ball speed/spin/acceleration, minimum limb-to-ball distance (`bD`), VFX timeline placement, `move_stage` calls, and SE call counts are extracted directly from the built `.pac` / `.act` / `.nsbca` / `.ctb` / `.nsbmd` files in `files/data_iz/` using `analyze_custom_moves.py` (v2), `extract_kick_forensics.py`, and our blocker/partner FK extractor (`partners_and_blockers.txt`).
- **Explicit Separation of Observation vs Interpretation:** Throughout Section 3, kinematic/script measurements are presented as **Observable Evidence**, while perceptual judgments (how "heavy," "floaty," or "sluggish" a phase feels in motion) are explicitly framed as **Kinematic/Perceptual Interpretation** grounded in `vanilla_ie3_animation_analysis.md`.
- **Evidence Limitations (Stated Explicitly):** This audit operates on exact decoded binary animation curves, rig transforms, camera matrices, VFX motion tracks, and `.act` scripts—**not** rendered DS emulator video frames or decoded `.sdat` audio waveforms. Consequently:
  1. Visual shader/texture qualities (particle alpha, color contrast, billboard opacity, texture scroll readability, bloom/silhouette clarity against stadium lighting) and audio timbre/loudness (beyond SE trigger count and frame placement) **cannot be directly verified** from binary motion data alone and are noted wherever relevant.
  2. Where a custom move relies heavily on 3D creature/prop meshes (`eff*.nsbmd` / `eff*.nsbca`, e.g., lions, penguins, construction mecha, sea serpent, fortress walls), we verify the effect clip playback timing and motion tracks, while explicitly distinguishing **VFX motion** from **underlying character animation quality** (per Prompt Sections 3 and 7).

---

## 2. Corpus-Wide Empirical Comparison: Custom (n=31) vs Vanilla (n=346)

### 2.1 Category-by-Category Quantitative Comparison

| Metric | Shoot 1P<br>**Custom** (n=10) vs *Vanilla* | Shoot 2P<br>**Custom** (n=2) vs *Vanilla* | Shoot 3P<br>**Custom** (n=3) vs *Vanilla* | Dribble<br>**Custom** (n=5) vs *Vanilla* | Block<br>**Custom** (n=8) vs *Vanilla* | Catch Save<br>**Custom** (n=3) vs *Vanilla* |
|---|---:|---:|---:|---:|---:|---:|
| **Duration (med)** | **6.99 s** vs *5.80 s* (+20.5%) | **5.63 s** vs *6.67 s* | **8.82 s** vs *9.07 s* | **7.49 s** vs *5.67 s* (+32.1%) | **6.90 s** vs *5.60 s* (+23.2%) | **8.18 s** vs *6.15 s* (+33.0%) |
| **Real Cuts (med)** | **4.0** (TL 6.0) vs *4.0* | **4.5** (TL 5.5) vs *5.0* | **6.0** (TL 6.0) vs *6.0* | **6.0** vs *4.0* | **6.0** vs *4.0* | **4.0** (TL 6.0) vs *4.0* |
| **Avg Real Cut Dur** | **1.48 s** vs *1.36 s* | **1.54 s** vs *1.27 s* | **1.10 s** vs *1.17 s* | **1.50 s** vs *1.27 s* | **1.37 s** vs *1.20 s* | **2.27 s** vs *1.27 s* (+79%) |
| **Cam Moving %** | **99.8%** vs *99.5%* | **99.6%** vs *100%* | **99.3%** vs *98.6%* | **96.1%** vs *100%* | **99.3%** vs *99.5%* | **96.0%** vs *100%* |
| **Max Dutch Roll (med)** | **13.8°** vs *25.6°* (-46%) | **9.0°** vs *30.6°* (-71%) | **14.0°** vs *35.0°* (-60%) | **9.7°** vs *19.5°* (-50%) | **7.3°** vs *16.7°* (-56%) | **6.0°** vs *24.5°* (-76%) |
| **Real Angle Jump (med)** | **42.4°** vs *72.8°* (-42%) | **39.8°** vs *82.0°* (-51%) | **37.9°** vs *91.3°* (-58%) | **102.9°** vs *76.7°* | **45.8°** vs *74.5°* (-39%) | **22.9°** vs *59.9°* (-62%) |
| **Real Dist Ratio (med)** | **1.31×** vs *1.64×* | **1.28×** vs *1.83×* | **1.23×** vs *2.11×* | **1.35×** vs *1.87×* | **1.68×** vs *1.89×* | **1.05×** vs *2.02×* |
| **Any Shake / `lookat` Shake** | **60% / 40%** vs *99% / 96%* | **50% / 50%** vs *100% / 96%+* | **67% / 33%** vs *100% / 96%+* | **60% / 40%** vs *72%* | **75% / 62%** vs *83%* | **100% / 67%** vs *96% / 94%* |
| **Speedlines Played** | **80%** vs *100%* | **100%** vs *100%* | **67%** vs *100%* | **60%** vs *100%* | **62%** vs *100%* | **100%** vs *100%* |
| **Varying CTB Speeds** | **40%** (4/10) vs *0.3%* | **0%** vs *0.3%* | **33%** (1/3) vs *0.3%* | **40%** (2/5) vs *0.3%* | **0%** vs *0.3%* | **0%** vs *0.3%* |
| **Ball Squash >1.05× / med** | **80% / 2.29×** vs *51% / 2.11×* | **100% / 1.94×** | **100% / 2.82×** | **40% / 1.57×** | **25% / 1.61×** | **67% / 1.73×** |
| **Clean Ball Peak Spd4 (med)** | **23.85** vs *49.0* (-51%) | **20.95** vs *49.0* (-57%) | **21.90** vs *49.0* (-55%) | **13.0** | **8.8** | **16.3** (2 glitched teleports) |
| **Active Joints / Frame** | **9.03** vs *9.85* | **5.35** (L1 hidden) | **10.93** | **10.53** | **10.23** (L1) | **8.88** (inflated by hair) |
| **Angular Share (L/A/S/C)** | **43 / 24 / 14 / 19%** vs *38/25/27/10* | **52 / 21 / 12 / 14%** | **46 / 26 / 10 / 18%** | **41 / 32 / 17 / 10%** | **43 / 30 / 16 / 11%** | **21 / 24 / 45 / 10%** |
| **`L1` StrictStill / `BodyLow` avg** | **4.4% / 23.5%** vs *3.9%* | **30.3% / 52.8%** | **2.2% / 14.4%** | **9.9% / 18.1%** | **30.7% / 32.5%** | **9.1% / 52.8%** |

> **Key Reading Note on Multi-Player & Block Metrics:** For **Blocks**, `L1` is the *attacker/victim* (`at_s0`) while `L2` (and `L3`/`L4` in 2P/3P Blocks) are the *defenders/blockers* (`df_s0..s2`). Similarly, in 2P/3P Shoots and Dribbles, `L2`/`L3`/`L4` hold partners or defenders. Every individual audit in Section 3 explicitly reports **both `L1` and all active `L2`/`L3`/`L4` tracks** extracted via `partners_and_blockers.txt`.

### 2.2 Pipeline Root Causes in `tools/mods/hissatsu_kit.py`

Inspection of the custom authoring kit (`tools/mods/hissatsu_kit.py`, 649 lines) explains why the exact same mechanical fingerprints recur across otherwise unrelated custom moves:

1. **Cubic Hermite Tangent Carry-Through (`pose_track()` + `smooth()`) at `SPEED = 0.5`:** `pose_track()` computes Catmull-Rom-style tangent carry-through across consecutive keyframes moving in the same direction, and `smooth()` applies smoothstep easing. Combined with authoring at 30 fps (`SPEED = 0.5`) instead of vanilla's 15 fps (`0.25`), sharp 2–3 kf (`0.13–0.20 s`) kinetic snaps get mathematically rounded into mushy mid-speed arcs unless authors manually break tangents or insert tight double-keys.
2. **Short `shake()` Helper & Misplaced Target Axis:** `shake(f, beat, amplitude, decay=1.4, length=6)` defaults to only **6 frames (`0.20 s` at `0.5`)** with rapid decay, and authors either omit it altogether (`10/31` moves have zero shake; `16/31` lack `lookat` shake) or apply it only to `eye` instead of `lookat` (vanilla uses `lookat` shake on **96% of Shoots**, producing angular impact recoil rather than lateral camera jitter).
3. **Mid-Clip Camera Teleports & `CONT-SPLIT` Padding (`camera_nsbca()`):** Several scripts cut the camera coordinates 1–4 frames *inside* a new clip (leaving `kf 0` equal to the previous clip's final frame, creating a 1–4 frame frozen ghost before teleporting) or split one continuous camera pan across 2–5 `.act` `timeline` blocks (`jump = 0.0°–1.4°`, `dist ratio = 1.00×`), inflating timeline count without delivering visual reframing.
4. **Synthetic Constant-Amplitude Hair Flutter (`5.4°–7.1°/4sf`):** Several scripts add a tiny mechanical sine-wave oscillation to hair joints (`hailL`/`hairR`/`hair_buck`) across entire clips—even when the character is standing completely motionless (`waist/chest/legs/arms = 0/0/0`). Conversely, Catch scripts loop `200°–406°/4sf` hair thrashing over `58%–63%` body-still keepers. Both mask frozen bodies without conveying physical air resistance or inertia.
5. **Under-Scaled Ball Launch Trajectories:** Authors routinely place the ball's destination only `40–120 u` ahead over `1.0–2.5 s` (yielding `10–24 u/4sf` instead of vanilla's `49–141 u/4sf`), and frequently use smoothstep easing on ball translation—causing the ball to **visibly decelerate immediately after being kicked**, the exact opposite of an explosive hissatsu projectile.
6. **Loaded-But-Unplayed Speedlines:** Four moves (`Tempest Break`, `Castle Wall`, `Waga Ashimoto e`, `The Garrison`) load `eff00000400` in setup bytecode (`load_effect 0, 0, 4`) yet never invoke `play_effect_clip` on slot 0, forfeiting vanilla's 100%-universal speed-layering baseline.

---
## 3. Exhaustive Individual Move Breakdowns (All 31 Custom Moves)

---

### 3A. 1-Player Shoots (10 Moves — Vanilla Benchmark: `5.80 s`, `4.0` cuts, `25.6°` roll, `72.8°` jump, `1.64×` dist, `96%` `lookat` shake, `49.0 u/4sf` ball, `9.85` actJ, `3.9%` still)

---

#### 1. Pacific State (`パシフィックステイト` | `act=109660`, `cmd=503`, `pacific_state.py`, 1P Wind Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `4.66 s` (`-20%` vs `5.80 s` — brisk) | **Timelines / Real Cuts:** `6 / 4` (2 `CONT-SPLIT`s: Cut 3 `4.7°`, Cut 5 `0.3°`) | **CTB Speed:** uniform `0.5` | **SE:** `5` calls
- **Camera:** `Move=98.6%`, `MaxRoll=14.0°` (vs `25.6°`), `RealAngJump=25.6°` (vs `72.8°`), `RealDistRatio=1.46×` (vs `1.64×`), **Zero multi-frame shake** (`LookatShk=False, EyeShk=False`), **No speedlines** (`eff00000400` absent), `MoveStage=True`
- **Ball:** `Aspect=1.67×` (`[1.19, 1.19, 0.71]`), `PeakSpd4=20.6 u/4sf` (vs `49.0`), `PeakSpin4=348.8°/4sf`
- **Body:** `ActJ=10.17/22`, Share `Legs 43.9% / Arms 31.9% / Hair 5.4% / Core 18.8%`, Peaks `FtSpd=10.9 u/4sf`, `Thg=88.1°`, `Kn=119.4°`, `Hair=7.1°` (synthetic constant wiggle)
- **Dead Space:** `StrictStill=0.0%`, **`BodyLow=31.4%`** (`1.43 s` across Cuts 4–5 + `0.13 s` frozen hit-stop)

**Phase-by-Phase Breakdown (Observable Evidence vs Kinematic Interpretation):**
1. **Initial Positioning & Footwork Buildup — Cut 0 (`0.00–1.03 s`, `31 kf @ 0.5`):**
   - *Character:* Plants right foot (`FtR-B=1.8–1.9 u`, `kf 0–9`), rolls ball backward/sideways with left-foot sweep (`kf 14–18`, `ThgL=-137°`, `FtL-B=1.9 u`), then scoops/flicks ball upward (`kf 27–31`, `Arms 97–115°/4sf`, `ThgL -45°→-88°`). `ActJ=14.1`.
   - *Camera / Ball / VFX:* Camera orbits slowly (`dist 21.1→15.2`, `roll 4.0°`, `eSpd4 0.0` on `kf 0–2`). Ball rolls `0.3–1.8 u/4sf`, compresses slightly `[1.13, 0.87, 1.0]` at `kf 17` and `kf 29`, launches to `Y=11.9` at `7.2 u/4sf`. VFX `press0` active (`4/9` parts).
   - *Momentum & Adherence:* Strong grounded footwork and clear center-of-gravity drop (`Waist Y 10.8→9.5`). Exceeds many custom moves on footwork craft, though `kf 0–2` camera pause (`0.07 s`) softens entry.
2. **Anticipation & Second-Touch Launch — Cut 1 (`1.03–1.50 s`, `14 kf @ 0.5`, Real Cut `71.8°`, `2.74×`):**
   - *Character:* Transitions cleanly from scoop into deep knee coil (`kf 8–10`, `Waist Y 11.6→9.0`, `KnL/R 94°/96°`), then springs and pops the falling ball upward with right foot at `kf 12–13` (`FtR-B=4.9 u`, `Chest ry +8°→-9°`, `Waist 28°/4sf`). `ActJ=15.14`.
   - *Camera / Ball / VFX:* `move_stage` shifts to ocean/sky stage (`[0, 2000, 0, 0]`). Camera pulls cleanly (`dist 41.6→34.1`, `roll -6.0°`). Ball rises to apex `Y=18.4` (`kf 5`), falls to `Y=7.4` (`kf 12`), squashes `[1.13, 0.87, 1.0]`, and pops up at `7.5 u/4sf`.
   - *Momentum & Adherence:* Best cut in the move—decisive `71.8°` cut jump, real crouch, clean contact timing (`vanilla Part 3.1/3.5`).
3. **Preparation & Aerial Wind-Up — Cut 2 (`1.50–2.20 s`, `21 kf @ 0.5`, Real Cut `25.6°`) + Cut 3 `kf 0–14` (`2.20–2.67 s`, `CONT-SPLIT 4.7°`):**
   - *Character:* Steps back (`X -5.8`, `kf 3–9`), loads deep bilateral jump crouch (`Cut 2 kf 15–18`, `KnL/R 106°/105°`), explodes upward (`kf 19–21`, `Kn 119°/101°/4sf`, `Waist Y 10.7→17.0`), then ascends across Cut 3 `kf 0–14` to apex `Y=41.2` (`Z 9.0→17.1`) twisting torso and tucking legs.
   - *Camera / Ball / VFX:* Camera pulls out from `52.6→109.6` in Cut 2 then dives back in (`99.5→42.5`, `roll -14.0°`) across the `4.7°` continuous split. Ball arcs smoothly up to `Y=62.5` (`kf 4`) and descends to `Y=56.2` (`kf 14`).
   - *Momentum & Adherence:* Good athletic leap, but Cut 2→Cut 3 is a continuous `4.7°` split showing `0.47 s` of linear ascent instead of vanilla spatial ellipsis (`Part 3.2`).
4. **Execution & Ball Contact — Cut 3 `kf 15–18` (`2.70–2.80 s`, `4 kf`):**
   - *Character (Critical Weakness):* Both legs strike symmetrically (`ThgL/R +15°→+19°`), **but both knees *bend* (`25°→71°`, `54°/4sf`) into contact instead of snapping into full extension** (`0°–15°`). Foot speed peaks at only `10.9 u/4sf` (earlier in leap), not on strike.
   - *Ball Contact:* `FtL/R-B = 3.7 u` at `kf 18`, ball squashes to `1.67×` (`[1.19, 1.19, 0.71]`) as `shock` VFX peaks (`s=144.0`).
   - *Interpretation:* Bending both knees into a double-foot strike reads like absorbing/catching the ball rather than kicking through it (`Part 3.1/3.4`).
5. **Hit-Stop & Release of Energy — Cut 3 `kf 18–23` (`2.80–2.97 s`):**
   - *Observable Defect:* From `kf 19–22` (`0.13 s`), **every single body joint freezes at `0/0/0/0/0/0/0`** (`aJ=1`, only `7.1°` synthetic hair!), while the ball drifts forward (`Z 23.0→25.6`, `1.4 u/4sf`) and **its squash *relaxes backward* (`1.67× → 1.53× → 1.33× → 1.23×`) *before* launch**! At `kf 23`, the ball pops straight back to `[1.0, 1.0, 1.0]` with **zero Z-stretch** (`1.0×`), **zero camera shake**, and launches at only **`20.0 u/4sf`** (less than half vanilla's `49.0 u/4sf`!).
6. **Follow-Through & Ending Ball Flight — Cut 3 `kf 23–31` (`2.97–3.23 s`) + Cuts 4–5 (`3.23–4.66 s`, `43 kf`):**
   - *Character:* Active mid-air flip recoil in Cut 3 `kf 23–31` (`Waist 38°/4sf`, `Y 38.2→24.0`), then **completely frozen in mid-air at `Y=24.0` (`0/0/0/0/0/0/0`, `aJ=1`, `7.1°` synthetic hair)** across ALL of Cut 4 (`0.70 s`) and Cut 5 (`0.73 s`, `CONT-SPLIT 0.3°`) — `1.43 s` (`31%` of the entire move).
   - *Ball / Camera:* Ball travels at a sluggish flat `20.6→18.0 u/4sf`, bounces slightly at Cut 4 `kf 15` (`Y=4.0`, `[1.13, 0.87, 1.0]`), and coasts into Cut 5 with no speedlines and no shake.

**Momentum, Weight & "Without VFX/Shake" Test:**
- Without ocean VFX, Cuts 0–2 hold up surprisingly well as nimble juggling/takeoff animation. However, **the climax kick fails the test completely**: knees folding inward at contact, a 4-frame frozen mannequin hit-stop where the ball un-squashes prematurely, zero recoil impulse at release, and a `20 u/4sf` floaty projectile make the shot feel like a gentle trampoline bounce rather than a wind hissatsu strike.

**Direct Vanilla Comparison (`Fire Tornado 100020` / `Bakunetsu Screw 104220`, Part 1.1–1.2):**
- *Setup & Ellipsis:* `Fire Tornado` cuts over dead jump height and hits its climax with a `4:1–6:1` whip; `Pacific State` spends `1.17 s` watching takeoff-to-apex travel across a `4.7°` split.
- *Hit-Stop & Launch:* Vanilla deepens ball squash during live hit-stop (`1.4×→2.1×+`), snaps to Z-elongation on release with `lookat` shake + speedlines, and fires at `49–141 u/4sf`; `Pacific State` relaxes squash *during* a frozen hit-stop, never stretches the ball, has zero shake, zero speedlines, and fires at `20 u/4sf`.

**Dead-Space Audit (`109660` Pacific State):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent (`vanilla_ie3_animation_analysis.md`) | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 0–2` (`0.00–0.07 s`) | `0.07 s` | Camera parked (`eSpd4=0.0`), body starts easing | Slight sluggish start before camera engages | Camera moving `99.5%` from `kf 0` (Part 3.5) | Start camera orbit velocity on `kf 0` (`eSpd4 ≥ 1.5`) |
| Cut 3 `kf 19–22` (`2.83–2.97 s`) | `0.13 s` | Body frozen `0/0/0` (`aJ=1`), ball un-squashes `1.67×→1.23×` | Hit-stop feels dead and deflating instead of charging | Live `5–10 kf` hit-stop with deepening squash + body push (Part 3.4) | Extend to `6 kf` (`0.20 s`), drive knees into extension + deepen squash `1.4×→2.4×` + add `lookat` shake |
| Cuts 4–5 `kf 1–21` & `1–22` (`3.26–4.66 s`) | `1.43 s` | Character frozen mid-air (`Y=24.0`, `aJ=1`, `7.1°` hair) while ball crawls `20→18 u/4sf`; Cut 5 is `0.3°` split | `31%` of move spent on slow ball flight across a non-cut with a frozen mannequin | Fast `49+ u/4sf` ball flight with speedlines, bold `60°+` cut, `≤0.8 s` tail (Part 3.3–3.5) | Merge Cuts 4–5 into one `0.85 s` cut (`≥65°` jump), speed ball to `55+ u/4sf` with Z-stretch `[0.75, 0.75, 1.7]`, add `eff00000400` speedlines, hide/land character cleanly |

**Scorecard (`109660` Pacific State):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Good footwork/leap momentum in Cuts 0–2 (`106°` crouch), broken at climax when knees flex into ball instead of extending |
| Physical weight and body mechanics | **6/10** | Strong `14–15` actJ in Cuts 0–3 (`9.0` waist drop), undercut by frozen mid-air mannequin in Cuts 4–5 and fake `7.1°` hair |
| Kick power | **3/10** | Weak bilateral knee-bend contact (`Kn 25°→71°`), `20.0 u/4sf` launch, zero Z-stretch, ball relaxes *before* release |
| Anticipation | **7/10** | Clear double-touch juggle + deep `106°` crouch telegraphs aerial climax cleanly |
| Timing and pacing | **6/10** | Compact `4.66 s` total and uniform `0.5` speed, but climax rushes through dead 4-kf hit-stop into bloated `1.43 s` tail |
| Elimination of dead space | **4/10** | `31.4%` `BodyLow` across Cuts 4–5 (`1.43 s` frozen pose) + `0.13 s` frozen hit-stop |
| Animation continuity | **6/10** | Smooth Cut 0→3 flow, marred by mid-air character freeze at Cut 3→4 transition |
| Impact and follow-through | **3/10** | Prematurely relaxing squash, dead hit-stop, no stretch flip, no shake; Cut 3 recoil flip is decent but isolated |
| Camera choreography | **4/10** | Good Cut 1 (`71.8°`), but timid `25.6°` med jump, two `CONT-SPLIT`s (`4.7°`, `0.3°`), `14°` max roll, zero shake |
| Visual-effects synchronisation | **5/10** | `shock` hits on Cut 3 `kf 18`, but **no speedlines** (`eff00000400`) and sparse `5` SE calls |
| Adherence to vanilla animation principles | **4/10** | Matches duration & uniform speed; fails vanilla ball velocity, shake, speedlines, live hit-stop, and real hair |

**Prioritized Correction Plan (`109660` Pacific State):**
1. **Rebuild Climax Kick & Hit-Stop (Cut 3 `kf 15–24`):** Replace the bilateral knee-bend (`25°→71°`) with a snap-extension double-kick (`Kn 95°→12°` over `3 kf`, `kf 16–18`) driven by hip thrust (`Waist +35°/4sf`, `Chest` whipping `+1 kf` later). Hold live hit-stop `kf 18–23` (`0.17–0.20 s`) while deepening ball squash `[1.15, 1.15, 0.78] → [1.45, 1.45, 0.52]` (`2.79×`) and pushing feet `1.5 u` into the ball.
2. **Fix Launch Velocity, Stretch Flip & Camera Shake (Cut 3 `kf 23` + Cut 4):** On release (`kf 23`), flip ball scale instantaneously to `[0.75, 0.75, 1.75]` and increase ball launch velocity from `20.0` to `55–65 u/4sf` (accelerating through Cut 4). Bake `lookat` camera shake (`amp 2.5–3.5`, `8–10 kf`) starting on `kf 18` and re-pulsing on `kf 23`.
3. **Eliminate Continuous Splits & Frozen Tail (Cuts 3–5):** Replace Cut 2→3 `4.7°` split with a decisive `≥65°` low-angle cut directly to apex; merge Cuts 4–5 into a single `0.85 s` dynamic follow shot (`≥60°` jump, `22°` roll) with `eff00000400` speedlines active from Cut 3 `kf 16` onward, and either cut away from `L1` cleanly or finish `L1`'s landing recovery.

---

#### 2. Resonance (`レゾナンス` | `act=109670`, `cmd=500`, `resonance.py`, 1P Wood Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `7.93 s` (`+37%` vs `5.80 s` — severely bloated) | **Timelines / Real Cuts:** `6 / 4` (2 `CONT-SPLIT`s: Cut 3 `0.1°`, Cut 4 `0.9°`) | **CTB Speed:** 5 jittery micro-varied speeds (`0.479`–`0.494`) | **SE:** `16` calls
- **Camera:** `Move=100%`, `MaxRoll=10.0°` (vs `25.6°`), `RealAngJump=46.5°` (vs `72.8°`), `RealDistRatio=1.31×`, **Zero shake** (`LookatShk=False, EyeShk=False`), **No speedlines**, `MoveStage=True`
- **Ball:** **`Aspect=1.0×` (ZERO squash/stretch anywhere)**, `PeakSpd4=45.4 u/4sf` (fastest custom shoot, still below vanilla `49.0` med), `PeakSpin4=158.3°/4sf`
- **Body:** `ActJ=8.61/22`, Share `Legs 54.2% / Arms 20.7% / Hair 8.4% / Core 16.6%`, Peaks **`FtSpd=6.5 u/4sf` (lowest of all 15 Shoots!)**, `Thg=78.1°`, `Kn=80.7°`, `Hair=7.1°` (synthetic)
- **Dead Space:** `StrictStill=0.0%`, `BodyLow=18.1%` (`1.35 s` frozen tail in Cut 5, plus **`4.07 s` of repetitive low-energy ground ball-rocking** across Cuts 0–3!)

**Phase-by-Phase Breakdown:**
1. **Prolonged Ground Rocking Buildup — Cuts 0–3 (`0.00–4.07 s`, `118 kf` across 4 cuts!):**
   - *Character:* Alternates tapping/rolling the ball gently back and forth on the turf (`Z 4.1↔5.9`, `Ball spd4 0.1–1.1 u/4sf`) using the exact same rhythmic foot-swap loop for **`4.07 full seconds` (`51%` of the entire move!)**. Waist shifts `±1.1 u`, knees cycle `53°↔142°`, `ActJ=10.1–11.5`.
   - *Camera / VFX:* Flat `Roll=0.0°` across all 4 cuts! Cut 1 jumps only `10.7°`; Cut 2 shifts `move_stage` to dusk stage (`[0, 2000, 0, 0]`, `48.7°`); **Cut 3 is a `0.1°` continuous split** continuing the exact same slow pull-out (`dist 45.2→55.6`). Resonance wave rings (`wave1`) pulse periodically.
   - *Interpretation:* While rhythmic footwork fits the musical/resonance theme, spending over `4.0 s` on nearly identical ground taps with `0°` camera roll and `1.0 u/4sf` ball drift violates vanilla's escalation principle (`Part 3.2` — vanilla builds anticipation in `1.0–1.5 s`, never `4.0 s` of unescalated repetition).
2. **Lift & Pivot Preparation — Cut 4 (`4.07–5.30 s`, `36 kf @ 0.487`, `CONT-SPLIT 0.9°`):**
   - *Character:* Pops the ball gently upward (`kf 11–14`, `Ball Y 4.1→13.1`, `2.6 u/4sf`), then pivots laterally (`X 0→11.5`, `Z 0.7→5.2`) while **locking `Chest=(0, 0)` completely rigid from `kf 20` onward** (`Chest deg/4sf = 0` for the entire rest of the move!).
   - *Camera:* Another continuous split (`0.9°`), `roll` nudges gently to `6.0°`.
3. **Wind-Up & Kick Execution — Cut 5 `kf 0–28` (`5.30–6.25 s`, Real Cut `46.5°`):**
   - *Character (Catastrophic Kick Mechanics):* Character runs an arc around the hovering ball (`kf 0–26`, `Waist 13–24°/4sf`, **`Chest = 0/0` completely locked, `Arms = 2–5°/4sf` nearly limp**). Right leg extends slowly over `kf 14–27` (`KnR 40°→0°` at `1–8°/4sf`!) and **actually *decelerates* into ball contact (`kf 27`: `tR=2°/4sf`, `kR=1°/4sf`, `FtSpd=6.5 u/4sf`!)**.
   - *Ball Contact & Hit-Stop:* At `kf 27` (`FtR-B=4.1 u`), **0-kf hit-stop**, **zero ball squash (`[1.0, 1.0, 1.0]`)**, **zero camera shake**. On `kf 28`, the ball teleports into `15.0 u/4sf` flight while the player's leg is barely moving (`tR=1°, kR=1°`)!
4. **Release, Follow-Through & Frozen Tail — Cut 5 `kf 28–78` (`6.25–7.93 s`, `50 kf`):**
   - *Character:* Mild `0.33 s` drift (`kf 28–38`), then **completely frozen (`0/0/0/0/0/0/0`, `aJ=1`, `7.1°` synthetic hair)** for `kf 39–78` (**`1.35 s`**).
   - *Ball:* Accelerates smoothly along a long linear path (`18.2→45.4 u/4sf`, `Z 30.7→758.1`)—the one genuine kinetic win—yet stays a rigid `[1.0, 1.0, 1.0]` sphere with zero speedlines and zero camera shake.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Severe failure.** Without the resonance wave VFX (`wave0/1`, `band1`), `Resonance` looks like 4 seconds of gentle keep-ball drills followed by a stiff-chested jog into the ball where the leg slows to `1°/4sf` at impact and the ball inexplicably rockets away on its own. Despite having the highest peak ball speed (`45.4 u/4sf`) in the custom set, it proves vanilla's core lesson (`Part 3.1/3.4`): **fast ball flight cannot create kick power if the character's kinetic chain is dead at contact.**

**Direct Vanilla Comparison (`Odin Sword 104110` / `Tiger Drive 104000`, Part 1.3–1.4):**
- `Tiger Drive` coils torso (`Chest`+`Waist` counter-rotation) and whips the kicking leg at `>100°/4sf` into a `6-kf` live hit-stop with `2.5×` squash and `lookat` shake; `Resonance` locks `Chest=(0,0)` for `2.63 s`, slows the kicking knee to `1°/4sf` at contact, uses `0-kf` hit-stop, `1.0×` squash, and zero shake.

**Dead-Space Audit (`109670` Resonance):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–3 (`0.00–4.07 s`) | `4.07 s` (excess `~2.5 s`) | Identical ground ball-tapping loop (`ball spd 0.1–1.1`), `Roll=0°`, Cut 3 is `0.1°` split | Pseudo-active repetition; zero escalation for half the move | Compact `1.0–1.5 s` setup with escalating tempo & `60°+` cuts (Part 3.2) | Compress Cuts 0–3 into 2 cuts totaling `1.6 s` with accelerating foot tempo and `≥65°` cut jump |
| Cut 4 (`4.07–5.30 s`) | `1.23 s` | `0.9°` `CONT-SPLIT`; slow pop (`2.6 u/4sf`) + stiff-chest circle (`Chest=0`) | Wastes a cut boundary and slows energy before climax | Decisive angle jump into wind-up crouch (Part 3.5) | Cut sharply (`≥70°`, `16°` roll) on pop; shorten to `0.70 s` with active torso coil |
| Cut 5 `kf 39–78` (`6.58–7.93 s`) | `1.35 s` | Character frozen (`0/0/0`, `aJ=1`, `7.1°` hair) while ball accelerates through empty dusk stage | Monolithic `2.63 s` cut with `1.35 s` frozen mannequin and zero speedlines | Separate dynamic ball-flight cut (`0.6–0.8 s`) with speedlines + `lookat` recoil (Part 3.3–3.5) | Split Cut 5 into kick/impact cut + `0.75 s` speedlined projectile cut (`≥70°` jump) |

**Scorecard (`109670` Resonance):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **2/10** | Zero transfer into ball: `Chest=(0,0)` locked for `2.63 s`, kicking leg decelerates to `1°–2°/4sf` at contact (`FtSpd 6.5`) |
| Physical weight and body mechanics | **3/10** | Rigid upper body in Cuts 4–5, mechanical ground tapping in Cuts 0–3, synthetic `7.1°` hair |
| Kick power | **2/10** | Decelerating leg tap, `0-kf` hit-stop, `1.0×` zero squash/stretch, zero shake—ball velocity (`45.4`) feels completely disconnected |
| Anticipation | **4/10** | Over-extended `4.07 s` ground buildup dulls tension instead of coiling energy |
| Timing and pacing | **3/10** | Bloated `7.93 s`, monolithic `2.63 s` Cut 5, 5 jittery CTB speeds (`0.479–0.494`), no slow-to-fast contrast at kick |
| Elimination of dead space | **3/10** | `1.35 s` frozen tail + `~2.5 s` redundant ground-tap padding |
| Animation continuity | **5/10** | Smooth transitions, but disconnected ball launch impulse on Cut 5 `kf 28` |
| Impact and follow-through | **2/10** | No hit-stop, no squash/stretch, no recoil, abrupt freeze at `kf 39` |
| Camera choreography | **3/10** | `0°` roll across first `4.07 s`, two `CONT-SPLIT`s (`0.1°`, `0.9°`), `10°` max roll, zero shake |
| Visual-effects synchronisation | **4/10** | Resonance rings/bands sync to taps/release, but no speedlines (`eff00000400`) and VFX masks dead kick |
| Adherence to vanilla animation principles | **2/10** | Violates duration, fixed speed, shake, speedlines, squash/stretch, whip chain, and cut contrast |

**Prioritized Correction Plan (`109670` Resonance):**
1. **Re-animate the Climax Kick (Cut 5 `kf 14–32`):** Unlock `Chest` (`rx/ry` counter-twist `±30°`) and `Arms` (`80–120°/4sf` whip). Pull kicking leg back to `ThgR +45° / KnR 115°` (`kf 18–23`), then snap through in `3 kf` (`kf 24–26`: `ThgR 110°/4sf`, `KnR 140°/4sf`, `FtSpd ≥ 25 u/4sf`) with `1-kf` waist→chest→leg whip lag.
2. **Add Live Hit-Stop, Squash-to-Stretch & Shake (Cut 5 `kf 26–32`):** Insert a `6-kf` (`0.20 s`) live hit-stop compressing ball to `[1.35, 1.35, 0.58]` (`2.33×`), flip to `[0.78, 0.78, 1.65]` on release with `lookat` shake (`8 kf`, `amp 3.0`) and `eff00000400` speedlines.
3. **Cut Bloat & Standardize Speed:** Lock all cuts to uniform `0.5` (or `0.25`) CTB speed. Trim Cuts 0–3 from `4.07 s` to `1.6 s` (two escalating cuts), eliminate both `CONT-SPLIT`s (`0.1°`, `0.9°`), add `18–24°` Dutch roll on climax, and split the ball flight into a crisp `0.75 s` final cut (`total ~5.2 s`).

---

#### 3. Crown Head (`クラウンヘッド` | `act=109710`, `cmd=494`, `crown_head.py`, 1P Earth Shoot, Shoot Block)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `4.80 s` (`-17%` vs `5.80 s` — snappy and compact) | **Timelines / Real Cuts:** `6 / 6` (`0` continuous splits!) | **CTB Speed:** **5 varying speeds** (`0.406, 0.5, 0.528, 0.65, 0.875`) | **SE:** `22` calls
- **Camera:** `Move=100%`, `MaxRoll=15.0°` (vs `25.6°`), `RealAngJump=32.7°` (Cut 1 `144.4°`!), `RealDistRatio=1.84×` (exceeds vanilla `1.64×`!), **Zero multi-frame shake** (`LookatShk=False, EyeShk=False`), **Speedlines played (`True`)**
- **Ball:** `Aspect=2.02×` (true squash-to-stretch flip: `[1.40, 1.40, 0.78] → [1.0, 1.0, 2.02]`), `PeakSpd4=30.2 u/4sf` (vs `49.0`), `PeakSpin4=325.3°/4sf`
- **Body:** `ActJ=11.61/22` (exceeds vanilla `9.85`!), Share `Legs 49.2% / Arms 30.2% / Hair 5.2% / Core 15.4%`, Peaks `FtSpd=15.8`, `Thg=80.9°`, `Kn=72.1°`, `Hair=12.5°` (synthetic `6–12°`)
- **Dead Space:** **`StrictStill=0.0%`, `BodyLow=0.0%`, `TotalDead=0.0%` (`0` low windows!)**

**Phase-by-Phase Breakdown:**
1. **Flick-Up Setup — Cut 0 (`0.00–1.11 s`, `27 kf @ 0.406`):**
   - *Character:* Steps in (`kf 1–10`), scoops ball skyward with right foot (`kf 10–13`, `FtR-B=4.2 u`, `Arms 56°/4sf`), and shifts into ready gaze as ball climbs (`Y 4.0→44.6`, `4.7 u/4sf`). `ActJ=10.85`.
   - *Camera / VFX:* Orbit + tilt up (`roll -7.0°`), `flick` VFX triggers cleanly at `kf 9`.
   - *Adherence:* Clean, purposeful opening with zero dead frames, though `kf 17–27` (`0.41 s`) of watching the ball rise could trim `~0.20 s` for snappier rhythm.
2. **Deep Crouch, Leap & Header Wind-Up — Cut 1 (`1.11–2.94 s`, `55 kf @ 0.5`, Real Cut `144.4°`, `2.00×`):**
   - *Character:* Compresses into a textbook vanilla-grade deep athletic crouch (`kf 5–12`: `Waist Y 12.5→7.9`, `KnL/R 115°/121°`, `Thg -115°/-104°`), explodes vertically (`kf 14–18`, `Arms 201°/4sf`, `KnL 72°/4sf`), rises smoothly to `Y=58.1` (`kf 42`) arching back (`Chest rx -32°`), then **snaps torso and head violently forward** (`kf 52–54`: `Waist 39°/4sf`, `Chest 43°/4sf`, `Arms 184°/4sf`, `Thg 81°/4sf`, `Chest rx -32°→+17°`)!
   - *Observable Flaw:* Waist, chest, arms, and thighs all peak simultaneously on `kf 52–53` (`0-kf` proximal-to-distal whip lag, slightly mechanical snap), and `kf 22–50` (`0.93 s`) spends extra time riding the full ascent arc.
   - *Camera:* Dramatic `144.4°` angle jump + `2.00×` pull-out, `roll +8°→-10°→+7.8°`, strong `dust0` takeoff burst and `spark` charge at `kf 53`.
3. **Header Contact & Hit-Stop — Cut 2 (`2.94–3.09 s`, `8 kf @ 0.875`, Real Cut `9.8°`, `0.84×`):**
   - *Observable Defect (CTB Speed Crush):* Authoring Cut 2 at **`speed=0.875`** compresses `8 kf` into only **`0.15 s`** (less than half of vanilla's `0.33–0.67 s` live hit-stop!). Moreover, the ball slides forward `5.2 u/4sf` during `kf 3–6` (`Z 36.0→41.1`) while squashing `[1.40, 1.40, 0.78]` (`1.80×`), and there is **zero multi-frame camera shake** (`LookatShk=False, EyeShk=False`).
4. **Release, Z-Stretch Flip & Grounded Landing — Cut 3 (`3.09–3.69 s`, `19 kf @ 0.528`, Real Cut `32.7°`, `1.84×`):**
   - *Character:* Executes a genuine downward landing arc (`Y 45.4→8.1` at `kf 15`) with real bilateral knee impact absorption (`KnL/R 12°→109°/110°` at `kf 14–15`) and rebound (`Y 8.1→10.0`) synced to `dust0`!
   - *Ball:* Snaps cleanly from pancake squash to Z-stretch `[1.0, 1.0, 2.02]` (`kf 2`) while accelerating from `6.7→15.7 u/4sf` (still slow during the launch cut).
5. **Projectile Flight — Cuts 4–5 (`3.69–4.80 s`, `43 kf @ 0.65`, Real Cuts `17.5°`, `37.5°`):**
   - *Ball / Camera:* Clean `p=[]` ball-only flight cuts (smartly avoiding frozen-player dead space!), accelerating to `27.4` then `30.2 u/4sf` (`spin 128°/4sf`). **However**, ball Z teleports backward at each cut (`Cut 3 end Z=146.5` → `Cut 4 kf 0 Z=-128.0` → `Cut 5 kf 0 Z=-107.0` — standard local-origin reset, fine visually if camera resets with it, though `roll` flattens to `0.0°` in Cut 5 and ball returns to rigid `[1.0, 1.0, 1.0]`).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Passes well above custom average.** Even without VFX, `Crown Head` reads as a grounded, athletic diving header: real `121°` crouch, powerful upward jump, clear arch-to-snap header whip, and authentic `110°` landing compression. What keeps it from true vanilla punch is the **complete absence of camera shake**, the **`0.15 s` speed-crushed hit-stop**, **flat synthetic `6–12°` hair**, and **`30.2 u/4sf` ball speed** (vs vanilla `49+`).

**Direct Vanilla Comparison (`Fire Tornado 100020` / `Bakunetsu Screw 104220`, Part 1.1–1.2):**
- *Strengths matching vanilla:* `4.80 s` total duration, `0%` dead space, `121°` crouch, `144.4°` cut jump, `2.02×` squash-to-stretch flip, speedlines enabled, active landing compression.
- *Gaps vs vanilla:* Vanilla maintains uniform CTB speed (`99.7%`), holds live hit-stop `0.33–0.67 s` with zero ball drift, bakes `lookat` shake on `96%` of Shoots, layers `30–155°/4sf` reactive hair drag (`27%` angular share vs `Crown Head`'s `5.2%`), and launches at `49+ u/4sf`.

**Dead-Space Audit (`109710` Crown Head):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 16–27` (`0.66–1.11 s`) | `0.45 s` | Player stands at `Y=12.5` shifting legs gently while ball slowly rises | Mild lull after flick-up before leap crouch | Immediate cut from flick to crouch takeoff (`Part 3.2`) | Trim Cut 0 by `6–8 kf` (`~0.25 s`) to cut directly into Cut 1 crouch |
| Cut 1 `kf 24–50` (`0.80–1.67 s`) | `0.87 s` | Player rides full ascent arc (`Y 34.8→58.1→53.7`) slowing to `aJ=3` at `kf 50` | Slightly elongated air hang before snap (`kf 50` brief lull `w/c=0/0`) | Spatial ellipsis or tightening wind-up tension (`Part 3.2/3.3`) | Trim `8–10 kf` (`~0.30 s`) from mid-ascent and keep chest/arms actively pulling back into `kf 51` |

*(No strict-still or body-low dead-space windows exist in `Crown Head`—best dead-space discipline among all 1P Shoots.)*

**Scorecard (`109710` Crown Head):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **8/10** | Deep `121°` crouch, crisp jump, full-body arch-to-header snap (`Chest -32°→+17°`), real `110°` landing cushion |
| Physical weight and body mechanics | **7/10** | High `11.61` actJ, grounded takeoff/landing; penalized for simultaneous joint peaks (no whip lag) and synthetic `5.2%` hair |
| Kick power | **6/10** | Good `2.02×` squash-to-stretch flip, but `0.15 s` rushed hit-stop, zero camera shake, and `30.2 u/4sf` ball ceiling blunt punch |
| Anticipation | **8/10** | Clear flick → deep crouch → full back-arch telegraph |
| Timing and pacing | **7/10** | Brisk `4.80 s`, `0` continuous splits; docked for 5 varying CTB speeds (`0.406–0.875`) crushing Cut 2 to `0.15 s` |
| Elimination of dead space | **9/10** | `0.0%` `StrictStill`, `0.0%` `BodyLow`, `0` low windows; clean `p=[]` ball-flight cuts |
| Animation continuity | **8/10** | Cohesive spatial flow from ground flick through header to landing; Cut 2 `0.875` speed shift creates brief cadence jolt |
| Impact and follow-through | **6/10** | Great squash-to-stretch flip + landing compression, undermined by zero shake and drifting ball during `0.15 s` hit-stop |
| Camera choreography | **6/10** | Great Cut 1 (`144.4°`, `2.0×`) and `1.84×` dist ratio; docked for zero shake, timid Cut 2 (`9.8°`), `15°` max roll, flat `0°` Cut 5 |
| Visual-effects synchronisation | **7/10** | Speedlines played, `flick`/`dust0`/`spark`/`ring` well-timed, `22` SE calls |
| Adherence to vanilla animation principles | **7/10** | Closest custom 1P Shoot to vanilla pacing/weight alongside `Death Bloom`; missing shake, fixed CTB speed, real hair, and `49+` ball speed |

**Prioritized Correction Plan (`109710` Crown Head):**
1. **Normalize CTB Speed & Lengthen Hit-Stop (Cut 2):** Lock all 6 cuts to uniform `0.5` CTB speed. Expand Cut 2 hit-stop from `0.15 s` to `0.33–0.40 s` (`10–12 kf @ 0.5`), pinning ball translation near `0.5 u/4sf` while deepening squash `[1.25, 1.25, 0.72] → [1.55, 1.55, 0.48]` (`3.2×`).
2. **Bake `lookat` Camera Shake & Boost Launch Speed:** Add alternating `lookat` shake (`amp 3.0`, `8–10 kf`) on Cut 2 contact (`kf 0–8`) and Cut 3 launch (`kf 0–4`). Increase Cut 3–5 ball velocity from `15.7→30.2` to `45→60 u/4sf` while maintaining `[0.82, 0.82, 1.65]` Z-stretch into Cut 4–5 and adding `18°–22°` Dutch roll on Cuts 2, 3, and 5.
3. **Add Whip Lag & Reactive Hair:** Stagger Cut 1 `kf 51–54` so `Waist` peaks `1 kf` before `Chest`/`Head`, and replace synthetic `6–12°` hair with reactive `50–110°/4sf` snap-back trailing `+2 kf` behind the crouch, jump, header, and landing.

---

#### 4. Zeal Beyond (`ゼアルビヨンド` | `act=109730`, `cmd=492`, `zeal_beyond.py`, 1P Fire Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `8.19 s` (`+41%` vs `5.80 s` — severely bloated!) | **Timelines / Real Cuts:** `8 / 8` | **CTB Speed:** uniform `0.5` | **SE:** `35` calls
- **Camera:** `Move=96.3%` (frozen in Cuts 3 & 5!), **`MaxRoll=3.0°` (essentially flat horizon vs vanilla `25.6°`!)**, `RealAngJump=32.4°`, `RealDistRatio=2.27×`, **Zero shake** (`LookatShk=False, EyeShk=False`), Speedlines played (`True`), `MoveStage=True`
- **Ball:** **`Aspect=1.0×` (ZERO squash/stretch)**, **`PeakSpd4=14.8 u/4sf` (3.3× slower than vanilla `49.0`!)**, `PeakSpin4=112.4°/4sf`
- **Body:** `ActJ=7.89/22` (below vanilla `9.85`), Share `Legs 40.3% / Arms 32.0% / Hair 10.9% / Core 16.7%`, Peaks `FtSpd=8.4`, `Thg=67.0°`, **`Kn=150.0°`** (sharp 2-kf snap!), `Hair=7.1°` (synthetic)
- **Dead Space:** `StrictStill=0.0%`, `BodyLow=22.0%` (`3` windows totaling `1.60 s` + `1.10 s` stiff floating Cut 3 + `0.43 s` dead-zone hit-stop)

**Phase-by-Phase Breakdown:**
1. **Sluggish Jog Setup — Cuts 0–1 (`0.00–2.13 s`, `64 kf @ 0.5`):**
   - *Character:* Slow, tiny-stride dribble jog (`Z -18.6→-2.0`, `ball spd 0.2–1.0 u/4sf`, knees only `31°–68°`, waist `1–2°/4sf`) lasting **`2.13 full seconds`**.
   - *Camera:* Flat `0°–3°` roll, slow drift (`eSpd4 0.5–2.8`), timid `25.5°` jump into Cut 1.
2. **Stop, Charge & Jump Takeoff — Cut 2 (`2.13–3.27 s`, `34 kf @ 0.5`, `32.4°`, `3.81×`):**
   - *Character:* Stops dribbling (`kf 0–15`), raises arms (`kf 17–23`, `127°/4sf`), crouches (`kf 24–30`, `Kn 92°/89°`, **`Arms=0°` locked rigid from `kf 26–34`**), and jumps (`kf 32–34`, `Y 9.8→14.7`, `Kn 66°/4sf`).
3. **Stiff Straight-Legged Levitation — Cut 3 (`3.27–4.37 s`, `33 kf @ 0.5`, `10.3°`):**
   - *Observable Defect:* Character floats vertically (`Y 18.0→64.3`) for **`1.10 s`** with **`Arms=0/0/0` across ALL 33 frames**, `Waist/Chest=0/0` from `kf 19–33`, and `aJ=1–3` (`Thg/Kn 1–3°`)! Meanwhile the **camera freezes completely dead (`eSpd4=0.0`) on `kf 30–33`** while `crown` VFX appears.
4. **Hover Pose & Slow Turn — Cut 4 (`4.37–5.17 s`, `24 kf @ 0.5`, `7.5°`, `move_stage`):**
   - *Character:* `BodyLow` for `kf 1–9` (`0.30 s`, `w/c/arm=0/0/0`), then slowly swings arms (`kf 17–24`, `109°/4sf`) at `Y=66.1` while ball sits nearly motionless (`0.1–0.4 u/4sf`).
5. **Aerial Kick & Dead-Zone Hit-Stop — Cut 5 (`5.17–6.90 s`, `52 kf @ 0.5`, Real Cut `73.3°`, `Roll=0.0°`):**
   - *Good Moment:* Wind-up (`kf 6–18`) coils right thigh to `-98°` / `KnR 111°`, then snaps into full extension over **`2 kf` (`kf 20–21`: `KnR 75°→0°`, `150°/4sf`, `ThgR 67°/4sf`, `FtR-B=4.9 u`)**!
   - *Ruined Immediately After:* From **`kf 22–34` (`13 kf = 0.43 s`!)**, the kick hits a dead-zone hit-stop where **the camera is 100% FROZEN (`eSpd4=0.0` for 9 straight frames `kf 26–34`!)**, **ball squash is `1.0×` (ZERO deformation!)**, ball drifts lazily forward (`Z 12.0→13.6`, `0.4 u/4sf`, spinning a constant `37°`), and there is **zero camera shake**!
6. **Glacial Ball Flight & Frozen Tail — Cut 5 `kf 35–52` + Cuts 6–7 (`6.33–8.19 s`, `56 kf`):**
   - *Ball:* Releases at `Cut 5 kf 35` at a **completely flat, un-accelerating `14.8 u/4sf`** (constant `14.8` on every single frame from `Cut 5 kf 35` to `Cut 7 kf 23` — `2.33 s` of slow linear coasting with `[1.0, 1.0, 1.0]` scale and `Roll=0.0°`!).
   - *Character:* Freezes completely dead (`0/0/0`, `aJ=1`, `7.1°` synthetic hair) from `Cut 5 kf 50` through ALL of Cuts 6–7 (**`1.37 s`**).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Fails heavily.** Without fire/sky/crown VFX, `Zeal Beyond` spends `4.3 s` jogging slowly and levitating upright like an elevator (`Arms=0`), delivers one genuinely sharp 2-frame knee snap, immediately kills all energy in a static camera + zero-squash hit-stop, and launches a `14.8 u/4sf` foam-ball lob across flat `0°` horizon framing.

**Direct Vanilla Comparison (`Fire Tornado 100020` / `Meteor Blade 100500`, Part 1.1 & 1.6):**
- `Meteor Blade` cuts straight over ascent dead space, tilts camera `28°+`, layers `lookat` shake + heavy squash, and rockets the ball down; `Zeal Beyond` animates `1.90 s` of stiff vertical float (Cuts 3–4), caps roll at `3.0°`, freezes camera during hit-stop, omits squash and shake, and launches at `30%` of vanilla's median speed.

**Dead-Space Audit (`109730` Zeal Beyond):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–1 (`0.00–2.13 s`) | `2.13 s` | Tiny-stride jog (`ball spd 0.2–1.0`, `Roll ≤ 3°`) | Far too long for low-energy buildup | `0.8–1.2 s` dynamic sprint/pop (`Part 3.2`) | Collapse Cuts 0–1 into one `0.90 s` brisk run-up |
| Cut 3 `kf 14–33` (`3.73–4.37 s`) | `0.67 s` | Straight-legged float (`Arms=0`, `aJ=1–3`), camera freezes `kf 30–33` | Elevator-like levitation with dead camera stop | Spatial ellipsis cut directly to aerial apex (`Part 3.2`) | Cut straight from Cut 2 takeoff crouch to Cut 4/5 aerial wind-up (saves `1.10 s`) |
| Cut 4 `kf 1–9` (`4.40–4.67 s`) | `0.30 s` | `BodyLow` hover (`w/c/arm=0/0/0`), `7.5°` timid cut | Unmotivated hover gap before wind-up | Continuous momentum from leap into coil (`Part 3.6`) | Remove hover delay; start torso/arm coil on `kf 0` |
| Cut 5 `kf 26–34` (`6.03–6.30 s`) | `0.30 s` | Camera frozen `eSpd4=0.0`, `1.0×` zero squash, no shake | Dead-zone hit-stop stalls the good `kf 21` knee snap | Live `5–8 kf` hit-stop with camera push + `lookat` shake + deepening squash (`Part 3.4`) | Shorten hit-stop to `7 kf` (`0.23 s`), keep camera pushing in + `lookat` shake + `2.5×` squash |
| Cut 5 `kf 50`–Cut 7 `kf 23` (`6.83–8.19 s`) | `1.37 s` | Body frozen `0/0/0` (`aJ=1`), ball coasts flat `14.8 u/4sf`, `Roll=0°` | Sluggish, un-accelerating projectile with frozen player | `0.7–0.9 s` `50+ u/4sf` Z-stretched flight with `20°+` roll (`Part 3.4–3.5`) | Merge Cuts 6–7 into one `0.75 s` shot, boost ball to `55 u/4sf` + `[0.75, 0.75, 1.8]` stretch, hide `L1` |

**Scorecard (`109730` Zeal Beyond):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **4/10** | Crisp `150°/4sf` knee snap at Cut 5 `kf 21`, completely disconnected from stiff `Arms=0` float and flat `14.8 u/4sf` launch |
| Physical weight and body mechanics | **4/10** | Low `7.89` actJ, weightless straight-legged Cut 3 levitation (`Arms=0` all 33 kf), synthetic `7.1°` hair |
| Kick power | **3/10** | Zero ball squash (`1.0×`), zero shake, frozen hit-stop camera, glacial `14.8 u/4sf` flat launch |
| Anticipation | **4/10** | `4.37 s` of slow jog + elevator float dissipates tension rather than building it |
| Timing and pacing | **3/10** | Severely bloated `8.19 s` (`+41%`), prolonged flat flight (`2.33 s`), uniform slow cadence |
| Elimination of dead space | **3/10** | `22.0%` `BodyLow` + `1.10 s` stiff float + `0.30 s` frozen hit-stop camera |
| Animation continuity | **4/10** | Abrupt stalls between jog, elevator float, hover, and dead hit-stop |
| Impact and follow-through | **3/10** | Good `kf 21` leg snap negated by `13-kf` zero-squash/frozen-camera hold and `14.8` floaty release |
| Camera choreography | **3/10** | **`MaxRoll=3.0°`**, zero shake, frozen camera in Cuts 3 & 5, timid `7.5°`/`10.3°` cuts |
| Visual-effects synchronisation | **6/10** | Speedlines played, `35` SE calls, `release`/`tail`/`flow0` aligned to Cut 5—but VFX is forced to carry flat kinematics |
| Adherence to vanilla animation principles | **3/10** | Uniform `0.5` speed & speedlines only; fails duration, roll, shake, squash, launch speed, and ellipsis |

**Prioritized Correction Plan (`109730` Zeal Beyond):**
1. **Cut `~2.6 s` of Bloat (`8.19 s → ~5.6 s`):** Collapse Cuts 0–1 into a single `0.90 s` sprint-setup; apply vanilla spatial ellipsis to cut straight from Cut 2 crouch/takeoff to Cut 4/5 aerial wind-up (deleting the stiff `1.10 s` elevator float in Cut 3); merge Cuts 6–7 into one `0.75 s` projectile cut.
2. **Rescue the Cut 5 Impact:** Keep the sharp `kf 20–21` knee extension, compress hit-stop to `7 kf` (`0.23 s`) with progressive ball squash `[1.45, 1.45, 0.52]` (`2.79×`), continuous camera push-in (`eSpd4 ≥ 4.0`), and baked `lookat` shake (`amp 3.5`, `9 kf`).
3. **Fix Ball Velocity & Camera Energy:** Flip ball on `kf 29` release to `[0.75, 0.75, 1.85]` at **`55–65 u/4sf`** (not `14.8`), tilt Dutch roll to `18°–26°` across Cuts 2, 5, and 6, and add reactive `40–100°/4sf` hair drag.

---

#### 5. Gindan Meteor (`ぎんだんメテオ` | `act=109750`, `cmd=490`, `gindan_meteor.py`, 1P Earth Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `7.38 s` (`+27%` vs `5.80 s`) | **Timelines / Real Cuts:** `9 / 5` (**4 `CONT-SPLIT`s**: Cut 2 `0.6°`, Cut 3 `1.8°`, Cut 5 `1.5°`, Cut 6 `0.7°`) | **CTB Speed:** **8 different CTB speeds across 9 cuts** (`0.328, 0.375, 0.438, 0.5, 0.562, 0.625, 0.641, 0.812`)! | **SE:** `13` calls
- **Camera:** `Move=100%`, `MaxRoll=14.0°` (vs `25.6°`), `RealAngJump=63.8°` (Cut 4 `155.3°`!), `RealDistRatio=1.28×`, **`LookatShk=True`, `EyeShk=True`**, **Speedlines played (`True`)**
- **Ball:** `Aspect=2.36×` (true squash-to-stretch flip: `[1.25, 1.25, 0.59] → [0.78, 0.78, 1.83]`), `PeakSpd4=25.8 u/4sf` (during ascent; **climax launch peaks at only `19.0` and DECELERATES to `11.0 u/4sf`!**), `PeakSpin4=278.7°/4sf`
- **Body:** `ActJ=7.33/22` (below vanilla `9.85`), Share `Legs 28.6% / Arms 21.3% / Hair 20.3% / Core 29.8%` (**real reactive hair `46.4°/4sf`!**), Peaks `FtSpd=26.8`, `Thg=82.9°`, `Kn=68.6°`
- **Dead Space:** `StrictStill=2.9%`, **`BodyLow=28.5%`** (`3` windows totaling `1.69 s` + `1.94 s` tucked ascent)

**Phase-by-Phase Breakdown:**
1. **Hop, Ground Stomp & Super-Launch — Cuts 0–1 (`0.00–1.47 s`, `30 kf @ 0.375 / 0.328`, Real Cut `13.0°`):**
   - *Character:* Quick hop (`Cut 0`, `Kn 90°→12°`), lands on/beside ball (`Cut 1 kf 5–15`) compressing into a genuine deep **`121°/115°` crouch** (`Waist Y 14.3→7.4`), then explodes skyward (`kf 16–22`: `Arms 119°/4sf`, `Y 7.4→38.2`, ball rockets upward `14.5 u/4sf`, `blast` VFX + `lookat`/`eye` shake).
   - *Adherence:* Authentic grounded weight (`Part 3.1`), real `1.34×` ground-compression ball squash on `kf 6`.
2. **Real-Time Ascent & Apex Drift — Cuts 2–3 (`1.47–3.41 s`, `78 kf @ 0.562 / 0.812`, TWO `CONT-SPLIT`s `0.6°` & `1.8°`):**
   - *Observable Flaw (Missing Spatial Ellipsis):* For **`1.94 full seconds`**, the player and ball ride together from `Y=51.1` all the way to `Y=308.3` in one unbroken tucked pose (`Thg/Kn/Waist/Chest = 0–2°/4sf`, `aJ=1–5`, `BodyLow 12/41` in Cut 3 `kf 21–31` as speed slows from `25.8` to `0.1 u/4sf`!). Only arms briefly swing (`Cut 2 kf 33–36`).
3. **Aerial Wind-Up Hang — Cuts 4–5 (`3.41–4.95 s`, `52 kf @ 0.641 / 0.5`, Real Cut `155.3°` then `CONT-SPLIT 1.5°`):**
   - *Character:* Slowly opens into an aerial scissor-wind-up (`ThgR -50°→+75°`, `Chest ry -2°→-24°`) over **`1.53 s`** at `2–12°/4sf` (Cut 5 drops to `aJ=1` at `kf 17–18`). Camera tilts to `-14.0°` while `gather` VFX charges.
4. **Climax Strike, Hit-Stop & Launch — Cut 6 (`4.95–5.71 s`, `20 kf @ 0.438`, `CONT-SPLIT 0.7°`):**
   - *Kick:* Right leg whips forward (`kf 1–4`: `ThgR +59°→-67°`, `83°/4sf`, `KnR 69°/4sf`, `Arms 108°/4sf`, `FtR-B=3.3 u`).
   - *Hit-Stop (`kf 5–8`, `0.15 s`):* Compresses ball to `[1.22, 1.22, 0.62] → [1.25, 1.25, 0.59]` (`2.12×`), **but `kf 6–7` are 2 strict-still frozen body frames (`0/0/0/0/0/0/0`, `aJ=0`)** before `kf 8` pops hair `46.4°`.
   - *Release (`kf 10–20`):* **Great visual craft on scale & shake:** instant 90° squash-to-stretch flip (`[1.25, 1.25, 0.59] → [0.78, 0.78, 1.83]` = `2.36×`), genuine `lookat`+`eye` shake (`kf 10–11`), and lively body follow-through recoil (`Waist 22°/4sf`, `ThgR -75°→-156°`). **CRITICAL DEFECT:** Launch speed peaks at only **`17.7 u/4sf` (`kf 13–14`) and then DECELERATES to `14.8 u/4sf` by `kf 20`!**
5. **Decelerating Meteor Dive & Frozen Shooter — Cuts 7–8 (`5.71–7.38 s`, `59 kf @ 0.625 / 0.562`, Real Cuts `56.8°`, `70.8°`):**
   - *Observable Defects:* Character hangs frozen at `Y=288.0` (`0/0/0/0/0/0/0`, only `23–26°` hair flutter) for `Cut 7 kf 9–26` (`0.48 s`) and ALL of `Cut 8` (`0.98 s`, `33/33` `BodyLow` — **`1.46 s` frozen**). Worse, the meteor ball **decelerates across Cut 7 (`19.0→13.8 u/4sf`) and drops to `11.0 u/4sf` in Cut 8 `kf 5–7`**, only creeping back to `19.7 u/4sf` at `kf 31`—while shrinking to `[0.46, 0.46, 0.46]` in Cut 7 `kf 25` then popping back to `[1.0, 1.0, 1.0]` in Cut 8 `kf 0`!

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Mixed (high craft ceiling sabotaged by pacing & velocity):** Cuts 0–1 and Cut 6 show genuine vanilla instincts—`121°` crouch, `20.3%` real hair, `2.36×` squash-to-stretch flip, and real `lookat`+`eye` shake. Without VFX, however, the move drags across `3.47 s` of slow space-ascent/hover (Cuts 2–5), suffers 8 jarring CTB speed changes, and **visually loses all meteoric force when the kicked ball slows down from `19.0` to `11.0 u/4sf`**!

**Direct Vanilla Comparison (`Meteor Blade 100500`, Part 1.6):**
- `Meteor Blade` shares the exact space-launch-into-overhead-meteor-strike concept (`vanilla_ie3_animation_analysis.md`, Case Study 6). `Meteor Blade` skips dead ascent via bold spatial ellipsis, keeps uniform CTB speed (`0.25`), and rockets the meteor downward at accelerating high velocity; `Gindan Meteor` shows the entire `Y=51→308` elevator climb across 2 continuous splits, mutates CTB speed 8 times, and decelerates its meteor mid-dive.

**Dead-Space Audit (`109750` Gindan Meteor):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 2–3 (`1.47–3.41 s`) | `1.94 s` | Tucked ascent `Y 51→308` across two `CONT-SPLIT`s (`0.6°`, `1.8°`), `BodyLow` `kf 21–31` | Shows linear travel in real time with rigid tucked limbs (`aJ=1–5`) | Spatial ellipsis (`Meteor Blade`, Part 1.6 & 3.2): cut straight to apex | Compress Cuts 2–3 into one `0.55 s` explosive launch cut, then hard-cut to apex |
| Cut 5 (`4.11–4.95 s`) | `0.83 s` | `CONT-SPLIT 1.5°`, ultra-slow drift (`2–6°/4sf`, `aJ=1` at `kf 17–18`) | Redundant extension of Cut 4 wind-up without reframing | `0.6–0.9 s` escalating coil (`Part 3.2`) | Merge Cuts 4–5 into one `0.80 s` intensifying wind-up, cut (`≥70°`) directly into Cut 6 kick |
| Cut 6 `kf 6–7` (`5.18–5.22 s`) | `0.08 s` | `2 kf` strict-still body (`0/0/0`, `aJ=0`) in middle of hit-stop | Brief robotic pop inside otherwise solid hit-stop | Continuous pushing tension during hit-stop (`Part 3.4`) | Keep hip/knee driving `3–6°/4sf` through `kf 5–8` |
| Cut 7 `kf 9`–Cut 8 `kf 33` (`5.95–7.38 s`) | `1.46 s` | Player frozen (`0/0/0`) while meteor decelerates (`19.0→11.0 u/4sf`) | Drags out slow, weakening meteor dive across 2 cuts | Fast accelerating `55–120 u/4sf` meteor dive (`0.7–0.9 s`, Part 3.4) | Merge Cuts 7–8 into one `0.80 s` cut, accelerate meteor continuously `35→75 u/4sf` with sustained Z-stretch |

**Scorecard (`109750` Gindan Meteor):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Great `121°` launch crouch and solid Cut 6 kick recoil, undermined by `1.94 s` dead climb and decelerating post-kick ball |
| Physical weight and body mechanics | **6/10** | Genuine `121°` crouch, real reactive hair (`20.3%`, `46.4°`), authentic recoil; hurt by low `7.33` avg actJ across Cuts 2–3, 7–8 |
| Kick power | **5/10** | `2.36×` squash-to-stretch flip + `lookat`/`eye` shake are strong, but `17.7→11.0 u/4sf` decelerating launch destroys impact force |
| Anticipation | **6/10** | Deep ground crouch works well; aerial hang (`Cuts 4–5`, `1.53 s`) over-stretches tension |
| Timing and pacing | **4/10** | Bloated `7.38 s`, **8 different CTB speeds** (`0.328–0.812`), 4 continuous splits |
| Elimination of dead space | **4/10** | `28.5%` `BodyLow` (`1.69 s`) + `1.94 s` tucked ascent travel |
| Animation continuity | **5/10** | Frequent CTB speed shifts + Cut 7→8 ball scale pop (`0.46→1.0`) disrupt flow |
| Impact and follow-through | **6/10** | Proper squash-to-stretch flip, shake, and leg follow-through; docked for `2-kf` hit-stop freeze and decelerating ball |
| Camera choreography | **6/10** | Strong Cut 4 (`155.3°`), `lookat`+`eye` shake, `100%` moving; penalized for 4 `CONT-SPLIT`s and `14°` max roll |
| Visual-effects synchronisation | **7/10** | Speedlines played, `blast`/`gather`/`wakeL0` aligned cleanly to takeoff, charge, and dive |
| Adherence to vanilla animation principles | **5/10** | Hits vanilla shake, speedlines, hair, crouch, and squash-to-stretch; violates fixed CTB speed, ellipsis, and ball launch velocity |

**Prioritized Correction Plan (`109750` Gindan Meteor):**
1. **Unify CTB Speed & Cut `~2.2 s` via Spatial Ellipsis (`7.38 s → ~5.2 s`):** Lock all cuts to uniform `0.5` CTB speed. Shorten Cuts 2–3 into a `0.55 s` takeoff-blast cut, merge Cuts 4–5 into a `0.80 s` coil cut, and replace the Cut 5→6 `0.7°` split with a real `≥65°` kick cut (`24°` Dutch roll).
2. **Invert the Ball Velocity Curve (Cuts 6–8):** Eliminate smoothstep easing on the kicked ball so it launches at `35 u/4sf` on Cut 6 `kf 11` and **accelerates monotonically to `70–85 u/4sf`** across a single `0.80 s` final dive cut—maintaining `[0.78, 0.78, 1.80]` elongation with zero `0.46→1.0` scale pop.
3. **Keep Hit-Stop Live:** Replace the 2 strict-still frames (`Cut 6 kf 6–7`) with micro-pushing hip/leg tension (`4–6°/4sf`).

---


#### 6. Multiply Drive (`マルチプライドライブ` | `act=109760`, `cmd=489`, `multiply_drive.py`, 1P Wood Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `6.86 s` (`+18%` vs `5.80 s`) | **Timelines / Real Cuts:** `8 / 8` (`100%` real cuts—zero `CONT-SPLIT`s!) | **CTB Speed:** **7 different CTB speeds across 8 cuts** (`0.344, 0.5, 0.562, 0.625, 0.75, 0.812, 0.875`) | **SE:** `14` calls
- **Camera:** `Move=99.6%`, `MaxRoll=17.0°` (vs `25.6°`), `RealAngJump=73.4°` (`127.3°`, `157.0°`, `73.4°`, `107.8°`), `RealDistRatio=1.32×`, **`LookatShk=True`, `EyeShk=True`**, **Speedlines played (`True`)**
- **Ball:** `Aspect=2.35×` (`[9.97, 9.97, 4.48]` compressed giant ball → `[1.0, 1.0, 2.35]` stretched shot!), `PeakSpd4=29.2 u/4sf` (Cut 6; **drops to `18.4 u/4sf` in Cut 7!**), `PeakSpin4=206.7°/4sf`
- **Body:** **`ActJ=11.97/22`** (beats vanilla `9.85`!), Share `Legs 48.7% / Arms 22.0% / Hair 13.2% / Core 16.1%` (**real reactive hair `62.6°/4sf`**), Peaks `FtSpd=19.6`, `Thg=117.6°`, `Kn=119.4°`
- **Dead Space:** `StrictStill=1.3%`, `BodyLow=20.3%` (`2` windows in Cuts 6–7 totaling `0.77 s` + two brief mid-Cut 3 freezes)

**Phase-by-Phase Breakdown:**
1. **Escalating Keepy-Uppy Doubling — Cuts 0–2 (`0.00–2.55 s`, `31/28/33 kf @ 0.5625 / 0.625 / 0.625`, Real Cuts `127.3°`, `157.0°`):**
   - *Character & Ball:* Three crisp alternating-foot juggles (`Cut 0 kf 13` right foot `FtR-B=5.1`, ball doubles `[1.0]→[2.0]` with `1.4×` squash `[1.12, 0.80, 1.10]`; `Cut 1 kf 10` left foot `FtL-B=7.1`, doubles `[2.0]→[4.0]` with `lookat`+`eye` shake; `Cut 2 kf 17` right foot `FtR-B=10.9`, doubles `[4.0]→[8.0]`). Whole-body coordination is genuinely lively (`ActJ=13.5–13.7`, `0` low frames, alternating hip sway, `20–32°` hair bounce).
   - *Adherence:* Strong escalating 3-beat rhythm (`Part 2.2` & `3.1`) with bold `127.3°` and `157.0°` cuts (`Part 3.6`). Note Cut 2 drops shake entirely (`lookat=0, eye=0`) even though the `4×→8×` juggle is supposed to feel heavier than `2×→4×`.
2. **Prolonged Ground Charge Under Giant Ball — Cut 3 (`2.55–4.63 s`, `43 kf @ 0.3438`, Real Cut `73.4°`):**
   - *Observable Flaw:* CTB speed plunges to `0.3438`, stretching Cut 3 to **`2.08 s` (`30%` of the entire move!)** while the `8×`-scale ball slowly climbs to apex `Y=108.5` (`spd4=3.3→0.3→1.6`). `L1` performs three separate arm/stance gestures separated by **two strict-still dead beats**: `kf 10` (`0.48 s`, `0/0/0/0/0/0/0`, `aJ=0`) and `kf 28` (`1.36 s`, `0/0/0/0/0/0/0`, `aJ=0`), plus slow `kf 12–20` (`aJ=9–17`, `4–6°` waist) and `kf 40–43` (`aJ=8–16`, `1–3°` waist). Five SE calls (`kf 15, 23, 38, 76, 105`) and `shock` VFX (`14/14` parts) try to sustain tension across an overlong charge.
3. **Deep Crouch & Explosive Leap — Cut 4 (`4.63–5.14 s`, `23 kf @ 0.75`, Real Cut `107.8°`):**
   - *Character:* Drops into an exemplary deep **`120°/112°` crouch (`kf 8–9`, `Waist Y 11.3→8.0`)**, then springs into the air (`kf 10–15`: `KnL 119°/4sf`, `ThgL 115°/4sf`, `Arms 107°/4sf`, `Waist Y 8.0→22.5`, `ThgR` cocked back to `+75°`).
   - *Camera Flaw:* On `kf 0–7` (`0.16 s`), the camera eye is **parked completely motionless (`eSpd4=0.0`, `Dist=64.5`, `Pitch=-49.4°`)** while only roll ticks (`-2.8°→-3.8°`), then suddenly accelerates to `20.7` on `kf 13`.
4. **Aerial Climax Strike, Giant-to-Normal Compression & Release — Cut 5 (`5.14–5.74 s`, `18 kf @ 0.5`, Real Cut `16.5°`):**
   - *Kick (`kf 1–6`):* Right leg whips from `ThgR +70° → -87°` (`118°/4sf` at `kf 4`), `KnR 109°→28°` (`76°/4sf`), `Waist 25°/4sf`, driving into the descending `8×` ball (`kf 6`, `lookat`+`eye` shake `7.7/11.7`). Note camera eye is again parked `eSpd4=0.0` for `kf 0–2` (`0.07 s`).
   - *Hit-Stop & Compression (`kf 6–11`, `0.20 s`):* Conceptually inventive—the `8×` ball squashes flat `[9.97, 9.97, 4.48]` (`2.23×`) at `kf 9` and crushes back down to `[1.0, 1.0, 1.0]` at `kf 11` (`FtR-B=4.8 u`). **Defect:** `kf 7–8` (`0.07 s`) are **2 strict-still frozen frames (`0/0/0/0/0/0/0`, `aJ=0`)** right after contact, interrupting kinetic drive.
   - *Release (`kf 12–18`):* Snaps into `[1.0, 1.0, 2.35]` stretch (`2.35×`), speedlines fire (`TP kf 22`), `eye` whip hits `30.6`, ball jumps to `19.4→23.0 u/4sf`, and `L1` follows through cleanly (`ThgR -106°→-142°`, `Waist 26°/4sf`).
5. **Landing Cushion & Decelerating Finish — Cuts 6–7 (`5.74–6.86 s`, `39/17 kf @ 0.8125 / 0.875`, Real Cuts `21.3°`, `42.5°`):**
   - *Character:* Cut 6 opens with a great grounded landing cushion (`kf 0–8`: `Waist Y 15.0→9.8`, `KnR 30°→78°`), then **freezes rigid (`0/0/0/0/0/0/0`, only `30–33°` hair flutter)** from `Cut 6 kf 18` through ALL of `Cut 7` (`0.45 s + 0.32 s = 0.77 s`).
   - *Ball Velocity Regression:* Cut 6 delivers solid accelerating flight (`28.6→29.2 u/4sf`, `192°` spin) as camera pulls wide (`Dist 224→510`), **but Cut 7 (`0.875` speed) inexplicably drops ball speed from `29.2` down to a constant `18.4 u/4sf`** (a `-37%` slowdown right on the final close-up!).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Above average (`6.5/10` feel without VFX):** One of the most physically animated 1P Shoots in the custom roster. The 3-juggle buildup, `120°` leap crouch, `118°` aerial whip, giant-ball compression, and Cut 6 landing cushion genuinely read as athletic football movement even with VFX stripped. The momentum breaks only during the over-long `2.08 s` Cut 3 stall, the `2-kf` hit-stop freeze, and the jarring `-37%` ball slowdown in Cut 7.

**Direct Vanilla Comparison (`Bakunetsu Storm 100730` & `Dragon Crash 100450`, Parts 1.2 & 1.3):**
- Like `Bakunetsu Storm` (`Part 1.2`), `Multiply Drive` pairs an escalating setup with an athletic jump-volley and a true squash-to-stretch release (`2.35×`). Unlike vanilla—which holds fixed CTB speed (`0.5`), cuts cleanly to apex without a 2-second ground stall, and accelerates through the final shot (`44–62 u/4sf`)—`Multiply Drive` juggles **7 different CTB speeds**, parks the camera at the start of Cuts 4–5, and slows the projectile in its closing cut.

**Dead-Space Audit (`109760` Multiply Drive):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 3 `kf 10–21` & `kf 28–33` (`3.03–4.10 s`) | `1.07 s` (in `2.08 s` cut) | `0.344` slow-mo charge under floating `8×` ball; 2 strict-still pauses (`kf 10`, `kf 28`, `aJ=0`) | Over-extends setup by >1 full second; pauses interrupt rising buildup | `0.7–1.0 s` continuous power-gather (`Part 3.2`) | Trim Cut 3 from `2.08 s` to `1.05 s` at `0.5` CTB speed; delete `kf 10` & `kf 28` freezes so one continuous surge drives into Cut 4 |
| Cut 4 `kf 0–7` & Cut 5 `kf 0–2` (`4.63–4.79 s`, `5.14–5.21 s`) | `0.23 s` | Camera eye parked motionless (`eSpd4=0.0`) at cut openings | Dead camera at transition dulls cut energy (`Part 3.6`: `100%` moving) | Immediate velocity on `kf 1` (`Part 3.6`) | Give camera `eSpd4 ≥ 4.0` push-in / arc from `kf 0→1` on both cuts |
| Cut 5 `kf 7–8` (`5.37–5.41 s`) | `0.07 s` | `2 kf` strict-still body (`0/0/0`, `aJ=0`) inside hit-stop | Brief robotic freeze right after foot meets giant ball | Alive tension crawl during hit-stop (`Part 3.4`) | Keep hip/knee driving `+3–5°/4sf` through `kf 6–10` as ball compresses |
| Cut 6 `kf 18`–Cut 7 `kf 17` (`6.11–6.86 s`) | `0.77 s` | Shooter body `0/0/0` rigid (`hair` only) while Cut 7 slows ball `29.2→18.4 u/4sf` | Post-landing statue + decelerating final shot bleed climax momentum | Continuous follow-through or ball-focused accelerating finish (`Part 3.4`) | Add subtle torso breathing/step settle in Cut 6 `kf 18–39`; accelerate Cut 7 ball to **`45–55 u/4sf`** |

**Scorecard (`109760` Multiply Drive):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **7/10** | Crisp 3-beat keepy-uppy escalation, deep `120°` leap crouch, `118°` aerial kick, real Cut 6 landing; docked for Cut 3 stall & Cut 7 slowdown |
| Physical weight and body mechanics | **8/10** | Strongest all-around athletic body work among 1P Shoots (`ActJ=11.97`, `Legs 48.7%`, real `62.6°` hair, genuine landing weight) |
| Kick power | **7/10** | Great `2.35×` giant-to-stretched compression flip + `lookat`/`eye` shake; capped by `29.2→18.4 u/4sf` ball velocity regression |
| Anticipation | **7/10** | Juggle doubling + deep `120°` crouch telegraph the finale cleanly; Cut 3 over-holds anticipation past its peak |
| Timing and pacing | **5/10** | `6.86 s` (`+18%`), bloated `2.08 s` Cut 3, and **7 varying CTB speeds** (`0.344–0.875`) break rhythmic unity |
| Elimination of dead space | **6/10** | Low `1.3%` strict-still, zero `CONT-SPLIT`s, but `0.77 s` frozen landing + `1.07 s` sluggish Cut 3 + parked camera openings |
| Animation continuity | **7/10** | Seamless juggle-to-leap-to-kick chain; slight hitches at Cut 3 freezes, Cut 5 `kf 7–8`, and Cut 6→7 ball slowdown |
| Impact and follow-through | **7/10** | Inventive compression hit-stop, strong aerial follow-through, grounded Cut 6 landing; hurt by `2-kf` freeze and Cut 7 drop-off |
| Camera choreography | **7/10** | `8/8` real cuts (`127°`, `157°`, `108°`), `lookat`+`eye` shake; docked for `17°` max roll, Cut 2 missing shake, and parked Cut 4/5 starts |
| Visual-effects synchronisation | **8/10** | Speedlines played, `14` SE calls, `recoil`/`shock`/`fracture`/`helix` tightly synchronized with doubling & compression beats |
| Adherence to vanilla animation principles | **7/10** | One of the closest custom shoots to vanilla craft; main deviations are 7 CTB speeds, `2.08 s` Cut 3, and sub-30 ball speed |

**Prioritized Correction Plan (`109760` Multiply Drive):**
1. **Normalize CTB Speed & Tighten Cut 3 (`6.86 s → ~5.75 s`):** Standardize Cuts 0–7 to `0.5` (or `0.5 / 0.75` max) and trim Cut 3 from `2.08 s` to `1.05 s`, deleting the `kf 10` and `kf 28` freezes so one rising power surge feeds straight into Cut 4's crouch.
2. **Fix Cut 7 Launch Speed Regression:** Raise Cut 6 ball velocity to `35–42 u/4sf` and **accelerate Cut 7 to `48–58 u/4sf`** (eliminating the `29.2→18.4` drop) with sustained `[0.82, 0.82, 1.85]` Z-elongation.
3. **Polish Micro-Hits:** Add `lookat`+`eye` shake to the `4×→8×` juggle impact in Cut 2 `kf 17–18`, eliminate camera stalls at Cut 4 `kf 0–7` and Cut 5 `kf 0–2`, and keep `L1`'s hip/knee moving `3–5°/4sf` through Cut 5 `kf 7–8`.

---

#### 7. Kaen Ippitsu (`かえんいっぴつ` | `act=109830`, `cmd=483`, `kaen_ippitsu.py`, 1P Fire Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `6.20 s` (`+7%` vs `5.80 s`) | **Timelines / Real Cuts:** **`4 / 1` (`0` real cuts at clip boundaries!! Every transition Cuts 1, 2, 3 has `jump=0.0°, ratio=1.0×`!)** | **CTB Speed:** Uniform `0.5` (vanilla-aligned) | **SE:** `11` calls
- **Camera:** `Move=99.5%`, **`MaxRoll=11.8°`** (vs `25.6°`), **3 jarring mid-clip camera teleports 2–3 frames INSIDE clips** (`Cut 1 kf 2` `eSpd4=125.6`, `Cut 2 kf 3` `56.7`, `Cut 3 kf 3` `157.8`), **`LookatShk=False`** (`EyeShk=True`), **Speedlines played (`True`)**
- **Ball:** `Aspect=2.22×` (true squash-to-stretch flip `[1.46, 1.46, 1.0] → [1.24, 1.24, 2.75]`), `PeakSpd4=22.8 u/4sf` (Cut 3; **Cut 2 launch slows `17.1→15.3 u/4sf` with near-zero `2–4°/4sf` spin!**), `PeakSpin4=359.1°/4sf` (during orbit buildup)
- **Body:** `ActJ=10.25/22` (above vanilla `9.85`), Share `Legs 20.8% / Arms 18.1% / Hair 32.4% / Core 28.7%` (high hair share, peaks `478.3°/4sf` on aerial flip), Peaks `FtSpd=33.2`, `Thg=98.7°`, `Kn=124.5°`
- **Dead Space:** `StrictStill=9.7%` (`17/39` frames in Cut 3), `BodyLow=12.9%` (`1` formal `0.60 s` window in Cut 3, **plus `1.00 s` of `0/0/0` frozen torso/arms/legs hidden in Cut 0** by hair motion!)

**Phase-by-Phase Breakdown:**
1. **Over-Long Orbiting-Ball Buildup — Cut 0 (`0.00–2.77 s`, `83 kf @ 0.5`, Open):**
   - *Character & Ball:* Quick opening stance shift (`kf 0–9`), then **torso, arms, and legs freeze completely (`0/0/0/0/0/0/0`) for `kf 12–24` (`0.40 s`)**, shift slowly (`kf 27–45`, `1°` waist, `8–33°` arms), and **freeze completely (`0/0/0/0/0/0/0`) AGAIN for `kf 48–66` (`0.60 s`)** while only hair whips (`131–143°/4sf`) and `Waist(X,Z)` orbits slightly (`±1.5 u`) as the ball spirals around the player (`spd4 3.4→14.6`, `Y 4.3→18.3`). Finally drops into a crouch (`kf 69–83`, `Waist Y 12.6→9.0`, `KnL 99°`, `ThgR -43°→+34°`).
   - *Flaw:* Cut 0 consumes **`45%` of the entire move (`2.77 s`)** on one single static-distance (`47→37 u`) camera shot with `1.00 s` of frozen body poses.
2. **Mid-Clip Camera Teleport, Explosive Aerial Flip & Slow Hover — Cut 1 (`2.77–4.27 s`, `45 kf @ 0.5`, `CONT-SPLIT 0.0°`):**
   - *Camera Bug:* Cut 1 opens on the exact same camera frame as Cut 0 (`jump=0.0°`), then **teleports `125.6` units (`Dist 37.5→47.4`) 2 frames inside the clip (`kf 2`)!**
   - *Character:* Starts climbing (`kf 2–8`, `Y 9.3→12.2`), then unleashes an genuinely explosive aerial spin (`kf 10–12`: `Waist 175°/4sf`, `Chest 45°`, `Arms 127°`, `Hair 173°`, `Y 12.2→24.4`). **Then momentum dies:** across `kf 18–32` (`0.47 s`), waist and thighs crawl at `1–2°/4sf` (`KnR=0°`) as `L1` floats to `Y=44.5`. Finally whips into an impressive full-body overhead kick wind-up (`kf 40–45`: `Waist 139°`, `Chest 67°`, `Arms 277°`, `KnR 80°`, `FtR-B=7.9`).
3. **Mid-Clip Camera Teleport, Live Hit-Stop & Weak Launch — Cut 2 (`4.27–4.90 s`, `19 kf @ 0.5`, `CONT-SPLIT 0.0°`):**
   - *Camera Bug:* Again `jump=0.0°` at `kf 0`, followed by a jarring **`56.7`-unit mid-clip camera teleport at `kf 3` (`Dist 40.4→32.0`, `Pitch +6.6°→-3.9°`)** right on ball impact!
   - *Impact & Hit-Stop (`kf 1–9`):* Right leg extends sharply (`kf 1–2`, `KnR 45°→2°`, `FtR-B=3.3 u`). On `kf 3–9` (`0.23 s`), ball squashes to `[1.46, 1.46, 1.0]` (`1.46×`) and—**a major positive**—the body stays genuinely ALIVE throughout hit-stop (`aJ=14–16`, `Chest ry -2°→+18°`, `Arms 25–50°`, `Hair 101–278°`), never hitting a dead `0/0/0` frame!
   - *Release (`kf 10–19`):* Great `2.22×` stretch flip (`[1.46, 1.46, 1.0] → [1.24, 1.24, 2.75]`), explosive torso follow-through (`kf 10–15`: `Waist 84°`, `Arms 220°`, `ThgR 99°`), speedlines (`TP kf 5`), and `ball_head` VFX. **Defects:** NO `lookat` shake (only `eye` shake), launch speed peaks at only **`17.1 u/4sf` (`kf 11`) and DECELERATES to `15.3 u/4sf` by `kf 19`**, ball spin drops from `349°` to **`3–4°/4sf`**, and `kf 19` is a 1-frame strict-still pop (`aJ=0`).
4. **Mid-Clip Camera Teleport, Landing & Frozen Statue — Cut 3 (`4.90–6.20 s`, `39 kf @ 0.5`, `CONT-SPLIT 0.0°`):**
   - *Camera Bug:* For the third time in a row, `jump=0.0°` at `kf 0`, followed by a **massive `157.8`-unit mid-clip camera teleport at `kf 3` (`Dist 56.5→182.5`)!**
   - *Character & Ball:* `L1` drops from `Y=43.5` to `Y=11.4` (`kf 3–21`), then **freezes 100% strict-still (`0/0/0/0/0/0/0/0`, `aJ=0`, `94%` strict still) for `0.60 s` (`kf 22–39`)** standing upright (`Kn 2°/2°`—zero landing knee bend or weight absorption!). Meanwhile the stretched fireball slowly creeps from `16.9` to `22.8 u/4sf` with `2–4°/4sf` spin, ballooning monotonically to `[1.96, 1.96, 4.34]`.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Kinetic bursts trapped in broken editing:** The aerial torque (`175°` waist, `277°` arms) and live hit-stop (`aJ=14–16`) show real animation skill, and without VFX the mid-air kick coil feels genuinely whippy. However, `2.77 s` of static-body orbit buildup, `0.47 s` of mid-air crawl, zero landing cushion (`Kn=2°/2°` straight into a `0.60 s` freeze), and a slow `17.1→15.3→22.8` non-spinning ball undermine the payoff. Worst of all, **all 3 camera cuts occur 2–3 frames *late* inside `CONT-SPLIT` clips**, making the camera appear to teleport randomly mid-motion!

**Direct Vanilla Comparison (`Fire Tornado 100400`, Part 1.1):**
- Both are `~6 s` 1P Fire aerial-spin shoots (`Fire Tornado 4.90 s` vs `Kaen Ippitsu 6.20 s`). `Fire Tornado` executes a snappy `0.73 s` launch, clean hard cuts right at timeline boundaries (`70–130°`), continuous mid-air spin torque with zero float stall, `lookat`+`eye` shake, and an explosive `45–60 u/4sf` launch; `Kaen Ippitsu` burns `2.77 s` on Cut 0, places camera teleports 2–3 frames after timeline boundaries, omits `lookat` shake, and launches at `17.1 u/4sf`.

**Dead-Space Audit (`109830` Kaen Ippitsu):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 12–24` & `kf 48–66` (`0.40–0.80 s`, `1.60–2.20 s`) | `1.00 s` (in `2.77 s` cut) | Torso, arms, legs `0/0/0/0/0/0/0` while ball orbits & hair whips | Body turns into a mannequin for a full second during a `45%`-duration opening cut | Active stance coil + footwork (`Fire Tornado`, Part 1.1) | Cut Cut 0 from `2.77 s` to `1.40 s`, add an intermediate cut at `0.70 s`, and animate continuous torso/arm brushwork tracking the orbiting flame |
| Cut 1 `kf 18–32` (`3.37–3.83 s`) | `0.47 s` | Waist/legs crawl `1–2°/4sf`, `KnR=0°` during apex float | Kills aerial spin momentum right before the kick wind-up | Continuous spin deceleration straight into kick coil (`Part 3.2`) | Trim `kf 18–32` to `5 kf` (`0.17 s`) and blend spin directly into the `kf 40–45` wind-up |
| Cut 3 `kf 22–39` (`5.63–6.20 s`) | `0.60 s` | `94%` strict-still (`0/0/0/0/0/0/0/0`, `aJ=0`) upright (`Kn=2°/2°`) after landing | Zero landing compression + dead statue tail while slow ball creeps | `~90°` landing knee absorption + shorter, faster projectile tail (`Part 3.4`) | Add `kf 18–26` deep landing knee bend (`Kn 85°→35°`) and cut Cut 3 to `0.85 s` with a `48–60 u/4sf` projectile |

**Scorecard (`109830` Kaen Ippitsu):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Great `175°`/`277°` aerial whip, but `2.77 s` static orbit + `0.47 s` mid-air stall + stiff `2°`-knee landing + slow ball break transfer |
| Physical weight and body mechanics | **6/10** | Lively aerial spin and alive hit-stop (`aJ=14–16`), offset by `1.00 s` mannequin pose in Cut 0 and weightless straight-legged landing |
| Kick power | **5/10** | Good `2.22×` squash-to-stretch flip, ruined by `17.1→15.3 u/4sf` launch deceleration, `3°` spin, and missing `lookat` shake |
| Anticipation | **5/10** | Strong `kf 40–45` overhead coil, diluted by `2.77 s` Cut 0 bloat and `0.47 s` apex crawl |
| Timing and pacing | **5/10** | Good `6.20 s` total & uniform `0.5` speed, but `45%` weight in Cut 0 and mid-clip camera teleports wreck rhythmic punctuation |
| Elimination of dead space | **4/10** | `1.00 s` frozen torso/legs in Cut 0 + `0.47 s` aerial crawl + `0.60 s` `94%` strict-still Cut 3 tail (`2.07 s` inactive) |
| Animation continuity | **4/10** | Three jarring mid-clip camera teleports (`kf 2–3` inside `CONT-SPLIT`s) + `kf 19` 1-frame freeze |
| Impact and follow-through | **6/10** | Rare genuinely alive hit-stop (`aJ=14–16`) & energetic aerial follow-through, undercut by weak ball velocity and stiff landing |
| Camera choreography | **2/10** | **`RealCuts=1`** (0 cuts at clip boundaries), **3 mid-clip teleports (`125.6`, `56.7`, `157.8`)**, `MaxRoll=11.8°`, **no `lookat` shake** |
| Visual-effects synchronisation | **7/10** | Speedlines played, `11` SE calls, `vortex_fl0`/`leg_coil0`/`ball_head` synced well to orbit, kick, and brush stroke |
| Adherence to vanilla animation principles | **4/10** | Matches duration, uniform `0.5` speed, live hit-stop, and squash-to-stretch, but fails fundamental camera-cut discipline & ball speed |

**Prioritized Correction Plan (`109830` Kaen Ippitsu):**
1. **Fix All 3 Broken Mid-Clip Camera Teleports (Top Priority):** Move the camera angle/distance jumps from `Cut 1 kf 2`, `Cut 2 kf 3`, and `Cut 3 kf 3` onto `kf 0` of their respective cuts (creating clean `≥60°` boundary cuts), increase peak Dutch roll to `22°–26°` in Cut 2, and bake `lookat` shake (`amp 4.0`, `8 kf`) onto Cut 2 impact (`kf 3–10`).
2. **Halve Cut 0 & Remove Mid-Air Stall (`6.20 s → ~4.85 s`):** Compress Cut 0 from `2.77 s` to `1.40 s` (splitting into 2 real cuts with continuous brushwork arm/torso motion so zero `0/0/0` blocks occur), and cut `10 kf` out of Cut 1's `kf 18–32` apex stall.
3. **Triple Ball Launch Speed & Add Landing Cushion:** Launch Cut 2 `kf 10–19` at **`45–55 u/4sf`** accelerating to **`65 u/4sf`** in Cut 3 with `180°/4sf` fire-brush spin; add a grounded `Kn 85°→30°` (`Waist Y 11.4→8.8→11.2`) landing cushion in Cut 3 `kf 18–28` and trim the dead `kf 29–39` tail.

---

#### 8. Raiga (`らいが` | `act=109890`, `cmd=477`, `raiga.py`, 1P Wind Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** **`8.00 s`** (`+38%` vs `5.80 s`) | **Timelines / Real Cuts:** `5 / 4` (`Cut 3` is a `1.87 s` `CONT-SPLIT 1.1°`!) | **CTB Speed:** Uniform `0.5` | **SE:** Only **`5` calls** (1 per cut—vs vanilla median `11`)
- **Camera:** `Move=92.9%` (**Cut 0 camera frozen `eSpd4=0.0` for `kf 0–16`, `0.53 s`, `Move=64.6%`**), `MaxRoll=13.5°` (vs `25.6°`), `RealAngJump=108.4°` (Cut 2 `108.4°`, Cut 4 `110.5°`), `RealDistRatio=1.21×`, **`LookatShk=True`, `EyeShk=True`**, **Speedlines played (`True`)**
- **Ball:** `Aspect=2.47×` (oscillating squash `[1.43, 1.43, 0.65]` → stretch `[0.95, 0.95, 1.45]`), **`PeakSpd4=16.9 u/4sf` (DECELERATES monotonically from `16.9` to `8.3 u/4sf` across Cut 4!)**, `PeakSpin4=160.0°/4sf`
- **Body:** `ActJ=8.26/22` (below vanilla `9.85`), Share `Legs 46.5% / Arms 13.3% / Hair 30.4% / Core 9.7%` (real hair `124.5°/4sf`), **Gimbal flip in Cut 4 (`ThgR 329°` at `kf 6`, `347.3°` at `kf 8`!)**
- **Dead Space:** `StrictStill=0.0%`, **`BodyLow=32.1%`** (`3` windows totaling `2.50 s`, **PLUS a staggering `2.07 s` torso-frozen hit-stop in Cuts 2–3 = `4.57 s` (`57%`) of the move inactive!**)

**Phase-by-Phase Breakdown:**
1. **Run-Up, Ball Pop & Frozen Finish — Cut 0 (`0.00–1.60 s`, `48 kf @ 0.5`, Open):**
   - *Camera Bug:* From `kf 0` to `kf 16` (`0.53 s`), the camera is **100% locked static (`Dist=49.3, Pitch=2.3°, Roll=0.0°, eSpd4=0.0`)**!
   - *Character & Ball:* Energetic sprint (`kf 0–16`, `Z -11.3→+0.4`, `KnR 104°/4sf`), sharp chip-kick at `kf 17` (`KnR 83°/4sf`, `FtR-B=2.7 u`, ball squashes `1.47×` `[1.12, 0.76, 1.12]` and pops up at `9.5 u/4sf` with `lookat`/`eye` shake). Then from `kf 36–48` (`0.43 s`), **`L1` slows to a near-halt (`0–2°` waist/chest/arms, `BodyLow`, `aJ=3–5`)** watching the ball reach `Y=58.5`.
2. **Staring Up While VFX Charges — Cut 1 (`1.60–3.13 s`, `46 kf @ 0.5`, Real Cut `14.8°`):**
   - *Observable Defect:* For **`0.97 s` (`kf 1–29`, `30/46` `BodyLow`)**, `L1` stands rooted at `Y=11.6` (`0–2°` torso/arms/legs, `aJ=2–5`) while camera shakes repeatedly (`15` shake frames) and `mane_outer`/`imp_fl` VFX animate around the floating ball (`spd4=0.1–0.7`). Only at `kf 44–46` does `L1` begin crouching (`Y 11.6→9.4`, `Kn 84°/90°`).
3. **Deep Crouch, Leap & Impact Entry — Cut 2 (`3.13–4.20 s`, `32 kf @ 0.5`, Real Cut `108.4°`):**
   - *Character:* Exemplary deep **`119°/127°` crouch (`kf 2`, `Y=7.0`)**, clean vertical leap (`kf 3–20`, `Y 7.0→55.0`, `Arms 115°`, `Kn 78°`), and right-leg overhead/volley swing (`kf 21–26`: `Waist 32°`, `Arms 100°`, `ThgR -5°→-114°` at `82°/4sf`, `FtR-B=3.2 u` at `kf 27`).
   - *Hit-Stop Begins (`kf 27–32`, `0.20 s`):* Ball squashes `[1.28, 1.28, 0.61]`, `lookat`/`eye` shake triggers (`kf 28`), and torso drops to `0–1°/4sf`.
4. **Catastrophic `1.87 s` Vibrating Hit-Stop — Cut 3 (`4.20–6.07 s`, `56 kf @ 0.5`, `CONT-SPLIT 1.1°`):**
   - *Observable Defect:* Rather than releasing the ball after `~0.23 s`, `Raiga` holds the **exact same contact frame for an additional `1.87 s` (`56 kf`, total hit-stop = `2.07 s` — `8–10×` longer than vanilla's `0.17–0.30 s`!)** on a `1.1°` non-cut. Across all 56 keyframes, **waist (`0°`), chest (`0°`), arms (`0–2°`), left thigh (`0°`), and left knee (`0°`) are completely frozen** while only the right leg mechanically oscillates (`ThgR -65° ↔ -120°`, `KnR 94° ↔ 106°`) and the ball bounces `±0.5 u` (`Y 57.8 ↔ 59.0`) cycling squash `[1.19→1.43]`. Even with `el_fl` lightning VFX and speedlines (`a_black`), holding a frozen character in mid-air for `2.07 s` obliterates every ounce of kick kinetic energy.
5. **Gimbal-Flipped Follow-Through, Decelerating Shot & Frozen Landing — Cut 4 (`6.07–8.00 s`, `58 kf @ 0.5`, Real Cut `110.5°`):**
   - *Release & Ball Velocity Disaster:* At `kf 1–2`, ball flips to `[0.95, 0.95, 1.45]` (`1.53×` weak stretch) with `lookat`/`eye` shake (`8.1/10.7`), **but peaks at only `16.9 u/4sf` (`kf 2`) and DECELERATES EVERY SINGLE FRAME down to `8.3 u/4sf` by `kf 58`!** (By the end of the shot, the "lightning cannon" is crawling at half-jog speed!)
   - *Rig Gimbal Bug:* On `kf 6` and `kf 8` of the follow-through, `ThgR` snaps **`329°/4sf` (`-145°→-124°` Euler wrap) and `347.3°/4sf` (`-129°→-175°`)**—a visible thigh gimbal pop.
   - *Landing & Frozen Tail:* Nice heavy landing cushion (`kf 14–16`: `Y 10.9→7.6`, `Kn 112°/116°` with `lookat`/`eye` shake `kf 15`), followed by **`1.10 s` (`kf 26–58`, `33/58` `BodyLow`)** of standing frozen (`0/0/0–2°`, `aJ=1–3`) watching the decelerating ball drift away.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Severe kinetic collapse:** The raw ingredients (`kf 0–17` chip-up, `119°/127°` jump crouch, `112°/116°` landing crouch, real hair) prove the animator understands grounded weight. Yet without lightning VFX and camera shake, `Raiga` is unwatchable as a kick: `0.53 s` dead opening camera, `1.40 s` standing idle watching the ball, an absurd **`2.07 s` frozen-torso hit-stop** with mechanical leg jitter, a **`347°` thigh gimbal flip**, a **`16.9→8.3 u/4sf` decelerating ball**, and `1.10 s` frozen ending.

**Direct Vanilla Comparison (`Inazuma Break` / `Bakunetsu Storm` / `Wolf Legend`, Parts 1.2 & 3.4):**
- Vanilla aerial lightning/beast shoots (`Part 3.4`) cap hit-stop at `0.17–0.30 s` (`5–9 kf`), keep the whole body driving into release, and fire the ball at `45–80+ u/4sf` with constant or rising speed. `Raiga`'s `2.07 s` hit-stop is **7× too long**, its `5` SE calls starve audio cadence, and its `16.9→8.3 u/4sf` slowdown is the exact inverse of projectile momentum.

**Dead-Space Audit (`109890` Raiga):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 0–16` (`0.00–0.53 s`) | `0.53 s` | Camera 100% frozen (`eSpd4=0.0`, `Dist=49.3`) during run-up | Static tripod camera deadens opening sprint | `100%` moving chase cam from `kf 0` (`Part 3.6`) | Add tracking dolly (`eSpd4 5–8`) and `8°` roll ramp from `kf 0` |
| Cut 0 `kf 36`–Cut 1 `kf 29` (`1.20–2.57 s`) | `1.40 s` | `L1` stands nearly motionless (`0–2°` torso/arms/legs, `BodyLow`) staring up | `1.4 s` of mannequin staring while VFX charges | Active stance coil + crouch transition (`0.5–0.7 s`, Part 3.2) | Cut `25 kf` (`0.83 s`) from Cuts 0–1; start dynamic weight-shift & arm charge at Cut 1 `kf 2` |
| Cut 2 `kf 27`–Cut 3 `kf 56` (`4.03–6.07 s`) | **`2.07 s`** | `CONT-SPLIT 1.1°` hit-stop: torso/arms/L-leg frozen `0/0/0/0`, R-leg jitters mechanically | **7× vanilla hit-stop duration**; destroys all kick momentum | `0.20–0.30 s` (`6–9 kf`) live-tension hit-stop (`Part 3.4`) | **Delete 48 kf (`1.60 s`) of Cut 3**, compressing total hit-stop to `0.30 s` (`9 kf`) with full-body twist tension and a real `≥70°` angle cut |
| Cut 4 `kf 26–58` (`6.93–8.00 s`) | `1.10 s` | `L1` frozen (`0/0/0–2°`, `aJ=1–3`) while ball decelerates `14.3→8.3 u/4sf` | Endless dead landing tail + ball visibly losing speed | Fast accelerating `0.75–0.90 s` projectile cut (`Part 3.4`) | Trim Cut 4 from `1.93 s` to `1.00 s` (`kf 0–30`) and accelerate ball `32→68 u/4sf` |

**Scorecard (`109890` Raiga):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **3/10** | Good takeoff/landing crouches utterly destroyed by `2.07 s` hit-stop halt and `16.9→8.3 u/4sf` decelerating ball |
| Physical weight and body mechanics | **5/10** | Deep `119°/127°` & `112°/116°` crouches + real `124.5°` hair offset by `2.50 s` `BodyLow` + **`347°` thigh gimbal flip** |
| Kick power | **3/10** | Ball squashes nicely (`2.47×`) but `2.07 s` stall + `16.9→8.3 u/4sf` slowdown makes the shot feel dead on arrival |
| Anticipation | **4/10** | Good `kf 2` crouch, buried under `1.40 s` of standing-still buildup |
| Timing and pacing | **2/10** | Severely bloated `8.00 s` (`+38%`), `2.07 s` hit-stop black hole, only `5` SE calls |
| Elimination of dead space | **2/10** | `32.1%` `BodyLow` + `2.07 s` torso-dead hit-stop + `0.53 s` static camera (`>4.5 s` inactive/stalled!) |
| Animation continuity | **3/10** | `329°`/`347°` thigh gimbal pop in Cut 4 + abrupt stop-start between Cuts 1, 3, and 4 |
| Impact and follow-through | **3/10** | Good landing cushion, negated by `2.07 s` jittering hit-stop, gimbal flip, and `1.10 s` frozen tail |
| Camera choreography | **5/10** | Strong `108°`/`110°` cuts and real `lookat`+`eye` shake, penalized for `0.53 s` frozen Cut 0 cam, `1.1°` Cut 3 split, and `13.5°` max roll |
| Visual-effects synchronisation | **6/10** | Speedlines played + rich `mane_outer`/`imp_fl`/`el_fl`/`ch_cor` VFX, but VFX is stretched across a `2.07 s` stall and only `5` SE calls |
| Adherence to vanilla animation principles | **3/10** | Uniform `0.5` speed, crouch, shake, and speedlines present, but violates duration, hit-stop window, gimbal cleanliness, and ball speed |

**Prioritized Correction Plan (`109890` Raiga):**
1. **Slash `~2.6 s` by Fixing the `2.07 s` Hit-Stop & Cuts 0–1 (`8.00 s → ~5.35 s`):** Cut `48 kf` (`1.60 s`) from Cut 3 so total hit-stop is `0.30 s` (`9 kf`) with full-body pushing torque (no isolated leg jitter), trim `0.83 s` from Cuts 0–1, and trim Cut 4's dead tail after `kf 30` (`0.93 s`).
2. **Fix the Cut 4 Gimbal Flip & Ball Velocity Curve:** Unwrap `ThgR` Euler angles across `Cut 4 kf 5–9` to remove the `329°`/`347°` flips. Replace the `16.9→8.3 u/4sf` decelerating spline with a linear-to-accelerating launch **`35→68 u/4sf`** maintaining `[0.80, 0.80, 1.85]` stretch.
3. **Activate Opening Camera & Audio:** Animate Cut 0's camera from `kf 0` (`eSpd4 ≥ 5.0`), raise Dutch roll to `22°–26°` in Cut 2/3, and expand SE cues from `5` to `11–14` (footsteps, charge crackle, kick snap, lightning roar).

---

#### 9. Death Bloom (`デスブルーム` | `act=109910`, `cmd=475`, `death_bloom.py`, 1P Wood Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** **`5.96 s`** (`+3%` vs `5.80 s` — **dead-on vanilla duration!**) | **Timelines / Real Cuts:** `6 / 4` (`Cut 1` `0.4°` & `Cut 4` `0.2°` are `CONT-SPLIT`s with mid-clip camera teleports!) | **CTB Speed:** Uniform `0.5` | **SE:** **`15` calls** (exceeds vanilla `11`)
- **Camera:** `Move=100%`, `MaxRoll=15.3°` (vs `25.6°`), `RealAngJump=32.4°` (Cut 5 `62.7°`), `RealDistRatio=1.19×` (Cut 5 `2.04×`), **`LookatShk=True`, `EyeShk=True`**, **Speedlines played (`True`)**, **`MoveStage=True`**
- **Ball:** **`Aspect=4.94×`** (TWO dramatic squash-to-stretch flips: Cut 1 `[1.68, 1.68, 0.34]` → `[0.68, 0.68, 1.31]`; Cut 2 `[0.35, 1.65, 1.65]` → `[0.70, 0.70, 1.88]`), `PeakSpd4=24.9 u/4sf` (Cut 5; dips to `13.2` in Cut 3 before accelerating!), `PeakSpin4=187.9°/4sf`
- **Body:** `ActJ=8.44/22` (note: dragged down by `L1` intentionally hidden offstage at `Y=-2993.6` in pure-projectile Cuts 3–5; **on-screen Cuts 0–2 average `11.96/22` — well above vanilla `9.85`!**), Share `Legs 45.6% / Arms 24.7% / Hair 10.5% / Core 19.2%` (**real hair `68.2°/4sf`**), Peaks `Thg=188.4°`, `Kn=158.1°`
- **Critical Bug:** **`FtSpd=6139.4` on Cut 2 `kf 34`** (`L1` teleports underground `Y: 74.4 → -2993.6` one frame *before* Cut 3!)
- **Dead Space:** `StrictStill=30.2%`, `BodyLow=36.3%` — **CRITICAL DISTINCTION:** `50` of those `54` strict-still frames are `L1` parked offstage at `Y=-2993.6` during Cuts 3–5 while camera tracks the blooming floral projectile (`4` active VFX slots, `13–21` parts). True visible dead space is very small (`Cut 0 kf 0–16`, plus `2-kf` hit-stop freezes in Cuts 1 & 2).

**Phase-by-Phase Breakdown:**
1. **Sigil Summon, Deep Crouch & Explosive Vertical Leap — Cut 0 (`0.00–1.87 s`, `56 kf @ 0.5`, Open):**
   - *Character & Ball:* Slow atmospheric opening (`kf 0–30`, `1.00 s`, `aJ=2–15`, `Waist/Chest 1–3°/4sf`, ball levitates `Y 4.0→15.0` as `sigil` VFX blooms `19/24` parts). Then **textbook athletic loading:** drops into an extreme **`131°/134°` crouch (`kf 32–44`, `Waist Y 12.1→6.6`)**, and explodes vertically (`kf 46–56`: **`Kn 157°/158°/4sf`, `Thg 164°/158°`, `Arms 217°`, `Waist Y 6.6→69.6`**) with `eye` shake (`13.1`) and camera pitching up to `+21.9°`.
2. **Mid-Air Setup Strike & Reposition — Cut 1 (`1.87–3.10 s`, `37 kf @ 0.5`, `CONT-SPLIT 0.4°`):**
   - *Camera Bug:* `jump=0.4°` at `kf 0`, then a **`169.1`-unit mid-clip camera teleport at `kf 1–2` (`Dist 39.2→54.1`)**!
   - *Character & Ball:* Apex poise (`kf 2–10`), then a ferocious setup volley (`kf 12–15`: `Waist 85°`, `Chest 52°`, `Arms 364°`, `ThgR 118°`, `KnR 102°`, `FtR-B=3.1 u`), compressing the ball **`4.94×` (`[1.68, 1.68, 0.34]`)** with `lookat`+`eye` shake (`kf 16–17`), flipping into `[0.68, 0.68, 1.31]` stretch (`kf 20`), then **smoothly repositioning around the ball in mid-air (`kf 26–37`, `Z -2.1→+9.9`, `Kn 138°/138°` tuck)** to set up the finishing strike!
   - *Minor Flaw:* `kf 16–17` (`0.07 s`) are `2` strict-still frozen body frames (`aJ=0`) inside the first hit-stop.
3. **Proximal-to-Distal Climax Strike, Heavy Hit-Stop & Recoil — Cut 2 (`3.10–4.23 s`, `34 kf @ 0.5`, Real Cut `32.4°`):**
   - *Kick Mechanics (Best in Custom Roster!):* Genuine proximal-to-distal kinetic whip (`kf 8–10`): **`Waist 90°` + `Chest 65°` + `Arms 267°` (`kf 9`) → `ThgR 92°` → `KnR 120°` (`kf 10`, `FtR-B=3.2 u`)**, driving straight into an extreme **`4.73×` squash (`[0.35, 1.65, 1.65]`)** while `core` VFX (`21/24` parts) and `lookat`+`eye` shake erupt.
   - *Hit-Stop (`kf 10–25`, `0.50 s`):* Mostly ALIVE (`kf 13–22` `aJ=11–15`, chest driving `+22°→+40°`, leg pumping against ball resistance while squash pulses `0.35↔0.48`), slightly long at `0.50 s`, with **2 strict-still frames (`kf 24–25`, `aJ=0`)** right before launch.
   - *Release & Recoil (`kf 26–33`):* Flips to `[0.70, 0.70, 1.88]` stretch (`2.69×`), ball launches at `20.2 u/4sf` (`182°` spin) as camera whips `27.8`, and `L1` displays **genuine Newton's-3rd-law backward aerial recoil (`X +11.9→+24.2`, `Z +13.1→-2.4`, `Chest rx +13°→-16°`)**!
   - *CRITICAL BUG (`kf 34`):* On the very last frame of Cut 2 (`kf 34`), **`L1` teleports `3,068 u` underground (`Y 74.4 → -2993.6`, `FtSpd=6139.4`)** one frame *before* Cut 3 starts—creating a 1-frame vanish pop if `L1` is still in frame!
4. **Pure-Projectile Floral Bloom Escalation — Cuts 3–5 (`4.23–5.96 s`, `21/16/15 kf @ 0.5`, Real Cuts `20.2°`, `CONT-SPLIT 0.2°`, `62.7°`):**
   - *Projectile & VFX:* `L1` is intentionally parked offstage (`Y=-2993.6`) while the camera chases the projectile through 3 progressive floral stages (`tip_branch2`, `flower7/18/10`, `tip_coil_a/b`, speedlines `TP kf 0` in Cut 5, `lookat`+`eye` shake on Cuts 3, 4, 5, `7` SE calls).
   - *Observable Flaws:* (a) Cut 4 is a `CONT-SPLIT 0.2°` with a **`104.3`-unit mid-clip camera teleport at `kf 1` (`Pitch +5.3°→-31.0°`)**; (b) ball speed **dips across Cuts 2–3 (`20.2→15.4→13.2 u/4sf`)** before recovering to `24.9 u/4sf` in Cut 5, and reverts to rigid `[1.0, 1.0, 1.0]` scale across all 3 projectile cuts (`1.73 s`) with zero stretch.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Strongest 1P Shoot in the entire custom roster:** Even with every petal and sigil stripped away, Cuts 0–2 read like a genuine Level-5 hissatsu: `131°/134°` leap crouch, `158°/4sf` takeoff extension, two-stage mid-air combo, true `Waist 90° → Chest 65° → Thigh 92° → Knee 120°` proximal-to-distal whip, extreme `4.94×`/`4.73×` squash-to-stretch flips, and real backward aerial recoil. Only the Cut 2 `kf 34` underground vanish bug, the two mid-clip camera teleports, and the sub-25 `u/4sf` projectile dip separate it from true vanilla A-tier quality.

**Direct Vanilla Comparison (`Death Zone 2` / `Eternal Blizzard 100510`, Part 1.5):**
- Matches `Eternal Blizzard` (`5.96 s` vs `5.23 s`, uniform `0.5` speed, deep crouch-to-leap, dual aerial beats, bold squash-to-stretch, `lookat`+`eye` shake, speedlines, `move_stage`, `15` SE calls). Differs only in vanilla's clean boundary cuts (no `kf 1–2` mid-clip teleports), shorter `0.25 s` hit-stop (vs `0.50 s`), and `50–80 u/4sf` stretched projectile finish (vs `13.2→24.9 u/4sf` rigid `[1,1,1]`).

**Dead-Space Audit (`109910` Death Bloom):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 0–16` (`0.00–0.53 s`) | `0.53 s` | Slow `aJ=2–6` stance shift (`1–3°` torso) as `sigil` rises | Opening half-second feels slightly tentative before crouch | Immediate stride/coil (`0.2–0.3 s`, Part 3.1) | Trim `8 kf` (`0.27 s`) from Cut 0 opening or add active arm-summon sweep |
| Cut 1 `kf 16–17` & Cut 2 `kf 24–25` (`2.40–2.44 s`, `3.90–3.93 s`) | `0.13 s` total | `2 kf` strict-still (`aJ=0`) freezes inside both hit-stops | Brief mechanical lock inside otherwise live impacts | Continuous micro-tension through release (`Part 3.4`) | Keep `3–5°/4sf` hip/leg drive through `kf 16–17` & `kf 24–25`; trim Cut 2 hit-stop from `0.50 s` to `0.30 s` (`-6 kf`) |
| Cuts 3–5 (`4.23–5.96 s`) | `1.73 s` | `L1` offstage (`Y=-2993.6`, **not visible dead space**), **but ball dips to `13.2 u/4sf` at rigid `[1,1,1]` scale** | Projectile loses launch speed in Cut 3 before Cut 5 recovers | Accelerating `45–80 u/4sf` stretched projectile (`Part 3.4`) | Maintain `35→65 u/4sf` monotonic acceleration across Cuts 3–5 with `[0.82, 0.82, 1.75]` stretch |

**Scorecard (`109910` Death Bloom):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **8/10** | Deep `131°` crouch, `158°` leap, two-hit aerial combo, true proximal-to-distal whip, and real recoil; slight Cut 3 ball dip |
| Physical weight and body mechanics | **8/10** | `11.96` on-screen `ActJ`, `Legs 45.6%`, real `68.2°` hair, genuine recoil; docked for Cut 2 `kf 34` underground vanish bug |
| Kick power | **8/10** | Dual `4.94×`/`4.73×` squash-to-stretch flips, `90°→120°` whip, `lookat`+`eye` shake; capped by `20.2→13.2→24.9 u/4sf` ball speed |
| Anticipation | **8/10** | Clear `131°/134°` leap crouch and two-stage aerial coil telegraph both strikes convincingly |
| Timing and pacing | **8/10** | Spot-on `5.96 s` duration, uniform `0.5` speed, `15` SE cues, escalating 6-cut arc; minor Cut 0 slow start & `0.50 s` hit-stop |
| Elimination of dead space | **8/10** | Virtually zero visible dead space (Cuts 3–5 `StrictStill` is offstage hiding); only `2-kf` hit-stop locks and slow `kf 0–16` |
| Animation continuity | **6/10** | Smooth two-strike aerial choreography, penalized sharply for Cut 2 `kf 34` (`Y=-2993.6`) 1-frame vanish pop and 2 mid-clip cam teleports |
| Impact and follow-through | **8/10** | Extreme squash/stretch, live hit-stop tension, real backward aerial recoil; docked for `2-kf` locks & `kf 34` pop |
| Camera choreography | **6/10** | `100%` moving, `lookat`+`eye` shake, bold `62.7°` finale; penalized for `169.1` (`Cut 1 kf 1–2`) & `104.3` (`Cut 4 kf 1`) mid-clip teleports & `15.3°` roll |
| Visual-effects synchronisation | **9/10** | Best VFX choreography in 1P Shoots: `4` rich slots (`sigil`, `core`, `tip_branch`, `flower`), speedlines, `move_stage`, `15` synced SE |
| Adherence to vanilla animation principles | **8/10** | **Benchmark 1P custom move**: nails duration, uniform speed, whip mechanics, squash-to-stretch, shake, recoil, and offstage projectile framing |

**Prioritized Correction Plan (`109910` Death Bloom):**
1. **Fix the 3 Technical Bugs (Quick High-Impact Wins):** Move `L1`'s offstage hide (`Y=-2993.6`) from `Cut 2 kf 34` to `Cut 3 kf 0` so the shooter never vanishes on-camera; move the mid-clip camera teleports (`Cut 1 kf 1–2` and `Cut 4 kf 1`) cleanly onto `kf 0` of Cuts 1 and 4; raise peak Dutch roll to `22°–26°` in Cut 2.
2. **Boost Projectile Velocity & Stretch (Cuts 2–5):** Eliminate the `20.2→13.2 u/4sf` speed dip in Cut 3 by accelerating monotonically `32→45→68 u/4sf` across Cuts 2–5 while holding `[0.82, 0.82, 1.75]` Z-stretch.
3. **Tighten Hit-Stop & Opening (`5.96 s → ~5.50 s`):** Trim `8 kf` from Cut 0 `kf 0–16`, shorten Cut 2 hit-stop from `0.50 s` to `0.30 s`, and replace the `2-kf` `aJ=0` locks (`Cut 1 kf 16–17`, `Cut 2 kf 24–25`) with continuous `4°/4sf` follow-through pressure.

---

#### 10. Dark Legacy (`ダークレガシー` | `act=109940`, `cmd=470`, `dark_legacy.py`, 1P Wood Shoot)

**Quantitative Profile vs Vanilla 1P Shoot:**
- **Duration:** `7.11 s` (`+23%` vs `5.80 s`) | **Timelines / Real Cuts:** `5 / 4` (`Cut 2` is a `CONT-SPLIT 0.0°` with an **`84.5` mid-clip camera teleport at `kf 1`**!) | **CTB Speed:** Uniform `0.375` | **SE:** Only **`5` calls** (1 per cut!)
- **Camera:** `Move=100%`, **`MaxRoll=7.5°`** (vs `25.6°`), `RealAngJump=42.4°` (Cut 4 `110.4°`), `RealDistRatio=1.24×`, **`LookatShk=False`** (`EyeShk=True`), **Speedlines played (`True`)**, `MoveStage=True`
- **Ball:** `Aspect=1.46×` (Cut 0 stomp-pop only; **ZERO squash `1.0×` on Cut 3 climax kick!**), **`PeakSpd4=4.4 u/4sf` across the ENTIRE MOVE!!** (**Cut 3 climax shrinks ball to `[0.0, 0.0, 0.0]` and Cut 4 has `bal=None`—the ball is never kicked forward at all!**), `PeakSpin4=69.1°/4sf`
- **Body:** **`ActJ=5.81/22`** (lowest of all 1P Shoots—`41%` below vanilla `9.85`!), Share `Legs 50.7% / Arms 27.6% / Hair 7.3% / Core 14.3%` (**synthetic `5.4°` constant hair oscillator**), Peaks **`FtSpd=8.2`** (weakest kick velocity in 1P Shoots!)
- **Dead Space:** `StrictStill=0.0%` (masked solely by `5°` synthetic hair!), **`BodyLow=33.8%`** (`2` formal windows totaling `1.77 s`, plus `0.90 s` slow backward drift in Cut 4 = `>2.6 s` inactive!)

**Phase-by-Phase Breakdown:**
1. **Heavy Ground Stomp-Pop — Cut 0 (`0.00–1.60 s`, `36 kf @ 0.375`, Open):**
   - *Character & Ball:* Raises right leg (`kf 0–14`, `ThgR -114°`, `KnR 110°`), then slams it down (`kf 16–19`: `Waist/Chest 34°`, `Arms 174°`, `KnR 115°`, `Waist Y 13.6→7.5`, `eye` shake `8.7`), popping the ball vertically (`4.4 u/4sf`, `1.46×` vertical stretch `[0.86, 1.26, 0.86]`) as `shock_gnd` erupts. Then slowly stands back up (`kf 22–36`, `aJ` dropping `13→3`).
   - *Adherence:* Cut 0 `kf 14–20` is the single best physical beat in the move—grounded weight and real shockwave pop.
2. **Frozen Staring Buildup — Cut 1 (`1.60–3.20 s`, `36 kf @ 0.375`, Real Cut `21.4°`):**
   - *Observable Defect:* Camera sits at `Roll=0.0°` drifting backward (`eSpd4=0.6–1.2`), while `L1` stands **100% frozen (`0/0/0–1/0/0/0/0`, `aJ=0`) for `0.93 s` (`kf 4–24`, `22/36` `BodyLow`)**—kept off `StrictStill` exclusively by the `5°` synthetic hair jitter! At `kf 26–36`, `L1` finally shifts into a modest stance twist (`Chest ry +24°→-8°`).
3. **Mid-Clip Camera Teleport & Slow Aerial Rise — Cut 2 (`3.20–4.00 s`, `18 kf @ 0.375`, `CONT-SPLIT 0.0°`):**
   - *Camera Bug:* Opens at `jump=0.0°`, then **teleports `84.5` units (`Dist 78.3→67.8`) on `kf 1`!**
   - *Character:* Deep crouch (`kf 2–3`, `Kn 107°/106°`), arm flare (`kf 5` `459°/4sf` arm spike), then slowly floats up to `Y=22.5` (`kf 8–18`, `aJ=5–7`, `Chest 1°`, `ThgR 1–2°`, only knee slowly curling `4°→120°`).
4. **Anemic Climax Kick & Vanishing Ball — Cut 3 (`4.00–4.49 s`, `11 kf @ 0.375`, Real Cut `42.4°`):**
   - *Kick Failure:* Right leg extends slowly (`kf 3–7`: `Waist 12–14°`, `Chest 10–14°`, `ThgR 63°→6°`, `KnR 68°`, **`FtSpd=8.2`**—less than half a normal kick!). At contact (`kf 7`, `FtR-B=3.5 u`), **the ball exhibits ZERO squash (`[1.0, 1.0, 1.0]`) and ZERO forward velocity (`spd4=0.0`)!**
   - *Ball Disappearance (`kf 8–11`, `0.18 s`):* `L1` freezes (`0/0–1/1–2/0/0–1/0/0`, `aJ=0` for 4 straight frames!) while the ball simply **shrinks to `[0.5, 0.5, 0.5]` (`kf 9`) and `[0.0, 0.0, 0.0]` (`kf 10–11`)** as `warp_veil` VFX (`44/44` parts, `scale 123.6`) swallows the screen.
5. **Monolithic Ball-Less VFX Beam & Frozen Tail — Cut 4 (`4.49–7.11 s`, `59 kf @ 0.375`, Real Cut `110.4°`):**
   - *Observable Defect:* Cut 4 consumes **`2.62 s` (`37%` of the entire move!)** with **`bal=None` (NO BALL EXISTS)**! While `muz_r0` (`40/50` parts, `scale 71.8`) fires a dark beam, `L1` slowly drifts backward/downward from `Y=23.2, Z=+3.8` to `Y=4.4, Z=-21.0` (`kf 0–40`, `aJ=1–5`, `Waist/Chest=0–1°/4sf`), then **freezes (`0/0/0–2/0/0/0/0`, `aJ=0`, `BodyLow`) for `0.84 s` (`kf 41–59`)** while the camera slowly drifts out to `Dist=220.9` with zero `lookat` shake and only `1` SE call (`kf 0`).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Severe VFX-only illusion (`2/10` without VFX):** Aside from Cut 0's solid ground stomp (`kf 16–19`), `Dark Legacy` completely abandons football animation. Strip away `warp_veil` and `muz_r0` and you see a player stand frozen for `0.93 s`, float weakly upward, tap a stationary ball (`FtSpd=8.2`, `0` squash) that shrinks to zero, and drift backward into a `0.84 s` frozen crouch across an empty `2.62 s` cut with no ball.

**Direct Vanilla Comparison (`Dark Phoenix` / `Astro Break` / `Death Spear`, Parts 3.3–3.5):**
- Even energy-beam/dark-void vanilla shoots (`Part 3.4` & `3.5`) commit the full body to a violent strike (`Waist ≥35°`, `Thg/Kn ≥110°`, `FtSpd ≥25`), squash and blast the ball forward (`≥40 u/4sf`) *inside* the beam rather than deleting it, cut rapidly (`0.7–1.1 s` climax cuts, never a single `2.62 s` monolith), and reinforce with `lookat` shake, `≥20°` Dutch roll, and `11+` SE cues.

**Dead-Space Audit (`109940` Dark Legacy):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 1 `kf 4–24` (`1.78–2.67 s`) | `0.93 s` | `L1` completely frozen (`0/0/0`, `aJ=0`, `5°` synthetic hair) at `Roll=0°` | Nearly a full second of dead statue while ball gently floats | Continuous stance charge & crouch (`0.6–0.8 s`, Part 3.2) | Cut Cut 1 from `1.60 s` to `0.75 s` and animate active shoulder/hip charge throughout |
| Cut 3 `kf 8–11` (`4.31–4.49 s`) | `0.18 s` | `4 kf` dead body (`aJ=0`) as ball shrinks `[1.0]→[0.0]` with `0` movement | Ball vanishes instead of compressing and launching | Live `0.20–0.25 s` squash hit-stop → high-speed launch (`Part 3.4`) | Keep body driving into contact (`Waist 30°`, `ThgR 110°`), squash ball `2.5×` then launch it forward inside the beam! |
| Cut 4 `kf 0–59` (`4.49–7.11 s`) | **`2.62 s`** (`0.84 s` frozen tail) | Monolithic cut with `bal=None`; `L1` crawls `aJ=1–5` then freezes `aJ=0` (`kf 41–59`) | `37%` of move spent on a single ball-less slow drift + dead crouch | Two crisp `0.6–0.8 s` beam/projectile cuts with accelerating ball (`Part 3.4`) | Split into two `0.70 s` cuts (`-1.22 s`), restore ball flying inside the dark beam at `45→75 u/4sf`, add recoil + landing crouch |

**Scorecard (`109940` Dark Legacy):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **2/10** | Good Cut 0 stomp, followed by total kinetic collapse: `0.93 s` freeze, `FtSpd=8.2` tap, zero-velocity vanishing ball, `2.62 s` drift |
| Physical weight and body mechanics | **3/10** | Lowest `ActJ` of any 1P Shoot (`5.81/22`), synthetic `5.4°` hair, weak `13–14°` climax torso; Cut 0 stomp (`kf 16–19`) saves it from `1` |
| Kick power | **1/10** | **Worst climax kick in 1P Shoots:** `FtSpd=8.2`, `0` ball squash, `0.0 u/4sf` launch velocity, ball simply scales to `0.0` |
| Anticipation | **3/10** | Cut 0 stomp-raise works, but Cut 1's `0.93 s` frozen wait kills buildup before an anemic aerial coil |
| Timing and pacing | **2/10** | Bloated `7.11 s`, `2.62 s` monolithic Cut 4 (`37%`), `0.375` sluggish cadence, only `5` SE calls |
| Elimination of dead space | **2/10** | `33.8%` `BodyLow` (`1.77 s`) + `0.90 s` slow Cut 4 drift (`aJ=1–5`), masked from `StrictStill` only by `5°` hair noise |
| Animation continuity | **3/10** | `84.5` mid-clip camera teleport at Cut 2 `kf 1`, `459°` arm spike at Cut 2 `kf 5`, ball vanishes between Cuts 3 & 4 |
| Impact and follow-through | **1/10** | Zero-squash impact, `4 kf` dead `aJ=0` freeze, vanishing ball, and slow `aJ=1–5` backward float |
| Camera choreography | **3/10** | **`MaxRoll=7.5°`**, **no `lookat` shake**, `84.5` mid-clip teleport on `CONT-SPLIT 0.0°` Cut 2, passive `Roll=0°` Cut 1 |
| Visual-effects synchronisation | **6/10** | Heavy VFX (`shock_gnd`, `warp_veil 44/44`, `muz_r0 40/50`), speedlines, `move_stage`—clearly compensating for absent kick animation; only `5` SE |
| Adherence to vanilla animation principles | **2/10** | Fails nearly every vanilla benchmark: `ActJ`, kick speed, ball squash/launch, hit-stop, roll, `lookat` shake, SE density, and pacing |

**Prioritized Correction Plan (`109940` Dark Legacy):**
1. **Rebuild Cut 3 Into a Real Kick (`FtSpd 8.2 → ≥28`):** Drive `Waist/Chest` to `35–45°/4sf`, whip `ThgR`/`KnR` to `105–125°/4sf` into `kf 6`, squash the ball `[1.55, 1.55, 0.45]` (`3.4×`) over a `0.22 s` live hit-stop with baked `lookat` shake (`amp 4.5`), then **launch the ball forward (`45→75 u/4sf`) inside the dark beam** instead of shrinking it to `[0,0,0]`.
2. **Eliminate `~1.8 s` of Dead Time (`7.11 s → ~5.3 s`):** Compress Cut 1 from `1.60 s` to `0.75 s` (deleting the `0.93 s` freeze); split monolithic `2.62 s` Cut 4 into a `0.65 s` violent recoil-and-launch cut plus a `0.70 s` ball-in-beam surge cut (deleting the `0.84 s` frozen tail).
3. **Fix Camera & Audio:** Move Cut 2's `kf 1` (`84.5`) camera jump cleanly to `kf 0`, raise Dutch roll to `20°–26°` in Cuts 2–4, add reactive `40–90°/4sf` hair lag, and expand SE from `5` to `11–14` cues.

---


### 3B. Multi-Player Shoots (2P & 3P — 5 Moves)

> **Multi-Player Audit Note:** For every 2P and 3P shoot below, both `L1` and every active partner (`L2`, `L3`) were audited via full forward kinematics (`partners_and_blockers.txt`) alongside the camera, ball, VFX, and SE tracks. Where `L1` is parked offstage (`Y = -247.5`) during a partner's solo beat, that offstage hold is explicitly distinguished from on-camera dead space.

---

#### 11. Koutei Penguin R (`皇帝ペンギンＲ` | `act=109820`, `cmd=484`, `koutei_penguin_r.py`, 2P Fire Shoot)

**Quantitative Profile vs Vanilla 2P Shoot:**
- **Duration:** `7.16 s` (`+12%` vs `6.40 s`) | **Timelines / Real Cuts:** `7 / 7` (`100%` real cuts—zero `CONT-SPLIT`s!) | **CTB Speed:** Uniform `0.5` | **SE:** `14` calls
- **Camera:** `Move=99.1%`, **`MaxRoll=13.0°`** (vs `23.5°`), `RealAngJump=69.3°` (`95.7°`, `153.5°`, `122.3°`, `42.9°`), `RealDistRatio=1.53×`, **`LookatShk=True`, `EyeShk=False`** (`eye` shake only 1 spike in Cuts 2 & 4), **Speedlines played (`True`)**, **`MoveStage=True`**
- **Ball:** `Aspect=2.28×` (Cut 4 squash-to-stretch flip `[1.32, 1.32, 0.58] → [1.36, 1.36, 2.39]`), `PeakSpd4=24.7 u/4sf` (Cut 2 first kick! **Cut 4 climax kick peaks at ONLY `11.7 u/4sf` and DECELERATES to `6.3 u/4sf`**, before creeping back to `10.7→14.1` in Cuts 5–6!), `PeakSpin4=257.6°/4sf` (**drops to `0–1°/4sf` across Cuts 5–6!**)
- **Body (`L1` + `L2`):** `L1` on-screen Cuts 0–2 (`ActJ=9.17 / 8.79 / 13.84`, real hair `184.8°/4sf`, `Thg=108.7°`, `Kn=92.9°`); `L2` on-screen Cuts 3–4 (`avgAJ=17.0` agile aerial flip in Cut 3, `w=158°`, `hr=95°`; Cut 4 solid volley `thg=100°`, `kn=87°`, `hr=206°`, **with a `4-kf` strict-still freeze at `kf 3–6`**). Both players hidden (`Y=-247.5`) in Cuts 5–6 (`2.33 s`).
- **Dead Space:** `L1` `StrictStill=60.5%` (mostly offstage in Cuts 3–6, **not** visible dead space in Cuts 3–4 when `L2` is on-camera); true visible dead/weak windows are Cut 0 `kf 22–29` (`0.27 s`), Cut 4 `L2` `4-kf` hit-stop freeze (`kf 3–6`), and **`2.33 s` of ultra-slow `6.3→14.1 u/4sf` projectile drift across Cuts 5–6**!

**Phase-by-Phase Breakdown:**
1. **Whistle Summon & Penguin Eruption — Cuts 0–1 (`0.00–1.60 s`, `29/19 kf @ 0.5`, Real Cut `95.7°`):**
   - *Character (`L1`; `L2` hidden):* `L1` leans back then snaps forward (`Cut 0 kf 15–18`: `Chest rx -22°→+52°`, `43°/4sf`, `lookat` shake `kf 20, 22`, `Roll=0°`), then settles into a crouched summon (`kf 22–29`, `Arms=0°`, `aJ=2–9`). Cut 1 shifts into a grounded preparatory wind-up (`Chest rx 52°→14°`, `ry 1°→32°`, `Roll=0°`) as `gburst_0` VFX & penguins emerge.
2. **`L1` Launching Volley — Cut 2 (`1.60–2.83 s`, `37 kf @ 0.5`, Real Cut `153.5°`):**
   - *Character & Ball:* Energetic run-in & volley (`ActJ=13.84`, `0` low frames): `kf 10–12` drives `Chest 82°/4sf`, `ThgR 109°/4sf`, `Hair 184.8°/4sf`, pinpoint `FtR-B=0.7 u` at `kf 10`! Ball blasts upward at `24.7 u/4sf` (`1.45×` Z-stretch, `168°→128°` spin) as `L1` executes a full leaping follow-through and landing crouch (`kf 27–30`: `Kn 128°/93°`). **Flaw:** Ball decelerates steeply from `24.7` down to `5.6 u/4sf` (`kf 37`) over a `0.87 s` post-kick tail while `L1` holds `0°` hair after `kf 25`.
3. **`L2` Aerial Flip Intercept — Cut 3 (`2.83–3.93 s`, `33 kf @ 0.5`, Real Cut `122.3°`):**
   - *Partner (`L2`; `L1` hidden):* `L2` performs an athletic mid-air flip (`avgAJ=17.0`, `Waist 158°/4sf`, `Hair 95°`) catching up to the rising ball (`Y 40→151`, decelerating `13.7→5.8 u/4sf`, `smk_p0_2` + `ball_embers0` VFX).
4. **`L2` Climax Volley & Inverted-Velocity Launch — Cut 4 (`3.93–4.83 s`, `27 kf @ 0.5`, Real Cut `23.0°`):**
   - *Impact (`kf 1–10`):* `L2` swings cleanly (`thg=100°`, `kn=87°`, `hr=206°`), compressing the ball `[1.32, 1.32, 0.58]` (`2.28×`) at `kf 2` with `6` `lookat` shake hits (`amp 5.4`), speedlines (`TP kf 4`), and `ball_head` VFX. **Flaws:** `L2` freezes strictly still (`aJ=0`) for `4 kf` (`kf 3–6`, `0.13 s`) inside hit-stop; and on `kf 11` release, although the ball flips nicely to `[1.26, 1.26, 1.94] → [1.38, 1.38, 2.42]`, **its launch velocity is ONLY `11.7 u/4sf`—LESS THAN HALF of `L1`'s `24.7 u/4sf` pass in Cut 2—and DECELERATES to a pathetic `6.3 u/4sf` at `kf 25` while spin collapses from `258°` to `1–6°/4sf`!**
5. **Slow Penguin-Flight Finale — Cuts 5–6 (`4.83–7.16 s`, `37/33 kf @ 0.5`, Real Cuts `30.6°`, `42.9°`):**
   - *Observable Defect:* Both players are hidden offstage (`Y=-247.5`) for **`2.33 full seconds`** (`33%` of the move) watching the giant stretched fireball (`[1.78, 1.78, 4.00]`) crawl forward at **`6.7→10.7 u/4sf` (Cut 5) and `10.9→14.1 u/4sf` (Cut 6)** with **`0°/4sf` ball spin**, zero camera shake, and timid `7.0°–8.5°` roll.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Strong athletic first half ruined by inverted climax speed:** `L1`'s Cut 2 kick (`13.84` actJ, `0.7 u` contact, `185°` hair) and `L2`'s Cut 3–4 aerial flip/volley (`17.0` avgAJ) are genuinely energetic and grounded—without VFX, Cuts 0–4 read like a real 2P relay. Then the climax *physically decelerates*: the setup pass (`24.7 u/4sf`) is more than **twice as fast** as the finishing shot (`11.7→6.3 u/4sf`), turning the final `2.33 s` into a slow-motion glide.

**Direct Vanilla Comparison (`Koutei Penguin 2gou 100290` / `Koutei Penguin 3gou 100850`, Part 2.1):**
- Vanilla penguin shoots (`Part 2.1`) use crisp `0.5–0.8 s` summon cuts, escalate ball speed from setup pass to finishing strike, keep the final penguin-escorted shot scorching forward (`40–75 u/4sf`) for `≤1.2 s` total, and push roll to `20°–25°`. `Koutei Penguin R` nails `7/7` real cuts, uniform `0.5` speed, `move_stage`, and `14` SE calls, but breaks the speed escalation curve completely in Cuts 4–6.

**Dead-Space Audit (`109820` Koutei Penguin R):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 22–29` (`0.73–0.97 s`) | `0.27 s` | `L1` holds leaned posture (`Arms=0°`, `w/c 0–4°`, `aJ=2–9`) at `Roll=0°` | Stalls slightly at end of summon whistle | Crisp cut out of summon pose (`Part 3.2`) | Trim `5 kf` (`0.17 s`) off Cut 0 tail to cut straight into Cut 1 wind-up |
| Cut 4 `kf 3–6` (`4.03–4.17 s`) | `0.13 s` | `L2` strict-still (`aJ=0`) during `4 kf` of climax hit-stop | Brief robotic lock on finishing volley | Live driving tension (`Part 3.4`) | Keep `L2` hip/knee pressing `4–6°/4sf` through `kf 3–6` |
| Cut 4 `kf 11`–Cut 6 `kf 33` (`4.30–7.16 s`) | **`2.86 s`** (`2.33 s` Cuts 5–6) | Finishing ball launches at `11.7`, decelerates to `6.3`, then crawls `6.7→14.1 u/4sf` at `0°` spin | Finishing shot is **2–4× slower** than Cut 2 setup pass (`24.7`), dragging out a `2.33 s` slow-mo flight | `1.1–1.4 s` accelerating `45–70 u/4sf` penguin rush (`Part 2.1`) | Cut Cuts 5–6 from `2.33 s` to `1.20 s`, launch Cut 4 at `32 u/4sf`, and accelerate Cuts 5–6 from **`40→70 u/4sf`** with `180°/4sf` spin |

**Scorecard (`109820` Koutei Penguin R):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Great `L1` Cut 2 volley (`24.7`) & `L2` Cut 3–4 flip, sabotaged by inverted climax velocity (`11.7→6.3 u/4sf`) |
| Physical weight and body mechanics | **7/10** | Strong `L1` (`13.84` actJ, `185°` hair) and `L2` (`17.0` avgAJ, `206°` hair); minor `4-kf` Cut 4 lock & zero hair late Cut 2 |
| Kick power | **4/10** | `2.28×` squash-to-stretch + `lookat` shake on Cut 4 are completely undermined by `11.7→6.3 u/4sf` weak launch & `0°` flight spin |
| Anticipation | **7/10** | Clear whistle summon → ground volley → aerial intercept → finishing volley 2P relay arc |
| Timing and pacing | **5/10** | Uniform `0.5` speed & `7/7` real cuts, but `7.16 s` drags due to `2.33 s` of slow-mo Cuts 5–6 |
| Elimination of dead space | **6/10** | Offstage hiding in Cuts 3–6 is intentional, but `2.33 s` slow projectile + `4-kf` `L2` hit-stop lock + Cut 0 tail waste time |
| Animation continuity | **7/10** | Clean `7/7` boundary cuts and smooth 2P handoff; velocity drop from `24.7` (Cut 2) to `11.7→6.3` (Cut 4) breaks kinetic continuity |
| Impact and follow-through | **5/10** | Strong Cut 2 landing & Cut 4 squash/shake, undercut by `4-kf` freeze & sluggish Cut 4→6 ball release |
| Camera choreography | **6/10** | `7/7` real cuts (`96°`, `154°`, `122°`), `lookat` shake; docked for `MaxRoll=13°` (`0°` in Cuts 0–1) and missing `eye` shake on Cuts 5–6 |
| Visual-effects synchronisation | **7/10** | Speedlines played, `move_stage`, `14` SE calls, penguin + smoke + `ball_head` synced cleanly to relay beats |
| Adherence to vanilla animation principles | **6/10** | Nails real cuts, uniform `0.5` speed, real hair, and 2P relay structure; fails finishing ball speed escalation and roll amplitude |

**Prioritized Correction Plan (`109820` Koutei Penguin R):**
1. **Fix the Inverted Climax Velocity Curve (Top Priority):** Launch the ball out of `L2`'s Cut 4 `kf 11` volley at **`34–40 u/4sf`** (never decelerating to `6.3`), and accelerate Cuts 5–6 monotonically from **`42→70 u/4sf`** with `180°/4sf` ball spin so the 2P finisher is decisively faster than `L1`'s `24.7` setup pass.
2. **Tighten the Finale (`7.16 s → ~5.90 s`):** Trim Cuts 5–6 from `2.33 s` combined to `1.20 s` (`0.65 s` + `0.55 s`) and shave `5 kf` off Cut 0's tail.
3. **Polish Cut 4 Hit-Stop & Roll:** Remove `L2`'s `4-kf` strict-still freeze (`Cut 4 kf 3–6`), add `eye` shake to Cut 4 `kf 2–4` and Cut 5 entry, and ramp Dutch roll to `20°–24°` in Cuts 3–4.

---

#### 12. The Crest (`ザ・クレスト` | `act=109980`, `cmd=466`, `the_crest.py`, 2P Earth Shoot, SB)

**Quantitative Profile vs Vanilla 2P Shoot:**
- **Duration:** **`4.10 s`** (`-36%` vs `6.40 s` — very compact) | **Timelines / Real Cuts:** `4 / 2` (**2 `CONT-SPLIT`s**: Cut 2 `0.1°` & Cut 3 `0.0°`, BOTH with huge mid-clip camera teleports!) | **CTB Speed:** Uniform `0.5` | **SE:** `10` calls
- **Camera:** `Move=100%`, **`MaxRoll=5.0°`** (vs `23.5°`!), `RealAngJump=10.2°` (Cut 1 is a timid `10.2°`), **mid-clip camera teleports on `kf 1` of Cut 2 (`70.8`) and Cut 3 (`142.6`)**, **`LookatShk=False`, `EyeShk=False`** (ZERO shake!), **Speedlines played (`True`)**
- **Ball:** `Aspect=1.60×` (mild `[0.70, 1.12, 1.12]` squash → `[0.90, 0.90, 1.34]` weak stretch, **reverts to `[1.0, 1.0, 1.0]` rigid sphere across ALL of Cuts 2–3!**), **`PeakSpd4=17.2 u/4sf`** (slow `11.7→17.2`), `PeakSpin4=120.0°/4sf`
- **Body (`L1` & mirrored `L2`):** `ActJ=6.29/22` (low), Share `Legs 62.1% / Arms 19.7% / Hair 5.8% / Core 12.4%` (**synthetic `7.1°` hair**), Peaks **`FtSpd=9.4`**, `Thg=197.4°`, `Kn=135.7°`. `L2` perfectly mirrors `L1` across all 4 cuts (same sprint, synced kick, same hit-stop, same frozen tail).
- **Dead Space:** `StrictStill=0.0%` (masked by `7°` synthetic hair!), **`BodyLow=42.3%`** (`1.66 s` frozen crouch across Cuts 2–3 = `40%` of the entire move, **plus an over-long `0.87 s` torso-dead hit-stop in Cut 1 `kf 14–39`!**)

**Phase-by-Phase Breakdown:**
1. **Mirrored Twin Sprint — Cut 0 (`0.00–0.47 s`, `14 kf @ 0.5`, Open):**
   - *Characters (`L1`/`L2`):* Crisp, synchronized twin sprint (`ActJ=13.43`, `Kn 136°/4sf`, `Thg 101°/4sf`, `Arms 251°`) converging on the descending ball (`Y 33.1→24.1`). Camera sits flat (`Roll=1.5°`, `eSpd4=0.7–3.4`).
2. **Synced Twin Kick, Bloated `0.87 s` Hit-Stop & Grounded Recoil — Cut 1 (`0.47–2.17 s`, `51 kf @ 0.5`, Real Cut `10.2°`):**
   - *Wind-Up & Kick (`kf 1–13`):* Strong twin ground plant (`kf 4–8`, `Y 9.3→8.7`, `Kn 121°`), followed by an energetic synchronized inward strike (`kf 10–13`: `Waist 41°`, `Chest 29°`, `Arms 170°`, `ThgL 197°`, `KnL 93°`, `FtL-B=3.7 u`).
   - *Over-Long Torso-Dead Hit-Stop (`kf 14–39`, **`0.87 s`**!):* **Nearly 3× vanilla hit-stop!** From `kf 18` to `kf 39`, **waist (`0°`), chest (`0°`), and arms (`0–1°`) freeze completely** while legs rhythmically pulse (`kf 25–39` `tR/kR 12–31°`) and the ball barely compresses (`[0.70, 1.12, 1.12]` = `1.6×`) with **ZERO camera shake**.
   - *Release & Recoil (`kf 40–51`):* Weak `[0.90, 0.90, 1.34]` stretch (`kf 40`) that vanishes back to `[1.0, 1.0, 1.0]` by `kf 44`; **ball launches at only `11.7→12.5 u/4sf`**. `L1`/`L2` do execute an authentic heavy backward landing slide (`kf 44–51`: `Y 12.2→6.7`, `Kn 110°/119°`)—the move's best weight beat.
3. **Mid-Clip Camera Teleports & `1.66 s` Frozen Twin Statues — Cuts 2–3 (`2.17–4.10 s`, `24/34 kf @ 0.5`, TWO `CONT-SPLIT`s `0.1°`, `0.0°`):**
   - *Camera Bugs:* Cut 2 starts at `jump=0.1°` then **teleports `70.8` units (`Dist 66.6→52.9`) on `kf 1`**; Cut 3 starts at `jump=0.0°` then **teleports `142.6` units (`Dist 42.5→135.0`) on `kf 1`!** Max roll is only `3.5°–4.0°` with zero shake.
   - *Dead Space:* Both `L1` and `L2` freeze into `aJ=1` statues (`0–2°` across all joints, synthetic `7°` hair) from `Cut 2 kf 9` through ALL of `Cut 3` (`0.53 s + 1.13 s = 1.66 s` — **`40%` of the entire `4.10 s` move!**) while the rigid `[1,1,1]` ball creeps from `12.6` to `17.2 u/4sf` under `aura`/`wake` VFX.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Great `1.0 s` core trapped inside `2.53 s` of stall and flat camera:** Without VFX, the mirrored twin sprint (`Cut 0`), synchronized twin volley (`Cut 1 kf 10–13`), and heavy landing slide (`Cut 1 kf 44–51`) look genuinely cohesive. Unfortunately, `62%` of this short `4.10 s` move is consumed by an `0.87 s` torso-dead hit-stop (`Cut 1 kf 14–39`) and `1.66 s` of frozen statues watching a slow `12.5→17.2 u/4sf` ball—with **`MaxRoll=5.0°`, ZERO shake, and two broken `kf 1` camera teleports**.

**Direct Vanilla Comparison (`Twin Boost` / `The Earth` / `Inazuma-1gou 100250`, Part 2.1):**
- Compact vanilla 2P ground shoots (`4.5–5.5 s`, Part 2.1) compress twin contact hit-stop to `0.25–0.30 s`, blast the ball at `45–65 u/4sf` with `≥2.2×` squash-to-stretch and heavy `lookat`+`eye` shake, frame the twin strike with `≥60°` angle cuts and `20°+` Dutch roll, and keep closing projectile cuts punchy (`0.7–0.9 s`).

**Dead-Space Audit (`109980` The Crest):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 1 `kf 14–39` (`0.93–1.77 s`) | **`0.87 s`** | Torso/arms `0/0/0` frozen hit-stop with mild `1.6×` squash & zero shake | `3×` too long; dead torso drains kick impulse before release | `0.23–0.30 s` (`7–9 kf`) live-torque hit-stop + shake (`Part 3.4`) | Trim `17 kf` (`0.57 s`) from Cut 1 hit-stop; add `lookat`+`eye` shake and progressive `[1.45, 1.45, 0.50]` squash |
| Cut 2 `kf 9`–Cut 3 `kf 34` (`2.47–4.10 s`) | **`1.66 s`** | Both `L1` & `L2` frozen (`aJ=1`, `0–2°` body) while rigid `[1,1,1]` ball creeps `13.2→17.2` | `40%` of the entire move is dead statues + slow ball | Single `0.85 s` accelerating `48–65 u/4sf` stretched shot (`Part 3.4`) | Merge Cuts 2–3 into one `0.90 s` cut (`-1.03 s`), launch ball at `45→65 u/4sf` with `[0.80, 0.80, 1.85]` stretch |

**Scorecard (`109980` The Crest):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **4/10** | Good twin run-in & kick recoil, killed by `0.87 s` torso-dead hit-stop and slow `11.7→17.2 u/4sf` launch |
| Physical weight and body mechanics | **5/10** | Solid twin sprint (`13.43` actJ) & `110°/119°` landing recoil, dragged down by `42.3%` `BodyLow` & `7.1°` synthetic hair |
| Kick power | **3/10** | Mild `1.6×` squash, `11.7→17.2 u/4sf` ball speed, rigid `[1,1,1]` flight, and **ZERO camera shake** |
| Anticipation | **6/10** | Crisp `0.47 s` twin sprint + grounded plant (`kf 4–8`) cleanly sets up the twin volley |
| Timing and pacing | **4/10** | Compact `4.10 s` & uniform `0.5` speed, but `62%` of runtime is spent in an `0.87 s` hit-stop + `1.66 s` slow tail |
| Elimination of dead space | **3/10** | **`42.3%` `BodyLow`** (`1.66 s` frozen) + `0.87 s` torso-dead hit-stop |
| Animation continuity | **4/10** | Synced `L1`/`L2` motion is clean, but `kf 1` camera teleports (`70.8` & `142.6`) on both Cuts 2 & 3 break continuity |
| Impact and follow-through | **4/10** | Authentic `kf 44–51` landing slide wasted after a `0.87 s` shake-less hit-stop and weak ball launch |
| Camera choreography | **2/10** | **`MaxRoll=5.0°`**, **ZERO shake**, timid `10.2°` Cut 1, and **2 broken `kf 1` mid-clip teleports (`70.8`, `142.6`)** |
| Visual-effects synchronisation | **7/10** | Rich `ring`/`form`/`imp`/`aura`/`wake` VFX (`38/38`, `20/23`, `17/17` parts), speedlines, `10` SE calls—doing all the heavy lifting |
| Adherence to vanilla animation principles | **3/10** | Fails camera cuts, roll, shake, hit-stop duration, ball stretch/velocity, and hair realism |

**Prioritized Correction Plan (`109980` The Crest):**
1. **Fix Camera Cuts, Roll & Shake (Top Priority):** Move Cut 2 `kf 1` (`70.8`) and Cut 3 `kf 1` (`142.6`) teleports onto `kf 0` (`≥55°` real cuts), boost Cut 1 angle jump from `10.2°` to `≥60°`, ramp Dutch roll to `18°–24°`, and add `lookat`+`eye` shake (`amp 4.5`) on Cut 1 impact & release.
2. **Compress Hit-Stop & Accelerate Ball:** Shorten Cut 1 hit-stop from `0.87 s` (`26 kf`) to `0.27 s` (`8 kf`) with `2.8×` squash `[1.45, 1.45, 0.52]`; flip to `[0.80, 0.80, 1.85]` stretch at **`42→65 u/4sf`** across a single punchy `0.90 s` final cut.
3. **Replace Synthetic Hair:** Replace constant `7.1°` hair jitter with `35–80°/4sf` reactive whip on sprint, strike, and recoil.

---

#### 13. Tempest Break (`テンペストブレイク` | `act=109690`, `cmd=496`, `tempest_break.py`, 3P Wind Shoot)

**Quantitative Profile vs Vanilla 3P Shoot:**
- **Duration:** `8.82 s` (`+17%` vs `7.55 s`) | **Timelines / Real Cuts:** `9 / 8` (`Cut 6` is a `CONT-SPLIT 1.7°`) | **CTB Speed:** 3 speeds (`0.5, 0.625, 0.875`) | **SE:** **`25` calls** (rich audio!)
- **Camera:** `Move=95.5%` (**Cut 4 camera frozen `eSpd4=0.0` for `kf 0–13`, `0.35 s`, `Move=55.2%`**; Cut 6 camera frozen `eSpd4=0.0` for `kf 19–28`, `0.33 s`!), **`MaxRoll=21.0°`** (close to vanilla `25.1°`!), `RealAngJump=37.9°` (`74.4°`, `96.6°`, `48.9°`), `RealDistRatio=1.22×` (`3.09×` in Cut 5), **`LookatShk=True`, `EyeShk=True`**, **Speedlines LOADED (`TP` called) but `played=False` (NOT rendered!)**
- **Ball:** **`Aspect=5.19×`** (`[1.33, 2.54, 0.49]` extreme triple-squash → `[1.17, 1.17, 3.61]` stretch!), **`PeakSpd4=21.9 u/4sf`** (Cut 7; **Cut 6 triple-kick launch peaks at only `13.6` and drops to `6.9 u/4sf`!**), `PeakSpin4=346.4°/4sf`
- **Body (`L1`, `L2`, `L3`):** **`ActJ=10.28/22`** (matches vanilla `10.17`!), Share `Legs 42.2% / Arms 30.0% / Hair 5.3% / Core 22.5%` (**synthetic `6.5°` hair**), Peaks `FtSpd=17.0`, `Thg=108.3°`, `Kn=124.0°`. Every player gets an active solo beat (`L1` Cut 0 & 4, `L2` Cut 2, `L3` Cut 3) plus synchronized 3P convergence & strike in Cuts 5–6.
- **Dead Space:** `StrictStill=0.0%`, `BodyLow=2.0%` (`0` formal low windows—**great continuous body motion!**), **HOWEVER** Cut 6 holds an over-long **`0.83 s` hit-stop (`kf 7–31`)** with `0–2°` waist/chest and frozen camera (`kf 19–28`)!

**Phase-by-Phase Breakdown:**
1. **`L1` Wind-Up & Launch Pass + Sky Ellipsis — Cuts 0–1 (`0.00–1.46 s`, `44/15 kf @ 0.625 / 0.875`, Real Cut `74.4°`):**
   - *Character (`L1`):* Smooth stance coil (`Cut 0 kf 0–28`), sharp torso-whip launch (`kf 30–33`: `Waist 45°`, `Chest 28°`, `KnR 82°`, `lookat`+`eye` shake, ball up at `13.5 u/4sf`). **Great vanilla spatial ellipsis** in Cut 1 (`0.29 s`, ball-only cut jumping straight from `Y=33.4` to `Y=264.9` under `sky`/`filigree` VFX!).
2. **`L2` & `L3` Solo Aerial Relays — Cuts 2–3 (`1.46–3.91 s`, `47/45 kf @ 0.625`, Real Cuts `14.8°`, `32.3°`):**
   - *Partners (`L2` Cut 2, `L3` Cut 3):* Both partners deliver full aerial strikes (`L2` `kf 24–27`: `KnR 63°`, `FtR-B=4.4 u`, ball `16.4 u/4sf`, `Roll=-14°`; `L3` `kf 24–27`: `Waist 37°`, `Chest 34°`, `KnR 124°`, `FtR-B=3.2 u`, `3.25×` squash `[1.43, 1.43, 0.44]` → `[0.82, 0.82, 1.91]` stretch at `19.5 u/4sf` with `lookat`+`eye` shake, `Roll=16°`!). Minor drag on Cut 2 & 3 tails (`kf 40–47`, ball slowing to `0.7–1.3 u/4sf`).
3. **`L1` Leap & 3P Convergence — Cuts 4–5 (`3.91–5.99 s`, `29/39 kf @ 0.625 / 0.5`, Real Cuts `37.0°`, `37.9°`):**
   - *Character (`L1` then `L1/L2/L3`):* `L1` executes a deep aerial tuck-and-launch (`Cut 4 kf 10–18`, `Kn 103°/102°`, `Thg 104°/108°`, `Roll=-19.7°`)—**but camera is parked motionless (`eSpd4=0.0`, `Move=55.2%`) for the first `0.35 s` (`kf 0–13`)!** Cut 5 pulls wide (`Dist 152→92`, `Roll=-21.0°`) as all three attackers converge cleanly around the hovering ball (`kf 0–39`, slightly long at `1.30 s` with `kf 30–36` slowing to `aJ=3–6`).
4. **3P Climax Strike, Over-Long Hit-Stop & Weak Launch — Cut 6 (`5.99–7.35 s`, `41 kf @ 0.5`, `CONT-SPLIT 1.7°`):**
   - *Strike (`kf 2–6`):* All 3 attackers whip inward (`Chest 20°`, `Arms 84°`, `KnR 62°`, `FtR-B=5.2 u`, `lookat` shake `kf 7`).
   - *Bloated Hit-Stop (`kf 7–31`, **`0.83 s`**!):* Ball builds an awesome **`5.19×` squash (`[1.33, 2.54, 0.49]`)**, **but `0.83 s` is ~3× vanilla hit-stop**: waist/chest sit at `0–2°` (`kf 9–28`, `aJ=2–6`), and **the camera eye freezes completely (`eSpd4=0.0`) across `kf 19–28` (`0.33 s`)**!
   - *Release Defect (`kf 33–41`):* Ball flips dramatically to `[1.17, 1.17, 3.61]` (`3.09×` stretch) with `lookat`+`eye` shake (`kf 33`), **yet launch speed peaks at ONLY `13.6 u/4sf` (`kf 35`) and immediately HALVES to `6.9 u/4sf` for `kf 36–41`!** Moreover, speedlines were scripted (`TP kf 12`) but failed to render (`played=False`).
5. **Decent Accelerating Projectile Finale — Cuts 7–8 (`7.35–8.82 s`, `25/24 kf @ 0.625 / 0.5`, Real Cuts `96.6°`, `48.9°`):**
   - *Ball & Camera:* Clean ball-only finale (`p=[]`, zero frozen-player clutter!) accelerating steadily `17.8→21.9 u/4sf` in Cut 7 (`jet0` VFX) and `17.8→20.9` in Cut 8 (`Roll=0°`), still roughly **half of vanilla's `45–80+ u/4sf`** 3P launch speed, with no final camera shake.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Best-structured 3P Shoot in the custom roster (`6.5/10` feel without VFX):** Unlike `Raiou Inferno` or `Royal Crest`, all three players actually *play football together*—each gets a distinct athletic kick, spatial ellipsis works (`Cut 1`), `MaxRoll=21.0°` approaches vanilla, `ActJ=10.28` matches vanilla, and `5.19×` triple-squash is spectacular. Only 4 concrete flaws hold it back from true A-tier: the `0.83 s` hit-stop with `0.33 s` frozen camera, the `13.6→6.9 u/4sf` post-climax slowdown, the `0.35 s` frozen Cut 4 camera, and broken speedlines (`played=False`) + `6.5°` synthetic hair.

**Direct Vanilla Comparison (`Grand Fire 100860` / `Big Bang` / `Tri-Pegasus`, Part 2.1):**
- Matches vanilla 3P orchestration (`Part 2.1`): distinct solo beats for all 3 players, spatial ellipsis, `25` SE calls, `21°` roll, `lookat`+`eye` shake, and player-free projectile cuts. Falls short on vanilla's `0.25–0.33 s` hit-stop cap, `100%` moving camera, `50–80 u/4sf` 3P release velocity, and working speedlines.

**Dead-Space Audit (`109690` Tempest Break):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 4 `kf 0–13` (`3.91–4.26 s`) | `0.35 s` | Camera eye 100% parked (`eSpd4=0.0`, `Roll=0°`) during `L1` crouch | Static tripod opening breaks 3P aerial rhythm | `100%` moving camera (`Part 3.6`) | Add `eSpd4 ≥ 5.0` dolly-in and `-6°→-19°` roll ramp from `kf 0` |
| Cut 5 `kf 18–36` (`5.29–5.89 s`) | `0.60 s` | Slow convergence float (`aJ=3–9`, `w/c 0–1°`, ball `0.5–0.7 u/4sf`) | Over-extends 3P arrival before the strike | `0.6–0.8 s` brisk convergence (`Part 2.1`) | Trim `14 kf` (`0.47 s`) from Cut 5 so convergence drives straight into Cut 6 |
| Cut 6 `kf 7–31` (`6.22–7.02 s`) | **`0.83 s`** | Hit-stop `3×` too long; `w/c 0–2°`, **camera frozen `eSpd4=0.0` `kf 19–28` (`0.33 s`)** | Stalls climax energy; dead camera mid-impact | `0.25–0.35 s` (`8–11 kf`) live hit-stop with moving push-in (`Part 3.4`) | Compress Cut 6 hit-stop to `10 kf` (`0.33 s`) with continuous push-in (`eSpd4 ≥ 5.0`) + real `≥60°` cut from Cut 5 |
| Cut 6 `kf 36–41` (`7.19–7.35 s`) | `0.17 s` | Ball velocity halves (`13.6→6.9 u/4sf`) right after triple-kick release | Instantly deflates climax launch energy | Accelerating `45→75 u/4sf` launch (`Part 3.4`) | Launch at `38 u/4sf` (`kf 33`) accelerating to **`55–70 u/4sf`** through Cuts 7–8 |

**Scorecard (`109690` Tempest Break):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **6/10** | Strong 3-player relay & `Cut 1` ellipsis, undermined by `0.83 s` hit-stop stall and `13.6→6.9 u/4sf` climax drop |
| Physical weight and body mechanics | **7/10** | Vanilla-level `ActJ=10.28`, active solo kicks for all 3 players, `2.0%` `BodyLow`; docked for `6.5°` synthetic hair |
| Kick power | **6/10** | Awesome `5.19×` squash-to-stretch & `lookat`+`eye` shake, heavily capped by `13.6→6.9→21.9 u/4sf` slow launch |
| Anticipation | **7/10** | Clear 3P escalation (pass → `L2` → `L3` → `L1` leap → 3P strike); Cut 5 convergence lingers `~0.5 s` too long |
| Timing and pacing | **6/10** | `8.82 s` (`+17%`), 3 CTB speeds (`0.5/0.625/0.875`), `25` SE calls; `0.83 s` hit-stop & Cut 5 drag slow the climax |
| Elimination of dead space | **6/10** | Zero formal `BodyLow` windows, but `0.35 s` Cut 4 cam freeze + `0.33 s` Cut 6 cam freeze + `0.83 s` hit-stop drag |
| Animation continuity | **7/10** | Smooth multi-player handoffs and clean Cut 7–8 projectile finish; `13.6→6.9→17.8` ball velocity dip jars continuity |
| Impact and follow-through | **6/10** | Extreme `5.19×` compression and strong `L3` Cut 3 strike, hurt by `0.83 s` stall and halved post-launch ball speed |
| Camera choreography | **6/10** | **`MaxRoll=21.0°`**, `8/8` strong angle jumps (`74°`, `97°`), `lookat`+`eye` shake; docked for `0.68 s` total frozen cam & `1.7°` Cut 6 split |
| Visual-effects synchronisation | **7/10** | `25` SE calls + rich `hail`/`filigree`/`shock`/`flare`/`jet` VFX, **docked for `Speedlines played=False` bug!** |
| Adherence to vanilla animation principles | **7/10** | **Best 3P Shoot in the custom roster**—closest to vanilla 3P structure, roll, and body density; needs hit-stop, speedline, and ball-speed fixes |

**Prioritized Correction Plan (`109690` Tempest Break):**
1. **Compress Cut 6 Hit-Stop & Fix Launch Velocity (`8.82 s → ~7.55 s`):** Trim `15 kf` (`0.50 s`) from Cut 6 hit-stop (`kf 7–31 → 10 kf`) and `14 kf` (`0.47 s`) from Cut 5 convergence; replace the `13.6→6.9` release dip with a **`38→68 u/4sf`** accelerating launch across Cuts 6–8, and replace the Cut 5→6 `1.7°` split with a real `≥60°` angle cut.
2. **Eliminate Camera Freezes & Fix Speedlines:** Animate Cut 4 `kf 0–13` (`eSpd4 ≥ 5.0`) and Cut 6 hit-stop (`eSpd4 ≥ 4.0`, zero `0.0` stall); fix the `TP` / speedline clip trigger so speedlines actually render (`played=True`) on Cut 6–8!
3. **Unify CTB Speed & Hair:** Standardize all cuts to `0.5` CTB speed and replace synthetic `6.5°` hair with reactive `40–100°/4sf` wind-whip across all 3 attackers.

---

#### 14. Raiou Inferno (`らいおうインフェルノ` | `act=109780`, `cmd=487`, `raiou_inferno.py`, 3P Fire Shoot)

**Quantitative Profile vs Vanilla 3P Shoot:**
- **Duration:** **`10.20 s`** (`+35%` vs `7.55 s` — **longest Shoot in the custom roster!**) | **Timelines / Real Cuts:** **`5 / 4` (Cut 2 alone is a monolithic `4.60 s` — `45%` of the entire move!!)** | **CTB Speed:** Uniform `0.5` | **SE:** **`33` calls**
- **Camera:** `Move=99.3%`, **`MaxRoll=8.5°`** (vs `25.1°`; **`Roll=0.0°` across ALL of Cut 0 AND ALL `4.60 s` of Cut 2!**), `RealAngJump=36.8°` (Cut 2 `10.9°`, Cut 3 `CONT-SPLIT 0.0°`), **`LookatShk=False`, `EyeShk=False` (ZERO camera shake in a `10.20 s` 3P inferno shoot!!)**, Speedlines played (`True`), `MoveStage=True`
- **Ball:** `Aspect=2.82×` (`[1.18, 0.70, 1.18] → [0.85, 2.40, 0.85]` vertical pop in Cut 2 `kf 16–17`, plus `[1.59, 1.59, 0.79] → [1.05, 1.05, 1.42]` climax), **`PeakSpd4=24.3 u/4sf` (Cut 2 pop; climax kick peaks at ONLY `14.8` and DECELERATES to `9.2 u/4sf` across Cuts 2–3 before creeping back to `14.8` in Cut 4!)**
- **Body (`L1`, `L2`, `L3`):** `L1` is genuinely athletic in Cut 0 (`ActJ=15.07`, `Hair 107.3°`, `Arms 230°`, `Kn 85°`)—then **1-kf static for the remaining `8.27 s` (`Cuts 1–4`)!** `L2` is 1-kf static in Cuts 0–1, then executes a full **`4.60 s` athletic climb & volley in Cut 2 (`0/138` low, `avgAJ=12.6`, leaps to `Y=422.9`, `thg=156°`)** before slowly drifting down in Cut 3 (`0.25`) and freezing in Cut 4. **`L3` sits `35/58` `bodyLow` in Cut 0 and 1-kf STATIC across ALL of Cuts 1, 2, 3, and 4—a "3P" move where the 3rd player barely participates!**
- **Dead Space:** `L1` `StrictStill=6.5%` (only 1 keyframe per cut in Cuts 1–4); **true pacing disaster is `1.20 s` Cut 1 where ALL 3 PLAYERS ARE 1-KF STATIC watching a slow `8.1→9.8 u/4sf` ball roll across the field, PLUS `2.47 s` of slow `9.2→14.8 u/4sf` ball drift across Cuts 3–4, PLUS `4.60 s` uncut Cut 2 at `Roll=0°` with ZERO shake!**

**Phase-by-Phase Breakdown:**
1. **`L1` Opening Ground Pass — Cut 0 (`0.00–1.93 s`, `58 kf @ 0.5`, Open):**
   - *Characters (`L1` active; `L2` 1-kf static; `L3` `35/58` low):* `L1` executes a genuinely dynamic run-in and sharp volley (`kf 25–30`: `Chest 49°`, `Arms 230°`, `Kn 85°/73°`, `FtR-B=3.4 u`, `1.71×` squash `[1.16, 1.16, 0.68]` → `23.5 u/4sf` pass!), followed by an energetic leap and landing (`kf 32–58`, `ActJ=15.07`, `Hair 104°`). **Flaws:** `Roll=0.0°` throughout; ball drops immediately from `23.5` to `8.2 u/4sf` across `kf 32–58` (`0.93 s` slow ground travel).
2. **All-3-Players-Static Ball-Watch Cut — Cut 1 (`1.93–3.13 s`, `36 kf @ 0.5`, Real Cut `36.8°`):**
   - *Observable Defect:* For **`1.20 full seconds`**, **ALL THREE PLAYERS (`L1`, `L2`, `L3`) are 1-keyframe static** while the camera slowly orbits (`Roll=-7.5°`) a ball rolling slowly from `Z=-96.3` to `Z=+61.1` at `8.1→9.8 u/4sf` (`cage_l` VFX)! Zero spatial ellipsis (`Part 3.2`).
3. **Monolithic `4.60 s` Single-Shot `L2` Solo & Weak Climax — Cut 2 (`3.13–7.73 s`, `138 kf @ 0.5`, Real Cut `10.9°`):**
   - *`L2` Athletic Sequence (`L1`/`L3` 1-kf static):* `L2` sprints in, pops the ball vertically at `kf 16–17` (`2.82×` vertical stretch `[0.85, 2.40, 0.85]`, `24.3 u/4sf` upward, `Y 7.2→436.0`), leaps skyward alongside it (`Y→422.9`, `avgAJ=12.6`, `0/138` low, `move_stage` swaps sky at `kf 124`), winds up, and strikes at `kf 118–124` (`thg=156°`, ball squashes `2.01×` `[1.59, 1.59, 0.79]` → `[1.05, 1.05, 1.42]`, speedlines `TP kf 248`).
   - *Catastrophic Directing & Impact Failures:* (a) **One unbroken `4.60 s` camera shot (`138 kf`) at `Roll=0.0°` and ZERO camera shake (`LookatShk=False, EyeShk=False`)** covering ground intercept, `Y=7→436` real-time ascent (`2.37 s` watching ball decelerate `24.3→0.0 u/4sf`!), aerial wind-up, hit-stop, AND climax launch! (b) **Finishing kick launches at ONLY `14.8 u/4sf` (`kf 125`) and DECELERATES to `12.0 u/4sf` (`kf 138`)**—nearly **half** the speed of Cut 0's `23.5` pass and Cut 2's `24.3` pop!
4. **Slow Decelerating Dive Finale — Cuts 3–4 (`7.73–10.20 s`, `42/32 kf @ 0.5`, `CONT-SPLIT 0.0°` then Real Cut `110.1°`):**
   - *Observable Defects:* `L1` and `L3` remain 1-kf static while `L2` drifts slowly downward (`Cut 3`). Across **`2.47 full seconds`**, the `bow0`/`bow1` inferno projectile **decelerates further from `11.8` down to `9.2 u/4sf` (`Cut 3 kf 29–32`)**, then slowly creeps back to `14.8 u/4sf` (`Cut 4 kf 32`)—with ZERO camera shake, `6.0°–8.5°` roll, and `Cut 3` starting on a `0.0°` `CONT-SPLIT`.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Extreme structural bloat drowning two good individual animations:** `L1` (Cut 0, `15.07` actJ) and `L2` (Cut 2, `12.6` avgAJ) are animated with genuine athletic energy, and `33` SE calls show strong audio ambition. Without VFX, however, this `10.20 s` "3P" shoot completely collapses: `L3` is practically a prop, **`1.20 s` (Cut 1) + `2.37 s` (Cut 2 `Y 7→436` ascent) + `2.47 s` (Cuts 3–4 slow `9–14 u/4sf` dive) = `6.04 s` (`59%` of the move)** are spent watching a slow ball travel in real time, Cut 2 runs `4.60 s` without a single camera cut, roll is `0°` on every kick, shake is **completely absent**, and the climax strike (`14.8→9.2 u/4sf`) is **slower than the opening pass (`23.5`)**!

**Direct Vanilla Comparison (`Chaos Break` / `Big Bang` / `Grand Fire`, Part 2.1):**
- Vanilla 3P spectacles (`7.55 s` median, `8.5` cuts, `25.1°` roll, `lookat`+`eye` shake) never run a `4.60 s` uncut shot, never leave the 3rd attacker idle across 4 cuts, cut out dead flight via spatial ellipsis (`Part 3.2`), and accelerate finishing shots above `45–80 u/4sf`.

**Dead-Space Audit (`109780` Raiou Inferno):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 1 (`1.93–3.13 s`) | **`1.20 s`** | ALL 3 players 1-kf static; ball rolls `8.1→9.8 u/4sf` across pitch | Pure dead travel time with zero player action | Spatial ellipsis (`Part 3.2`): cut straight from `L1` pass to `L2` receive | **Delete Cut 1 entirely** (or compress to `0.25 s` fast `30 u/4sf` pass cut) |
| Cut 2 `kf 24–96` (`3.93–6.33 s`) | **`2.40 s`** (in `4.60 s` single cut) | Real-time ball/player ascent `Y 100→436`, decelerating `21.9→0.0→0.6` at `Roll=0°` | Zero cuts for `4.60 s`; watches entire elevator climb in real time | Hard cut from takeoff straight to aerial apex (`Meteor Blade`, Part 1.6) | Split Cut 2 into 3 real cuts (`≥60°` jumps, `20°–26°` roll) and ellipsis-cut `1.70 s` of vertical climb |
| Cuts 3–4 (`7.73–10.20 s`) | **`2.47 s`** | `L1`/`L3` static, `L2` drifts; climax ball decelerates `11.8→9.2→14.8 u/4sf`, zero shake | Endless slow-mo projectile that is slower than the opening pass! | `1.1–1.3 s` accelerating `48–75 u/4sf` dive with shake (`Part 3.4`) | Merge into `1.20 s` (`2` crisp `0.60 s` real cuts), launch Cut 2 climax at `38 u/4sf` accelerating to **`70 u/4sf`** |

**Scorecard (`109780` Raiou Inferno):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **3/10** | Great `L1` Cut 0 & `L2` Cut 2 kinematics utterly dissipated by `1.20 s` dead Cut 1, `2.40 s` climb, and `14.8→9.2` decelerating climax |
| Physical weight and body mechanics | **6/10** | High-quality `L1` (`15.07` actJ, `107°` hair) & `L2` (`12.6` avgAJ) work, sharply docked because **`L3` is nearly static across the whole move** |
| Kick power | **3/10** | Good `2.82×`/`2.01×` ball squash, completely undone by **`14.8→9.2 u/4sf` climax speed** (slower than Cut 0 pass!) and **ZERO shake** |
| Anticipation | **4/10** | `6+ s` of real-time travel exhausts anticipation long before `L2` strikes at `t=7.1 s` |
| Timing and pacing | **2/10** | **Worst pacing bloat among Shoots:** `10.20 s` (`+35%`), monolithic `4.60 s` Cut 2 (`45%`), `1.20 s` dead Cut 1 |
| Elimination of dead space | **2/10** | `~6.0 s` of unedited travel/slow-ball drift + inactive `L3` throughout |
| Animation continuity | **4/10** | Smooth within `L1` Cut 0 & `L2` Cut 2, but `CONT-SPLIT 0.0°` Cut 3 and `23.5→8.1→24.3→0.0→14.8→9.2` speed roller-coaster break flow |
| Impact and follow-through | **4/10** | Good Cut 0 kick/landing & Cut 2 squash, ruined by shake-less, roll-less, decelerating climax release |
| Camera choreography | **2/10** | **`MaxRoll=8.5°` (`0°` on ALL kicks!)**, **ZERO shake (`Lookat=False, Eye=False`)**, `4.60 s` single shot, `0.0°` Cut 3 split |
| Visual-effects synchronisation | **7/10** | Rich `33` SE calls, `mane_outer`/`ball_orb`/`bow0/1` VFX, speedlines, `move_stage`—forced to compensate for missing cuts & shake |
| Adherence to vanilla animation principles | **3/10** | Uniform `0.5` speed & strong `L1`/`L2` hair/body only; violates 3P participation, cut cadence, ellipsis, roll, shake, and ball speed |

**Prioritized Correction Plan (`109780` Raiou Inferno):**
1. **Cut `~3.4 s` of Travel & Split Monolithic Cut 2 (`10.20 s → ~6.8 s`):** Delete `0.95 s` of dead Cut 1; split `4.60 s` Cut 2 into 3 real cuts (`0.85 s` `L2` intercept/pop → ellipsis hard-cut → `0.95 s` `L2`+`L3` aerial convergence → `0.85 s` climax strike), giving **`L3` an active aerial assist/combo strike** so all 3 players actually earn the 3P designation.
2. **Add Real Camera Energy (`Roll`, `Shake`, `Cuts`):** Tilt Dutch roll to `20°–26°` on all aerial and climax cuts, bake `lookat`+`eye` shake (`amp 4.5–6.0`) onto Cut 0 kick, Cut 2 pop, and Cut 2 climax strike, and replace Cut 3's `0.0°` split with a `≥65°` real cut.
3. **Fix Climax Ball Velocity (`14.8→9.2` → `38→72 u/4sf`):** Launch Cut 2 `kf 125` at `38 u/4sf` with `[0.80, 0.80, 1.95]` stretch and accelerate monotonically to **`72 u/4sf`** across a crisp `1.20 s` Cuts 3–4 finale.

---

#### 15. Royal Crest (`ロイヤルクレスト` | `act=109970`, `cmd=467`, `royal_crest.py`, 3P Earth Shoot)

**Quantitative Profile vs Vanilla 3P Shoot:**
- **Duration:** **`5.26 s`** (`-30%` vs `7.55 s`) | **Timelines / Real Cuts:** `6 / 6` (`100%` real cuts—**BUT Cuts 2 & 3 literally replay the EXACT SAME animation frames twice!**) | **CTB Speed:** Uniform `0.5` | **SE:** `13` calls
- **Camera:** `Move=99.4%`, `MaxRoll=14.0°` (vs `25.1°`), `RealAngJump=59.4°` (`61.3°`, `59.4°`, `46.7°`, `119.2°`), `RealDistRatio=1.52×`, **`LookatShk=False`** (`EyeShk=True`, only 1 tiny `lookat` tick in Cut 4), **Speedlines played (`True`)**
- **Ball:** `Aspect=1.73×` (mild `[0.83, 1.14, 0.66]` squash → `[0.92, 0.92, 1.30]` stretch, **reverts to `[1.0, 1.0, 1.0]` rigid sphere across ALL of Cut 5!**), **`PeakSpd4=19.7 u/4sf`** (`13.1→19.7`), `PeakSpin4=200.0°/4sf`
- **Body (`L1`, `L2`, `L3`):** `ActJ=8.41/22` (below vanilla `10.17`), Share `Legs 52.0% / Arms 24.5% / Hair 5.4% / Core 18.2%` (**synthetic `7.1°` hair**), Peaks `FtSpd=9.7`, `Thg=129.2°`, `Kn=178.7°`. **SEVERE PARTNER RIG BUGS (`partners_and_blockers.txt`):**
  - **Cut 0:** `L2` and `L3` legs are **completely frozen `0/0` (`thg=0, kn=0`) for `kf 1–24`** while their arms pump `79°`, then **snap `233°/166°` in 1 single frame at `kf 25`!**
  - **Cut 1:** `L2` and `L3` suffer **repeated `355°–357°` thigh gimbal flips every 5 frames!**
  - **Cuts 2 & 3:** Literally replay overlapping global keyframes (`Waist Y 8.4→27.3→22.9`, `Ball Y 39.3→15.6`) **TWICE in a row** from two angles, then **Cut 4 rewinds AGAIN to `Y=26.8, Ball Y=24.0`** (overlapping Cut 3 `kf 12–16`!)—a triple temporal-overlap glitch!
- **Dead Space:** `StrictStill=0.0%` (masked by `7°` hair), **`BodyLow=31.6%`** (`Cut 4 kf 15–21` `0.23 s` + **`Cut 5 kf 7–39` `1.10 s` frozen landing across all 3 players!**)

**Phase-by-Phase Breakdown:**
1. **`L1` Chip-Up & Broken Partner Sprint — Cut 0 (`0.00–0.83 s`, `25 kf @ 0.5`, Open):**
   - *Characters:* `L1` runs in smoothly (`ActJ=11.44`, `Z -13.3→-5.8`) and chips the ball upward (`kf 15–16`, `KnR 46°`, `7.2 u/4sf`, `sweep` VFX). **CRITICAL BUG:** Partners `L2` & `L3` glide forward with **frozen `0/0` legs (`thg=0, kn=0`) for `24` straight frames**, pumping arms `79°`, then snap `233°/166°` in 1 frame on `kf 25`!
2. **Crouch & Partner Gimbal-Flip Storm — Cut 1 (`0.83–1.60 s`, `23 kf @ 0.5`, Real Cut `61.3°`):**
   - *Characters:* `L1` sinks into a deep **`113°/117°` crouch (`kf 18–19`)** and explodes upward (`kf 22`: `KnR 179°/4sf`, `ThgR 129°/4sf`, `Y 9.1→16.6`)—**while `L2` and `L3` visibly break every 5 frames with `355°–357°` thigh Euler gimbal flips!**
3. **Triple Temporal Replay / Overlap Bug — Cuts 2, 3 & Early Cut 4 (`1.60–2.90 s`, `19/16 kf @ 0.5`, Real Cuts `59.4°`, `20.6°`, `46.7°`):**
   - *Observable Evidence:* Look at `L1`'s exact coordinates and `Ball Y`:
     - `Cut 1 kf 17–23`: `L1 Y 8.4 → 16.6`, `Ball Y 39.3 → 36.2`
     - `Cut 2 kf 0–19`: **Rewinds back to `L1 Y 8.4`, replays `8.4 → 27.3 → 22.9`, `Ball Y 39.3 → 15.6`!**
     - `Cut 3 kf 0–16`: **Rewinds AGAIN to `L1 Y 8.5`, replays the EXACT SAME `8.5 → 27.3 → 22.9`, `Ball Y 38.3 → 15.6`!**
     - `Cut 4 kf 0–4`: **Rewinds a THIRD TIME to `L1 Y 26.8 → 22.9`, `Ball Y 24.0 → 15.6`!**
   - *Interpretation:* Likely an attempted anime "action-replay / multi-angle leap" cut (`Part 3.2` dramatic beat repeat), **but unlike vanilla's brief `3–5 kf` impact overlap, replaying a full `0.53 s` jump arc three times across 3 cuts makes time visibly stutter backward repeatedly!**
4. **Synced 3P Aerial Strike, Long Hit-Stop & Good Recoil — Cut 4 (`2.77–3.97 s`, `36 kf @ 0.5`, Real Cut `46.7°`):**
   - *Kick & Hit-Stop:* Strong synchronized 3P strike at `kf 5–6` (`Waist 45°`, `Arms 181°`, `ThgR 78°`, `KnR 73°`, pinpoint `FtR-B=1.3 u`, `eye` shake `10.2`), followed by a **`0.50 s` (`kf 7–21`) low-energy hit-stop** (`aJ=1–4` for `kf 11–21`, `BodyLow` `kf 15–21`, mild `1.73×` squash `[0.83, 1.14, 0.66]`, `Roll=0.0°`!).
   - *Release & Landing (`kf 22–36`):* Weak `[0.92, 0.92, 1.30]` stretch vanishes by `kf 26`, ball launches at only `13.1→14.8 u/4sf`, while all 3 players execute an energetic backward flip-recoil (`kf 23–30`, `Waist 39°`, `Z +1.1→-13.8`) and heavy `111°/117°` landing cushion (`kf 32–36`).
5. **`1.10 s` Frozen 3P Statues — Cut 5 (`3.97–5.26 s`, `39 kf @ 0.5`, Real Cut `119.2°`):**
   - *Observable Defect:* After `kf 1–6` (`0.20 s`) standing settle, **all 3 players freeze (`aJ=1`, `0–2°` body, `7°` synthetic hair) for `1.10 full seconds` (`kf 7–39`, `33/39` `BodyLow`)** while the rigid `[1,1,1]` ball slowly accelerates from `14.9` to `19.7 u/4sf` (`streak2` VFX, speedlines, zero shake).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Severely broken by partner rig glitches & triple time-rewind:** `L1`'s solo ground-to-air mechanics (`113°` crouch, `179°` leap knee, `1.3 u` strike, `111°` landing cushion) are solid. Yet without VFX, `Royal Crest` fails QA outright: `L2`/`L3` glide with frozen legs then snap `233°` in Cut 0, gimbal-flip `357°` every 5 frames in Cut 1, the leap replays itself three times across Cuts 2–4, Cut 4's climax hits at `Roll=0°` with `13.1 u/4sf` launch, and all 3 players freeze for `1.10 s` in Cut 5.

**Direct Vanilla Comparison (`Death Zone 2` / `Emperor Penguin 3` / `Grand Fire`, Part 2.1):**
- Vanilla 3P jumps stagger each attacker's takeoff sequentially rather than rewinding the exact same 16-frame jump three times, never ship Euler gimbal flips or frozen-leg glides on partners, cap hit-stop at `0.25–0.30 s` with `20°+` roll + `lookat` shake, and launch at `45–75 u/4sf`.

**Dead-Space & Defect Audit (`109970` Royal Crest):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Broken | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 1–25` & Cut 1 (`0.00–1.60 s`) | `1.60 s` | **Rig Bugs:** `L2`/`L3` frozen `0/0` legs → `233°` 1-frame snap; `355°–357°` thigh gimbal flips | Visually broken partner models shatter illusion immediately | Clean per-partner run & crouch curves (`Part 2.1`) | Animate proper `L2`/`L3` run cycles in Cut 0 and unwrap `ThgL/R` Euler angles in Cut 1 |
| Cuts 2–3 & Cut 4 `kf 0–4` (`1.60–2.90 s`) | `1.30 s` | Same leap (`Y 8.4→27.3→22.9`) replayed 3 times across overlapping clips | Redundant time-stutter stalls forward momentum | Sequential `L1 → L2 → L3` quick-cuts (`0.35 s` each) or max `3-kf` impact overlap (`Part 3.2`) | Delete duplicate Cut 3 frames (`-0.53 s`); stagger `L2`/`L3` leap arcs so time advances continuously into Cut 4 |
| Cut 4 `kf 7–21` (`3.00–3.47 s`) | `0.50 s` | Hit-stop drops to `aJ=1–4` (`BodyLow kf 15–21`) at `Roll=0°`, mild `1.73×` squash | Drains strike energy; flat horizon (`0°` roll) & weak `lookat` shake | `0.25–0.30 s` (`8–9 kf`) live-tension hit-stop at `22°` roll + shake (`Part 3.4`) | Trim hit-stop to `9 kf` (`0.30 s`), tilt Cut 4 roll to `22°`, bake `lookat`+`eye` shake (`amp 4.5`), squash to `2.8×` |
| Cut 5 `kf 7–39` (`4.20–5.26 s`) | **`1.10 s`** | All 3 players frozen (`aJ=1`, `0–2°`) while rigid `[1,1,1]` ball creeps `15.8→19.7` | `21%` of move spent on 3 frozen statues + slow ball | `0.75 s` ball-focused accelerating `48–70 u/4sf` shot (`Part 3.4`) | Trim Cut 5 to `0.75 s`, accelerate ball `42→68 u/4sf` with `[0.80, 0.80, 1.90]` stretch |

**Scorecard (`109970` Royal Crest):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **4/10** | Solid `L1` crouch/leap/recoil mechanics sabotaged by triple leap rewind, `0.50 s` weak hit-stop, and `13.1→19.7` slow ball |
| Physical weight and body mechanics | **3/10** | `L1` has good crouches (`113°`/`117°`), but **`L2`/`L3` frozen-leg glide → `233°` snap & `357°` gimbal flips** are severe rig defects |
| Kick power | **4/10** | Pinpoint `1.3 u` contact + energetic recoil, undercut by `1.73×` mild squash, `13.1→19.7 u/4sf` launch, `Roll=0°`, and weak `lookat` shake |
| Anticipation | **4/10** | Deep `113°` crouch is negated by rewinding the leap three times across Cuts 2–4 |
| Timing and pacing | **4/10** | Compact `5.26 s` & uniform `0.5` speed, but triple temporal replay + `1.10 s` frozen Cut 5 ruin rhythmic flow |
| Elimination of dead space | **4/10** | `31.6%` `BodyLow` (`1.10 s` frozen 3P statues in Cut 5 + `0.23 s` low hit-stop) + `0.53 s` duplicated Cut 3 |
| Animation continuity | **2/10** | **Severe continuity failures:** `L2`/`L3` `233°` snap, `357°` gimbal flips, and 3× backward time-rewinds across Cuts 2–4 |
| Impact and follow-through | **5/10** | Strong 3P backward flip-recoil & landing cushion (`Cut 4 kf 23–36`), hurt by `0.50 s` low hit-stop & weak ball release |
| Camera choreography | **5/10** | `6/6` real cuts (`61°`, `59°`, `119°`), `100%` moving; docked for `Roll=0°` during climax Cut 4, `14°` max roll, and weak `lookat` shake |
| Visual-effects synchronisation | **7/10** | `13` SE calls, speedlines, `sweep`/`eddy`/`ring`/`form`/`streak` VFX aligned to launch and flight |
| Adherence to vanilla animation principles | **3/10** | Uniform `0.5` speed & real cuts only; broken partner rigs, triple temporal rewind, `7.1°` hair, and `<20 u/4sf` launch fail vanilla standards |

**Prioritized Correction Plan (`109970` Royal Crest):**
1. **Fix All Partner Rig Bugs Immediately (Top Priority):** Author genuine run-cycle leg curves for `L2`/`L3` in Cut 0 (eliminating the `0/0` glide and `kf 25` `233°` snap) and unwrap `ThgL/R` Euler curves in Cut 1 (eliminating every `355°–357°` gimbal flip).
2. **Eliminate Triple Time-Rewind:** Replace the duplicate Cuts 2–3 leap replay with continuous forward time (either staggered `L1 → L2 → L3` takeoffs or a single clean aerial ascent cut directly into Cut 4).
3. **Power Up Climax Strike & Cut Dead Tail:** Compress Cut 4 hit-stop from `0.50 s` to `0.28 s` with `2.8×` squash, `22°` Dutch roll, and `lookat`+`eye` shake (`amp 4.5`); launch ball at **`42→68 u/4sf`** with `[0.80, 0.80, 1.90]` stretch and trim Cut 5's `1.10 s` frozen tail to `0.75 s`.

---


### 3C. Dribbles (5 Moves)

> **Dribble Benchmark Reminder (Section 1.2 & `vanilla_ie3_animation_analysis.md`, Part 2.1):** Vanilla Dribbles are the fastest, tightest category in IE3—median duration **`4.08 s`** (`3.5–4.7 s` IQR), `4.0` cuts, `96.1%` camera movement, `13.2°` max roll, `55%` with `lookat` shake, `59%` with speedlines, and `11.10/22` active joints. The 5 custom Dribbles average **`7.73 s` (`+89%` bloat!)**—nearly double vanilla duration.

---

#### 16. Penguin Glide (`ペンギングライド` | `act=109680`, alt `109681`, `cmd=499`, `penguin_glide.py`, 1P Wind Dribble)

**Quantitative Profile vs Vanilla Dribble:**
- **Duration:** **`6.65 s`** (`+63%` vs `4.08 s`) | **Timelines / Real Cuts:** `8 / 7` (`Cut 3` is a `CONT-SPLIT 0.9°`) | **CTB Speed:** **6 different CTB speeds across 8 cuts** (`0.3, 0.391, 0.438, 0.5, 0.578, 0.625`) | **SE:** `20` calls
- **Camera:** `Move=99.5%`, **`MaxRoll=9.7°`** (vs `13.2°`; **`Roll=0.0°` in Cuts 0, 3, 4, 6, 7!**), `RealAngJump=67.2°` (`116.8°`, `142.3°`, `70.8°`), `RealDistRatio=1.58×`, `LookatShk=True`, **`EyeShk=False`**, **Speedlines `False`**
- **Ball:** **`Aspect=1.0×` (ZERO squash/stretch anywhere)**, `PeakSpd4=13.0 u/4sf`, **`PeakSpin4=0.0°/4sf` across Cuts 3–7 (`3.97 s`!)**
- **Body (`L1` + `L2` defender):** `ActJ=10.43/22` (close to vanilla `11.10`), Share `Legs 37.0% / Arms 46.5% / Hair 5.0% / Core 11.5%` (real hair `57.2°` in Cuts 0–1, **then `0°` hair across ALL of Cuts 2–7!**). `L2` (`df_s0`) actively sprints in Cuts 0 & 2–4 (`avgAJ=19.1`), slips and falls cleanly in Cut 5 (`Y 15.5→4.3`), then lies frozen `38/38` (`1.10 s`) in Cut 7.
- **Dead Space:** `StrictStill=0.0%`, `BodyLow=0.0%` (`L1` limbs keep paddling continuously!)—**however, Cuts 3–7 (`3.97 s`, `60%` of the move) repeat the exact same belly-glide paddling loop across 5 cuts** with zero escalation after `L2` falls in Cut 5!

**Phase-by-Phase Breakdown:**
1. **Sprint Stop & Whistle Summon — Cuts 0–1 (`0.00–1.86 s`, `24/17 kf @ 0.4375 / 0.3`, Real Cut `51.7°`):**
   - *Character (`L1`; `L2` sprinting):* High-energy dribble sprint (`Cut 0 kf 0–15`, `ActJ=16.46`, real hair `50°`), plants into a stop (`kf 16–24`), then Cut 1 (`0.94 s`, `bal=None`, slow `0.3` CTB speed, `Roll=-9.7°`) executes the classic penguin-whistle torso snap (`Chest rx -23°→+60°`, `lookat` shake `6.6`). *Note:* Cut 0+1 alone (`1.86 s`) already consumes `46%` of a vanilla Dribble's total budget before the actual dodge even starts.
2. **Chip-Up & Dive Onto Belly — Cuts 2–3 (`1.86–3.26 s`, `25/17 kf @ 0.5`, Real Cut `70.8°`, `CONT-SPLIT 0.9°`):**
   - *Character & Ball:* `L1` chips the ball up (`Cut 2 kf 6`, `9.5 u/4sf`, `0` squash), leaps forward (`kf 11–18`, `Y 11.1→15.2`), and belly-flops onto the ice (`Cut 3 kf 0–3`, `Y 9.6→4.3`, `skate0`/`penguin1` VFX). **Flaws:** Hair drops to `0°/4sf` permanently from Cut 2 `kf 0` onward; ball stops spinning (`0°/4sf`) at `Cut 3 kf 10` and floats rigidly at `Y=10.3` (`10 u` ahead of `L1`) for the rest of the move.
3. **Repetitive Belly-Glide & Defender Slip — Cuts 4–7 (`3.26–6.65 s`, `16/32/15/38 kf @ 0.391 / 0.438 / 0.625 / 0.578`, Real Cuts `52.2°`, `116.8°`, `142.3°`, `63.7°`):**
   - *Action:* `L1` slides smoothly along `Y=4.3` (`Z -199→+386`) paddling arms (`30–83°/4sf`) and kicking knees (`10°↔46°`) across 4 consecutive cuts (`3.39 s`!). `L2` (`df_s0`) chases cleanly in Cut 4 and slips/crashes (`Y 15.5→4.3`) during Cut 5 (`1.22 s`)—the actual dodge payoff!
   - *Redundancy & Flatness:* **Cuts 6–7 (`1.50 s`) add ZERO new gameplay or story information**—`L2` is already beaten and frozen on the ground (`38/38` in Cut 7), while `L1` simply repeats the identical belly-paddle loop for another `1.50 s` at `Roll=0.0°`, `0°` ball spin, `0°` hair, zero shake, and zero speedlines as the camera pulls slowly back (`Dist 72→247`, `eSpd4=2.3→0.9`).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Charming concept, over-stretched and frictionless:** The belly-dive transition (`Cut 2–3`) and `L2`'s slip-fall (`Cut 5`) are genuinely playful and readable without VFX. However, because `L1`'s `Y=4.3` glide runs at near-constant speed (`9.0–13.0 u/4sf`) across **5 cuts (`3.97 s`)** with `0°` hair, `0°` roll, `0°` ball spin, zero speedlines, and 6 different CTB speeds, the momentum flattens into a treadmill long before Cut 7 ends.

**Direct Vanilla Comparison (`Flurry Dash` / `Illusion Ball` / `Ice Ground`, Part 2.1):**
- Vanilla ice/speed dribbles (`3.8–4.4 s`, Part 2.1) summon in `≤0.7 s`, deliver one crisp `0.8–1.0 s` dodge-past cut with `14°–18°` roll + speedlines + `eye`/`lookat` shake, and conclude within `0.5 s` of passing the defender—never spending `1.50 s` (`Cuts 6–7`) gliding away from an already-fallen opponent.

**Dead-Space & Redundancy Audit (`109680` Penguin Glide):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Redundant | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–1 (`0.00–1.86 s`) | `1.86 s` | `0.91 s` run + `0.94 s` `0.3`-speed whistle cut | Consumes nearly half a vanilla dribble before the dodge starts | `0.8–1.0 s` brisk setup + summon (`Part 2.1`) | Tighten Cut 0 to `0.55 s` & Cut 1 to `0.55 s` at `0.5` CTB speed (`-0.76 s`) |
| Cut 4 (`3.26–3.94 s`) | `0.68 s` | Extra straight-line glide cut before `L2` slips in Cut 5 (`Roll=0°`) | Delays defender bypass without adding a new beat | Cut straight from dive into defender bypass (`Part 3.2`) | Fold Cut 4 into a single accelerating `0.85 s` dodge-and-slip Cut 4/5 (`-0.68 s`) |
| Cuts 6–7 (`5.16–6.65 s`) | **`1.50 s`** | Identical belly-paddle loop after `L2` already fell (`L2` frozen `38/38`), `Roll=0°`, `0°` hair/spin | Pure post-climax redundancy—dodge is already over | `0.45–0.60 s` pop-up recovery & sprint exit (`Part 2.1`) | **Delete Cut 6 (`0.40 s`)** and replace Cut 7 with a crisp `0.55 s` pop-up-to-feet exit with ball spin & speedlines (`-0.95 s`) |

**Scorecard (`109680` Penguin Glide):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **6/10** | Crisp sprint-to-dive entry and clean `L2` slip; constant-speed `3.97 s` glide loses acceleration and never recovers to feet |
| Physical weight and body mechanics | **6/10** | Active `10.43` `ActJ`, `0%` `BodyLow`, real Cut 5 defender fall; docked for **`0°` hair across Cuts 2–7** and static `Y=4.3` glide |
| Kick power | **5/10** | Dribble chip (`Cut 2 kf 6`, `9.5`) is clean, but `0` ball squash (`1.0×`) and **`0°` ball spin for `3.97 s`** make the ball look glued in mid-air |
| Anticipation | **6/10** | Whistle summon + belly-dive telegraph the glide well, though Cuts 0–1 take `1.86 s` |
| Timing and pacing | **4/10** | Bloated `6.65 s` (`+63%` vs vanilla `4.08 s`), **6 varying CTB speeds (`0.3–0.625`)**, `1.50 s` redundant ending |
| Elimination of dead space | **6/10** | Zero strict-still/low-motion frames on `L1`, but `2.18 s` of repetitive non-escalating glide (`Cuts 4, 6, 7`) + `L2` dead `1.10 s` |
| Animation continuity | **6/10** | Smooth dive-to-glide flow; 6 CTB speed jumps and Cut 2→3 `0.9°` split + abrupt hair-freeze at Cut 2 disrupt polish |
| Impact and follow-through | **5/10** | Good `L2` slip (`Cut 5`), zero camera shake on slip/dive, and no recovery-to-feet finish |
| Camera choreography | **5/10** | Bold real cuts (`117°`, `142°`, `71°`) and `lookat` shake in Cuts 0–1, hurt by `Roll=0°` across Cuts 0, 3, 4, 6, 7 and `EyeShk=False` |
| Visual-effects synchronisation | **6/10** | `20` SE calls + `spray`/`skate`/`penguin` VFX aligned well, but **no speedlines** to sell high-speed ice glide |
| Adherence to vanilla animation principles | **5/10** | Strong cut angles and SE cadence, undermined by `+63%` duration bloat, 6 CTB speeds, `0°` hair/ball-spin, and missing speedlines |

**Prioritized Correction Plan (`109680` Penguin Glide):**
1. **Cut `~2.3 s` & Lock Uniform `0.5` CTB Speed (`6.65 s → ~4.30 s`):** Tighten Cuts 0–1 to `1.10 s`, merge Cuts 3–5 into one crisp dive-and-bypass sequence (`1.80 s`), delete redundant Cut 6, and replace `1.10 s` Cut 7 with a `0.55 s` spring-back-to-feet dribble exit.
2. **Restore Dynamic Secondary & Ball Physics:** Add reactive `30–70°/4sf` hair drag across Cuts 2–7 (currently `0°`), add `120–180°/4sf` ball forward-spin + ground-bounce contact (`1.2×` squash) on Cut 2 chip and Cuts 3–7 glide.
3. **Add Speed-Sense Cinematography:** Tilt Dutch roll to `14°–18°` during the bypass (Cuts 3–5), trigger speedlines during the dodge pass, and add `eye` shake (`amp 3.0`) on the Cut 3 belly-land and Cut 5 defender crash.

---

#### 17. Miniature Heaven (`ミニチュアーヘブン` | `act=109850`, `cmd=481`, `miniature_heaven.py`, 1P Wind Dribble)

**Quantitative Profile vs Vanilla Dribble:**
- **Duration:** **`7.49 s`** (`+84%` vs `4.08 s`!) | **Timelines / Real Cuts:** `5 / 5` (`100%` real cuts!) | **CTB Speed:** Uniform `0.4` | **SE:** `23` calls
- **Camera:** `Move=96.1%` (parked `eSpd4=0.0` at Cut 2 `kf 0–3` & `kf 16–20`, Cut 4 `kf 0–3`), **`MaxRoll=2.5°`** (vs `13.2°`; `0.0°` in Cuts 0, 3, 4!), **`RealAngJump=137.2°`** (`136.8°`, `149.7°`, `132.1°`, `137.5°`), **`LookatShk=False`, `EyeShk=False` (ZERO shake!)**, Speedlines played (`True`), `MoveStage=True`
- **Ball:** **`Aspect=1.0×` (ZERO squash)**, **`PeakSpd4=5.8 u/4sf`** (very gentle dribble/chip), `PeakSpin4=136.6°/4sf`
- **Body (`L1` + `L2` defender):** `L1` `ActJ=11.61/22` (`19.21 / 17.57 / 15.45 / 19.16` on-screen—vanilla-grade run cycles with real `190.4°` hair!). **Crucial Multi-Actor Verification (`partners_and_blockers.txt`):** During Cut 3 (`2.75 s`), `L1` and Ball are hidden underground (`Y=-267.5 / -278.0`) while **`L2` (`df_s0`) IS actively animated (`bodyLow=1/66, avgAJ=12.6`)**—spinning/dazed by the miniature heaven illusion and collapsing (`Y 11.7→2.2`) at `kf 54–60`—then lies frozen (`35/38`) in Cut 4.
- **Dead Space:** `L1`'s `36.7%` `StrictStill` is offstage hiding during `L2`'s Cut 3 illusion (NOT a frozen on-camera `L1`). **Real pacing bloat is `1.75 s` Cut 0 (3× identical run loop) + `2.75 s` Cut 3 (over-stretched defender daze on a `0.3–2.9` drift cam at `Roll=0°`) + `1.58 s` Cut 4 (2.7× identical run loop with ZERO VFX)!**

**Phase-by-Phase Breakdown:**
1. **Triple-Looped Opening Sprint — Cut 0 (`0.00–1.75 s`, `42 kf @ 0.4`, Open):**
   - *Character & Ball:* `L1` and `L2` run an authentic, fluid vanilla-grade dribble cycle (`ActJ=19.21`, `Hair 40–98°`, `Kn 132°`, `Ball spd 1.7–4.8`, `135°` spin), **but repeating the exact 14-frame loop 3 full times (`1.75 s`)** at `Roll=0.0°` with slow `aura_vague` VFX turns an energetic sprint into filler before anything happens.
2. **Spin-Feint & Angelic Chip — Cuts 1–2 (`1.75–3.17 s`, `14/20 kf @ 0.4`, Real Cuts `136.8°`, `149.7°`):**
   - *Character (`L1`):* **The genuine highlight of the move!** Cut 1 decelerates smoothly into a dramatic upper-body coil (`Chest rx -61°, ry +76°`, `ActJ=17.57`), then Cut 2 whips violently (`kf 4–7`: `ThgR 170°/4sf`, `Arms 243°`, `Chest 78°`, `KnR 103°`, `Hair 190.4°`, `FtR-B=2.3 u`) launching the ball (`5.8 u/4sf`) with `kick_ring0` VFX and speedlines (`TP kf 10`).
   - *Flaws:* Camera is parked motionless (`eSpd4=0.0`) on Cut 2 `kf 0–3` (`0.13 s`) and `kf 16–20` (`0.21 s`), **ball stops dead (`spd4=0.0`) at `kf 18–20`** with `0` squash, `MaxRoll` is only `2.5°`, and there is **ZERO camera shake**!
3. **Over-Long Defender Illusion & Collapse — Cut 3 (`3.17–5.92 s`, `66 kf @ 0.4`, Real Cut `132.1°`):**
   - *Defender (`L2`; `L1`/Ball hidden; `move_stage` swaps to heaven sky):* `L2` (`df_s0`) plays a full `2.75 s` dazed/bewildered performance (`avgAJ=12.6`, `1/66` low, collapsing `Y 11.7→2.2` at `kf 54–60`, `mote1` VFX, `3` SE calls).
   - *Pacing Defect:* While `L2`'s acting is genuine, **`2.75 s` on a single unbroken `Roll=0.0°` shot (`eSpd4=0.3–2.9`) is `67%` of an entire vanilla Dribble's total length!** Without a mid-cut or stronger camera tilt/orbit, the joke stretches past its comedic timing.
4. **Over-Long Unadorned Exit Run — Cut 4 (`5.92–7.49 s`, `38 kf @ 0.4`, Real Cut `137.5°`):**
   - *Character:* `move_stage` resets to the pitch and `L1` replays the **exact same 14-frame run cycle 2.7 times (`1.58 s`)** with **`0` active VFX parts**, `Roll=0.0°`, camera parked `kf 0–3`, and `L2` lying frozen (`35/38`) behind.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **High animation quality trapped inside `3.3 s` of loop padding & flat camera:** Strip away VFX and you immediately see two things: (1) the underlying character animation (`ActJ=19.2`, `190°` hair, Cut 2's `170°` spin-feint, `L2`'s Cut 3 collapse) is **actually very good**; (2) the move is padded to `7.49 s` (`+84%`) by running 3 identical sprint loops in Cut 0, `2.75 s` uncut in Cut 3, and 2.7 identical sprint loops in Cut 4—while `MaxRoll=2.5°` and ZERO camera shake flatten every dramatic beat.

**Direct Vanilla Comparison (`Heaven's Time 102000` / `Illusion Ball`, Part 2.1):**
- Vanilla supernatural/time-stop dribbles (`Heaven's Time`, `4.2–4.8 s`, Part 2.1) open with a `0.6–0.8 s` approach (1 stride, never 3 loops), hit the snap/feint with sharp camera tilt (`15°+`) & shake, deliver the defender's bewildered collapse in `1.1–1.4 s` across 2 punchy cuts, and exit in `0.6–0.8 s`.

**Dead-Space & Bloat Audit (`109850` Miniature Heaven):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Bloated | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 15–42` (`0.63–1.75 s`) | `1.12 s` | Repeats identical 14-kf run cycle 2 extra times at `Roll=0°` | Pure approach padding before Cut 1 coil | `0.60–0.75 s` single sprint approach (`Part 2.1`) | Cut Cut 0 from `42 kf` (`1.75 s`) to `18 kf` (`0.75 s`) |
| Cut 2 `kf 0–3` & `kf 16–20` (`2.33–2.46 s`, `2.96–3.17 s`) | `0.34 s` | Camera parked `eSpd4=0.0`; ball freezes `spd4=0.0` (`kf 18–20`) | Stalls entry and tail of the move's sharpest action beat | Continuous camera follow + live ball arc (`Part 3.6`) | Keep `eSpd4 ≥ 4.0` throughout Cut 2; trim `kf 18–20` so spin-chip cuts sharply into Cut 3 |
| Cut 3 `kf 0–66` (`3.17–5.92 s`) | **`2.75 s`** | Single `Roll=0°` shot (`eSpd4 0.3–2.9`) of `L2` dazed & falling | `2.75 s` unbroken shot drags comedic beat `2×` too long | `1.2–1.5 s` across 2 cuts (wide reveal → close collapse) | Trim Cut 3 to `1.45 s` (`35 kf`, split into 2 cuts with `10°–14°` Dutch roll on collapse) |
| Cut 4 `kf 15–38` (`6.54–7.49 s`) | `0.95 s` | Repeats identical run cycle with `0` VFX & `Roll=0°` | Post-dodge exit lingers `2.5×` longer than needed | `0.60–0.70 s` snappy exit sprint (`Part 2.1`) | Trim Cut 4 from `38 kf` (`1.58 s`) to `16 kf` (`0.67 s`), eliminating `kf 0–3` cam stall |

**Scorecard (`109850` Miniature Heaven):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **6/10** | Fluid sprint-to-spin-feint (`Cut 2`) & clean `L2` collapse, diluted by `3.3 s` of looped run & slow `2.75 s` Cut 3 |
| Physical weight and body mechanics | **8/10** | Excellent vanilla-grade run cycles (`ActJ=19.2`), real `190.4°` hair, `170°` feint whip, and full `L2` collapse acting (`avgAJ=12.6`) |
| Kick power | **6/10** | Sharp `2.3 u` dribble-chip mechanics (`Chest 78°`, `Arms 243°`), docked for `0` ball squash (`1.0×`) and `kf 18–20` ball halt |
| Anticipation | **5/10** | Cut 1 coil is great, but `1.75 s` of triple-looped Cut 0 running dulls opening tension |
| Timing and pacing | **4/10** | Uniform `0.4` speed, **but `7.49 s` (`+84%` vs vanilla `4.08 s`)** is severely over-padded across Cuts 0, 3, and 4 |
| Elimination of dead space | **5/10** | Characters are active (Cut 3 `L2` is animated!), yet `3.3 s` of redundant loops + `0.46 s` parked camera frames slow the pace |
| Animation continuity | **7/10** | Smooth run/feint/stage-swap transitions; docked for Cut 2 `kf 18–20` ball stop and `kf 0–3` parked cameras |
| Impact and follow-through | **6/10** | Strong Cut 2 whip & `L2` Cut 3 collapse, completely lacking camera shake, ball squash, and Dutch roll punctuation |
| Camera choreography | **4/10** | Bold `132°–150°` angle jumps (`5/5` real cuts), **severely hurt by `MaxRoll=2.5°`, ZERO shake, and parked Cut 2/4 starts** |
| Visual-effects synchronisation | **7/10** | `23` SE calls, speedlines, `move_stage`, `wing_halo`/`kick_ring0`/`mote1` cleanly synced; Cut 4 has `0` VFX |
| Adherence to vanilla animation principles | **6/10** | Underlying character animation is genuinely vanilla-caliber; pacing (`+84%`), `2.5°` roll, and zero shake are the only blockers |

**Prioritized Correction Plan (`109850` Miniature Heaven):**
1. **Trim `~3.2 s` of Loop Padding (`7.49 s → ~4.30 s` — Instant Transformation!):** Cut Cut 0 from `42→18 kf` (`-1.00 s`), trim & split Cut 3 from `66→35 kf` (`-1.30 s`, 2 cuts), and cut Cut 4 from `38→16 kf` (`-0.91 s`).
2. **Add Roll, Shake & Live Camera Motion:** Tilt Cut 2 feint & Cut 3 collapse roll to `14°–18°`, add `lookat`+`eye` shake (`amp 3.0`) on Cut 2 `kf 4–5` chip and `L2`'s Cut 3 collapse, and remove camera stalls (`eSpd4=0.0`) on Cut 2 `kf 0–3`/`16–20` & Cut 4 `kf 0–3`.
3. **Polish Cut 2 Ball Contact:** Add `[1.18, 0.78, 1.18]` squash on Cut 2 `kf 4` and cut cleanly on `kf 17` before the ball freezes (`kf 18–20`).

---

#### 18. Raion (`らいおん` | `act=109960`, `cmd=468`, `raion.py`, 1P Wind Dribble)

**Quantitative Profile vs Vanilla Dribble:**
- **Duration:** **`8.47 s`** (`+108%` vs `4.08 s` — **more than DOUBLE vanilla Dribble length!**) | **Timelines / Real Cuts:** `6 / 6` (`100%` real cuts!) | **CTB Speed:** Uniform `0.5` | **SE:** **`32` calls**
- **Camera:** `Move=93.7%` (**Cut 0 camera 100% frozen `eSpd4=0.0` for `kf 0–16`, `0.53 s`, `Move=55.6%`**), `MaxRoll=13.4°` (vanilla-aligned `13.2°`), **`RealAngJump=102.9°`** (`173.2°`, `111.0°`, `71.5°`), `RealDistRatio=1.69×`, **`LookatShk=True`, `EyeShk=True`**, **Speedlines played (`True`)**
- **Ball:** `Aspect=1.55×` (ground pop/grab/bounce squashes), `PeakSpd4=13.0 u/4sf`, **`0°` ball spin across Cuts 2–4 (`4.07 s`!)**
- **Body (`L1`):** `ActJ=8.82/22` (below vanilla `11.10`), Share `Legs 46.7% / Arms 17.4% / Hair 24.2% / Core 11.7%` (**real hair `125.5°/4sf`**), Peaks `Thg=95.2°`, `Kn=104.0°`
- **Dead Space:** `StrictStill=0.0%`, **`BodyLow=19.3%`** (`Cut 1 kf 1–42` **`1.40 s` frozen standing** + `Cut 4 kf 24–39` `0.53 s` frozen saddle crouch + `Cut 0` `0.53 s` frozen camera!)

**Phase-by-Phase Breakdown:**
1. **Run-Up & Chip-Up on Frozen Camera — Cut 0 (`0.00–1.20 s`, `36 kf @ 0.5`, Open):**
   - *Camera Bug:* Identical to `Raiga` (`109890`), Cut 0's camera is **100% locked static (`Dist=35.3, Roll=0.0°, eSpd4=0.0`) for `0.53 s` (`kf 0–16`)!**
   - *Character & Ball:* Energetic sprint (`kf 0–16`) and chip-kick (`kf 17`: `KnR 83°`, `FtR-B=2.7 u`, `1.48×` squash `[1.12, 0.76, 1.12]`, `9.9 u/4sf` up).
2. **`1.40 s` Standing Statue Watching Lion Summon — Cut 1 (`1.20–2.87 s`, `50 kf @ 0.5`, Real Cut `102.9°`):**
   - *Observable Defect:* For **`1.40 full seconds` (`kf 1–42`, `42/50` `BodyLow`)**, `L1` stands completely rooted (`0–2°` waist/chest/arms/legs, `aJ=1–6`) while `mane_outer`/`grab_rg` lion VFX grabs the ball (`kf 14`, `1.55×` squash, `lookat`/`eye` shake) and carries it forward. Only at `kf 44–50` does `L1` begin running.
3. **Athletic Leap Onto Lion's Back — Cut 2 (`2.87–4.13 s`, `38 kf @ 0.5`, Real Cut `173.2°`):**
   - *Character:* Strong sprint (`kf 0–7`), deep **`121°/127°` crouch (`kf 7–8`, `Y=7.2`)**, explosive vault (`kf 10–12`: `Arms 167°`, `Hair 125.5°`, `lookat` shake `9.2`, `Y 7.2→36.8`), landing cleanly on the lion (`kf 28–30`, `Y=18.1`, `lookat`/`eye` shake). **Best athletic cut in the move!**
4. **Over-Long Lion Gallop & Leap-Over — Cuts 3–4 (`4.13–6.93 s`, `45/39 kf @ 0.5`, Real Cuts `111.0°`, `71.5°`):**
   - *Character & Ball:* For **`2.80 full seconds`** (`69%` of a vanilla Dribble!), `L1` rides the invisible lion silhouette in a repetitive crouched-saddle bob (`Chest=0–1°/4sf`, `Kn 96°↔109°`, `lookat` shake on paw strikes `kf 7, 21, 38`, speedlines `Cut 4 kf 16`). After the Cut 4 `kf 10` bypass hit (`hit_r0` VFX, `Roll=-13.4°`, `lookat`/`eye` shake), `L1` freezes in a locked saddle pose (`kf 24–39`, **`0.53 s`, `0–2°` body, `aJ=2–3`**) floating in mid-air (`Y 46.7→51.3→47.6`) while the non-spinning (`0°`) ball floats rigidly `25 u` ahead.
5. **Dismount, Ground Bounce & Slow Settle — Cut 5 (`6.93–8.47 s`, `46 kf @ 0.5`, Real Cut `17.0°`):**
   - *Character & Ball:* `L1` descends (`kf 2–22`), lands cleanly into a **`119°/101°` crouch (`kf 25–28`, `Y 11.2→7.4`, `eye` shake)** as the ball bounces twice (`1.44×` squash `kf 22`, `1.17×` `kf 32`), then **stands near-frozen for `kf 38–46` (`0.30 s`, `aJ=2–6`, ball `0.0`)** watching the ball stop dead.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Creative concept bloated past 2× vanilla duration:** Cuts 0, 2, and 5 prove solid athletic fundamentals (`127°` leap crouch, `119°` landing cushion, real `125°` hair, genuine ground-bounce ball squash, `lookat`+`eye` shake, `32` SE calls). Yet without the lion VFX, `Raion` drags endlessly across `8.47 s`: `0.53 s` frozen opening camera, **`1.40 s` statue staring in Cut 1**, `1.50 s` repetitive riding bob in Cut 3, `0.53 s` frozen aerial saddle in Cut 4, and `0.30 s` stopped ball in Cut 5.

**Direct Vanilla Comparison (`Gale Dash` / `Air Ride` / `Wolf Legend`-style beast summon dribbles, Part 2.1):**
- Vanilla beast/vehicle dribbles (`4.0–4.8 s`, Part 2.1) summon and mount in `≤1.6 s` total (never `4.13 s` across 3 cuts!), deliver one explosive `1.0 s` gallop-and-bypass cut (`Roll 14°–18°`), and dismount cleanly in `0.8–1.0 s` while still sprinting forward (never stopping the ball to `0.0 u/4sf`!).

**Dead-Space Audit (`109960` Raion):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 0–16` (`0.00–0.53 s`) | `0.53 s` | Camera 100% frozen (`eSpd4=0.0`, `Roll=0°`) during run-up | Dead tripod opening | Moving tracking cam (`Part 3.6`) | Add `eSpd4 5–7` dolly from `kf 0` |
| Cut 1 `kf 1–42` (`1.23–2.60 s`) | **`1.40 s`** | `L1` rooted (`42/50` `BodyLow`, `0–2°` body) staring at lion grab | `1.40 s` standing statue stalls dribble rhythm completely | Immediate sprint-to-leap (`0.5–0.6 s`, Part 2.1) | Cut Cut 1 from `1.67 s` to `0.65 s` (`-1.02 s`), keeping `L1` running right into Cut 2's vault |
| Cut 3–Cut 4 `kf 24–39` (`4.13–6.93 s`) | `2.80 s` (`0.53 s` frozen) | Repetitive saddle bob (`1.50 s` Cut 3) + `0.53 s` locked aerial crouch (`aJ=2–3`) | Over-long gallop + frozen post-hit hang (`0°` ball spin) | Single `1.1–1.3 s` accelerating charge + bypass (`Part 2.1`) | Trim Cut 3 from `1.50 s` to `0.75 s` & Cut 4 from `1.30 s` to `0.80 s` (`-1.25 s`), cutting out `kf 24–39` |
| Cut 5 `kf 34–46` (`8.07–8.47 s`) | `0.40 s` | `L1` settles to `aJ=2` & ball stops at `0.0 u/4sf` | Dribbles should exit with forward carry, not dead stop | Forward sprint carry-out (`Part 2.1`) | Trim `kf 34–46` (`-0.40 s`) and transition landing crouch into forward dribble stride |

**Scorecard (`109960` Raion):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Great Cut 0 chip, Cut 2 vault, and Cut 5 landing, repeatedly broken by `1.40 s` Cut 1 halt, `0.53 s` Cut 4 hang, and dead-stop ending |
| Physical weight and body mechanics | **6/10** | Authentic `127°`/`119°` crouches & real `125°` hair; hurt by `19.3%` `BodyLow` (`42/50` Cut 1) and stiff `Chest 0–1°` saddle bob |
| Kick power | **6/10** | Crisp Cut 0 chip (`1.48×` squash) & Cut 5 bounce squashes (`1.44×`); docked for `4.07 s` of `0°`-spin ball floating |
| Anticipation | **5/10** | Cut 2 crouch-vault telegraphs nicely, but `4.13 s` before the lion even starts charging exhausts anticipation |
| Timing and pacing | **3/10** | **`8.47 s` (`+108%` vs vanilla `4.08 s`)**—far too slow for a mid-match Dribble |
| Elimination of dead space | **4/10** | `1.40 s` Cut 1 statue + `0.53 s` frozen Cut 0 camera + `0.53 s` Cut 4 aerial freeze + `0.40 s` dead-stop tail |
| Animation continuity | **6/10** | Clean `6/6` boundary cuts and smooth Cut 2 mount; abrupt halt between Cut 0 and Cut 1 breaks flow |
| Impact and follow-through | **7/10** | Good Cut 4 bypass shake (`lookat`+`eye`, `Roll -13.4°`) and grounded Cut 5 landing cushion; ends in a stop instead of carry |
| Camera choreography | **6/10** | Bold `103°–173°` real cuts, `lookat`+`eye` shake, `13.4°` roll; docked for `0.53 s` frozen Cut 0 camera (`Move=55.6%`) |
| Visual-effects synchronisation | **8/10** | `32` SE calls, speedlines, `mane_outer`/`paw_r0`/`hit_r0`/`diss_rg` tightly synchronized to beast beats |
| Adherence to vanilla animation principles | **5/10** | Nails uniform `0.5` speed, real hair, roll, shake, and speedlines; fails Dribble duration budget (`+108%`) and Cut 1 dead space |

**Prioritized Correction Plan (`109960` Raion):**
1. **Cut `~3.2 s` to Hit Dribble Cadence (`8.47 s → ~5.25 s`):** Shrink Cut 1 from `1.67→0.65 s` (keep `L1` running smoothly into Cut 2's vault—zero standing statue), trim Cut 3 from `1.50→0.75 s`, trim Cut 4 from `1.30→0.80 s` (deleting `kf 24–39` hang), and trim Cut 5's `kf 34–46` dead stop (`-0.40 s`).
2. **Fix Opening Camera & Saddle Vitality:** Animate Cut 0 camera from `kf 0` (`eSpd4 ≥ 5.0`), add `8–12°` torso lean/shoulder counter-rotation during Cuts 3–4 riding, and add `60°/4sf` ball spin while carried.
3. **End on Forward Momentum:** Convert Cut 5's `kf 28–36` recovery into a forward push-dribble stride rather than braking the ball to `0.0 u/4sf`.

---

#### 19. Twin Raion (`ツインらいおん` | `act=109790`, `cmd=486`, `twin_raion.py`, 2P Wind Dribble)

**Quantitative Profile vs Vanilla Dribble:**
- **Duration:** **`10.00 s`** (`+145%` / **`2.45×` vanilla `4.08 s` — longest Dribble in the entire custom roster!**) | **Timelines / Real Cuts:** `6 / 6` (`100%` real cuts) | **CTB Speed:** Uniform `0.5` | **SE:** **`51` calls**
- **Camera:** `Move=98.0%`, `MaxRoll=15.0°`, `RealAngJump=129.8°` (`167.5°`, `139.5°`, `129.8°`), **`LookatShk=False`** (`EyeShk=True`, only 1 tick in Cuts 3–5), Speedlines played (`True`), `MoveStage=True`
- **Ball:** `Aspect=1.59×` (Cut 5 ground bounce only), `PeakSpd4=14.4 u/4sf` (ignoring **CRITICAL TELEPORT GLITCHES: `250.0` at Cut 3 `kf 15` and `465.7` at Cut 5 `kf 4`!**), **`0°` ball spin across Cuts 0–4 (`7.10 s`!)**
- **Body (`L1`, `L2` partner, `L3` defender):** `ActJ=8.02/22`, real hair (`24.8%`, `125.6°`), **SEVERE TELEPORT GLITCHES (`FtSpd=211.1`)**: BOTH `L1` and `L2` teleport `106.5 u` underground mid-shot at `Cut 3 kf 8` (`Y 24.1 → -82.4`), then teleport `163.9 u` skyward mid-shot at `Cut 5 kf 3` (`Y -82.4 → +81.5`)! `L3` (`df_s0`) is actively launched skyward in Cut 3 (`Y 7.8→50.2`), crashes down in Cut 4 (`Y 56.5→3.0`), and freezes `32/44` in Cut 5.
- **Dead Space:** `BodyLow=21.6%` (`4` formal windows), **PLUS `L1`/`L2` character clips terminate early inside Cuts 0 (`kf 28/57`), 1 (`kf 20/42`), and 5 (`kf 44/87`)**, leaving the second half of Cuts 0, 1, and 5 (`~3.1 s` total) running on held last poses—including **`1.43 s` at the end of Cut 5 (`kf 44–87`) watching a ball bounce to `0.0 u/4sf`!**

**Phase-by-Phase Breakdown:**
1. **Twin Lion Gallop — Cuts 0–2 (`0.00–4.20 s`, `57/42/27 kf @ 0.5`, Real Cuts `44.1°`, `30.5°`):**
   - *Bloat & Truncated Clips:* `4.20 full seconds`—**already longer than an entire vanilla Dribble!**—are spent just riding two lions down a swapped sky stage (`move_stage`) with `0°` ball spin and repetitive saddle bob (`Chest=0°`, `Kn 96°↔110°`). Worse, `L1`'s keyframe track ends at `kf 28` of `57` in Cut 0 (`0.97 s` past clip end) and `kf 20` of `42` in Cut 1 (`0.73 s` past clip end); in Cut 2 (`0.90 s`) `L1`/`L2` are parked underground (`Y=-83.5`) while the camera watches the ball bounce between paws (`14.4 u/4sf`).
2. **Mid-Shot Underground Teleport Glitch & Defender Launch — Cuts 3–4 (`4.20–7.10 s`, `42/45 kf @ 0.5`, Real Cuts `167.5°`, `139.5°`):**
   - *CRITICAL BUGS (Cut 3):* Camera sits frozen `eSpd4=0.0` for `kf 0–4`; on `kf 6→8`, **BOTH `L1` and `L2` (`at_s1`) teleport `106.5 u` straight underground (`Y 24.1 → -82.4`, `FtSpd=110.5`)** while still inside Cut 3, and at `kf 15` **the ball teleports `124.3 u` underground (`Y 30.3 → -94.0`, `spd4=250.0`, scale `[0.01]`)**! Meanwhile `L3` (`df_s0`) is knocked sky-high (`Y 7.8→50.2`, `hit_r0` VFX, speedlines `TP kf 49`, `Roll=-14.8°`, `eye` shake `12.6`).
   - *Cut 4 (`1.50 s`):* `move_stage` resets to the pitch; `L1`/`L2` & Ball stay underground while `L3` falls from `Y=56.5` and slams into the ground (`Y=3.0`, `land_r0` VFX, `eye` shake `12.5` at `kf 28`), then lingers `0.57 s` (`kf 29–45`) on the aftermath (`eSpd4→0.0`).
3. **Mid-Shot Sky Teleport Glitch & Endless `2.90 s` Dismount/Bounce Tail — Cut 5 (`7.10–10.00 s`, `87 kf @ 0.5`, Real Cut `129.8°`):**
   - *CRITICAL BUGS (Cut 5 `kf 0–4`):* Cut 5 opens with `L1`/`L2` & Ball STILL underground (`Y=-82.4 / -94.0`), then **teleports `L1`/`L2` `163.9 u` into mid-air (`Y -82.4 → +81.5`, `FtSpd=211.1`) at `kf 3`** and **teleports the ball `180.2 u` (`Y -94.0 → +86.2`, `spd4=465.7`, `[0.01]→[1.0]`) at `kf 4`**!
   - *Dismount & `1.43 s` Dead Ending:* `L1`/`L2` flip acrobatically (`kf 12–18`, `Thg 81°`, `Waist 29°`), land in a great `124°/105°` crouch (`kf 28–30`), **and then freeze (`kf 37–44` `BodyLow` + clip ends at `kf 44`!)** while Cut 5 drags on for another **`1.43 full seconds` (`kf 44–87`)** watching the ball drop from `Y=44.7`, bounce twice (`kf 51` `1.59×`, `kf 62` `1.20×`), and slowly roll to a **complete dead stop (`0.0 u/4sf`, `0°` spin) at `kf 84–87`!**

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Severe bloat and multiple visible teleport glitches:** `L3`'s Cut 3–4 launch/crash and `L1`/`L2`'s Cut 5 flip-dismount (`124°` landing crouch, real hair, `51` SE calls) show real craft. Yet at **`10.00 s` (`2.45×` vanilla Dribble length!)** with **4 mid-shot underground/sky teleport glitches**, `3.3 s` of repetitive riding, and **`1.43 s` of standing still watching a ball bounce to `0.0 u/4sf`**, it completely exhausts the player's patience during a match.

**Direct Vanilla Comparison (`Dual Pass` / `Illusion Ball` / `Southern Crosscut`, Part 2.1):**
- Vanilla 2P Dribbles run **`4.5–5.5 s`** (half of `Twin Raion`'s `10.00 s`), never teleport players/ball mid-shot (`kf 3–8`), never end character tracks halfway through a cut, and exit on an active forward dribble stride within `0.5 s` of clearing the defender.

**Dead-Space & Defect Audit (`109790` Twin Raion):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Broken | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–2 (`0.00–4.20 s`) | **`4.20 s`** | Repetitive lion-riding gallop (`0°` ball spin); `L1` tracks end halfway through Cuts 0 & 1 | `4.20 s` of buildup already exceeds an entire vanilla Dribble! | `1.3–1.6 s` brisk 2P charge (`Part 2.1`) | Merge Cuts 0–2 into two crisp `0.85 s` cuts (`-2.50 s`) with full-length `L1`/`L2` tracks |
| Cut 3 `kf 6–15` & Cut 5 `kf 0–4` (`4.40–4.70 s`, `7.10–7.23 s`) | `0.43 s` | **Teleport Bugs:** `L1`/`L2` & Ball pop `106–180 u` underground/skyward mid-shot (`FtSpd=211.1`, `spd4=465.7`) | Visible pop-out / pop-in teleport glitches | Hide/reveal strictly on cut boundary `kf 0` (`Part 3.6`) | Move hide/reveal coordinates strictly onto `Cut 4 kf 0` and `Cut 5 kf 0` |
| Cut 4 `kf 30–45` (`6.60–7.10 s`) | `0.50 s` | Lingers on downed `L3` as camera stalls (`eSpd4→0.0`) | Over-holds defender crash aftermath | Cut straight from impact bounce (`0.20 s` hold) | Cut Cut 4 cleanly at `kf 34` (`-0.37 s`) |
| Cut 5 `kf 37–87` (`8.33–10.00 s`) | **`1.67 s`** | `L1`/`L2` freeze (`kf 37–44`, track ends `kf 44`) while ball bounces to `0.0 u/4sf` dead stop | Endless `1.67 s` anticlimactic wait after dismount | `0.60 s` catch-and-sprint exit (`Part 2.1`) | Trim Cut 5 from `2.90 s` to `1.15 s` (`-1.75 s`), landing onto ball and carrying it forward |

**Scorecard (`109790` Twin Raion):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **4/10** | Great `L3` launch/crash & `L1`/`L2` flip-dismount drowned by `4.20 s` gallop bloat and `1.67 s` dead-stop ending |
| Physical weight and body mechanics | **6/10** | Good `124°` landing crouch, real `125.6°` hair, and expressive `L3` slam; hurt by `21.6%` `BodyLow` and truncated clips |
| Kick power | **5/10** | Good Cut 5 ground-bounce squashes (`1.59×`), but `0°` ball spin for `7.10 s` and no actual kick/dribble strike into the bypass |
| Anticipation | **4/10** | `4.20 s` of riding before the bypass stretches anticipation far past breaking point |
| Timing and pacing | **2/10** | **Worst Dribble bloat (`10.00 s`, `+145%`)**—plays like a full 3P Shoot rather than a Dribble |
| Elimination of dead space | **3/10** | `1.67 s` dead Cut 5 ending + `0.50 s` Cut 4 linger + `1.70 s` truncated `L1` tracks in Cuts 0–1 |
| Animation continuity | **2/10** | **4 mid-shot teleport glitches** (`L1`/`L2` `106 u` & `164 u`, Ball `124 u` & `180 u`) + tracks ending mid-cut |
| Impact and follow-through | **5/10** | Strong `L3` slam (`Cut 4`) and Cut 5 landing crouch, followed by `1.67 s` dead-stop anticlimax |
| Camera choreography | **6/10** | Bold `130°–168°` cuts, `15.0°` roll, `eye` shake; docked for `LookatShk=False` and `kf 0–4` Cut 3 stall |
| Visual-effects synchronisation | **7/10** | Massive `51` SE calls, speedlines, `move_stage`, dual lion VFX—carrying an over-long runtime |
| Adherence to vanilla animation principles | **3/10** | Fails Dribble duration (`2.45×`), boundary-only hide/reveal discipline, `lookat` shake, and forward-carry exit |

**Prioritized Correction Plan (`109790` Twin Raion):**
1. **Cut `~4.6 s` to Reach 2P Dribble Standard (`10.00 s → ~5.40 s`):** Collapse Cuts 0–2 (`4.20 s`) into `1.70 s` (2 cuts), trim Cut 4 by `0.37 s`, and trim Cut 5 from `2.90 s` to `1.15 s` (deleting the `1.67 s` dead-stop ball bounce tail).
2. **Fix All 4 Mid-Shot Teleport Glitches & Truncated Tracks:** Hide `L1`/`L2`/Ball strictly on `Cut 4 kf 0` and reveal strictly on `Cut 5 kf 0` (eliminating `Cut 3 kf 8/15` and `Cut 5 kf 3/4` teleports); extend `L1`/`L2` animation tracks to cover 100% of every cut's duration.
3. **Add `Lookat` Shake & Ball Spin:** Bake `lookat` shake (`amp 4.0`) onto Cut 3 bypass (`kf 25`) and Cut 4 slam (`kf 28`), and restore ball spin (`90°/4sf`) during Cuts 0–2.

---

#### 20. Abbey Road (`アビイ・ロード` | `act=109810`, `cmd=485`, `abbey_road.py`, 3P Wood Dribble)

**Quantitative Profile vs Vanilla Dribble:**
- **Duration:** **`6.06 s`** (`+49%` vs `4.08 s`) | **Timelines / Real Cuts:** **`3 / 3` (Cut 2 alone is a monolithic `4.27 s` — `70%` of the entire move!!)** | **CTB Speed:** 2 speeds (`0.625, 0.5`) | **SE:** `24` calls
- **Camera:** **`Move=64.6%` (WORST camera freeze in Dribbles: Cut 2 camera locks 100% STATIC `eSpd4=0.0` from `kf 60` to `kf 128` = `2.27 full seconds`!!)**, **`MaxRoll=0.0°` (ZERO camera roll anywhere!)**, `RealAngJump=79.0°` (`40.4°`, `117.7°`), **MASSIVE `224.2`-unit mid-clip camera teleport at Cut 1 `kf 14`!**, **`LookatShk=False`, `EyeShk=False` (ZERO shake!)**, **Speedlines `False`**, `MoveStage=True`
- **Ball:** **`Aspect=1.0×` (ZERO squash)**, `PeakSpd4=14.3 u/4sf`, `PeakSpin4=309.2°/4sf` (great sprint-dribble spin in Cuts 0–1; drops to `0°` during Cut 2 freeze)
- **Body (`L1`, `L2`, `L3`, `L4` defender):** **`ActJ=13.75/22`** (very lively `19.58 / 20.07` sprint-dribble in Cuts 0–1 with real `156.5°` hair and `161.3°` knee drive!). `L2`/`L3` (`at_b0/b1`) march in tight formation and share `L1`'s exact `0.73 s` freeze in Cut 2; `L4` (`df_s0`) is cleanly knocked down in Cut 1 `kf 24–43` and lies frozen `115/128` in Cut 2.
- **Dead Space:** **`StrictStill=11.3%`, `TotalDead=11.3%` (`22 kf = 0.73 s` at Cut 2 `kf 68–89` where ALL 3 ATTACKERS, BALL, AND CAMERA ARE 100.0% FROZEN SIMULTANEOUSLY!)** — inside a `2.27 s` static-tripod camera lock!

**Phase-by-Phase Breakdown:**
1. **High-Energy 3P Sprint-Dribble & Mid-Clip Camera Teleport — Cuts 0–1 (`0.00–1.79 s`, `24/43 kf @ 0.625`, Real Cut `40.4°`):**
   - *Characters & Ball:* **Outstanding vanilla-grade sprint choreography!** All 3 attackers sprint together (`ActJ=19.58 / 20.07`, `Kn 161°`, `Thg 152°`, `Hair 156.5°`) tapping the ball sharply (`12.5–14.3 u/4sf`, `309°` spin), knocking `L4` (`df_s0`) down cleanly across `Cut 1 kf 24–43`.
   - *Camera Bugs:* **`Roll=0.0°`**, **ZERO camera shake** when `L4` gets knocked down, and a **jarring `224.2`-unit mid-clip camera teleport inside Cut 1 at `kf 14` (`Dist 51.0→62.2`, `Pitch +5.6°→-3.2°`)** where a clean timeline cut belongs!
2. **Monolithic `4.27 s` Crosswalk March, `0.73 s` Total-Dead Freeze & `2.27 s` Tripod Lock — Cut 2 (`1.79–6.06 s`, `128 kf @ 0.5`, Real Cut `117.7°`):**
   - *Deceleration (`kf 0–67`, `2.23 s`):* All 3 attackers progressively decelerate from sprint (`9.0 u/4sf`) into a stately crosswalk stroll (`1.2–1.7 u/4sf`) as the camera dollies gently (`eSpd4 5.5→0.7`) at `Roll=0.0°` (`globe_l` VFX).
   - *The `0.73 s` Total-Dead Album-Cover Freeze (`kf 68–89`, `2.27–2.97 s`):* **Creative Intent vs Execution Critique:** The synchronized mid-stride freeze on the crosswalk is an unmistakable, charming homage to The Beatles' *Abbey Road* album cover—**the creative idea is great, NOT a flaw.** However, its *execution* violates vanilla IE3's dramatic-pause craft (`Part 3.2` & `3.6`): for `22` consecutive keyframes (`0.73 s`), **every joint on `L1`/`L2`/`L3` (`0/0/0/0/0/0/0/0`), hair (`0°`), the ball (`0.0–0.1`), AND the camera (`eSpd4=0.0`) are 100% mathematically dead**—making the game look like it literally hung/dropped frames rather than executing an intentional photographic freeze! (In vanilla IE3, even a deliberate dramatic tableau keeps a subtle camera push/orbit, hair flutter, or a crisp shutter flash + angle cut so the viewport never goes 100% dead.)
   - *Locked-Tripod Walk-Out (`kf 90–128`, `1.27 s`):* After unfreezing at `kf 90`, the 3 attackers stroll slowly off (`1.6 u/4sf`, `0°` hair!) while **the camera stays 100% locked static (`Dist=66.0, Pitch=-1.2°, Roll=0.0°, eSpd4=0.0`) for the entire final `2.27 s` of Cut 2 (`kf 60–128`)**—ending the dribble at a slow walking pace rather than athletic acceleration!

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Stark split between a `9/10` opening sprint and a `2/10` camera-locked second half:** Cuts 0–1 feel fast, weighty, and genuinely joyful even without VFX. Then Cut 2 drains all athletic momentum across `4.27 s` of zero-roll, zero-shake, single-cut deceleration into a `0.73 s` 100%-dead freeze and a `1.27 s` slow walk-out on a locked tripod camera.

**Direct Vanilla Comparison (`Field of Force` / `Judge Through` / `Illusion Ball`, Part 2.1):**
- Vanilla 3P/thematic Dribbles (`Part 2.1`) keep the camera moving `≥96%` of every cut (even during pose holds!), use `10°–16°` Dutch roll + shake on defender knockdowns, break `4+ s` sequences into `2–3` crisp angle cuts, and snap out of a comedic/stylistic pose into an energetic exit burst rather than a `1.27 s` slow walk.

**Dead-Space & Defect Audit (`109810` Abbey Road):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 1 `kf 14` (`1.01 s`) | `1 kf` | **`224.2`-unit mid-clip camera teleport** (`Dist 51→62`) | Jarring mid-clip snap; should be a clean timeline cut | Clean timeline boundary cut (`Part 3.6`) | Split Cut 1 at `kf 14` into two clean timeline cuts + add `eye` shake on `L4` knockdown |
| Cut 2 `kf 30–67` (`2.79–4.03 s`) | `1.24 s` | Long gradual deceleration into crosswalk walk on single `Roll=0°` shot | Over-extends transition from sprint to album pose | Brisk `0.55 s` cadence shift + angle cut (`Part 3.2`) | Trim `20 kf` (`0.67 s`) of walk-in and cut cleanly into the iconic side-profile crosswalk shot |
| Cut 2 `kf 68–89` (`4.06–4.76 s`) | **`0.73 s`** | **100% `TotalDead`** (`L1`/`L2`/`L3`, hair, ball, AND camera all `0.0`) | Deliberate album-cover beat feels like a game freeze/hang | Dramatic pose with subtle `eSpd4 1.5–2.5` camera push + `12°` hair breeze (`Part 3.2`, `3.6`) | Keep `0.55 s` iconic hold, **but add slow `eSpd4=1.5` photographic dolly-in + subtle `10–15°` hair/breeze flutter + shutter SE/flash** |
| Cut 2 `kf 90–128` (`4.79–6.06 s`) | **`1.27 s`** | Slow `1.6 u/4sf` walk-out on **100% frozen tripod camera (`eSpd4=0.0`, `kf 60–128 = 2.27 s`!)**, `0°` hair | Ends a football dribble at a slow walk on a dead camera | Crisp `0.55 s` sprint burst exit (`Part 2.1`) | Cut cleanly at `kf 90` to a `0.55 s` tracking-cam sprint-away exit (`-0.72 s`, `eSpd4 ≥ 6.0`, hair restored) |

**Scorecard (`109810` Abbey Road):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Electric Cuts 0–1 3P sprint-dribble (`ActJ=20.0`) completely drains into a `4.27 s` slow walk & dead stop |
| Physical weight and body mechanics | **7/10** | Top-tier Cuts 0–1 running (`Kn 161°`, real `156°` hair) & `L4` knockdown; docked for `0°` hair after `kf 41` and `22 kf` statue |
| Kick power | **6/10** | Crisp `14.3 u/4sf`, `309°`-spin dribble touches in Cuts 0–1; zero ball squash (`1.0×`) and dead `0.0–1.6` ball in Cut 2 |
| Anticipation | **6/10** | Clean sprint-to-march buildup toward the crosswalk homage, though Cut 2 walk-in takes too long |
| Timing and pacing | **4/10** | `6.06 s` (`+49%`), monolithic `4.27 s` Cut 2 (`70%` of move), slow `1.27 s` walk-out |
| Elimination of dead space | **3/10** | **`TotalDead=11.3%` (`0.73 s` 100% frozen frame)** inside a **`2.27 s` completely frozen camera (`Move=46.1%`)** |
| Animation continuity | **5/10** | Smooth `L1`/`L2`/`L3` choreography, sharply docked for Cut 1 `kf 14` (`224.2`) mid-clip camera teleport and dead freeze |
| Impact and follow-through | **4/10** | `L4` knockdown lacks shake/roll, and the post-pose `1.27 s` slow walk on a tripod camera kills exit energy |
| Camera choreography | **2/10** | **`MaxRoll=0.0°`**, **ZERO shake**, **`224.2` mid-clip teleport**, and **`2.27 s` locked tripod camera (`Move=64.6%`)** |
| Visual-effects synchronisation | **6/10** | `24` SE calls, `move_stage`, `ring_sum`/`globe_l`/`mote` fit the whimsical theme, but no speedlines on sprint or flash on pose |
| Adherence to vanilla animation principles | **4/10** | Cuts 0–1 body animation is vanilla A-tier, but `0°` roll, zero shake, `TotalDead` freeze, and `2.27 s` static camera fail core vanilla rules |

**Prioritized Correction Plan (`109810` Abbey Road):**
1. **Preserve the Iconic Pose While Making It Visually Alive:** Keep the *Abbey Road* crosswalk tableau (`~0.55 s`), **but eliminate the `100%` dead-screen feel** by adding a gentle `eSpd4=1.5–2.0` photographic dolly-in during the hold, subtle `10–15°` hair breeze, and a crisp camera-shutter VFX/SE beat.
2. **Break Up `4.27 s` Cut 2 & Fix Camera Failures (`6.06 s → ~4.55 s`):** Split Cut 1 cleanly at `kf 14` (eliminating the `224.2` teleport), add `12°–15°` Dutch roll + `eye` shake (`amp 3.0`) on `L4`'s knockdown, trim `0.67 s` off the Cut 2 walk-in, and cut out of the crosswalk pose into a `0.55 s` tracking-cam sprint-out (eliminating the `2.27 s` tripod lock and `1.27 s` slow walk).
3. **Restore Hair & Ball Pop:** Keep hair active (`>0°`) past Cut 2 `kf 41` and add `1.18×` dribble-tap ball squashes on Cuts 0–1 touches.

---

---

### 3D. Block Hissatsu (`#21`–`#28`, 8 Moves)

> **Structural Note on Block `.act` Choreography:** In IE3 Block files, `L1` (`at_s0`) is the **attacking dribbler (victim)**, while `L2` (`df_s0`, plus `L3`/`L4` in 2P/3P blocks) is the **actual defender executing the technique**. Auditing only `L1` would misdiagnose intentional offstage cuts (`Y=-137.5/-167.5`) as dead space and miss real defender freezes; every Block breakdown below integrates full frame-by-frame motion for **both `L1` and `L2` (plus `L3`/`L4`)** alongside camera, ball, VFX, and SE tracks, benchmarked against the vanilla Block corpus (`n=58`: median `4.45 s`, `4.0` real cuts, `97.9%` cam move, `14.5°` max roll, `64%` `lookat` shake, `53%` speedlines, `ActJ=10.35/22`).

---

#### 21. Genjuu Storm (`ゲンジュウストーム` | `act=109740`, `cmd=491`, `genjuu_storm.py`, 1P Wind Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`10.87 s` — LONGEST MOVE IN THE ENTIRE 31-MOVE CUSTOM ROSTER (`+144%`, `2.44×` vanilla Block median!)** | **Timelines / Real Cuts:** `8 / 8` (every cut is a real cut: `140.5°`, `55.0°`, `82.1°`, `140.5°`, `13.1°`, `36.5°`, `52.1°`) | **CTB Speed:** Uniform `0.5` | **SE:** `22` calls
- **Camera:** `Move=99.4%`, `MaxRoll=12.0°` (close to vanilla `14.5°`, but `0.0°` across Cuts 3–5 = `4.26 s`), `RealAngJump=55.0°`, `RealDistRatio=2.04×`, **`LookatShk=True`, `EyeShk=True`**, **`Speedlines=True (played=True)`** (`Cut 2 TP kf 4`), `MoveStage=False`
- **Ball:** **`Aspect=1.0×` (ZERO squash on storm blast!)**, `PeakSpd4=8.9 u/4sf`, `PeakSpin4=69.0°/4sf`
- **Body (`L1` attacker & `L2` blocker):**
  - `L1` (visible only in Cut 0 & Cut 6 = `2.50 s` of `10.87 s`!): **`ActJ=17.15/22`** — vanilla-grade opening sprint (`Cut 0`, `19.17`, `Hair 210°`) and energetic aerial tumble/crash (`Cut 6`, `16.25`, `Waist Y 12.6→30.0→2.0`), strict-still only `3/52` (`kf 50–52`).
  - `L2` (`df_s0`, visible in Cuts 1, 2, 3, 5, 7): Expressive summon gesture (`Cut 1`, `avgAJ=12.3`, `arm=162°`) and forceful storm-command lunge (`Cut 5`, `avgAJ=14.5`, `w/c=22/30`, `kn=79°`, `arm=103°`, `Y 10.3→6.4`), **but drops into a `1.47 s` (`44/58` `bodyLow`) near-freeze in Cut 3** and carries a bloated **`2.27 s` (`68 kf`, `15/68` low) post-climax victory pose in Cut 7**.
- **Dead Space / Pacing Bloat:** Visible-`L1` `StrictStill=4.0%`, `TotalDead=0.0%` — **yet `8.37 s` (`77%` of the move!) keeps `L1` and the Ball hidden offstage (`Y=-167.5 / -178.0`) across six cuts**, turning a `4.5 s` defensive tackle into a `10.87 s` VFX diorama!

**Phase-by-Phase Breakdown:**
1. **Attacker Approach — Cut 0 (`0.00–0.77 s`, `23 kf @ 0.5`):**
   - *Characters & Ball:* `L1` executes a crisp vanilla-grade sprint (`ActJ=19.17`, `Thg -99°`, `Kn 144°`, `Hair 210°`, `Ball spd4=8.4`, `spin=40°`), while `L2` waits offstage (`Y=-167.5`). Camera smoothly dollies (`Dist 42.5→34.6`, `Roll 0°→7.0°`, `eSpd4 7.6–9.3`). **Clean, tight `0.77 s` opener.**
2. **Defender Reveal & Serpent Summon — Cuts 1–2 (`0.77–2.60 s`, `35 + 20 kf`, Real Cuts `140.5°`, `55.0°`):**
   - *Cut 1 (`1.17 s`):* `L1` & Ball hide (`Y=-167.5/-178.0`). `L2` winds up (`kf 10–23`: `Y 8.6→10.8→8.0`, `kn 29°`, `arm 162°` at `kf 22`, `eye` shake `kf 24`), then eases down (`9/35` `bodyLow`) as `current0` (`2/8`) and `droplets` (`s=16.0`) build.
   - *Cut 2 (`0.67 s`, `TP kf 4` speedlines):* Camera sweeps rapidly back and overhead (`Dist 62.2→135.8`, `Pitch -37.7°→-64.6°`, `Roll -7.0°`, `eSpd4 14.5→4.7`) while `L2` crouches mildly (`Y 9.0→7.2`, `arm=0°` `kf 1–19`, `7/20` low) as `current0` (`7/8`) surges.
3. **Over-Extended Serpent Spectacle & `L2` Freeze — Cuts 3–4 (`2.60–5.47 s`, `58 + 28 kf = 2.87 s`, Real Cuts `82.1°`, `140.5°`, `Roll=0.0°`):**
   - *Cut 3 (`1.93 s`):* `L2` bursts upward for just `5 kf` (`0.17 s`, `Y 8.7→11.0`, `arm 116°`, `thg 36°`, `kn 34°`) synced to `lookat`/`eye` shake (`kf 6–7`, `eSpd4=17.3`), **and then virtually freezes for the remaining `1.47 s` (`44/58` `bodyLow`, `kf 14–58`: `w/c=0–1/0–2, thg=1–2, arm=1–3`)** while the giant sea-serpent (`neck0` `25/25`, `breaker` `8/8`, `droplets` `s=70.0`) unfolds on a `Roll=0.0°` camera decelerating to `0.7`.
   - *Cut 4 (`0.93 s`):* **BOTH `L1` AND `L2` AND Ball are offstage (`Y=-167.5/-178.0`)**—an entire `0.93 s` zero-shake, `Roll=0.0°`, slow-creeping (`eSpd4 3.7→0.7`) VFX-only cutaway (`neck0` `act_parts=0/25`, `spindrift` `1/8`, `flare` `3/10`) that stalls escalation right before the attack command!
4. **Storm-Strike Command — Cut 5 (`5.47–6.87 s`, `42 kf`, Real Cut `13.1°`, `2.76×`, `Roll=0.0°`):**
   - *Action:* `L1` & Ball are *still* absent (`6.10 s` straight without seeing the opponent!). **`L2` delivers its best animation of the move (`avgAJ=14.5`, `bodyLow=4/42`, `w/c=22/30`, `thg=35°`, `kn=79°`, `arm=103°`, `Y 10.3→6.4`, `lookat`+`eye` shake `kf 18/22`, `eSpd4=23.3`)**, launching `breaker`/`droplets` (`s=44.22`), though the final `0.40 s` (`kf 32–42`) coasts down (`eSpd4 4.6→1.6`).
5. **Victim Blast, Aerial Tumble & Crash — Cut 6 (`6.87–8.60 s`, `52 kf`, Real Cut `36.5°`, `Roll=12.0°`):**
   - *Impact & Follow-Through:* `L1` sprints `kf 0–14` (`Ball 8.9`), gets hurled upward/back at `kf 15` (`Y 12.6→30.0`, `ThgL -142°`, `Waist 76°/4sf`, `lookat(3)`+`eye(10)` shake `17.9`, `Roll 12.0°→-7.0°`), tumbles through a convincing 2-bounce ground crash (`Y 4.5→6.6→2.0` `kf 36–49`, `Hair 209°`), and rests `kf 50–52`. **This is genuinely strong impact choreography**—only marred by the Ball staying a rigid `[1,1,1]` sphere (`0` squash!) and `L2` being absent from the frame.
6. **Redundant `2.27 s` Post-Climax Victory Pose — Cut 7 (`8.60–10.87 s`, `68 kf`, Real Cut `52.1°`, `1.03×`):**
   - *Flaw:* After `L1` is already defeated on the turf at `t=8.60 s`, the move appends an **extra `2.27 s` (`68 kf`) solo victory cut** (`L1` & Ball hidden again!). `L2` steps calmly (`kf 1–18`, `ft=2.6`), flicks an arm at `kf 32` (`arm=60°`), and slowly breathes (`15/68` low, `w/c=0/0` `kf 65–68`) while the camera crawls `Dist 90.0→43.1` (`eSpd4 3.7→0.2`, zero shake).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Strong individual performances buried under `6+ s` of creature-summon bloat:** Without VFX, Cut 0 (`L1` sprint), Cut 5 (`L2` lunge), and Cut 6 (`L1` crash) all read as grounded, weighty football action. However, Cuts 1–4 (`4.70 s` of `L2` gesturing and freezing while `L1` disappears) and Cut 7 (`2.27 s` victory crawl) dissolve all confrontation tension: the viewer waits **`7.37 seconds`** from `t=0.00 s` before the storm actually hits the attacker!

**Direct Vanilla Comparison (`The Mountain` / `The Tower` / `Snow Angel`, Part 2.1 & 3.1):**
- Vanilla summon/elemental Blocks (`Part 2.1`: median `4.45 s`) stage the defender's summon in **1–2 crisp cuts (`~1.6–2.0 s` total)**, hit the attacker by **`t ≈ 2.2–2.8 s`** (not `7.37 s`!), maintain `12°–18°` Dutch roll through the summon climax, and **end immediately on the attacker's knockdown/steal** rather than tacking on a `2.27 s` solo epilogue.

**Dead-Space Audit (`109740` Genjuu Storm):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 3 `kf 14–58` (`3.07–4.53 s`) | **`1.47 s`** | `L2` drops to `bodyLow` (`44/58`, `w/c=0–1`) on `Roll=0°` cam (`eSpd4→0.7`) watching VFX | Defender stops performing for `1.5 s` mid-summon | `0.60–0.80 s` continuous summon wind-up (`Part 3.1`) | Trim Cut 3 from `1.93 s` to `0.85 s` (`-1.08 s`) and keep `L2` coiling directly into Cut 5 |
| Cut 4 `kf 0–28` (`4.53–5.47 s`) | **`0.93 s`** | **Both `L1` & `L2` & Ball hidden**; slow `eSpd4 3.7→0.7`, `Roll=0°`, `neck0 act_parts=0/25` | Pure dead-air cutaway with zero shake and zero characters | No character-less stall before strike (`Part 3.2`) | **Delete Cut 4 entirely (`-0.93 s`)**; merge `flare`/`spindrift` into Cut 3's peak |
| Cut 5 `kf 30–42` (`6.47–6.87 s`) | `0.40 s` | `L2` coasts out (`w/c=1/1`, `eSpd4 6.6→1.6`) after `kf 16–22` lunge | Unnecessary tail delaying the cut to `L1`'s hit | Hard cut `4–6 kf` after release peak (`Part 3.6`) | Cut straight from `L2`'s `kf 24` lunge follow-through into Cut 6 (`-0.60 s`) |
| Cut 7 `kf 0–68` (`8.60–10.87 s`) | **`2.27 s`** | Solo `L2` victory pose (`15/68` low, `eSpd4 3.7→0.2`) AFTER `L1` already crashed | Massive redundant epilogue bloating move to `10.87 s` | End on victim crash or `0.55 s` brisk steal-away (`Part 2.1`) | Trim Cut 7 to a brisk `0.65 s` catch-the-ball pose (`-1.62 s`), or cut entirely |

**Scorecard (`109740` Genjuu Storm):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Great Cut 0 sprint, Cut 5 `L2` lunge (`avgAJ=14.5`), and Cut 6 `L1` crash (`16.25`), severed by `6.10 s` offstage gap |
| Physical weight and body mechanics | **7/10** | Strong `L1` sprint/crash (`Hair 210°`) and `L2` lunge (`w/c=22/30, kn=79°`); docked for `1.47 s` `L2` Cut 3 idle |
| Kick power | **5/10** | Impactful Cut 6 blast/tumble (`Y 12.6→30.0`), but rigid `[1,1,1]` ball (`0` squash) and `7.37 s` wait to reach contact |
| Anticipation | **6/10** | Clear summon buildup in Cuts 1–2, diluted by over-extended Cuts 3–4 |
| Timing and pacing | **2/10** | **`10.87 s` (`2.44×` vanilla Block median!)** — worst duration bloat in the entire 31-move roster |
| Elimination of dead space | **3/10** | `1.47 s` `L2` Cut 3 freeze, `0.93 s` empty Cut 4 cutaway, and `2.27 s` post-climax Cut 7 epilogue (`>4.6 s` trimmable) |
| Animation continuity | **5/10** | Clean `8/8` real cuts, but `L1` disappears for `6.10 s` (5 straight cuts) and `L2` disappears during impact |
| Impact and follow-through | **6/10** | Cut 6 crash (`lookat`+`eye` shake `17.9`, `Roll 12°`) hits well, but `2.27 s` Cut 7 kills the ending punch |
| Camera choreography | **6/10** | `8/8` real cuts, `Move=99.4%`, `12.0°` peak roll, dual-channel shake; docked for `4.26 s` of `0°` roll (Cuts 3–5) & slow Cut 7 |
| Visual-effects synchronisation | **7/10** | `22` SE calls, speedlines played (`Cut 2`), rich `neck0`/`breaker`/`droplets` sync, though VFX drives excessive duration |
| Adherence to vanilla animation principles | **4/10** | Strong individual shots and shake/speedlines, disqualified from vanilla tier by `10.87 s` runtime and `4.6 s` of bloat |

**Prioritized Correction Plan (`109740` Genjuu Storm):**
1. **Cut `~5.1 s` to Reach Vanilla Elemental-Block Pacing (`10.87 s → ~5.75 s`):** Delete Cut 4 (`-0.93 s`), tighten Cut 1 (`-0.37 s`), compress Cut 3 from `1.93 s` to `0.85 s` (`-1.08 s`, eliminating `L2`'s `1.47 s` freeze), cut Cut 5 right at `kf 24` (`-0.60 s`), trim Cut 6's opening run-in (`-0.30 s`), and shrink Cut 7 from `2.27 s` to a crisp `0.65 s` ball-claim flourish (`-1.62 s`).
2. **Maintain Dutch Roll & Impact Squash:** Add `10°–14°` camera roll during Cuts 3 & 5 (currently `0.0°`), and add a `1.45×` ball squash/stretch pulse at Cut 6 `kf 15–17` when the storm blasts `L1` and the ball skyward.

---

#### 22. Constructionman (`コンストラクションマン` | `act=109770`, `cmd=488`, `constructionman.py`, 1P Wood Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`6.97 s`** (`+57%` vs `4.45 s`) | **Timelines / Real Cuts:** `6 / 6` (real cuts: `164.3°`, `12.0°`, `37.2°`, `30.6°`, `116.4°`) | **CTB Speed:** Uniform `0.5` | **SE:** `26` calls (strong density)
- **Camera:** `Move=95.2%` (**camera freezes `eSpd4=0.0` at tails of Cut 1 `kf 25–29`, Cut 2 `kf 34–40`, AND Cut 5 `kf 60–66`!**), **`MaxRoll=9.0°`** (below `14.5°`), `LookatShk=True`, `EyeShk=True` (**only in Cut 5 — ZERO shake on Cuts 0–4 mecha summon!**), `Speedlines=True (played=True)` (`Cut 2 TP kf 4`), `MoveStage=False`
- **Ball:** **`Aspect=1.0×` (ZERO squash on giant-mecha pancake slam!)**, `PeakSpd4=8.7 u/4sf`, `PeakSpin4=128.5°/4sf`
- **Body (`L1` attacker & `L2` blocker):**
  - `L1` (visible Cuts 0 & 5): **`ActJ=8.37/22`**, **`StrictStill=47.8%`, `BodyLow=54.4%`** — vanilla-grade sprint (`Cut 0`, `19.17`, `Hair 207°`) and dramatic pancake-slam (`Cut 5 kf 15–17`, `Y 12.5→1.6`, `KnR 154°`, `Hair 378.5°`), **marred by a `360°` waist Euler flip at `kf 16` followed by a `1.63 s` (`kf 18–66`, `88%` strict still) dead floor-freeze!**
  - `L2` (`df_s0`, blocker): **SEVERELY UNDER-ANIMATED RIG:** **`0°` hair in EVERY cut (`0/0/0/0/0/0`), `0/0` waist/chest across Cuts 3–5 (`4.00 s`!), `10/29` strict still in Cut 1, a 1-frame `162°` arm snap (`ft=14.0`) at Cut 2 `kf 19`, `23/23` `bodyLow` (`avgAJ=0.0` — 100% frozen statue!) across ALL of Cut 3 (`0.77 s`), and `36/66` `bodyLow` (`0/0/0` `kf 36–66`) in Cut 5!**

**Phase-by-Phase Breakdown:**
1. **Attacker Approach — Cut 0 (`0.00–0.80 s`, `24 kf @ 0.5`):**
   - `L1` sprints cleanly (`ActJ=19.17`, `Hair 207°`, `Ball 8.7`, `Roll -8.0°`, `eSpd4 7.8–9.8`). `L2` sits static (`1 kf`, `Y=44.3`). Clean `0.80 s` setup.
2. **Blocker Crouch & Mecha Levitation — Cuts 1–2 (`0.80–3.10 s`, `29 + 40 kf = 2.30 s`, Real Cuts `164.3°`, `12.0°`):**
   - *Cut 1 (`0.97 s`):* `L1` & Ball hide (`Y=-137.5/-148.0`). `L2` stands strict-still `kf 1–4`, gently dips `Y 9.5→6.6` (`w/c=2/3`, `arm=10°`, `0°` hair), then **freezes strict-still `kf 25–29` (`10/29` strict still) while the camera ALSO hits `eSpd4=0.0` (`kf 25–29`)** — `0.17 s` of dual stall.
   - *Cut 2 (`1.33 s`, `TP kf 4` speedlines, timid `12.0°` jump):* `L2` levitates from `Y=6.7` up to `53.4` inside the giant mecha (`chest` `15/15`, `bloom` `21/22`, `s=93.69`). From `kf 9–40` **`L2`'s torso locks to `0/0` waist/chest**, punctuated by a **1-frame `162°` arm snap & `6.8 u` vertical teleport (`Y 39.0→45.8`, `ft=14.0`) at `kf 19`**, and the **camera stops dead (`eSpd4=0.0`) from `kf 34–40` (`0.23 s`)** with zero shake despite a massive mecha materializing!
3. **100%-Frozen Statue Cut & Floating Advance — Cuts 3–4 (`3.10–4.77 s`, `23 + 27 kf = 1.67 s`, Real Cuts `37.2°`, `30.6°`):**
   - *Cut 3 (`0.77 s`):* **`L2` has `avgAJ=0.0` (`23/23` `bodyLow`, `16/23` strict still, `0/0/0/0/0/0` on EVERY joint!)**, only floating `±1.8 u` vertically (`Y 42.2–44.0`) while `spirit` (`11/22`, `s=78.0`) glows and camera slowly creeps (`eSpd4 4.1→1.4`, zero shake).
   - *Cut 4 (`0.90 s`):* `L2` translates forward (`Z 1.0→13.1`) with rigid `0/0` spine, minor leg swing (`thg 21°`), and freezes `4/27` at the end (`kf 24–27`), zero shake.
4. **Pancake Slam & `1.63 s` Double-Freeze Tail — Cut 5 (`4.77–6.97 s`, `66 kf`, Real Cut `116.4°`, `0.65×`):**
   - *Impact (`kf 0–17`, `0.57 s`):* `L1` sprints `kf 0–14` (`Ball 8.7`), then `L2` drops hard (`kf 15–17`: `Y 48.1→36.4`, `thg=78°`, `arm=68°`, `ft=15.0`, still `0/0` spine & `0°` hair!), flattening `L1` (`Y 12.5→1.6`, `KnR 154°`, `Hair 378.5°`, `shock` `31/31`, `s=70.0`, **`lookat(4)` `11.5` + `eye(5)` `24.1` shake!**). **Rig bug at `kf 16`:** `L1`'s waist reports a **`360°/4sf` Euler wraparound flip**, and the ball pops up with `128°` spin as a rigid `[1,1,1]` sphere (`0` squash).
   - *The `1.63 s` Dead-Floor Tail (`kf 18–66`, `5.37–6.97 s`):* From `kf 18` to `kf 66` (**`74%` of Cut 5!**), **`L1` is flattened strict-still (`0/0/0/0/0/0/0/0`, `88%` strict still, only a `1.0 u` `Y` bounce `kf 42–50`), `L2` locks dead (`0/0/0/0/0/0` `kf 36–66`, `36/66` low), and the camera stops completely (`eSpd4=0.0` `kf 60–66`) watching the ball slowly bounce down to `0.1 u/4sf`!**

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Mecha VFX masks a dead-rig blocker:** Without the giant mecha (`10977001`), `L2` is a `0°`-hair mannequin with a locked `0/0` spine that teleports `6.8 u` upward at Cut 2 `kf 19`, freezes solid for all of Cut 3 (`0.77 s`), and freezes again across the final `1.0 s` of Cut 5 while `L1` lies motionless for `1.63 s`. Only the `0.17 s` Cut 5 `kf 15–17` impact burst (driven by `eye` shake `24.1` and `shock`) delivers real weight.

**Direct Vanilla Comparison (`Majin the Hand` / `Iron Wall` / `The Mountain`, Part 2.1 & 3.3):**
- Vanilla giant-summon moves (`Part 3.3`) keep the summoner's torso, arms, and hair alive during every summon shot (`ActJ ≥ 10`), layer heavy `lookat`+`eye` rumble shake when the giant appears (Cuts 2–3), and exit **`~0.6–0.8 s`** after the slam rather than letting both players freeze for `1.63 s` while the ball dribbles to `0.1 u/4sf`.

**Dead-Space & Defect Audit (`109770` Constructionman):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 1 `kf 1–4, 25–29` (`0.83–1.77 s`) | `0.30 s` | `L2` strict-still (`10/29`); camera hits `eSpd4=0.0` (`kf 25–29`) | Both subject and camera stall at end of crouch | Continuous crouch-to-launch (`Part 3.2`) | Trim Cut 1 to `0.65 s` (`kf 5–24`) and keep `eSpd4 ≥ 2.5` through cut |
| Cut 2 `kf 19` & `kf 34–40` (`2.40–3.10 s`) | `0.23 s` | `162°` arm snap / `6.8 u` `Y` jump (`kf 19`); cam stalls `eSpd4=0.0` (`kf 34–40`) | Jarring 1-kf teleport followed by dead-stop camera | Smooth levitation + continuous zoom-out (`Part 3.6`) | Interpolate `kf 18–21` over `4 kf` + add `lookat` summon rumble; trim `kf 34–40` |
| Cut 3 `kf 0–23` (`3.10–3.87 s`) | **`0.77 s`** | **`L2` `23/23` `bodyLow` (`avgAJ=0.0`, `0/0/0/0/0/0`)** with zero shake | Entire cut shows a completely frozen puppet inside VFX | Active power-brace / fist-clench + hair wind (`Part 3.1`) | Animate `L2` spine/arms/hair (`w/c 12–18°`, `arm 45°`, `hair 25°`) + trim to `0.50 s` |
| Cut 5 `kf 16` (`5.30 s`) | `1 kf` | **`360°` waist Euler flip on `L1`** | Rotation wraparound glitch on slam frame | Quaternion/shortest-arc Euler unwrap | Unwrap `L1` waist Euler channel at Cut 5 `kf 16` |
| Cut 5 `kf 18–66` (`5.37–6.97 s`) | **`1.63 s`** | **`L1` `88%` strict still, `L2` `0/0/0` `kf 36–66`, cam `eSpd4=0.0` `kf 60–66`** | Massive dead-floor tail waiting for ball to stop bouncing | Crisp `0.55–0.70 s` post-slam follow-through (`Part 2.1`) | Trim Cut 5 at `kf 38` (`-0.93 s`), add `L1` recoil twitch + `L2` landing recovery, keep cam moving |

**Scorecard (`109770` Constructionman):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **4/10** | Good Cut 0 sprint & Cut 5 `kf 15–17` drop, completely broken by `3.97 s` of weightless/frozen Cuts 1–4 levitation |
| Physical weight and body mechanics | **3/10** | `L2` has `0°` hair everywhere, `0/0` spine for `4.0 s`, `avgAJ=0.0` across Cut 3, `6.8 u` snap, and `L1` has `360°` waist flip |
| Kick power | **5/10** | Strong `kf 15–17` pancake-slam impact (`eye 24.1`, `shock 31/31`), undercut by rigid `[1,1,1]` ball (`0` squash) and `1.63 s` flat tail |
| Anticipation | **5/10** | Mecha buildup reads conceptually, but `L2`'s frozen posture and zero summon shake blunt anticipation |
| Timing and pacing | **3/10** | `6.97 s` (`+57%`), 3 separate camera dead-stops, and `1.63 s` wasted watching a `0.1 u/4sf` ball dribble |
| Elimination of dead space | **2/10** | **`StrictStill=47.8%` on `L1` (`1.63 s` Cut 5 freeze)** + **`23/23` `avgAJ=0.0` `L2` Cut 3** + 3 camera `0.0` stalls |
| Animation continuity | **4/10** | `6/6` real cuts, docked for Cut 2 `kf 19` teleport, Cut 5 `kf 16` `360°` Euler flip, and rigid Cut 3→4→5 transitions |
| Impact and follow-through | **4/10** | `3 kf` of great slam impact ruined by `1.63 s` of frozen actors and a dead-stop camera |
| Camera choreography | **5/10** | Good `164°`/`116°` angle cuts and strong Cut 5 dual shake (`11.5/24.1`), docked for `MaxRoll=9.0°`, zero shake Cuts 0–4, and 3 `eSpd4=0.0` stalls |
| Visual-effects synchronisation | **7/10** | `26` SE calls, speedlines played (`Cut 2`), full `chest`/`bloom`/`shock` (`31/31`) pipeline, though VFX masks a dead `L2` rig |
| Adherence to vanilla animation principles | **4/10** | Passes speed/cut/speedlines basics, fails vanilla standards on secondary hair (`0°`), blocker spine life, and dead-space hygiene |

**Prioritized Correction Plan (`109770` Constructionman):**
1. **Bring `L2`'s Rig to Life Across Cuts 1–5:** Add spine pitch/yaw (`w/c 12–20°`), active arm command gestures, and wind-reactive hair (`20–45°`) to `L2` across Cuts 1–5—especially replacing the `0.77 s` `avgAJ=0.0` Cut 3 statue with a tense fist-clench brace; interpolate the Cut 2 `kf 19` `6.8 u` / `162°` snap smoothly over `4 kf`.
2. **Trim `~1.85 s` of Dead Tail & Fix Camera Stalls (`6.97 s → ~5.10 s`):** Cut Cut 5 at `kf 38` (`-0.93 s`), trim Cut 1 (`-0.32 s`), Cut 2 (`-0.23 s`), and Cut 3 (`-0.27 s`), keep `eSpd4 ≥ 2.5` through every cut boundary, boost Dutch roll to `14°–16°` on Cuts 2 & 5, and add `lookat` rumble shake (`amp 3.0`) on mecha emergence (Cut 2).
3. **Fix `L1` `360°` Flip & Add Ball Squash:** Unwrap `L1` waist Euler rotation at Cut 5 `kf 16` and add `1.50×` pancake ball squash at Cut 5 `kf 16–18`.

---

#### 23. Castle Wall (`キャッスルウォール` | `act=109840`, `cmd=482`, `castle_wall.py`, 1P Earth Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`5.53 s`** (`+24%` vs `4.45 s` — reasonable Earth-block length, though `1.47 s` of Cut 3 is dead tail) | **Timelines / Real Cuts:** `4 / 4` (`147.1°`, timid **`5.0°`** on Cut 2, `45.8°`) | **CTB Speed:** Uniform `0.5` | **SE:** `13` calls
- **Camera:** `Move=99.4%`, **`MaxRoll=2.8°` (nearly dead-flat horizon — `5.2×` below vanilla Block `14.5°`!)**, `RealAngJump=45.8°`, `RealDistRatio=1.68×`, **`LookatShk=True`, `EyeShk=True`** (strong `15`-hit wall eruption rumble in Cut 3!), **`Speedlines=True (played=False)` (BUG: `TP` called Cuts 2 & 3, never rendered!)**, `MoveStage=False`
- **Ball:** **`Aspect=1.0×` (ZERO squash on castle-wall rebound!)**, `PeakSpd4=8.7 u/4sf`, `PeakSpin4=69.6°/4sf`
- **Body (`L1` attacker & `L2` blocker):**
  - `L1` (visible Cuts 0, 1, 3): `ActJ=10.35/22` (matches vanilla Block median!), **`StrictStill=41.6%` (`LowWindows=3`)** — strong sprint (Cut 0 `19.0`) & forceful wall-bounce knockdown (`Cut 3 kf 13–44`, `Hair 195°`), **broken by an abrupt mid-stride 100% freeze at Cut 1 `kf 20–27` (`0.27 s`, Ball ALSO `0.0`!) and a `1.17 s` (`kf 45–79`) dead-floor freeze at Cut 3's end**.
  - `L2` (`df_s0`, blocker): **Stands idle (`bodyLow=34/34` Cut 0 & `27/27` Cut 1 = `2.03 s`), then executes one of the best single-cut Earth stomps in the custom roster (`Cut 2 kf 13–14`: `w/c=36/20, thg=121°, kn=153°, arm=59°, ft=10.2, Y 13.0→8.3`!)**, braces legs in Cut 3 (`thg=52°, kn=88°`, **but `w/c=0/0` & `arm=0`!**), then **freezes (`0/0/0/0/0`, `52/79` low) across `Cut 3 kf 36–79` (`1.47 s`!)**.

**Phase-by-Phase Breakdown:**
1. **Attacker Sprint & Abrupt Mid-Stride Freeze — Cuts 0–1 (`0.00–2.03 s`, `34 + 27 kf`, Real Cut `147.1°`):**
   - *Cut 0 (`1.13 s`):* `L1` sprints at vanilla fidelity (`ActJ=19.0`, `Hair 207°`, `Ball 8.7`) while `L2` waits motionless (`34/34` low, `hr=2–3°` idle wobble). Camera tracks smoothly at flat `Roll=-2.5°`.
   - *Cut 1 (`0.90 s`):* `L1` continues sprinting `kf 0–19`, **then hits an unmistakable animation-clip truncation freeze at `kf 20–27` (`0.27 s`, `100%` strict still on BOTH `L1` AND Ball `spd4=0.0, spin=0`!)** right in mid-stride (`ThgL/R -3°/-101°`, `Y=12.9`!), while `L2` is also `27/27` low (`0/1/1/0/2`) and camera creeps `Dist 29.5→28.5` (`Roll 2.0°`).
2. **Heavy Earth Stomp — Cut 2 (`2.03–2.90 s`, `26 kf`, Real Cut `5.0°`, `1.72×`, `TP kf 28` unplayed):**
   - *Blocker Highlight:* `L1` & Ball hide (`Y=-137.5/-148.0`). **`L2` delivers a textbook heavy-weight stomp (`avgAJ=12.8`, `bodyLow=1/26`):** knee-lift anticipation (`kf 2–9`, `Y 11.9→13.0`, `thg 60°, kn 108°`), explosive downward drive (`kf 13–14`: `w/c=36/20, thg=121°, kn=153°, arm=59°, ft=10.2, Y 13.0→8.3`), and ground absorption (`kf 15–21`, `Hair 14°`), tightly synced to `stomp_crack` (`s=17.0`), `stomp_ring` (`s=33.9`), and `lookat(1)`+`eye(2)` shake (`kf 15`, `9.2`).
   - *Camera Shortcoming:* Only a **`5.0°`** camera angle jump from Cut 1 (`Roll=2.4°`), and speedlines triggered at `kf 28` never render (`played=False`)!
3. **Castle-Wall Eruption, Knockdown & `1.47 s` Dead Tail — Cut 3 (`2.90–5.53 s`, `79 kf`, Real Cut `45.8°`, `1.68×`, `TP kf 26` unplayed):**
   - *Eruption & Impact (`kf 0–44`, `1.47 s`):* `wall_body` (`3/3`), `trench_crack` (`15/16`, `s=50.75`), and `erupt_ring_1` (`10/25`, `s=112.0`) erupt under **sustained `lookat(15)` + `eye(15)` earthquake shake (`eSpd4=12.7`)**! `L1` sprints into the wall (`kf 0–12`), slams violently at `kf 13–14` (`Arms 269°`, `Hair 195°`, `ThgL -141°`, `Ball spin 70°` rebound), bounces back and crashes (`Y 2.0`, `kf 40–44`, `Hair 146°`). `L2` pumps legs (`kf 12–33`: `thg 52°, kn 88°`), **but its spine (`w/c=0/0`) and arms (`0°`) remain completely rigid**.
   - *The `1.17–1.47 s` Dead-Ending Tail (`kf 36–79`, `4.10–5.53 s`):* From `kf 36–79` (`1.47 s`) `L2` freezes (`0/0/0/0/0`), from `kf 45–79` (`1.17 s`) `L1` is `100%` strict still (`0/0/0/0/0/0/0/0`), and the rigid `[1,1,1]` ball rolls to a literal stop (`spd4=0.0`, `kf 72–79`) while the flat `Roll=0.0°` camera barely drifts (`eSpd4=0.3`).

**Momentum, Weight & "Without VFX/Shake" Test:**
- **One of the strongest raw physical concepts in the Block roster — held back by polish bugs and a dead ending:** Strip away all VFX and shake, and `L2`'s Cut 2 stomp (`Y 13.0→8.3`, `kn 153°`, `w/c 36/20`) plus `L1`'s Cut 3 sprint-into-wall knockdown (`Hair 195°→146°`) genuinely convey mass and momentum transfer! What prevents vanilla parity is purely fixable craft: the Cut 1 `kf 20–27` mid-stride freeze, `MaxRoll=2.8°`, broken speedlines (`played=False`), rigid `L2` upper body in Cut 3, zero ball squash, and `1.17 s` of dead tail watching a stopped ball.

**Direct Vanilla Comparison (`The Wall` / `The Mountain`, Part 2.1 & 3.6):**
- Vanilla `The Wall` / `The Mountain` (`Part 2.1`, `~4.2–4.8 s`) frame the stomp with a dramatic low-angle `14°–18°` Dutch tilt + big angle jump (`≥45°`), render active speedlines on wall eruption, squash the ball sharply (`≥1.4×`) on wall rebound, and **cut out `~0.35 s` after the attacker hits the turf** (eliminating `1.17 s` of motionless tail).

**Dead-Space & Defect Audit (`109840` Castle Wall):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 1 `kf 20–27` (`1.80–2.03 s`) | **`0.27 s`** | **`L1` AND Ball freeze `100%` strict-still mid-stride (`ThgR -101°`, `Y=12.9`)** | Blatant animation truncation glitch mid-run | Continuous stride into cut (`Part 3.2`) | Extend `L1`+Ball sprint cycle through `kf 27` (or trim Cut 1 to `kf 19`, `-0.27 s`) |
| Cut 2 boundary (`2.03 s`) | Cut edge | Timid **`5.0°`** camera angle jump; `Roll=2.4°`; `TP` speedlines unplayed | Lacks visual punch entering the signature stomp | `≥40°` low-angle cut + `14°` Dutch roll + live speedlines (`Part 3.6`) | Swing Cut 2 camera `≥45°` into a low-angle `14°`-roll hero shot on `L2`'s stomp; fix `TP` playback |
| Cut 3 `kf 36–79` (`4.10–5.53 s`) | **`1.47 s`** | `L2` frozen (`kf 36–79`, `0/0/0/0/0`); **`L1` `100%` strict-still (`kf 45–79 = 1.17 s`)**; Ball hits `0.0` (`kf 72–79`); `eSpd4=0.3`, `Roll=0°` | Entire final quarter of move watches two frozen players and a dead ball | Exit `8–10 kf` (`~0.30 s`) after attacker lands (`Part 2.1`) | Trim Cut 3 at `kf 50` (`-0.97 s`), unlock `L2`'s Cut 3 spine/arms (`w/c 15°, arm 40°`), add `12°` roll |

**Scorecard (`109840` Castle Wall):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **7/10** | Weighty `L2` Cut 2 stomp (`Y 13→8.3`, `kn 153°`) clearly motivates wall eruption and `L1`'s Cut 3 rebound knockdown |
| Physical weight and body mechanics | **6/10** | Great `L1` sprint/crash and `L2` stomp; docked for Cut 1 mid-stride freeze and Cut 3 `0/0` rigid `L2` spine/arms |
| Kick power | **6/10** | Forceful wall-rebound bounce (`Hair 195°`, `15` earthquake shake hits), undercut by rigid `[1,1,1]` ball (`0` squash) |
| Anticipation | **7/10** | Clear `L2` knee-raise-to-stomp anticipation (`Cut 2 kf 2–14`), mildly diluted by `2.03 s` idle wait in Cuts 0–1 |
| Timing and pacing | **5/10** | `5.53 s` is close to vanilla, but `0.27 s` mid-stride freeze + `1.17 s` dead ending waste `26%` of runtime |
| Elimination of dead space | **4/10** | **`StrictStill=41.6%` (`LowWindows=3`)**: Cut 1 mid-stride freeze (`0.27 s`) + Cut 3 `1.17 s` (`L1`) / `1.47 s` (`L2`) tail |
| Animation continuity | **5/10** | Cut 1 `kf 20–27` mid-stride freeze creates an ugly hard stop right before Cut 2; Cut 3 flows well until `kf 45` |
| Impact and follow-through | **6/10** | Strong stomp (`kf 14`) and wall crash (`kf 13–44`) with 15-hit dual shake; ruined by `1.17 s` dead tail watching stopped ball |
| Camera choreography | **5/10** | Great `lookat`+`eye` earthquake shake (`15` hits) and `99.4%` motion, severely held back by **`MaxRoll=2.8°`** and timid `5.0°` Cut 2 |
| Visual-effects synchronisation | **6/10** | `stomp_crack`/`wall_body`/`trench_crack`/`erupt_ring` sync tightly with shake, docked for **broken `Speedlines (played=False)`** |
| Adherence to vanilla animation principles | **6/10** | One of the closest custom Blocks to vanilla feel in core action, just needs `MaxRoll`, speedlines fix, and dead-tail trim |

**Prioritized Correction Plan (`109840` Castle Wall):**
1. **Eliminate Both Freeze Bugs (`5.53 s → ~4.30 s` — Exact Vanilla Median!):** Trim Cut 1 at `kf 19` (`-0.27 s`, removing the mid-stride freeze) and trim Cut 3 at `kf 50` (`-0.97 s`, cutting `~0.20 s` after `L1` settles instead of watching a stopped ball).
2. **Fix Camera Dutch Roll & Speedlines:** Raise camera roll from `2.8°` to `12°–16°` across Cuts 2–3, change Cut 2's `5.0°` camera jump to a `≥45°` low-angle stomp hero shot, and fix the Cut 2/3 `TP` speedlines trigger so speedlines actually render (`played=True`).
3. **Unlock `L2`'s Cut 3 Upper Body & Squash the Rebound Ball:** Animate `L2`'s waist/chest (`12–18°`) and crossing/bracing arms (`40°`) during the Cut 3 wall rise, and add a `1.45×` ball squash at Cut 3 `kf 13–15` on wall contact.

---

#### 24. Fire Pillar (`ファイアピラー` | `act=109860`, `cmd=480`, `fire_hashira.py`, 1P Fire Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`5.33 s`** (`+20%` vs `4.45 s` — compact overall length) | **Timelines / Real Cuts:** **`4 / 1` (ZERO real cuts at clip boundaries! `jump=0.0°, ratio=1.0×` on Cuts 1, 2, AND 3!)** | **CTB Speed:** Uniform `0.5` | **SE:** `10` calls
- **Camera:** `Move=100.0%`, `MaxRoll=12.0°`, **`RealAngJump=None°`**, **THREE JARRING MID-CLIP CAMERA TELEPORTS (`Cut 1 kf 2 = 34.3`, `Cut 2 kf 2 = 73.4`, `Cut 3 kf 4 = 149.5`!)**, **`LookatShk=False`, `EyeShk=False` (ZERO camera shake in an explosive fire pillar!)**, `Speedlines=True (played=True)` (`TP` Cuts 0–2), `MoveStage=False`
- **Ball:** **`Aspect=1.0×` (ZERO squash!)**, `PeakSpd4=15.1 u/4sf` (**1-kf teleport at Cut 1 `kf 1`: `Z 71.0→78.5`!**), `PeakSpin4=52.0°/4sf`
- **Body (`L1` attacker & `L2` blocker):**
  - `L1` (victim): `ActJ=8.43/22`, **`StrictStill=41.9%` (`Cut 0 kf 1–46 = 1.53 s` `100%` strict-still statue; `Cut 3 kf 24–45 = 0.73 s` `95%` strict-still)**, AND a **CATASTROPHIC 1-frame rig snap at Cut 3 `kf 1` (`Waist 67°, Chest 109°, Arms 557°, Thg 149°/157°, Hair 698.0°/4sf`!)**.
  - `L2` (`df_s0`, blocker): Half-freezes in Cut 0 (`25/46` low, `13/46` strict still) and Cut 2 (`29/47` low), performs a solid stomp in Cut 1 (`w/c=31/25, thg=50°, arm=63°, Y 10.9→9.0`), **and delivers a standout sprint-steal across ALL of Cut 3 (`1/45` low, `avgAJ=19.0`, `thg=58°, kn=91°, arm=64°, hr=49°, ft=11.9`, pinpoint `bD=4.5 u` at `kf 23`!)**.

**Phase-by-Phase Breakdown:**
1. **Sluggish Opening & Frozen Opponent — Cut 0 (`0.00–1.53 s`, `46 kf @ 0.5`, `TP kf 23`):**
   - *Characters & Ball:* `L1` & Ball are **100% strict-still (`46/46`, `0/0/0/0`)** at `Z=86.0 / 71.0` for `1.53 s`. `L2` takes one brief step (`kf 3–9`: `thg=34°, arm=21°, ft=3.1`) as `sole_lick1` (`5/23`) ignites, **then stalls (`25/46` low, `13/46` strict still `kf 21–36 = 0.53 s`)** before starting to crouch at `kf 42`. Camera creeps very slowly (`eSpd4 2.3→0.2→2.2`, `Roll -6.0°→4.4°`).
2. **Stomp & Mid-Clip Teleports — Cut 1 (`1.53–2.27 s`, `22 kf`, `CONT-SPLIT 0.0°/1.0×`, `TP kf 9`):**
   - *Boundary Glitches:* At `kf 1`, the **Ball teleports `7.5 u` (`Z 71.0→78.5`, `spd4=15.1`) in 1 frame** as `L1` begins sprinting (`ActJ=18.68`); then **2 frames inside the clip (`kf 2`), the camera teleports (`eSpd4=34.3`, `Roll 4.9°→8.1°`)** instead of cutting cleanly on `kf 0`!
   - *Action:* `L2` drops into a solid fire-stomp (`kf 3–6`: `w/c=31/25, thg=50°, kn=28°, arm=63°, Y 10.9→9.0, ft=5.7, hr=58°`), igniting `sole_lick3` (`16/23`) & `pil_base2` (`4/20`)—**with ZERO camera shake!**
3. **Fire Pillar Eruption Without Shake — Cut 2 (`2.27–3.83 s`, `47 kf`, `CONT-SPLIT 0.0°/1.0×`, `TP kf 3`):**
   - *Glitch & Impact:* Again, `0.0°` jump at `kf 0`, then a **`73.4`-unit mid-clip camera teleport at `kf 2` (`Dist 43.3→65.4`)**! `stomp_enso` (`10/23`) and `pil_burst` (`13/20`) launch `L1` skyward (`Y 12.1→33.6`, `Chest rx -7°→82°→-51°`, `ActJ=15.11`)—**yet `LookatShk=False` and `EyeShk=False`, so a volcano-sized fire pillar erupts with a glassy-smooth camera (`eSpd4 0.4–1.6`)!** Meanwhile, **`L2` freezes (`29/47` low, `kf 9–36 = 0.93 s`)** after a brief `kf 3–6` arm raise.
4. **`698°` Rig Snap, `149.5` Camera Teleport, & Standout `L2` Sprint-Steal — Cut 3 (`3.83–5.33 s`, `45 kf`, `CONT-SPLIT 0.0°/1.0×`):**
   - *Catastrophic Glitches:* At `kf 1`, **`L1` suffers a violent 1-frame rig discontinuity (`Waist 67°, Chest 109°, Arms 557°, Thg 149°/157°, Hair 698.0°/4sf`!)** snapping from airborne pose (`Chest rx -51°`) directly into an incompatible crash clip (`Chest rx +2°`, `Thg -99°/-86°`). Then 4 frames in (`kf 4`), **the camera teleports `149.5` units (`Dist 105.2→50.6`)!**
   - *Genuinely Great `L2` Steal:* Once `L1` crashes (`kf 4–14`, `Y 12.3→2.9`, `KnR 141°`, then strict-still `kf 24–45 = 0.73 s`), **`L2` executes one of the best athletic finishes in the entire Block roster (`1/45` low, `avgAJ=19.0`, `thg=58°, kn=91°, arm=64°, hr=49°, ft=11.9`)**, sprinting from `Z=1.5` through `Z=43.7` (`kf 23`, `bD=4.5 u`) to cleanly dribble away with the ball (`Ball spd4=5.6`, `Z→90.2`)!

**Momentum, Weight & "Without VFX/Shake" Test:**
- **A genuinely punchy `5.33 s` block concept sabotaged by `CONT-SPLIT` pipeline bugs and zero shake:** `L2`'s Cut 1 stomp (`w/c=31/25`) and Cut 3 `avgAJ=19.0` sprint-steal feel athletic and decisive even without VFX. What destroys perceived quality is technical execution: **3 delayed mid-clip camera teleports (`34.3`, `73.4`, `149.5`)** caused by shifting camera poses 2–4 frames *after* clip boundaries instead of on `kf 0`, **zero shake on a fire-pillar explosion**, **`L1`'s `698°` Cut 3 `kf 1` rig snap**, and `1.53 s` of frozen Cut 0 waiting.

**Direct Vanilla Comparison (`Ignite Steal` / `Flame Dance`, Part 2.1 & 3.6):**
- Vanilla Fire Blocks (`Part 2.1`) place camera cuts cleanly on `kf 0` (never mid-clip teleports!), hit both `lookat` and `eye` shake hard on flame ignition (`Part 3.6`), squash the ball on eruption blast, and never snap a falling victim's pose by `557°` across a cut boundary.

**Dead-Space & Defect Audit (`109860` Fire Pillar):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 18–39` (`0.60–1.30 s`) | **`0.70 s`** | `L1` & Ball `100%` frozen; **`L2` stalls (`25/46` low, `13/46` strict still)** | Dead air before stomp setup | Tight `0.75 s` continuous wind-up (`Part 3.2`) | Trim Cut 0 from `1.53 s` to `0.80 s` (`-0.73 s`), cutting `kf 18–39` idle |
| Cut 1 `kf 1–2` (`1.57–1.60 s`) | `2 kf` | **Ball `7.5 u` jump (`kf 1`); cam `34.3` mid-clip teleport (`kf 2`)** | Visible 1-frame pop on both ball and camera | Clean `kf 0` cut boundary (`Part 3.6`) | Move camera angle change to `Cut 1 kf 0` and match Ball `Z=71.0` continuously |
| Cut 2 `kf 2` & `kf 9–36` (`2.33–3.47 s`) | **`0.93 s`** | **Cam `73.4` mid-clip teleport (`kf 2`), ZERO shake on eruption, `L2` frozen `29/47`** | Pillar explosion lacks visceral weight; defender freezes | Clean `kf 0` cut + dual shake (`amp 6–10`) + active follow-through (`Part 3.6`) | Move cut to `kf 0`, bake `lookat`+`eye` shake (`kf 4–16`), keep `L2` driving arms upward |
| Cut 3 `kf 1` & `kf 4` (`3.87–3.97 s`) | `4 kf` | **`L1` `557°` arm / `698°` hair 1-kf snap (`kf 1`); cam `149.5` teleport (`kf 4`)** | Severe rig pop + jarring mid-clip camera snap | Pose-matched clip handoff + clean `kf 0` cut (`Part 3.6`) | Move Cut 3 camera switch to `kf 0` and blend `L1`'s `Cut 2 kf 47` pose cleanly into `Cut 3 kf 0` |

**Scorecard (`109860` Fire Pillar):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **6/10** | Great Cut 1 `L2` stomp (`w/c=31/25`) and standout Cut 3 `avgAJ=19.0` sprint-steal (`bD=4.5 u`), broken by Cut 0 stall |
| Physical weight and body mechanics | **6/10** | Athletic `L2` sprint-steal (`Kn 91°, Hair 49°`) and `L1` launch/roll; sharply docked for Cut 3 `kf 1` `698°` rig snap |
| Kick power | **5/10** | Energetic launch & steal, but **ZERO shake** on pillar blast and rigid `[1,1,1]` ball (`0` squash, `7.5 u` jump) |
| Anticipation | **5/10** | `sole_lick` ignition sets up the stomp, weakened by `0.70 s` `L2` stall inside Cut 0 |
| Timing and pacing | **6/10** | Compact `5.33 s` total length with crisp Cut 3 finish; Cut 0 (`1.53 s`) is `0.7 s` too long |
| Elimination of dead space | **5/10** | `Cut 3` (`L2` `1/45` low) is super tight, dragged down by `0.70 s` Cut 0 stall & `0.93 s` Cut 2 `L2` freeze |
| Animation continuity | **2/10** | **3 mid-clip camera teleports (`34.3`, `73.4`, `149.5`), `7.5 u` ball jump, AND `557°`/`698°` `L1` rig snap!** |
| Impact and follow-through | **6/10** | Excellent Cut 3 sprint-steal follow-through (`L2`), handicapped by zero shake on Cut 2 pillar hit |
| Camera choreography | **2/10** | **`RealCuts=1` (0 clean boundary cuts), 3 mid-clip teleports, ZERO `lookat`/`eye` shake**; only `MaxRoll=12.0°` saves it from 1/10 |
| Visual-effects synchronisation | **6/10** | Speedlines played (`Cuts 0–2`), `sole_lick`/`stomp_enso`/`pil_burst` align with stomp, but lack shake reinforcement |
| Adherence to vanilla animation principles | **4/10** | Great Cut 3 steal mechanics and `5.33 s` pacing, severely undermined by `CONT-SPLIT` teleports, zero shake, and rig snap |

**Prioritized Correction Plan (`109860` Fire Pillar):**
1. **Convert All 3 Mid-Clip Camera Teleports into Clean `kf 0` Real Cuts + Add Eruption Shake:** Move the `Cut 1 kf 2` (`34.3`), `Cut 2 kf 2` (`73.4`), and `Cut 3 kf 4` (`149.5`) camera jumps onto `kf 0` of their respective timelines (`RealCuts: 1 → 4`), and bake strong `lookat`+`eye` shake (`amp 6.0–10.0`) onto Cut 1's stomp (`kf 4–8`) and Cut 2's `pil_burst` (`kf 3–15`).
2. **Fix Both Rig/Ball Discontinuities:** Eliminate the `Cut 1 kf 1` `7.5 u` ball teleport (`Z 71.0→78.5`), and match `L1`'s `Cut 3 kf 0` pose to `Cut 2 kf 47` (eliminating the `557°` arm / `698°` hair 1-frame snap), plus add `1.40×` ball squash on pillar blast.
3. **Trim Cut 0 Stall (`5.33 s → ~4.60 s`):** Remove `kf 18–39` (`-0.73 s`) from Cut 0 so `L2` flows directly from flame-step into stomp, and keep `L2`'s arms/torso driving through Cut 2.

---

#### 25. Goose Cannon (`グースキャノン` | `act=109870`, `cmd=479`, `goose_cannon.py`, 1P Wind Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`9.47 s`** (`+113%`, `2.13×` vanilla Block median — 2nd longest Block!) | **Timelines / Real Cuts:** `6 / 6` (timid `10.9°` Cut 1 & `8.1°` Cut 4; wide `164.4°`, `132.1°`, `134.2°`) | **CTB Speed:** Uniform `0.5` | **SE:** `14` calls
- **Camera:** **`Move=91.5%`** (Cut 3 `Move=81.4%`, stalls `eSpd4=0.0` `kf 58–70 = 0.43 s`; Cut 5 `Move=85.3%`, crawls `eSpd4 0.2→0.0`!), **`MaxRoll=3.1°`** (`0.0°` across Cuts 1, 4, 5!), `LookatShk=True`, `EyeShk=True`, `Speedlines=True (played=True)` (`Cut 2 TP kf 48`, `Cut 3 TP kf 60`), `MoveStage=False`
- **Ball:** **`Aspect=1.94×` (STRONG POSITIVE: real `[1.32, 1.32, 0.68]` squash on Cut 3 `kf 31` cannon blast!)**, `PeakSpd4=5.6 u/4sf` (quite slow for a cannon blast), `PeakSpin4=56.0°/4sf`
- **Body (`L1` attacker & `L2` blocker):**
  - `L1`: `ActJ=10.83/22`, **`StrictStill=25.1%`, `TotalDead=1.8%` (`5` frames)**. **Severe technical flaws:** (a) Runs **in place** (`Waist Z=185.0` fixed for `1.87 s` across Cuts 0–1 while Ball sits static at `Z=147.0`, `spd4=0.0`!), (b) teleports backward `14.6 u` (`Z 132.4→147.0`) at Cut 3 `kf 0`, (c) suffers a **massive 1-frame rig snap at Cut 3 `kf 30` (`Waist 122°, Chest 102°, Arms 512°, Thg 102°/174°, Kn 251°/131°, Hair 756.7°/4sf`!)**, (d) locks limbs `0/0/0/0/0/0/0` (`kf 46–68`), loses all hair (`0°`) across Cuts 4–5, and **lies `100%` strict-still across ALL `2.27 s` (`68/68`) of Cut 5**.
  - `L2` (`df_s0`, blocker): **OVER `5.6 SECONDS` OF FROZEN BLOCKER!** Stalls late in Cut 0 (`14/25` low, `8/25` strict still) & Cut 1 (`12/29` low, `11/29` strict still), drops into cannon pose in Cut 2 `kf 24–35` (`Y 10.7→4.0`, `w/c=72/21, thg=110°, kn=74°`), **then FREEZES DEAD (`0/0/0/0/0/0`, `Y=4.0, Z=-9.6`) across late Cut 2 (`kf 50–53`), ALL of Cut 3 (`69/69` low, `2.33 s`), ALL of Cut 4 (`35/35` low, `1.20 s`), and `62/68` of Cut 5 (`52/68` strict still, with only a 4-kf `arm=122°` twitch at `kf 11–14`)!**

**Phase-by-Phase Breakdown:**
1. **Treadmill Sprint & Blocker Setup — Cuts 0–1 (`0.00–1.87 s`, `26 + 30 kf`, Real Cut `10.9°`):**
   - *Treadmill Bug:* Throughout `1.87 s` (Cuts 0–1), `L1` cycles a brisk sprint (`ActJ=18.2`, `Kn 129°`) **strictly in place at `Waist Z=185.0` while the Ball remains glued at `Z=147.0` (`spd4=0.0, spin=0`)**! Meanwhile `L2` barely moves (`Cut 0` `w/c=4/2`, `8/25` strict still; `Cut 1` `11/29` strict still `kf 21–29`) while `cat_waist`/`charge_ring1` appear on a slow (`eSpd4 2.1→0.1`), near-flat (`Roll 2.5°→0.0°`) camera.
2. **Cannon Stance Drop — Cut 2 (`1.87–3.67 s`, `54 kf`, Real Cut `164.4°`, `TP kf 48`):**
   - *Action:* `L1` finally advances slowly (`Z 185→132.4`, `Ball 0.9–3.1 u/4sf`), while `L2` stands idle `kf 7–16` then drops forcefully into the cannon stance (`kf 24–35`: `Y 10.7→4.0`, `w/c=72/21`, `thg=110°`, `kn=74°`, `arm=71°`, `eye` shake `25.9` at `kf 25`), **and freezes (`0/0/0/0/0/0`) by `kf 50`** as `muzzle_star` (`s=3.0`) flashes.
3. **Cannon Blast, `757°` Rig Snap & Camera Stall — Cut 3 (`3.67–6.00 s`, `70 kf`, Real Cut `132.1°`, `TP kf 60`):**
   - *Glitches & Blast:* `L1` teleports back `14.6 u` (`Z 132.4→147.0`) at `kf 0` and jogs `1.00 s` (`kf 0–29`) toward the muzzle while **`L2` stays `69/69` frozen (`0/0/0/0/0/0`)**. At `kf 30`, the wind cannon blasts `L1` & Ball: **the Ball genuinely squashes `[1.32, 1.32, 0.68]` (`1.94×`!)** under `lookat`/`eye` shake (`13.1`, `Roll 2.5°`), **but `L1` suffers a brutal 1-frame `512°` arm / `756.7°` hair rig snap (`kf 30`)**, then freezes its limbs (`0/0/0/0/0/0/0` `kf 46–68`) while drifting slowly back (`Y→37.8→33.6`, `Ball 3.0–4.9 u/4sf`), and **the camera locks 100% static (`eSpd4=0.0`, `Dist=127.4`) from `kf 58–70` (`0.43 s`)!**
4. **Slow Fall & `2.27 s` Dead Epilogue — Cuts 4–5 (`6.00–9.47 s`, `36 + 68 kf = 3.47 s`, Real Cuts `8.1°`, `134.2°`, `Roll=0.0°`):**
   - *Cut 4 (`1.20 s`):* `L1` crashes (`Y 31.9→2.9`, `eye` shake `7.7` at `kf 9`, **`0°` hair**) and stops (`kf 30–35`), while `L2` remains `35/35` frozen.
   - *Cut 5 (`2.27 s`, `68 kf`):* **Massive dead-air epilogue!** `L1` is **`68/68` strict still (`0/0/0/0/0/0/0/0`)**, `L2` is `62/68` low (`52/68` strict still, only a brief `kf 11–14` arm gesture), the ball stops dead at `kf 32–68` (`1.23 s`, `spd4=0.0`), and the `Roll=0.0°` camera barely creeps (`eSpd4=0.2→0.0`, `totDead=5` frames at the end) watching `cat_neck` (`5/21`)!

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Comedic VFX carries a `9.47 s` sequence with a `5.6 s`-frozen blocker:** Strip away the giant goose/cat cannon (`10987001`), and `L2` performs ONE active `0.40 s` crouch (`Cut 2 kf 24–35`) and then freezes like a concrete statue for the remaining **`5.6 seconds`** of the move! Meanwhile `L1` runs on an invisible treadmill for `1.87 s`, teleports `14.6 u`, snaps `757°` on hit, and lies motionless for `2.27 s`. Only the `[1.32, 1.32, 0.68]` (`1.94×`) ball squash at Cut 3 `kf 31` hits vanilla craft.

**Direct Vanilla Comparison (`The Hurricane` / `Shooting Star` / `Cyclone`, Part 2.1 & 3.6):**
- Vanilla Wind/gag Blocks (`Part 2.1`, `~4.4–5.0 s`) never hold the defender frozen across 3 straight cuts—the defender recoils violently when firing a blast, stays active during follow-through, uses `14°–18°` roll on launch, and exits within `0.4–0.6 s` of the victim's crash (not `2.27 s` later!).

**Dead-Space & Defect Audit (`109870` Goose Cannon):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–1 (`0.00–1.87 s`) | `1.87 s` | `L1` sprints **in place** (`Z=185.0`); Ball `0.0`; `L2` stalls (`19/54` strict still) | Treadmill bug + slow setup before cannon pose | `0.80 s` real forward approach + crisp setup (`Part 3.2`) | Combine Cuts 0–1 into one `0.90 s` real forward approach (`-0.97 s`) with rolling ball |
| Cut 3 `kf 0, 30, 58–70` (`3.67–6.00 s`) | `0.43 s`+ | `L1` `14.6 u` back-teleport (`kf 0`), **`757°` snap (`kf 30`)**, **`L2` `69/69` frozen**, cam `eSpd4=0.0` (`kf 58–70`) | Rig snap + frozen firer + static-camera stall | Recoil animation on `L2` + pose-blended hit + continuous cam (`Part 3.6`) | Match `L1` `Z`, blend `kf 30` pose, add `L2` cannon-recoil kickback (`w/c 25°`), trim `kf 52–70` (`-0.63 s`) |
| Cut 4 (`6.00–7.20 s`) | `1.20 s` | `L2` `35/35` frozen; `L1` `0°` hair; timid `8.1°` jump; `Roll=0.0°` | Flat follow-up crash with zero hair physics | `12°` tilted crash with active hair (`Part 3.4`) | Trim Cut 4 to `0.85 s`, add `12°` roll and `L1` crash hair (`120°`) |
| Cut 5 `kf 0–68` (`7.20–9.47 s`) | **`2.27 s`** | **`L1` `68/68` strict still, `L2` `52/68` strict still, Ball `0.0` `1.23 s`, cam `0.2→0.0` (`TotalDead`)** | Enormous `2.27 s` dead-air epilogue (`24%` of move!) | Brisk `0.60 s` comedic beat or immediate exit (`Part 2.1`) | Trim Cut 5 from `2.27 s` to `0.65 s` (`-1.62 s`), keeping `L2`'s `kf 11–14` gesture + faster dolly (`eSpd4 ≥ 4.0`) |

**Scorecard (`109870` Goose Cannon):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **3/10** | Treadmill Cuts 0–1, `14.6 u` jump, `5.6 s` frozen `L2` (zero cannon recoil!), and slow `5.6 u/4sf` launch kill momentum |
| Physical weight and body mechanics | **3/10** | Good Cut 2 `kf 24–35` `L2` drop (`w/c=72/21`) drowned by `5.6 s` frozen `L2`, `757°` `L1` snap, and `0°` hair Cuts 4–5 |
| Kick power | **5/10** | **Genuine `1.94×` ball squash (`[1.32,1.32,0.68]`)** & Cut 3 shake (`13.1`), undercut by slow `5.6 u/4sf` ball & zero `L2` recoil |
| Anticipation | **4/10** | `3.67 s` wait before Cut 3 (with treadmill run + `L2` stalls) drains anticipation before the blast |
| Timing and pacing | **2/10** | **`9.47 s` (`2.13×` vanilla Block)** with `3.47 s` of slow crash + dead epilogue after the blast |
| Elimination of dead space | **2/10** | **`StrictStill=25.1%`, `TotalDead=1.8%`**, `2.27 s` dead Cut 5, `0.43 s` Cut 3 cam stall, **`>5.6 s` frozen `L2`** |
| Animation continuity | **2/10** | Treadmill `Z=185.0` → `14.6 u` teleport at Cut 3 `kf 0` → `512°`/`757°` 1-frame snap at `kf 30` |
| Impact and follow-through | **4/10** | Ball squash (`1.94×`) and Cut 3/4 shake work well, completely undone by `L2` zero recoil and `2.27 s` dead Cut 5 |
| Camera choreography | **3/10** | **`MaxRoll=3.1°`**, `Move=91.5%` (stalls in Cuts 3 & 5), timid `10.9°`/`8.1°` jumps; saved only by Cut 2/3/4 shake |
| Visual-effects synchronisation | **7/10** | Speedlines played (Cuts 2–3), `14` SE calls, `muzzle_star`/`charge_ring`/`cat_waist` align nicely with `kf 30` blast |
| Adherence to vanilla animation principles | **3/10** | Real ball squash (`1.94×`) and speedlines are bright spots, buried under `9.47 s` bloat, `3.1°` roll, rig snap, and `5.6 s` frozen `L2` |

**Prioritized Correction Plan (`109870` Goose Cannon):**
1. **Cut `~3.85 s` of Bloat & Dead Space (`9.47 s → ~5.60 s`):** Merge Cuts 0–1 into a single `0.90 s` real-translation approach (`-0.97 s`), trim Cut 2's `kf 7–16` idle (`-0.30 s`), cut Cut 3 at `kf 51` (`-0.63 s`, eliminating the `eSpd4=0.0` stall), tighten Cut 4 (`-0.35 s`), and slash Cut 5 from `2.27 s` to `0.65 s` (`-1.62 s`).
2. **Animate `L2` Recoil & Fix `L1` Discontinuities:** Give `L2` a forceful cannon-fire kickback at Cut 3 `kf 30–40` (`w/c 25°`, `thg 45°`, `arm 85°`) instead of freezing for `5.6 s`; fix `L1`'s treadmill `Z`, `14.6 u` Cut 3 jump, `kf 30` `757°` snap, and missing Cut 4 hair.
3. **Boost Dutch Roll & Launch Speed:** Increase camera roll from `3.1°` to `12°–16°` on Cuts 2–4 and double the post-blast ball launch speed (`5.6 → 11+ u/4sf`) so the cannon actually feels explosive.

---

#### 26. Waga Ashimoto e (`わがあしもとへ` | `act=109880`, `cmd=478`, `waga_ashimoto.py`, 1P Fire Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`6.84 s`** (`+54%` vs `4.45 s`) | **Timelines / Real Cuts:** `4 / 3` (**Cut 3 is a monolithic `3.20 s` `CONT-SPLIT 0.1°/0.99×` — `47%` of the entire move!**) | **CTB Speed:** Uniform `0.5` | **SE:** `15` calls
- **Camera:** `Move=94.6%` (Cut 3 `Move=88.5%`, crawls `eSpd4 0.3→0.0`), **`MaxRoll=3.5°` (`0.0°` across Cut 0 & entire `3.20 s` Cut 3!)**, **`LookatShk=False`** (minor `eye 4.2` in Cut 1, tiny `lookat 2.0` Cut 2, **ZERO shake in Cut 3!**), **`Speedlines=True (played=False)` (BUG: Cut 3 `TP kf 12` unplayed!)**
- **Ball:** **`Aspect=1.28×` (POSITIVE: subtle `[1.09, 0.85, 1.09]` foot-trap compression at Cut 2 `kf 22–24`!)**, `PeakSpd4=9.5 u/4sf`, `PeakSpin4=269.3°/4sf` (lively Cuts 0–1 dribble)
- **Body (`L1` attacker & `L2` blocker):**
  - `L1` (victim): **`ActJ=6.23/22`**, **`StrictStill=63.4%`, `BodyLow=63.9%`, `TotalDead=3.4%` (`7` frames)** — WORST dead-space ratio in the Block roster! Great Cuts 0–1 dribble & faceplant (`ActJ=19.29 / 15.41`), then **`100%` strict still (`35/35`) across Cut 2 (`1.17 s`)** and **`100%` strict still (`95/96`) across ALL `3.20 s` of Cut 3** (plus a `25 u` teleport `Z -3.0→-28.0` at Cut 3 `kf 0–3`!).
  - `L2` (`df_s0`, blocker): **Shocking `93%` inactivity!** `L2` stands **`35/35` strict still in Cut 0 (`1.17 s`)**, **`39/39` strict still in Cut 1 (`1.30 s`)**, moves ONLY its leg for **`0.47 s` (`kf 9–22`) in Cut 2** to trap the rolling ball (`thg=85°, kn=122°, ft=4.2, bD=3.4 u`, **`0°` hair, `w/c=3/3`!**), and then **freezes (`96/96` `bodyLow`, `68/96` strict still, `avgAJ=0.2`, `0/1/0/0/0/0`) for ALL `3.20 s` of Cut 3!**

**Phase-by-Phase Breakdown:**
1. **Dribble & Self-Trip Fall — Cuts 0–1 (`0.00–2.47 s`, `35 + 39 kf`, Real Cut `104.4°`):**
   - *Attacker & Ball:* **Strong vanilla-grade opening!** `L1` dribbles vigorously (`ActJ=19.29`, `Ball 9.5 u/4sf`, `spin 269°`, `Hair 154°`), then in Cut 1 (`kf 10–24`) trips/tumbles cleanly onto the turf (`Y 12.5→2.3`, `Arms 276°`, `eye` shake `4.2` at `kf 20`, `dust0`) as the loose ball rolls steadily toward `L2`'s feet (`Z→26.8`).
   - *Blocker:* `L2` is a `100%` strict-still statue (`74/74` frames, `2.47 s`!) waiting downfield at `Z=37.3`. Camera has flat `Roll=0.0°` (Cut 0) / `3.5°` (Cut 1).
2. **Casual Foot Trap — Cut 2 (`2.47–3.63 s`, `35 kf`, Real Cut `161.5°`, `0.39×`):**
   - *Action:* The ball rolls slowly (`0.8→0.0 u/4sf`) right under `L2`'s foot; at `kf 9–22` (`0.47 s`) `L2` raises and plants one foot onto the ball (`thg=85°, kn=122°, ft=4.2, bD=3.4 u`), squashing the ball cleanly (`[1.09, 0.85, 1.09]`, `1.28×`) with `fate_flash` (`s=24.0`) and a tiny `2.0` `lookat` nudge (`kf 23`). **Stylistic note:** The cool, minimalist "ball rolls right to my foot" concept (*"Come to my feet"*) is clever and intentional! **Execution flaw:** `L2`'s torso (`w/c=3/3`), arms (`3°`), and hair (`0°`) barely react, and then `L2` freezes (`kf 27–35`) while `L1` is `35/35` strict still.
3. **Monolithic `3.20 s` Double-Statue VFX Screensaver — Cut 3 (`3.63–6.83 s`, `96 kf`, `CONT-SPLIT 0.1°/0.99×`, `TP kf 12` unplayed):**
   - *Severe Pacing Collapse:* Instead of concluding sharply within `~0.8–1.0 s` of trapping the ball, the move cuts (via a `0.1°` `CONT-SPLIT`!) into a **`3.20-second` (`96 kf`) zero-roll (`0.0°`), zero-shake, broken-speedlines (`played=False`) shot** where `L1` teleports `25 u` backward (`Z -3.0→-28.0`) at `kf 0–3` and then **BOTH `L1` (`95/96` strict still), `L2` (`96/96` `bodyLow`, `68/96` strict still, `avgAJ=0.2`), AND the Ball (`96/96` `spd4=0.0`) remain completely frozen for `3.20 full seconds`** while `bf1_L`/`bf2_L` butterflies and `fate_veil` float around and the camera pulls out (`Dist 15.1→48.3`, `kf 0–30`) and then crawls/stops (`eSpd4 0.3→0.0`, `totDead=7` frames) for the final **`2.10 seconds`**!

**Momentum, Weight & "Without VFX/Shake" Test:**
- **A `3.5 s` cool-minimalist concept drowned by `3.20 s` of motionless statue:** The creative hook (dribbler trips in Cut 1, ball rolls straight under a calm defender's sole in Cut 2 with a real `1.28×` foot-trap squash) actually works conceptually! Without VFX, however, the viewer then stares at **two 100%-frozen characters and a stationary ball for `3.20 seconds`** (`47%` of the entire runtime) on a `0.0°`-roll, zero-shake camera.

**Direct Vanilla Comparison (`Mad Express` / `The Mist` / `Barbaric Shield`, Part 2.1 & 3.2):**
- Vanilla "cool/calm" Blocks (`Part 2.1`, `~4.2–4.8 s`) contrast the attacker's chaotic spill with a crisp defender pose, **keep subtle wind/hair/cape motion (`15–30°`), use a real angle cut (`≥40°`) + `10°–15°` Dutch tilt for the reveal hero shot, and hold the triumphant reveal for `~0.9–1.2 s` — NEVER `3.20 s` of dead-still `0.0` statues!**

**Dead-Space & Defect Audit (`109880` Waga Ashimoto e):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–1 (`0.00–2.47 s`) | `2.47 s` | `L1` dribbles/falls well, but Cut 0 (`1.17 s`) is slightly long and `L2` is `74/74` strict still | `L2` shows zero anticipatory poise | Compact `0.75 s` run-in + subtle defender poise (`Part 3.2`) | Trim Cut 0 to `0.75 s` (`-0.42 s`) and give `L2` subtle ready breathing/hair (`10°`) |
| Cut 2 `kf 0–8, 27–35` (`2.47–3.63 s`) | `0.57 s` | `L2` waits frozen `kf 1–8`, taps ball (`0.47 s`, `0°` hair, `w/c=3/3`), freezes `kf 27–35` | Rigid upper body during sole-trap + dead edges | Expressive weight shift (`w/c 12°`, arm balance `25°`) + tight cut | Add hip-shift/arm-balance/hair to `L2`'s sole-trap; trim `kf 27–35` (`-0.30 s`) |
| Cut 3 `kf 0–96` (`3.63–6.83 s`) | **`3.20 s`** | **`CONT-SPLIT 0.1°`, `L1` `25 u` teleport, BOTH `L1` (`95/96`) & `L2` (`96/96`) & Ball (`96/96`) FROZEN, `Roll=0°`, `eSpd4→0.0` (`TotalDead`), `TP` unplayed** | Catastrophic `3.20 s` statue screensaver (nearly half the move!) | Real `≥45°` hero reveal cut (`1.0–1.2 s` max) with `12°` roll, subtle hair/pose flourish, live `eSpd4 ≥ 4.0` (`Part 3.6`) | **Replace `3.20 s` Cut 3 with a crisp `1.15 s` real-cut hero reveal (`-2.05 s`)**: `≥50°` angle jump, `12°` roll, `L2` subtle smirk/head-turn + `20°` hair wind, fix `TP` speedlines, eliminate `L1` `25 u` jump |

**Scorecard (`109880` Waga Ashimoto e):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Lively Cut 0–1 dribble & faceplant transfer into ball roll, then dies completely across `3.20 s` of Cut 3 |
| Physical weight and body mechanics | **4/10** | Great `L1` dribble/trip (`ActJ=19.29`, `Hair 154°`), severely dragged down by `L2` moving only `7%` of the move with `0°` hair |
| Kick power | **5/10** | Neat `[1.09,0.85,1.09]` (`1.28×`) sole-trap ball squash & `269°` spin in Cuts 0–1; minimal kinetic punch on trap (`lookat 2.0`) |
| Anticipation | **5/10** | Ball rolling slowly toward `L2`'s boot builds cool tension in Cut 2, undercut by `L2` freezing dead for `2.47 s` beforehand |
| Timing and pacing | **2/10** | `6.84 s` (`+54%`), with **`3.20 s` (`47%`!) locked into one motionless `CONT-SPLIT` ending shot** |
| Elimination of dead space | **1/10** | **`StrictStill=63.4%`, `TotalDead=3.4%` (`L1`) + `93%` inactive `L2` (`96/96` low in Cut 3)** — worst Block dead space |
| Animation continuity | **4/10** | Smooth Cuts 0–1→2 narrative flow, broken by Cut 3 `0.1°` `CONT-SPLIT` and `L1`'s `25 u` teleport (`Z -3→-28`) |
| Impact and follow-through | **4/10** | Clean Cut 1 fall (`eye 4.2`) and Cut 2 sole-trap squash (`1.28×`), drowned by `3.20 s` of dead silence afterward |
| Camera choreography | **3/10** | Good `104°`/`161°` Cuts 1–2, ruined by **`MaxRoll=3.5°` (`0°` in Cut 3)**, **`LookatShk=False`**, `CONT-SPLIT` Cut 3, and `eSpd4→0.0` stall |
| Visual-effects synchronisation | **5/10** | `fate_flash` hits Cut 2 `kf 22` cleanly and butterfly veil fits the theme, but **speedlines broken (`played=False`)** and VFX pads `3.2 s` of dead air |
| Adherence to vanilla animation principles | **3/10** | Strong Cut 0–1 body work and real `1.28×` squash, fatally undermined by `3.20 s` double-statue ending, `3.5°` roll, and unplayed speedlines |

**Prioritized Correction Plan (`109880` Waga Ashimoto e):**
1. **Slash Cut 3 from `3.20 s` to `1.15 s` & Make It a Real Hero Cut (`6.84 s → ~4.07 s`!):** Convert Cut 3 from a `0.1°` `CONT-SPLIT` into a `≥50°` low-angle `12°`-roll hero reveal lasting `1.15 s` (`-2.05 s`), keep the camera sweeping (`eSpd4 ≥ 4.0`) to the end, fix `L1`'s `25 u` teleport, and trim `0.42 s` from Cut 0 and `0.30 s` from Cut 2.
2. **Give `L2` Subtle Life & Secondary Hair Motion:** Animate `L2` with a calm weight-shift (`w/c 12°`, arm balance `25°`) during the Cut 2 sole-trap, a cool chin-lift/shoulder-settle + `20°` wind-blown hair during the Cut 3 reveal, and fix the `TP` speedlines trigger (`played=True`).

---

#### 27. Cross Slide (`クロススライド` | `act=109700`, `cmd=495`, `cross_slide.py`, 2P Wood Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`5.30 s`** (`+19%` vs `4.45 s` — tightest multi-player Block in the custom roster!) | **Timelines / Real Cuts:** **`6 / 6`** (`5.5°`, `17.4°`, `15.8°`, **`110.1°`**, **`112.9°`**) | **CTB Speed:** Uniform `0.5` | **SE:** **ONLY `3` CALLS TOTAL (SEVERE AUDIO DEFICIT — ZERO SE ON THE ACTUAL SLIDE COLLISION?!)**
- **Camera:** **`Move=100.0%`**, **`MaxRoll=14.0°` (EXACT MATCH to vanilla Block `14.5°`!)**, `RealDistRatio=1.63×`, **`LookatShk=False`, `EyeShk=False` (ZERO CAMERA SHAKE ON A HIGH-SPEED 2P SCISSOR-SLIDE COLLISION!!)**, **`Speedlines=True (played=True)`** (`Cut 4 TP kf 14`), `MoveStage=True`
- **Ball:** **`Aspect=1.0×` (ZERO squash on twin-cleat pinch!)**, `PeakSpd4=8.9 u/4sf`, `PeakSpin4=241.3°/4sf`
- **Body (`L1` attacker, `L2` & `L3` blockers):** **BEST FULL-BODY CONTINUITY IN THE ENTIRE BLOCK ROSTER!**
  - `L1`: **`ActJ=14.97/22`, `StrictStill=0.0%`, `BodyLow=0.0%`, `TotalDead=0.0%`, `LowWindows=0`!**
  - `L2` & `L3` (`df_s0`/`df_s1`): **`0/28` low Cut 0 (`avgAJ=17.5–17.6`), `0/39` low Cut 1 (`avgAJ=18.5`), `0/27` low Cut 2 dive (`avgAJ=15.5–16.0`, `Hair 156°`), `0/8` low Cut 3 slide (`avgAJ=15.4–15.9`), `0/19` low Cut 4 PINPOINT CONTACT (`L2 bD=0.3 u`, `L3 bD=1.9 u` at `kf 7`!)** — only stiffening their held slide pose during Cut 5 glide-out (`L2 avgAJ=0.8`, `L3 avgAJ=0.0`, while translating rapidly `ft=8.0→3.0`).

**Phase-by-Phase Breakdown:**
1. **Converging Dual-Sprint Pursuit — Cuts 0–1 (`0.00–2.23 s`, `28 + 39 kf`, Real Cut `5.5°`, `MoveStage=True`):**
   - *Characters & Ball:* **Pure vanilla football athleticism!** `L1` dribbles smoothly (`ActJ=16.86`, `Ball 4.5`, `spin 128°`) while **`L2` and `L3` sprint hard in tandem (`avgAJ=17.6–18.5`, `w/c=29/51`, `thg=89°`, `kn=65°`, `arm=97°`, `hr=48°`, `ft=11.9`)**, closing from `Z=-275` to `-133`!
   - *Pacing/Camera Critique:* `2.23 s` of straight sprinting is slightly long (`~0.55 s` trimmable), Cut 1 has a timid **`5.5°`** camera angle jump (`Roll=0.0°`), and the entire `2.23 s` opener lacks rhythmic footstep SE.
2. **Synchronized Leap-Into-Slide & High-Speed Turf Skid — Cuts 2–3 (`2.23–3.40 s`, `27 + 8 kf`, Real Cuts `17.4°`, `15.8°`):**
   - *Characters:* **Superb physical mechanics!** In Cut 2 (`0.90 s`), `L2` and `L3` launch airborne (`Y 11.7→15.1`, `w/c=34/47`, `kn=71°`, **`Hair 156°`**) and dive cleanly into low sliding tackles (`Y→2.4`, `ft=14.2→10.0`) with `e10_1` & `dust1` (`7/18`) under **`Roll=-14.0°`**. Cut 3 (`0.27 s`, `8 kf`) is a lightning-quick `Roll=10.0°` slide-convergence flash (`ft=10.0`, `dust2` `14/18`) closing `bD` from `65 u` down to `27 u`!
   - *Camera Critique:* Cuts 2 & 3 angle jumps (`17.4°`, `15.8°`) are somewhat modest, though the `Roll` reversal (`-14.0° → +10.0°`) adds real visual snap.
3. **Overhead Scissor-Slide Pinch & Aerial Launch — Cut 4 (`3.40–4.03 s`, `19 kf`, Real Cut `110.1°`, `3.74×`, `TP kf 14` speedlines):**
   - *Pinpoint Impact (`kf 7`, `t=3.63 s`):* Camera snaps **`110.1°`** into a dramatic high-angle overhead crane (`Pitch -73.4°→-57.9°`, `Dist 101.5→169.7`, `eSpd4 15.8`, `cut14` `18/18` `s=126.79`, speedlines played!). **`L2` (`bD=0.3 u`) and `L3` (`bD=1.9 u`) converge simultaneously on `L1` and the Ball at `kf 7`!** `L1` rockets into a high spinning flip (`Y 11.0→25.8`, `Waist 74°`, `Chest 58°`, `Arms 224°`, `Hair 142°`) while the Ball accelerates instantly (`4.0→8.9 u/4sf`, `spin 241°`)!
   - *MISSING IMPACT JUICE (THE CRITICAL GAP):* Despite `0.3 u` pinpoint contact and a `110°` overhead cut, **there is ZERO `eye` shake (`EyeShk=False`), only one tiny `lookat` jolt (`kf 8`) flagged below threshold (`LookatShk=False`), ZERO ball squash (`[1,1,1]`), and almost ZERO SE (`3` total calls across the entire `5.30 s` move!)**. Adding `eye`+`lookat` impact shake, `1.55×` ball pinch-squash, and crisp slide/collision SE would immediately elevate this moment to vanilla A-tier!
4. **Aerial Spin & Dual Glide-Out — Cut 5 (`4.03–5.30 s`, `38 kf`, Real Cut `112.9°`, `0.40×`):**
   - *Follow-Through:* Camera snaps **`112.9°`** back down to field level (`Dist 67.1→39.6`, `Roll -10.0°→+3.6°`) as `L1` completes a full aerial tumble (`Y 26.6→31.5→16.0`, `Waist 53°/4sf`, `ActJ=9.84`) and the Ball flies ahead (`Z 36.5→103.6`, `spin 191°→78°`). `L2` and `L3` slide smoothly across the turf (`ft=8.0→3.0`), though their joint poses lock rigid (`L2 avgAJ=0.8`, `L3 avgAJ=0.0`) rather than popping up into a recovery knee-plant.

**Momentum, Weight & "Without VFX/Shake" Test:**
- **THE #1 BODY-MECHANICS EXEMPLAR IN THE BLOCK ROSTER!** Strip away ALL VFX, speedlines, and camera cuts, and `Cross Slide` **still reads as a blistering, weighty, physically convincing 2P scissor-slide tackle** (`0.0%` dead space on `L1`, `0%` low on `L2`/`L3` through contact, `0.3 u`/`1.9 u` exact contact geometry, `14.0°` Dutch roll, `100%` camera movement). Its *only* real gap versus vanilla IE3 is **missing impact juice**: zero camera shake, zero ball squash, and a barren `3`-SE soundscape!

**Direct Vanilla Comparison (`Dual Pass` / `Killer Slide` / `Twin Boost` tackle arcs, Part 2.1 & 3.6):**
- Vanilla `Killer Slide` / 2P tackle moves (`Part 2.1`, `~4.4–4.8 s`) share this exact sprint→dive→scissor-contact→flip skeleton, **but layer `12–18` SE calls (cleats, turf skid, impact boom, whoosh), punchy `lookat`+`eye` camera shake on contact, a `1.45×` ball pinch-squash, and trim the sprint lead-in to `~1.5 s`** so total duration sits right at `~4.6 s`.

**Dead-Space & Defect Audit (`109700` Cross Slide):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–1 (`0.00–2.23 s`) | `2.23 s` | Continuous sprint (zero dead space!), but `2.23 s` run-up + timid `5.5°` Cut 1 (`Roll=0°`) | Slightly prolonged approach before dive; weak Cut 1 angle change | `~1.50 s` approach with `≥35°` angle cut + `10°` roll (`Part 3.6`) | Trim `~0.55 s` across Cuts 0–1, widen Cut 1 angle jump to `≥35°` with `10°` roll |
| Cut 4 `kf 7–9` (`3.63–3.70 s`) | `3 kf` | Pinpoint `0.3 u`/`1.9 u` contact, **but ZERO shake, ZERO ball squash, missing collision SE** | Visually convincing contact feels strangely muted/silent | Dual `lookat`+`eye` shake (`amp 6–10`) + `1.5×` ball squash + impact boom SE (`Part 3.6`) | Bake dual shake (`kf 7–11`), add `[1.25,1.25,0.65]` ball squash (`kf 7–9`), add full `12–16` SE track |
| Cut 5 `kf 15–38` (`4.53–5.30 s`) | `0.77 s` | `L2`/`L3` glide rapidly (`ft=6→3`) in frozen slide poses (`avgAJ=0.8 / 0.0`) | Defenders look slightly stiff sliding out after contact | Knee-tuck / pop-up recovery into upright follow-through (`Part 3.4`) | Add `L2`/`L3` chest/arm/leg recovery brace (`kf 18–35`) and trim final `6 kf` (`-0.20 s`) |

**Scorecard (`109700` Cross Slide):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **9/10** | Textbook continuous sprint→dive→`0.3 u`/`1.9 u` scissor-pinch→aerial launch with zero momentum breaks |
| Physical weight and body mechanics | **8/10** | `0%` dead space across all 3 players through contact, real `156°` dive hair & `224°` flip; slight stiffness on Cut 5 `L2`/`L3` glide |
| Kick power | **7/10** | Pinpoint `0.3 u`/`1.9 u` contact launches `L1` (`Y→31.5`) & ball (`241°` spin), docked for `1.0×` ball (no squash) & zero shake |
| Anticipation | **8/10** | Escalating sprint → synchronized Cut 2 dive → ultra-crisp `0.27 s` Cut 3 convergence flash builds real tension |
| Timing and pacing | **8/10** | Compact `5.30 s` (`+19%`), crisp `0.27 s` Cut 3 & `0.63 s` Cut 4 climax rhythm; Cuts 0–1 could be `0.55 s` tighter |
| Elimination of dead space | **9/10** | **`StrictStill=0.0%`, `BodyLow=0.0%`, `TotalDead=0.0%`, `Move=100.0%`** — cleanest dead-space sheet in Blocks! |
| Animation continuity | **9/10** | Seamless `6/6` real cuts with zero teleports, zero Euler snaps, and consistent `L1`/`L2`/`L3` physical trajectories |
| Impact and follow-through | **6/10** | Great aerial flip & `110°`/`113°` cuts, held back heavily by **ZERO camera shake, ZERO ball squash, and missing impact SE** |
| Camera choreography | **6/10** | **`Move=100%`, `MaxRoll=14.0°`**, awesome `110°`/`113°` climax cuts; docked for **ZERO shake** and timid `5.5°`/`15.8°` early cuts |
| Visual-effects synchronisation | **6/10** | Speedlines played (`Cut 4`), `move_stage`, `dust1/2`, `cut14` (`18/18`) sync cleanly, **but ONLY `3` SE calls total!** |
| Adherence to vanilla animation principles | **7/10** | **Best Block in the custom roster** — already vanilla-grade in body mechanics, continuity, and roll; needs shake, squash, and SE |

**Prioritized Correction Plan (`109700` Cross Slide):**
1. **Add Missing Impact Juice (Highest ROI Fix in the Entire Audit!):** Bake crisp `lookat`+`eye` camera shake (`amp 6.0–9.0`) onto Cut 4 `kf 7–11`, add a `[1.25, 1.25, 0.65]` (`1.9×`) ball pinch-squash at Cut 4 `kf 7–9`, and author a full `14`-call SE track (footsteps Cuts 0–1, dive whooshes Cut 2, turf skids Cut 3, scissor-clash boom Cut 4 `kf 7`, air spin Cut 5).
2. **Tighten Early Cuts & Add Slide-Exit Recovery (`5.30 s → ~4.55 s`):** Trim `~0.55 s` off Cuts 0–1, widen Cut 1's angle jump from `5.5°` to `≥35°` with `10°` roll, and animate `L2`/`L3` tucking into a recovery brace across Cut 5 `kf 18–35`.

---

#### 28. The Garrison (`ザ・ギャリソン` | `act=109930`, `cmd=473`, `the_garrison.py`, 3P Earth Block)

**Quantitative Profile vs Vanilla Block (`4.45 s`, `4.0` cuts, `14.5°` roll):**
- **Duration:** **`8.84 s`** (`+99%`, `1.99×` vanilla Block median!) | **Timelines / Real Cuts:** `7 / 7` (`55.6°`, `28.4°`, timid **`5.0°`** Cut 3 & **`6.1°`** Cut 4, `24.2°`, `36.9°`) | **CTB Speed:** Uniform `0.5` | **SE:** `12` calls
- **Camera:** `Move=99.2%`, **`MaxRoll=5.5°` (`0.0°` across Cuts 2, 3, 4, 6 = `6.07 s`!)**, `LookatShk=True`, `EyeShk=True` (strong earthquake rumbles in Cuts 3–5!), **`Speedlines=True (played=False)` (BUG: Cut 3 `TP kf 34` never rendered!)**, `MoveStage=False`
- **Ball:** **`Aspect=1.0×` (ZERO squash on fortress impact!)**, `PeakSpd4=6.5 u/4sf`, `PeakSpin4=28.0°/4sf`
- **Body (`L1` victim, `L2`/`L3`/`L4` defenders):**
  - `L1`: **`ActJ=5.52/22`, `Hair=0.0%` (`0.0°` hair across the ENTIRE move!)**, hidden Cuts 0–4 (`4.67 s`), runs into fortress & crashes in Cut 5 (`kf 0–34`, `Kn 176.4°`, `Arms 271°`, **`0°` hair!**), lies frozen Cut 5 `kf 36–50` + ALL **`2.50 s`** of Cut 6 (`100%` strict still).
  - `L2`/`L3`/`L4` (3 defenders): **100% `bodyLow` across Cuts 0–2 (`1.63 s` of `1-kf` statue close-ups at `speed=0.025–0.039`!)**, strong synced stomp by `L3`/`L4` in Cut 3 (`w/c=32/21, thg=113°, kn=161°`), **REDUNDANT DOUBLE-ASCENT BUG in Cuts 4 & 5 (all 3 defenders ride the fortress from `Y=12→136` TWICE IN A ROW!)**, then **`18–19/25` `bodyLow` across a massive `2.50 s` Cut 6 crane-out (`speed=0.167`)**!

**Phase-by-Phase Breakdown:**
1. **Triple Static Portrait Cuts — Cuts 0–2 (`0.00–1.63 s`, `20 + 13 + 16 kf`, Real Cuts `55.6°`, `28.4°`):**
   - *Flaw:* Three consecutive hero close-ups introducing `L3`, `L4`, and `L2`—**yet EVERY defender is `100%` `bodyLow` (`1-kf` frozen poses played at `speed=0.025–0.039`, `0/0/0/0/0` except `2–4°` tiny hair tick)** while `L1`/Ball sit offstage (`Y=-137.5/-148.0`) and camera crawls (`eSpd4 0.2–1.5`, `Roll=5.5°→0.0°`). Even a 3-player roll-call needs alive stances (arms crossing, fists clenching, wind-blown hair, sharp `0.35 s` cuts)!
2. **Synchronized Wing-Defender Stomp — Cut 3 (`1.63–2.80 s`, `35 kf`, Real Cut `5.0°`, `5.54×`, `Roll=0.0°`, `TP kf 34` unplayed):**
   - *Highlight & Flaws:* **`L3` and `L4` execute an awesome synchronized heavy Earth stomp (`kf 17–18`: `w/c=32/21, thg=113°, kn=161°, arm=97°, ft=8.1, Y 12.7→8.8`)** with `crack_l`/`stomp_ring_l` and `lookat`+`eye` shake (`9.5`). However, `L2` stands idle `kf 1–17` (`20/35` low) before crouching slightly (`Y→9.2`), the cut enters with a timid **`5.0°`** jump at `Roll=0.0°`, and **speedlines fail to play (`played=False`)**.
3. **Redundant Double Fortress Ascent — Cuts 4 & 5 (`2.80–6.33 s`, `56 + 50 kf = 3.53 s`, Real Cuts `6.1°`, `24.2°`):**
   - *Cut 4 (`1.87 s`, `Roll=0.0°`):* `L1` & Ball remain hidden; `curtain_wall` (`7/7`), `crack_c` (`s=96.0`), and `quake_ring_1` (`s=174.85`) erupt under heavy `lookat(10)`+`eye(11)` shake (`19.0`) as **`L2`/`L3`/`L4` ascend on top of the wall from `Y=11.9` to `Y=136.0`** (`28 kf @ 0.25`, `L3`/`L4` arms `0°` locked, `eSpd4` dying to `0.2` at `kf 48–56`).
   - *Cut 5 (`1.67 s`, `Roll=2.6°` — **DOUBLE-ASCENT CONTINUITY BUG!**):* When `L1` and Ball finally appear (`Z=78.8→44.3`) and slam into the wall at `kf 12–13` (`Arms 271°`, `KnR 176.4°`, **`0°` hair!**, `lookat(15)`+`eye(15)` shake `15.1`, bouncing back to `Y=3.4` by `kf 34`), **`L2`, `L3`, and `L4` RESET BACK TO GROUND LEVEL (`Y=11.8–16.0`) AT `kf 0` AND RIDE THE FORTRESS ALL THE WAY UP TO `Y=136.1` A SECOND TIME (`kf 0–15`)!** Then from `kf 36–50` (`0.50 s`), `L1` freezes on the turf (`0/0/0/0/0`) while the rigid `[1,1,1]` ball rolls down to `0.2 u/4sf`.
4. **Bloated `2.50 s` Frozen-Fortress Crane-Out — Cut 6 (`6.33–8.83 s`, `75 kf`, Real Cut `36.9°`, `1.86×`, `Roll=0.0°`):**
   - *Dead-Space Finale:* An enormous **`2.50 s` (`75 kf`)** zero-roll, zero-shake slow pull-back (`Dist 218.6→259.1`, **`eSpd4=0.3` for the entire final `1.50 s` `kf 30–75`!**) staring at **`L1` (`100%` strict still) + Ball (`0.0`) below and `L2`/`L3`/`L4` (`18–19/25` `bodyLow`, `0/0/0/0/0` `kf 15–25`) frozen at `Y=130–134` above**!

**Momentum, Weight & "Without VFX/Shake" Test:**
- **Epic 3P Earth-fortress vision sabotaged by `8.84 s` bloat, duplicate ascent, and statue portraits:** `L3`/`L4`'s Cut 3 stomp (`kn 161°`) and Cut 4–5's earthquake shakes (`19.0 / 15.1`) carry genuine Earth-element heft. Without the giant fortress (`10993001`), however, the viewer sees `1.63 s` of 3 frozen statues, the defenders inexplicably teleporting back down to `Y=12` to repeat their `Y→136` ride a second time, a `0°`-hair victim hitting an invisible barrier, and `2.50 s` of four frozen mannequins on a `0.0°`-roll camera!

**Direct Vanilla Comparison (`Iron Wall` / `The Mountain` / `Triple Defense`, Part 2.1 & 3.1):**
- Vanilla 3P Earth Blocks (`Part 2.1`, `~4.8–5.6 s`) run 3-player roll-calls in rapid `0.30–0.40 s` energized pose-snaps (total `~1.0 s`, never `1.63 s` of `1-kf` statues), rise the fortress **once** (simultaneously with the attacker's approach/collision!), tilt `12°–16°`, render active speedlines, and end within `~0.65 s` of the reveal.

**Dead-Space & Defect Audit (`109930` The Garrison):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cuts 0–2 (`0.00–1.63 s`) | **`1.63 s`** | **All 3 defenders `100%` `bodyLow` (`1-kf` clips @ `spd 0.025–0.039`), cam `eSpd4 0.2–1.5`** | 3 frozen portraits with zero athletic buildup | Rapid `0.33 s` active brace cuts (`~1.0 s` total, `ActJ ≥ 10`, `Part 3.2`) | Animate arm-cross/fist-clench/hair wind on `L2`/`L3`/`L4` and trim Cuts 0–2 to `0.33 s` each (`-0.63 s`) |
| Cut 4 (`2.80–4.67 s`) | **`1.87 s`** | Defenders rise `Y=12→136` (`eSpd4→0.2` tail) — **then RESET to `Y=12` and repeat it in Cut 5!** | Duplicated narrative beat wastes `1.87 s` and breaks continuity | Single unified fortress rise colliding with `L1` (`Part 3.1`) | **Delete the duplicate ascent in Cut 5** (keep `L2`/`L3`/`L4` bracing atop `Y=134` during `L1`'s collision) AND trim Cut 4 to `1.10 s` (`-0.77 s`) |
| Cut 5 `kf 36–50` (`5.87–6.33 s`) | `0.47 s` | `L1` frozen (`0/0/0`, `0°` hair all move!); Ball crawls to `0.2`; `Roll=2.6°` | Dead tail after crash + missing hair physics | Cut `6 kf` after bounce (`Part 2.1`) + active `L1` hair | Cut Cut 5 at `kf 38` (`-0.40 s`), add `L1` hair physics (`150°` on crash) & `1.45×` ball squash |
| Cut 6 `kf 0–75` (`6.33–8.83 s`) | **`2.50 s`** | **`L1` & Ball `100%` frozen, `L2`/`L3`/`L4` `18–19/25` low, `Roll=0°`, `eSpd4=0.3` for `1.50 s`!** | Monumental `2.50 s` static diorama (`28%` of move!) | Crisp `0.75 s` sweeping `12°`-roll hero pull-out (`Part 3.6`) | Trim Cut 6 from `2.50 s` to `0.80 s` (`-1.70 s`) with `12°` roll and brisk `eSpd4 ≥ 6.0` |

**Scorecard (`109930` The Garrison):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **4/10** | Great `L3`/`L4` Cut 3 stomp (`kn 161°`) broken by `1.63 s` frozen intro, duplicate Cut 4→5 wall rise, and `2.50 s` frozen finale |
| Physical weight and body mechanics | **5/10** | Weighty `L3`/`L4` Cut 3 stomp & Cut 5 `L1` crash (`kn 176°`); docked for `1-kf` Cut 0–2 statues, `0°` `L1` hair, and `0°` `L3`/`L4` arms in Cut 4 |
| Kick power | **5/10** | Heavy `15`-hit Cut 5 wall-collision shake (`15.1`), undermined by rigid `[1,1,1]` ball (`0` squash) and slow `6.5 u/4sf` bounce |
| Anticipation | **4/10** | 3 frozen portraits (`1.63 s`) stall opening momentum before Cut 3's stomp kicks in |
| Timing and pacing | **2/10** | **`8.84 s` (`1.99×` vanilla Block)** bloated by redundant double-ascent and `2.50 s` static Cut 6 |
| Elimination of dead space | **2/10** | `1.63 s` frozen Cuts 0–2 + `2.50 s` frozen Cut 6 + `0.50 s` Cut 5 tail (`>4.6 s` dead/low!) |
| Animation continuity | **3/10** | **Blatant Cut 4→5 continuity break** where all 3 defenders teleport from `Y=136` back to `Y=12` to repeat the wall ascent |
| Impact and follow-through | **4/10** | Strong Cut 3–5 earthquake rumbles (`9.5 / 19.0 / 15.1`) completely deflated by `2.50 s` of frozen Cut 6 waiting |
| Camera choreography | **4/10** | Great Cuts 3–5 dual-channel rumble shake, ruined by **`MaxRoll=5.5°` (`0°` for `6.07 s`!)**, timid `5.0°`/`6.1°` jumps, and `1.50 s` `eSpd4=0.3` crawl |
| Visual-effects synchronisation | **6/10** | `crack_l`/`curtain_wall`/`quake_ring` sync tightly with shake, docked for **broken `Speedlines (played=False)`** |
| Adherence to vanilla animation principles | **3/10** | Good Earth-stomp core, fails vanilla standards on duration (`8.84 s`), continuity (double rise), roll (`5.5°`), `0°` `L1` hair, and dead space |

**Prioritized Correction Plan (`109930` The Garrison):**
1. **Fix the Double-Ascent Bug & Trim `~3.50 s` (`8.84 s → ~5.34 s`):** Keep `L2`/`L3`/`L4` atop the risen fortress (`Y=134`) in Cut 5 instead of resetting them to `Y=12` (or merge Cut 4's rise directly into Cut 5 so the wall rises *as* `L1` collides!), compress Cuts 0–2 to `0.33 s` energized pose-snaps (`-0.63 s`), trim Cut 4 (`-0.77 s`), Cut 5 (`-0.40 s`), and slash Cut 6 from `2.50 s` to `0.80 s` (`-1.70 s`).
2. **Restore Roll, Speedlines, `L1` Hair, and Ball Squash:** Raise camera roll from `5.5°` to `12°–16°` across Cuts 3–6, widen Cuts 3–4 angle jumps to `≥35°`, fix Cut 3 `TP` speedlines (`played=True`), restore `L1` hair physics in Cut 5 (`150°` on crash), and add a `1.45×` ball squash on Cut 5 `kf 12–14` wall impact.

---
### 3E. Catch Hissatsu (#29–#31, 3 Moves)

> **Vanilla Catch Benchmark (`vanilla_ie3_animation_analysis.md`, Part 2.1, Part 3.1, Part 3.5, Part 3.6 — `n = 50`):** Median Save duration **`4.80 s`** (Goal `~5.0 s`), **`5.0`** real camera cuts, **`98%+`** camera movement, **`19°–22°`** max Dutch roll, strong dual-channel `lookat` + `eye` catch/breakthrough shake, active speedlines, ball squash on contact (`~1.4–2.0×`) plus elongation on Goal breakthrough, and clean branching where the ball never teleports backward between setup and catch.

---

#### 29. Gehenna the Hand (`ゲヘンナ・ザ・ハンド` | `act=109720`, `cmd=493`, `gehenna.py`, 1P Fire Catch)

**Forensic Metrics Summary:**
- **Duration & Structure:** **`8.18 s` (Save `if_54`) / `7.55 s` (Goal `else_56`)** (**`+70%` / `+57%` over `4.80 s` vanilla Catch median!**) | Timelines=`9` (`0–6` shared + `7–8` Save + `9` Goal) | **RealCuts=`4`** (**`5` `CONT-SPLIT` cuts**: Cuts 2, 4, 6, 7, 8 have `0.0°–1.5°` angle jump!) | Speeds=`[0.5]` | **SE=`35` calls** (strongest audio layering among the 3 Catches).
- **Camera & VFX:** **`Move=90.2%`** (**Cut 1 `81.2%` frozen `kf 1–3`; Cut 2 `38.2%` frozen `kf 1–6` & `kf 20–34`; Goal Cut 9 `83.3%` frozen `kf 0–8`!**), `MaxRoll=12.7°` (`0.0°` across Cuts 0, 1, 2, 7, 8 — `4.33 s` of zero-roll footage), `RealAngJump=22.9°`, `LookatShk=True`, `EyeShk=True`, `Speedlines=True (played=True)` (Cut 1 `TP kf 8`), `MoveStage=False`.
- **Ball:** **`Aspect=1.0×` (ZERO ball squash across BOTH Save AND Goal branches!)**, `PeakSpd4=16.3 u/4sf` (Cut 3 incoming shot), `PeakSpin4=85.2°/4sf` (Save) / `103.4°/4sf` (Goal).
- **Body (`L1` GK):** `ActJ=9.99/22` (Legs `24.8%`, Arms `38.0%`, Hair `21.5%`, Core `15.7%`), `ThgDeg=79.4°`, `KnDeg=100.1°`, `HairDeg=135.8°`, `FtSpd=400.0` (**Cut 8 `kf 18` sudden underground hide teleport `Y 9.3→-190.7`!**), `StrictStill=6.5%`, **`BodyLow=37.4%` (`LowWindows=5`)**, `TotalDead=0.0%`.

**Phase-by-Phase Breakdown (Shared Setup + Save & Goal Branches):**
1. **Initial Brace & Hell-Hand Summon — Cuts 0–1 (`0.00–0.97 s`, `13 + 16 kf`, Real Cut `22.9°`, `Roll=0.0°`, `TP kf 8`):**
   - *Character & VFX:* **Energetic, well-grounded opening!** Cut 0 (`0.43 s`) drops `L1` smoothly into a coiled goalkeeper stance (`ActJ=14.62`, `Waist Y 9.7→7.5`, `arm 76°`, `kn 121°`, `3` SE). Cut 1 (`0.53 s`) snaps `L1` upward with an explosive summon thrust (`kf 2` `arm=314°`, `kf 5–6` `thg=79°`, `kn=100°`, `Y 7.4→11.7`, `5` SE, speedlines at `kf 8`), spawning `_1_hand1` and `glow` (`s=102.92`) with dual-channel impact shake (`lookat 6.6` + `eye 10.1` at `kf 11–12`).
   - *Camera Defect:* Cut 1 camera locks completely static (`eSpd4=0.0`) on `kf 1–3` (`Dist 38.0`), then whips abruptly at `eSpd4=83.0` (`Dist 38→241`) with `0.0°` roll throughout Cuts 0–1.
2. **Prolonged Hand-Manifestation Pose — Cut 2 (`0.97–2.10 s`, `34 kf`, `CONT-SPLIT 0.0°`, `Roll=0.0°`):**
   - *Dead Camera & Filler Shiver:* **`Move=38.2%` — worst camera lock in the Catch roster!** Camera sits dead (`eSpd4=0.0`) for `kf 1–6` (`0.20 s`) while `L1` is `bodyLow` (`kf 1–8`, `max_body4=1.2`). `L1` performs one `0.20 s` arm/torso command swing (`kf 9–14`, `arm 107°`, `lookat 9.9` + `eye 23.7` at `kf 12`), **then stands shivering in place (`w=0, thg=1, kL/kR=0–1`, rhythmic chest/arm tremor `5–44°/4sf`) for `kf 15–34` (`0.67 s`) while the camera locks stone-dead at `Dist=131.0`, `Roll=0.0°` for `kf 20–34` (`0.50 s`)!**
3. **Shot Approach & Forward Thrust — Cuts 3–4 (`2.10–2.97 s`, `13 + 13 kf`, Real Cut `32.0°` then `CONT-SPLIT 1.5°`):**
   - *Characters, Ball & Camera:* **Best `0.87 s` sequence in the move!** Cut 3 (`0.43 s`, `Roll=-12.7°`) tracks the incoming shot (`Ball spd4=16.3→12.5`, `Z -298→-392`) as `L1` coils back (`ActJ=15.77`, `arm 88°`, `eSpd4=56.6`). Cut 4 (`0.43 s`, `Roll=3.0°`) drives `L1` into a full-body forward heave (`ActJ=17.46`, `w/c=18/24`, `arm 200°` at `kf 8`, `heart` `11/22` `s=41.46`) while the camera plunges in (`Dist 240.6→142.6`, `eSpd4=60.6`) and the Ball closes to `Z=-462.2` (`spd4=8.0`).
   - *Ball Defect:* Incoming shot has **`[1.0, 1.0, 1.0]` rigid scale** (no flight elongation) and decelerates from `16.3` to `8.0 u/4sf` *before* touching the hand, slightly softening perceived shot velocity.
4. **Clash Struggle & Drag-Into-Pit Slam — Cuts 5–6 (`2.97–5.97 s`, `37 + 53 kf = 3.00 s!`, Real Cut timid `4.4°` then `CONT-SPLIT 1.4°`):**
   - *Cut 5 (`1.23 s`, `Roll=-6.0°→0°`):* Giant hand arrests the ball at `Z=-466` (`Ball Y 18.0→12.0`, jittering `spd4=0.4–3.3`). `L1` actively strains (`ActJ=13.62`, `0%` low, `Hair 136°`, `arm 68°`, `heart` `15/22` `s=84.97`). **Critical Impact Flaws:** Angle jump into the catch clash is a timid **`4.4°`**, **`eye` shake is completely absent (`eye(0)`)** (only modest `lookat` `7.7`), and the Ball remains **`[1.0, 1.0, 1.0]` with ZERO impact squash!**
   - *Cut 6 (`1.77 s`, `Roll=6°→-8°→0°`):* `L1` drives downward (`Waist Y 8.0→5.8`, `arm 85°`, `lookat 18.9` + `eye 3.2` at `kf 23`) slamming the Ball into the ground (`Y 13.8→1.7` by `kf 22`, `pit` `14/20` `s=21.0`, `7` SE). **Dead-Space Collapse (`kf 28–53`, `0.87 s`):** Once the ball hits `Y=1.7`, `L1` straightens slightly and then **freezes `bodyLow` (`w/c=0/0, thg=0, arm 2–4`, Ball `spd4=0.0`) for `0.87 s`** while the camera pulls back (`Dist 94→133→125`) at `Roll=0.0°` watching the pit VFX!
5. **SAVE Branch (`if_54`) — Cuts 7–8 (`5.97–8.20 s`, `27 + 40 kf = 2.23 s`, BOTH `CONT-SPLIT` `0.5°`/`1.2°`, `Roll=0.0°`):**
   - *Cut 7 (`0.90 s`):* Ball vanishes underground (`Y=-198.0`). `L1` remains `bodyLow` for `kf 1–12` (`0.40 s`), then slowly straightens (`kf 13–27`, `arm 26°`, `Y 7.3→8.9`) as the `0°`-roll camera cranes down (`Pitch 12.0°→-25.6°`, `Dist 127→60`).
   - *Cut 8 (`1.33 s`):* **SEVERE DEAD-SPACE EPILOGUE + RIG HIDE TELEPORT:** `L1` is **`39/40` `bodyLow` (`9/40` strict still)** — stopping completely by `kf 8` (`0/0/0/0/0/0/0`) — and then **teleports underground (`Waist Y 9.3→-190.7`, `FtSpd=400.0`) mid-clip at `kf 18`** so the `0°`-roll, zero-shake camera can creep forward (`Dist 27.7→18.4`, `eSpd4 1.6→0.8`) staring into the closing pit (`pit` `8/20`) for `0.77 s`!
6. **GOAL Branch (`else_56`) — Cut 9 (`5.97–7.57 s`, `48 kf = 1.60 s`, Real Cut `43.1°`, `Roll=0°→12.0°→0°`):**
   - *Defects & Highlights:* Opens with **`0.27 s` dead camera lock (`eSpd4=0.0`, `kf 0–8`)** and `0.40 s` `L1` `bodyLow` (`kf 1–12`) while `blast` (`15/22`, `s=88.0`) erupts at `kf 9–10` and the Ball breaks free (`Z -468→-553`, slow `4.4–5.6 u/4sf`, **`[1,1,1]` ZERO stretch**). **At `kf 16`, a jarring `184.2`-unit mid-clip camera teleport snaps `Dist 65.3→48.2`** (instead of a clean timeline cut!). `L1`'s knockdown launch at `kf 21–24` is explosive (`Y 8.2→24.3→9.3`, `w/c=44/32`, `Arms 438°`, `lookat`/`eye` shake, `Roll 12°→0°`), though `L1`'s arms lock at `0°` from `kf 28–48` during the airborne tumble.

**Momentum, Weight & "Without VFX/Shake" Test:**
- Strip away `_1_hand1`, `heart`, `pit`, and `blast`: Cuts 0–1, 3–4, and 5–6 (`kf 0–27`) show **genuinely solid, athletic GK posing** (low crouch, explosive summon rise, coiled brace, forward thrust, and downward slam). However, **without VFX**, Cut 2 (`0.67 s` shivering on a frozen camera), Cut 6 (`0.87 s` frozen after slam), and Cuts 7–8 (`2.23 s` watching an empty pit until the GK vanishes underground) collapse into **`~3.7 s` of VFX-dependent waiting**, and the ball's rigid `[1,1,1]` scale across both branches robs the catch and Goal breakthrough of physical crunch.

**Direct Vanilla Comparison (`God Hand` / `Maou the Hand` / `Ikari no Tettsui`, Part 2.1, Part 3.1 & Part 3.5):**
- Vanilla giant-hand Catches (`Part 2.1`, `4.6–5.2 s`) complete the summon in `~1.3 s` (never `2.10 s` with a frozen Cut 2 camera), hit the ball on a bold `≥35°` cut with **`1.5–1.9×` pancake squash + simultaneous `lookat`/`eye` shake**, compress the struggle + seal into a single `~1.4 s` arc, and resolve the Save with a crisp `0.65 s` victorious stance — never `2.23 s` of zero-roll pit-staring.

**Dead-Space & Defect Audit (`109720` Gehenna the Hand):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 1 `kf 1–3` & Cut 2 `kf 1–8`, `20–34` (`0.47–2.10 s`) | **`0.97 s`** (`0.70 s` cam dead) | **Cam `eSpd4=0.0` (`Move=38.2%` in Cut 2!); `L1` low `kf 1–8` then shivers `kf 15–34`** | Locked `0°`-roll camera stalls momentum right after summon | Continuous `1.2 s` summon-to-stance arc (`98%+` cam move, `Part 3.5`) | Keep Cut 1 cam moving from `kf 1`, trim Cut 2 from `1.13 s` to `0.50 s` (`-0.63 s`) with continuous dolly + `10°` roll |
| Cut 5 (`2.97–4.20 s`) | `1.23 s` | **Timid `4.4°` cut, `eye(0)` ZERO eye shake, `[1,1,1]` ball (zero squash)** | Catch contact lacks visual snap and physical compression | `≥35°` cut, `1.6–1.9×` ball squash, dual `lookat`+`eye` shake (`Part 3.4`) | Widen Cut 5 angle jump to `≥35°`, add `1.65×` ball squash (`kf 1–4`), add `eye` shake (`12–16`), trim to `0.85 s` (`-0.38 s`) |
| Cut 6 `kf 28–53` (`5.13–5.97 s`) | **`0.87 s`** | **`L1` `bodyLow` (`w/c=0/0, arm 2–4`), Ball `0.0`, `Roll=0°`** | Character stops acting while pit VFX finishes playing | Cut straight into Save/Goal branch `6 kf` after slam (`Part 2.1`) | Trim Cut 6 at `kf 32` (`-0.70 s`), overlapping pit closure with the Save/Goal transition |
| Save Cuts 7–8 (`5.97–8.20 s`) | **`2.23 s`** (`1.70 s` low/still) | **Cut 7 `0.40 s` low; Cut 8 `39/40` low + `kf 18` `Y→-190.7` hide teleport; `Roll=0°`** | Vast `2.23 s` empty-pit epilogue inflates Save to `8.18 s` | `0.70–0.85 s` crisp GK recovery/victory pose (`Part 2.1`) | Merge Cuts 7–8 into one `0.85 s` Save cut (`-1.38 s`) with a `≥30°` angle cut, `12°` roll, and visible triumphant stance (no mid-clip hide snap) |
| Goal Cut 9 `kf 0–8`, `kf 16` (`5.97–6.50 s`) | `0.40 s` low + teleport | **Cam locked `eSpd4=0.0` `kf 0–8`; `184.2` mid-clip cam teleport at `kf 16`; `[1,1,1]` ball** | Frozen Goal opener + unsplit mid-clip camera jump + slow `4.5` breakaway | Immediate explosive breakaway cut with `1.4×` ball stretch & `≥12 u/4sf` launch (`Part 3.4`) | Start cam motion at `kf 0`, split `kf 16` into a real timeline cut, boost ball exit speed to `12 u/4sf` with `1.45×` stretch, trim `0.25 s` |

**Scorecard (`109720` Gehenna the Hand):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Strong Cuts 0–1, 3–4, and 6 (`kf 0–27`) athletic transfer broken by Cut 2's frozen hold, Cut 6's `0.87 s` stop, and `2.23 s` Save epilogue |
| Physical weight and body mechanics | **6/10** | Expressive GK crouch/thrust/slam (`arm 314°/200°`, `kn 100°`, `Hair 136°`, Goal `438°` arms); docked for `37.4%` `BodyLow` and Cut 8 `kf 18` hide snap |
| Kick power | **4/10** | **ZERO ball squash (`1.0×`) across Save & Goal**, `eye(0)` in Cut 5 clash, and slow `4.5 u/4sf` Goal breakaway blunt perceived impact force |
| Anticipation | **6/10** | Crisp Cut 0 crouch and Cut 3 coil (`ActJ=15.77`, `Roll=-12.7°`), diluted by Cut 2's `0.67 s` filler shiver |
| Timing and pacing | **3/10** | **`8.18 s` Save (`+70%` vs `4.80 s`) / `7.55 s` Goal (`+57%`)** — way too long for a 1P Catch |
| Elimination of dead space | **3/10** | `0.70 s` dead cam in Cut 2 + `0.87 s` Cut 6 freeze + `1.70 s` low/still Save Cuts 7–8 + `0.27 s` dead cam in Goal Cut 9 |
| Animation continuity | **4/10** | **`5` `CONT-SPLIT` cuts**, **`184.2`-unit mid-clip camera teleport in Goal Cut 9 `kf 16`**, and **`Y 9.3→-190.7` mid-clip hide snap in Save Cut 8 `kf 18`** |
| Impact and follow-through | **4/10** | Good Cut 6 slam (`lookat 18.9`) & Goal knockdown (`Y→24.3`), undermined by zero-squash Cut 5 clash and `2.23 s` anticlimactic Save tail |
| Camera choreography | **4/10** | `Move=90.2%` (`38.2%` Cut 2), `MaxRoll=12.7°` (`0°` for `4.33 s`), timid `4.4°` Cut 5 clash cut, `184.2` mid-clip Goal teleport |
| Visual-effects synchronisation | **7/10** | `_1_hand1`, `heart`, `pit`, `blast`, speedlines (`played=True`), and `35` SE calls sync cleanly; docked for VFX carrying dead-body intervals |
| Adherence to vanilla animation principles | **4/10** | Strong audio (`35` SE) and good GK posing, but fails vanilla Catch duration (`8.18 s`), ball squash (`1.0×`), camera continuity, and dead-space standards |

**Prioritized Correction Plan (`109720` Gehenna the Hand):**
1. **Cut `~3.09 s` from Save (`8.18 s → ~5.09 s`) & `~1.96 s` from Goal (`7.55 s → ~5.59 s`):** Trim Cut 2 (`-0.63 s`), Cut 5 (`-0.38 s`), Cut 6 tail (`-0.70 s`), and collapse Save Cuts 7–8 into one crisp `0.85 s` triumphant recovery cut (`-1.38 s`, removing the `kf 18` underground hide snap).
2. **Add Real Ball Squash/Stretch & Impact Camera Juice:** Add `[1.25, 1.25, 0.72]` (`1.74×`) ball compression on Cut 5 `kf 1–6` clash and `[0.85, 0.85, 1.28]` (`1.51×`) stretch on Goal Cut 9 `kf 10–14` breakaway (boosting Goal ball speed `4.5 → 12 u/4sf`); add `eye` shake (`12–16`) on Cut 5 contact.
3. **Eliminate Camera Freezes, `CONT-SPLIT`s, and the Goal Mid-Clip Teleport:** Remove `eSpd4=0.0` locks in Cuts 1, 2, and 9; widen Cut 5 angle jump from `4.4°` to `≥35°`; convert Goal Cut 9 `kf 16` (`184.2` snap) into a proper timeline cut; apply `12°–18°` roll across Cuts 1, 2, 5, and 7.

---

#### 30. Ultima Hand (`アルティマハンド` | `act=109920`, `cmd=474`, `ultima_hand.py`, 1P Wood Catch)

**Forensic Metrics Summary:**
- **Duration & Structure:** **`7.46 s` (Save `case_0`) / `5.46 s` (Goal `case_1`)** (**`+55%` / `+14%` over `4.80 s` vanilla Catch median**) | Timelines=`5` (Save) / `4` (Goal) | **RealCuts=`3`** (`14.0°`, `42.7°`, Goal `10.0°`; Save Cuts 3–4 are `CONT-SPLIT` `2.3°` & `0.0°`!) | Speeds=`[0.5]` | SE=`16` calls.
- **Camera & VFX:** `Move=99.1%` (stalls `eSpd4=0.0` only at Cut 1 `kf 30–31`), **`MaxRoll=6.0°` (Save) / `9.9°` (Goal)** (`2–3×` below vanilla Catch `19–22°`!), `LookatShk=True`, `EyeShk=True` (strong dual impact/struggle shake!), `Speedlines=True (played=True)` (Cut 1 `TP kf 17`), `MoveStage=False`.
- **Ball:** **`Aspect=1.95×` (EXCELLENT — best ball deformation among all 3 Catches: `[1.29, 1.29, 0.66]` pancake catch squash in Cut 2, sustained `[1.15, 1.15, 0.82]` squeeze in Cut 3, and `[0.84, 0.84, 1.30]` (`1.55×`) breakthrough stretch in Goal Cut 8!)**, **`PeakSpd4=146.6 u/4sf` (BUG: Ball teleports `71.0 u` BACKWARD `Z -306.0→-235.0` at Cut 0 `kf 36`!!)**, `PeakSpin4=92.2°/4sf`.
- **Body (`L1` GK):** `ActJ=7.82/22` — **heavily skewed by `Hair=65.9%` (`HairDeg=406.0°` — extreme hair-whip masking a frozen torso!)** vs Legs `13.7%`, Arms `13.2%`, Core `7.3%` | `StrictStill=17.4%`, **`BodyLow=58.5%` (`LowWindows=6`)**, `TotalDead=0.0%`.

**Phase-by-Phase Breakdown (Shared Setup + Save & Goal Branches):**
1. **Establishing Approach & Backward-Teleport Bug — Cut 0 (`0.00–1.20 s`, `36 kf`, `Roll=-6.0°→3.0°`):**
   - *Character & Camera:* `L1` stands frozen `kf 1–7` (`0.23 s`), leans lightly `kf 8–22` (`arm 40°`, `Y 10.5→8.9`), then **freezes `kf 23–35` (`0.43 s`, `0/0/0/0` `kf 30–34`)** while the camera executes a wild `Dist 22.8→12.7→87.6→10.6→46.3` (`eSpd4=69.2`) whip-zoom that over-compensates for the static body.
   - *CRITICAL BALL CONTINUITY BUG (`kf 36`):* The incoming Ball travels forward from `Z=-160.0` to `-306.0` (`spd4=10.4→5.4`) across `kf 1–34`, **and then teleports `71.0` units BACKWARD (`Z -306.0→-235.0`, `spd4=146.6`!) on the very last keyframe (`kf 36`)** just to reset its starting position for Cut 1!
2. **Giant-Hand Summon & Hair-Masked Freeze — Cut 1 (`1.20–2.23 s`, `31 kf`, Real Cut `14.0°`, `Roll=4.5°→-3.0°`, `TP kf 17`):**
   - *Strong `0.33 s` Punch (`kf 1–10`):* `L1` lunges forward (`Z -501.0→-492.0`, `w/c=25/14`, `arm 253°`, `thg 56°`, `kn 43°`) summoning `arm_link` (`30/30`, `s=26.65`) with sharp `lookat 8.0` + `eye 24.8` shake (`kf 10`), `2` SE, and speedlines (`kf 17`).
   - *Severe `0.70 s` Freeze (`kf 11–31`):* Immediately after `kf 10`, **`L1` locks 100% rigid (`0/0/0/0/0/0/0` `kf 17–31`, `21/31` `bodyLow`) while hair violently oscillates `70°–258°/4sf`** (classic hair-noise masking a dead body), Ball sits `spd4=0.0` at `Z=-235.0`, and camera decelerates to a `0.0` stop (`kf 30–31`).
3. **Shot Flight, Mid-Clip Camera Teleport, & Exemplary Catch Impact — Cut 2 (`2.23–3.53 s`, `39 kf`, Real Cut `42.7°`, `Roll=-3.0°→4.5°`):**
   - *Frozen Wait + Mid-Clip Teleport (`kf 0–24`, `0.80 s`):* `L1` remains **100% rigid (`0/0/0/0/0/0/0`, `25/39` `bodyLow = 0.83 s`!)** with `158°` hair flutter for the first two-thirds of the cut. **At `kf 13–14`, a `182.6`-unit mid-clip camera teleport snaps `Dist 88.6→76.9` and `Roll -3.0°→+4.5°`** as the Ball finally launches from `Z=-235.0` at blistering speed (`spd4=14.7→51.3`, `kf 14–24`).
   - *EXEMPLARY CATCH IMPACT (`kf 25–39`, `t=3.07 s`):* **Best physical catch-impact moment in the custom roster!** At `kf 25–27`, the Ball smashes into the giant hand (`Z=-450.8`) and **pancakes cleanly to `[1.29, 1.29, 0.66]` (`1.95×` aspect ratio!)**; `L1` absorbs genuine recoil (`Z -491.9→-495.4`, `Y 9.1→8.1`, `w/c=22/16`, `arm 77°`, `kn 24°`) synchronized with `imp_rg2` (`23/30`), heavy dual shake (`lookat 6.5` + `eye 16.8`), and a sustained high-frequency struggle (`kf 28–39`, `[1.15, 1.15, 0.82]` ball squeeze, `Hair 406°`).
4. **SAVE Branch (`case_0`) — Cuts 3–4 (`3.53–7.47 s`, `76 + 42 kf = 3.93 s!`, BOTH `CONT-SPLIT` `2.3°`/`0.0°`):**
   - *Cut 3 (`2.53 s`, `Roll=4.5°→0.0°`):* Sustains the intense vibration struggle for `1.20 s` (`kf 1–36`: `lookat(15)` + `eye(15)` shake, `[1.15,1.15,0.82]` squeeze, `stop_rg` `28/30`, `rr00` `30/30`), smoothly un-squashing the ball back to `[1,1,1]` and zeroing spin `92°→0°` (`kf 33–38`). **Then momentum dies (`kf 44–63`, `0.67 s`):** `L1` and Ball both **freeze completely (`0/0/0/0/0/0/0`, Ball `0.0`, `kf 44–60`)** before `L1` finally reels the ball gently into his hands (`kf 62–76`, `Z -455→-480.3`, `arm 23°`).
   - *Cut 4 (`1.40 s`, `Roll=0.0°`):* **MASSIVE `1.33 s` STATUE FINALE!** `L1` dips lightly at `kf 2` (`arm 20°`, `eye 2.5`), **then freezes `90%` strict still (`36/42` strict still, `41/42` `bodyLow`, `0/0/0/0/0/0/0` `kf 8–42`, Ball `0.0`) for `1.33 FULL SECONDS`** while `rec_rg1` (`16/30`) & `rr00` play on a flat `0.0°`-roll camera crawling `eSpd4 0.5→0.1`!
5. **GOAL Branch (`case_1`) — Cut 8 (`3.53–5.46 s`, `58 kf = 1.93 s`, Real Cut `10.0°`, `Roll=4.5°→-9.9°`):**
   - *DRAMATICALLY BETTER THAN SAVE (`5.46 s` total, `0/58` `bodyLow`, `ActJ=13.67`!):* `L1` struggles actively (`kf 1–20`, `0.67 s`, `sh_ring` `29/29`), **then the Ball rips through at `kf 21–22` with crisp `[0.84, 0.84, 1.30]` (`1.55×`) breakthrough stretch**, strong dual shake (`lookat 9.5` + `eye 23.4`), and a weighty airborne GK knockdown (`Y 8.6→22.2→11.1`, `arm 116°`, `kn 134°`, `Roll 4.5°→-9.9°`). Minor flaws: timid `10.0°` cut into Cut 8, `L1`'s arms lock `0°` `kf 30–58`, and the ball hits the net (`Z=-570.0`) by `kf 52` leaving `6 kf` (`0.20 s`) of minor tail.

**Momentum, Weight & "Without VFX/Shake" Test:**
- Strip away `arm_link`, `imp_rg2`, and `stop_rg`: **Cut 2 `kf 25–39` (catch recoil + `1.95×` ball squash) and Goal Cut 8 (`1.55×` stretch + full airborne throw) genuinely feel heavy and physical** — proving this move's impact core works even without VFX! Conversely, **without VFX**, `58.5%` of the Save branch is an unmoving goalkeeper whose only motion is `200°–406°` frantic hair-oscillation (Cut 1 `kf 11–31`, Cut 2 `kf 1–24`, Cut 3 `kf 44–63`, and Cut 4's `1.33 s` `90%`-still statue).

**Direct Vanilla Comparison (`God Catch` / `Ijigen the Hand` / `Mugen the Hand`, Part 2.1, Part 3.4 & Part 3.5):**
- Vanilla `God Catch` / `Ijigen the Hand` (`Part 2.1`, `4.8–5.1 s`) share Ultima Hand's exact `1.9×` catch-squash and dual-channel struggle shake — **Ultima Hand's Cut 2 impact and Goal Cut 8 actually approach vanilla impact quality!** Where vanilla stays leagues ahead is pacing and body life: vanilla keeps the GK actively bracing through shot flight (never `1.53 s` of frozen `0/0/0/0` body across Cuts 1–2), tilts `18°–22°` roll (vs `6.0°`), never teleports the ball backward or camera mid-clip, and resolves a Save in `~1.3 s` total after contact (vs Ultima Hand's `3.93 s`!).

**Dead-Space & Defect Audit (`109920` Ultima Hand):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 1–7`, `23–36` (`0.00–1.20 s`) | `0.67 s` low + **BUG** | **`L1` frozen `0.67 s`; at `kf 36`, Ball teleports `71 u` BACKWARD (`Z -306→-235`)!** | Wild camera hides static GK, then ball jumps backward breaking spatial logic | Continuous `0.75 s` approach into summon with monotonic ball Z (`Part 3.1`) | Trim Cut 0 to `0.75 s` (`-0.45 s`), keep `L1` continuously bracing, and **fix ball Z trajectory so it never teleports backward** |
| Cut 1 `kf 11–31` & Cut 2 `kf 1–24` (`1.57–3.03 s`) | **`1.53 s`** + **BUG** | **`L1` `0/0/0/0` rigid (`46 kf` low) masked by `258°` hair noise; `182.6` mid-clip cam teleport at Cut 2 `kf 13–14`** | `1.53 s` frozen torso + unsplit mid-clip camera jump before catch | Active GK brace + real cut to shot flight (`~0.80 s` total, `Part 3.5`) | Trim Cut 1 tail (`-0.50 s`), **split Cut 2 `kf 14` into a real cut**, animate GK torso/arm brace during shot approach, trim `0.30 s` |
| Save Cut 3 `kf 44–63` (`5.00–5.63 s`) | **`0.67 s`** | **After ball stops, `L1` & Ball freeze (`0/0/0/0`, Ball `0.0`) for `0.67 s`** | Complete dead halt between stopping the shot and catching the ball | Immediate pull-in `4 kf` after spin hits `0°` (`Part 3.2`) | Cut Cut 3 struggle to `0.85 s`, **delete `kf 44–60` freeze** (`-0.95 s` total from Cut 3), reel ball in immediately |
| Save Cut 4 `kf 3–42` (`6.17–7.47 s`) | **`1.33 s`** | **`36/42` strict still (`90%`), `41/42` `bodyLow`, Ball `0.0`, `Roll=0.0°`, `eSpd4→0.1`** | `1.33 s` unmoving statue finale inflates Save to `7.46 s` | `0.55–0.65 s` victorious GK hold with `12°` roll & moving follow-through (`Part 2.1`) | Trim Cut 4 from `1.40 s` to `0.60 s` (`-0.80 s`), add active fist-clench/ball-tuck follow-through, `≥30°` cut, and `12°` roll |

**Scorecard (`109920` Ultima Hand):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **5/10** | Crisp Cut 1 punch, Cut 2 catch recoil, and Goal Cut 8 launch; severely interrupted by `1.53 s` Cuts 1–2 freeze, Cut 3 dead gap, and `1.33 s` Cut 4 statue |
| Physical weight and body mechanics | **4/10** | Strong Cut 2 recoil (`w/c=22/16`) & Goal throw (`Y→22.2`); ruined in Save by **`58.5%` `BodyLow` (`17.4%` strict still) masked by `65.9%` hair-only jitter (`406°`)** |
| Kick power | **7/10** | **Best catch-impact physics in roster:** real `1.95×` pancake squash (`[1.29,1.29,0.66]`), sustained `1.41×` squeeze, Goal `1.55×` breakthrough stretch, and strong dual shake (`16.8`/`23.4`) |
| Anticipation | **5/10** | Good Cut 1 lunge (`arm 253°`) and fast `51.3 u/4sf` incoming shot, blunted by `1.53 s` of frozen GK body awaiting contact |
| Timing and pacing | **3/10** | **`7.46 s` Save (`+55%` vs `4.80 s`)** with a bloated `3.93 s` post-contact Save sequence (Goal `5.46 s` is far better paced) |
| Elimination of dead space | **2/10** | **`58.5%` `BodyLow`** (`0.67 s` Cut 0 + `0.70 s` Cut 1 + `0.83 s` Cut 2 + `0.67 s` Cut 3 + **`1.33 s` `90%`-still Cut 4**) |
| Animation continuity | **3/10** | **Severe `71 u` backward ball teleport at Cut 0 `kf 36`**, **`182.6` mid-clip camera teleport at Cut 2 `kf 13–14`**, and `2` `CONT-SPLIT` Save cuts |
| Impact and follow-through | **5/10** | Excellent Cut 2 catch impact and Goal Cut 8 throw (`0%` low), completely deflated in Save by Cut 3's dead halt and Cut 4's `1.33 s` statue |
| Camera choreography | **4/10** | Good impact/struggle dual shake (`99.1%` move), dragged down by **`MaxRoll=6.0°` Save**, `182.6` mid-clip teleport, only `3` real cuts, and flat `0°` Cut 4 crawl |
| Visual-effects synchronisation | **7/10** | `arm_link`, `imp_rg2`, `stop_rg`, `sh_ring`, and speedlines (`played=True`) sync well to contact/struggle; `16` SE calls solid |
| Adherence to vanilla animation principles | **4/10** | Nails vanilla ball squash (`1.95×`) and dual shake, but fails vanilla Catch duration (`7.46 s`), roll (`6.0°`), continuous body life, and spatial continuity |

**Prioritized Correction Plan (`109920` Ultima Hand):**
1. **Fix the Two Continuity Bugs Immediately:** Remove the `71 u` backward ball teleport at Cut 0 `kf 36` (keep Z monotonically approaching the goal) and split Cut 2 `kf 14`'s `182.6` camera teleport into a clean timeline cut.
2. **Trim `~3.00 s` from Save (`7.46 s → ~4.46 s`) & Eliminate Hair-Masked Body Freezes:** Trim Cut 0 (`-0.45 s`), Cut 1 (`-0.50 s`), Cut 2 wait (`-0.30 s`), Cut 3 struggle/freeze (`-0.95 s`), and Cut 4 statue (`-0.80 s`). Replace `0/0/0/0` frozen frames in Cuts 1–2 with active torso brace/breathing and reduce artificial `406°` hair jitter to natural `80°–160°` wind-whip.
3. **Elevate Camera Roll & Cut Angles to Vanilla Catch Spec:** Raise `MaxRoll` from `6.0°` to `16°–20°` on Cuts 1–3 and Goal Cut 8, widen Goal Cut 8's angle jump from `10.0°` to `≥35°`, and replace Save Cuts 3–4 `CONT-SPLIT`s with real `≥30°` cuts.

---

#### 31. Seven Seed Burn (`セブンシードバーン` | `act=109950`, `cmd=469`, `seven_seed_burn.py`, 1P Fire Catch)

**Forensic Metrics Summary:**
- **Duration & Structure:** **`9.08 s` (Save `case_0` — LONGEST CATCH IN ROSTER, `+89%` over `4.80 s` vanilla median!) / `7.61 s` (Goal `case_1`, `+59%`)** | Timelines=`6` (Save) / `5` (Goal) | **RealCuts=`4`** (all timid: `4.9°`, `13.2°`, `14.4°`, Goal `7.4°`; Cuts 2 & 5 are `CONT-SPLIT` `0.1°`!) | Speeds=`[0.5]` | **SE=`28` calls** (great 7-seed rhythmic cadence).
- **Camera & VFX:** `Move=96.0%` (stalls `eSpd4=0.0` Cut 0 `kf 47–50` and Cut 5 `kf 2, 50–51`), **`MaxRoll=4.5°` (Save) / `10.0°` (Goal)** (**`4.5×` below vanilla Catch `19–22°`!** `0.0°` across ALL of Cut 1 `2.07 s` and Cut 5 `1.70 s`!), **`LookatShk=False`** (weakest shake among Catches: peak `eye` `5.2–7.1`, `lookat` only `1.5–3.0`), `Speedlines=True (played=True)` (Cut 1 `TP kf 7`), `MoveStage=False`.
- **Ball:** **`Aspect=1.52×` (POSITIVE: real `[0.87, 0.87, 1.32]` flight elongation, `[1.15, 1.15, 0.76]` (`1.52×`) catch compression in Cuts 3–4, and `[0.91, 0.91, 1.20]` (`1.31×`) Goal breakthrough stretch!)**, **`PeakSpd4=356.9 u/4sf` (SEVERE BUG: Ball teleports `178.4 u` BACKWARD `Z -453.4→-275.0` at Cut 0 `kf 22` and freezes for `4.80 s`!!)**, `PeakSpin4=173.4°/4sf`.
- **Body (`L1` GK):** `ActJ=8.82/22`, `Hair=46.8%` (`HairDeg=326.7°`), Legs `23.0%`, Arms `21.8%`, Core `8.4%`, `StrictStill=3.3%`, **`BodyLow=62.5%` (`LowWindows=6`) — WORST `BodyLow` RATE AMONG ALL CATCHES!**

**Phase-by-Phase Breakdown (Shared Setup + Save & Goal Branches):**
1. **Slow Prayer Opening & Massive Backward Ball Teleport — Cut 0 (`0.00–1.67 s`, `50 kf`, `Roll=-3.5°→0.0°`):**
   - *Character & Camera:* `L1` stands **frozen `kf 1–16` (`0.53 s`, `0/0/0/0/0/0/0`)**, rises smoothly into a prayer pose `kf 17–34` (`arm 128°`, `Y 9.1→12.1`, `pray_ring` `s=26.0`), then **freezes again `kf 41–50` (`0.33 s`, `27/50` `bodyLow`) while the snail-pace camera (`eSpd4 ≤ 2.5`) stalls to `0.0` on `kf 47–50`**.
   - *MASSIVE BALL TELEPORT BUG (`kf 22`):* Ball approaches cleanly from `Z=-375.0` to `-453.4` (`spd4=5.1→8.6`, `[0.88,0.88,1.28]` stretch) across `kf 1–21`, **then teleports `178.4` units BACKWARD to `Z=-275.0` (`spd4=356.9`!) at `kf 22` and sits completely frozen (`spd4=0.0`) at `Z=-275.0` for `4.80 FULL SECONDS` (until Cut 3 `kf 10`)!**
2. **Seven-Seed Ritual — `2.00 s` Dead-Body Bottleneck — Cut 1 (`1.67–3.73 s`, `62 kf`, Real Cut timid `4.9°`, `Roll=0.0°`, `TP kf 7`):**
   - *Monumental Dead Space:* **For `2.00` consecutive seconds (`kf 1–60`, `60/62` `bodyLow`!), `L1` barely breathes (`w/c=0/0–1, arm=0, thg=1–2`)** while `7` SE chimes (`play_se 1..7`) and `ring1` (`14/28`) trigger on a **flat `Roll=0.0°`, zero-shake, crawling (`eSpd4 0.1–1.3`) camera**! Only on the final `2 kf` (`kf 61–62`) does `L1` begin crouching (`thg 34°`, `kn 47°`). Despite speedlines firing at `kf 7`, the camera and body are nearly motionless — an acute visual contradiction.
3. **Barrier Ignition Burst & `0.80 s` Dead Tail — Cut 2 (`3.73–5.20 s`, `44 kf`, `CONT-SPLIT 0.1°`, `Roll=0°→3.2°→0°`):**
   - *Brief Athletic Peak (`kf 1–13`, `0.43 s`):* `L1` drops into a deep crouch (`Y 11.6→7.8`, `thg -105°`, `kn 106°`) and explodes upward (`kf 7–13`: `w/c=29/25, arm=309°, thg=55°, Hair=327°`, `ring0` `21/28`, `eye` `7.1` at `kf 12`).
   - *Immediate Collapse (`kf 21–44`, `0.80 s`):* `L1` immediately drops back into **`bodyLow` (`25/44` low, `w/c=0/0–2, arm=1–6`) for `0.80 s`** while the `Roll=0.0°` camera crawls at `eSpd4=0.4` and the Ball still sits motionless at `Z=-275.0`!
4. **Late Shot Flight & Barrier Catch Impact — Cut 3 (`5.20–6.27 s`, `32 kf`, Real Cut `13.2°`, `Roll=2.0°→-4.5°`):**
   - *Delayed Arrival (`t=6.13 s`!):* **`6.13 FULL SECONDS` elapse before the shot finally touches the barrier (`kf 28`)** — longer than an entire vanilla Catch move (`4.80 s`)! `L1` is `bodyLow` for `kf 1–12` (`0.40 s`) before the Ball finally rockets forward from `Z=-275.0` (`kf 10–27`, `spd4=11.3→31.9`, `[0.87,0.87,1.32]` stretch).
   - *Good Contact Mechanics, Weak Camera Juice (`kf 28–32`):* At `kf 28`, the Ball squashes cleanly (`[1.15, 1.15, 0.76]`, `1.52×`), and `L1` slides backward absorbing real knockback momentum (`Z -498.6→-507.0`, `Y 8.0→7.3`, `arm 205°`, `w/c=21/21`, `wave_r` `17/19`). However, camera impact feedback is severely underpowered: **`eye` shake peaks at just `5.2`, `lookat` at `2.9` (`LookatShk=False`), and `Roll` caps at `-4.5°`**.
5. **SAVE Branch (`case_0`) — Cuts 4–5 (`6.27–9.07 s`, `33 + 51 kf = 2.80 s`):**
   - *Cut 4 (`1.10 s`, Real Cut `14.4°`, `Roll=-3.9°→1.7°`):* **Best active Save cut in the move!** `L1` strains heavily against the shot (`ActJ=14.91`, `0%` strict still, `arm 75°`, `Hair 298°`, `wave_r` `s=56.0`, `smk11`), smoothly un-squashing the ball `[1.15,1.15,0.76]→[1,1,1]` and killing spin `147°→0°` (`kf 18–32`), though camera shake remains faint (`lookat 1.5`, `eye 2.0`).
   - *Cut 5 (`1.70 s`, `CONT-SPLIT 0.1°`, `Roll=1.9°→0.0°`):* **MID-CLIP TELEPORT + `1.20 s` DEAD EPILOGUE:** At `kf 2`, a **`59.5`-unit mid-clip camera teleport snaps `Dist 47.0→30.4` (`Roll 1.9°→0.0°`, `eSpd4=0.0`!)**. From `kf 16–51` (`1.20 s`, `41/51` `bodyLow`), `L1` gently sways (`w/c=0–1/0–3, arm=0–3`) holding a static ball (`spd4=0.0–0.4`) on a `0.0°`-roll camera crawling `eSpd4 0.3→0.0`!
6. **GOAL Branch (`case_1`) — Cut 10 (`6.27–7.60 s`, `40 kf = 1.33 s`, Real Cut timid `7.4°`, `Roll=-3.0°→10.0°`):**
   - *Much Tighter Than Save (`0/40` `bodyLow`, `ActJ=14.72`):* `L1` strains `kf 1–11`, then the Ball breaks through at `kf 12` with `[0.91, 0.91, 1.20]` (`1.31×`) stretch, `core_flash` (`17/19`), and a crisp airborne GK knockdown (`Y 7.8→20.5→10.1`, `arm 186°`, `Roll→10.0°`). **Defects:** **Mid-clip camera teleport `34.4` at `kf 12`**, weak breakthrough shake (`lookat 3.0`, `eye 6.6`), timid `7.4°` cut into Cut 10, slow ball travel into the net (`3.4→0.6 u/4sf`), and locked `0°` arms `kf 22–40`.

**Momentum, Weight & "Without VFX/Shake" Test:**
- Strip away `pray_ring`, `ring1`, `ring0`, and `wave_r`: Cuts 2 (`kf 1–13`), 3 (`kf 28–32`), 4, and Goal Cut 10 contain **genuine physical craftsmanship** (deep crouch-to-explosion, `8.4 u` knockback slide, `1.52×` ball compression, smooth spin-down). **However, those ~2.5 s of real animation are buried inside `9.08 s` of runtime (`62.5%` `BodyLow`!)** — without VFX, the player watches a nearly stationary goalkeeper pray and breathe for **`4.5+` seconds** while the ball teleports backward and freezes!

**Direct Vanilla Comparison (`Burnout` / `God Hand X` / `Tamashii the Hand`, Part 2.1, Part 3.1 & Part 3.5):**
- Vanilla ritual-summon Fire Catches (`Part 2.1`, `4.7–5.1 s`) fire rhythmic summoning beats in **`0.8–1.0 s`** accompanied by escalating camera whip-orbits, rising Dutch roll (`0°→18°`), and active torso/hand gestures — never `3.73 s` of frozen breathing across Cuts 0–1. Contact lands by `t≈2.6–3.0 s` (not `6.13 s`!) with heavy dual shake (`lookat ≥ 10`, `eye ≥ 15`).

**Dead-Space & Defect Audit (`109950` Seven Seed Burn):**

| Frame Range / Timestamp | Duration | What Happens | Why It Feels Inactive / Sluggish | Vanilla Equivalent | Actionable Fix |
|---|---:|---|---|---|---|
| Cut 0 `kf 1–16`, `22`, `41–50` (`0.00–1.67 s`) | `0.86 s` low + **BUG** | **`L1` frozen `0.53 s` + `0.33 s`; cam stalls `0.0`; Ball teleports `178.4 u` BACKWARD (`Z -453→-275`) at `kf 22`!** | Double-freeze intro + extreme spatial teleport (`4.80 s` frozen ball!) | Crisp `0.70 s` opener with monotonic incoming shot (`Part 3.1`) | Trim Cut 0 to `0.70 s` (`-0.97 s`), start prayer motion on `kf 1`, **remove backward ball teleport** |
| Cut 1 `kf 1–60` (`1.67–3.67 s`) | **`2.00 s`** | **`60/62` `bodyLow` (`w/c=0/0–1, arm=0`), `Roll=0°`, `eSpd4 0.1–1.3`, zero shake** | Longest dead-body ritual in the Catch roster; contradicts speedlines | `0.80 s` rapid 7-chime escalation with hand/torso rhythm & `12°` roll (`Part 3.5`) | Compress 7 chimes into **`0.80 s`** (`-1.27 s`), animate escalating arm/torso power-up + sweeping `14°` orbit |
| Cut 2 `kf 21–44` & Cut 3 `kf 1–12` (`4.43–5.60 s`) | **`1.20 s`** | **`L1` `bodyLow` (`w/c=0/0–2`), `Roll=0°`, `eSpd4=0.4`, Ball still frozen at `Z=-275`** | `1.20 s` dead pause *after* ignition burst before shot even moves | Shot immediately slams into barrier right off ignition peak (`Part 3.2`) | Trim Cut 2 at `kf 20` (`-0.80 s`) and launch Ball on Cut 3 `kf 1` (`-0.37 s`) so contact lands at `t≈2.8 s`! |
| Save Cut 5 `kf 2`, `16–51` (`7.37–9.07 s`) | **`1.20 s`** low + **BUG** | **`59.5` mid-clip cam teleport at `kf 2` (`eSpd4=0.0`); `41/51` `bodyLow` `kf 16–51`, `Roll=0°`** | Unsplit cam snap followed by `1.20 s` of swaying statue holding dead ball | `0.60 s` hero Save cut (`≥35°` jump, `12°` roll, crisp victory stance, `Part 2.1`) | Make Cut 5 a real `≥35°` cut (removing `kf 2` teleport) and trim from `1.70 s` to `0.65 s` (`-1.05 s`) with `12°` roll |
| Goal Cut 10 `kf 12` (`6.67 s`) | Mid-clip teleport | **`34.4` mid-clip cam teleport at `kf 12`, weak `3.0`/`6.6` shake, slow `3.4` ball exit** | Unsplit cam snap + sluggish ball breakthrough robs Goal impact | Real cut on breakthrough + `≥15` dual shake + `12 u/4sf` ball launch (`Part 3.4`) | Split `kf 12` into a real cut, triple shake (`lookat 10` / `eye 18`), boost Goal ball speed to `12 u/4sf` |

**Scorecard (`109950` Seven Seed Burn):**

| Category | Score | Observable Justification |
|---|---:|---|
| Momentum generation and transfer | **3/10** | Good Cut 2 ignition burst (`arm 309°`), Cut 3 knockback slide, and Cut 4 struggle are buried under `4.0+ s` of stalled ritual/epilogue |
| Physical weight and body mechanics | **4/10** | Real weight on Cut 2 crouch-burst and Cut 3 `8.4 u` knockback slide, heavily outweighed by **`62.5%` `BodyLow` (`46.8%` hair dominance)** |
| Kick power | **5/10** | Real `1.52×` ball compression & `1.31×` Goal stretch are good, but **`LookatShk=False`, faint `5.2` `eye` shake, and slow `3.4` Goal breakaway** sap force |
| Anticipation | **3/10** | **`6.13 s`** before ball contact kills dramatic urgency; `2.00 s` Cut 1 + `1.20 s` Cuts 2–3 dead gap break buildup completely |
| Timing and pacing | **2/10** | **`9.08 s` Save (`1.89×` vanilla Catch!) / `7.61 s` Goal (`1.59×`)** — severe structural bloat |
| Elimination of dead space | **2/10** | **Worst Catch `BodyLow` (`62.5%`):** `0.86 s` Cut 0 + `2.00 s` Cut 1 + `0.80 s` Cut 2 + `0.40 s` Cut 3 + `1.20 s` Cut 5 (`5.26 s` low!) |
| Animation continuity | **2/10** | **`178.4 u` backward ball teleport (`4.80 s` frozen ball!)** + **`59.5` Save Cut 5 & `34.4` Goal Cut 10 mid-clip camera teleports** + `2` `CONT-SPLIT`s |
| Impact and follow-through | **4/10** | Solid Cut 3–4 knockback/un-squash and Goal Cut 10 launch (`0%` low), under-sold by weak `5.2` shake and `1.70 s` Cut 5 dead hold |
| Camera choreography | **3/10** | **`MaxRoll=4.5°` Save (`0°` for `3.77 s`!)**, **`LookatShk=False`**, timid `4.9°–14.4°` angle jumps, and `2` mid-clip teleports |
| Visual-effects synchronisation | **6/10** | Strong `28`-SE 7-seed cadence, `ring1`/`ring0`/`wave_r`/`core_flash`, and speedlines (`played=True`); docked for VFX carrying `2.00 s` dead body |
| Adherence to vanilla animation principles | **3/10** | Preserves ball squash (`1.52×`) and SE density, but violates vanilla Catch duration (`9.08 s`), roll (`4.5°`), shake, continuity, and dead-space limits |

**Prioritized Correction Plan (`109950` Seven Seed Burn):**
1. **Cut `~4.46 s` from Save (`9.08 s → ~4.62 s`) & `~3.41 s` from Goal (`7.61 s → ~4.20 s`):** Trim Cut 0 (`-0.97 s`), compress Cut 1's 7-seed cadence from `2.07 s` to `0.80 s` (`-1.27 s`) with escalating arm/torso gestures, delete Cut 2's `0.80 s` tail (`-0.80 s`), start shot flight on Cut 3 `kf 1` (`-0.37 s`), and trim Save Cut 5 to `0.65 s` (`-1.05 s`).
2. **Fix All Three Continuity Teleports:** Keep Ball Z monotonically approaching from Cut 0 into Cut 3 (eliminating the `178.4 u` backward jump and `4.80 s` ball freeze), and convert Save Cut 5 `kf 2` (`59.5`) and Goal Cut 10 `kf 12` (`34.4`) mid-clip camera snaps into clean timeline cuts.
3. **Rebuild Camera Roll, Angle Cuts, and Impact Shake:** Raise `MaxRoll` from `4.5°` to `15°–20°`, widen Cuts 1/3/4/5/10 angle jumps to `≥35°`, and add real dual-channel impact shake (`lookat 10–14`, `eye 14–20`) on Cut 3 `kf 28` catch and Goal Cut 10 `kf 12` breakthrough (raising Goal ball speed from `3.4` to `12 u/4sf`).

---
## 4. Master Dead-Space & Technical Defect Audit (All 31 Moves)

### 4.1 Separating Accidental Dead Space from Intentional Staging

Raw `BodyLow` (`<5°/4sf`) and `StrictStill` (`0°/4sf`) percentages must be interpreted in context (see Section 1.2). Across the 31 custom moves, inactivity splits sharply into two distinct classes:

1. **Intentional Offstage Hiding / Dramatic Staging (NOT inherently defective):**
   - `Death Bloom` (`36.3%` `BodyLow` / `30.2%` `StrictStill`) and `Koutei Penguin R` (`63.3%` / `60.5%`) register high `L1` stillness primarily because `L1` is intentionally parked offstage (`Y=-190` / behind camera) while a partner, summon, or projectile dominates the screen — the *visible* framing stays kinetic and tightly cut.
   - `Crown Head`'s `6 kf` live hit-stop (`0.20 s`) and `Death Bloom`'s `4 kf` contact hold represent deliberate vanilla-style impact punctuation (`Part 3.2`), not accidental freezes.
2. **Accidental / Unmotivated Dead Space (SYSTEMIC DEFECT):**
   - **Frozen Statues On-Camera:** Characters standing rigid (`w/c/arm/legs = 0`) while a VFX asset plays or a slow camera drifts (`Waga Ashimoto e` `63.9%`, `Seven Seed Burn` `62.5%`, `Ultima Hand` `58.5%`, `Constructionman` `54.4%` + `L2` `100%` frozen Cut 3, `The Crest` `42.3%`, `Goose Cannon` `L2` frozen `5.6 s`).
   - **Hair-Noise Masking:** Synthetic `5°–406°/4sf` hair oscillation layered on top of a `0/0/0/0` frozen skeleton (`Ultima Hand` `65.9%` hair share / `406°`, `Seven Seed Burn` `46.8%` hair share, `Dark Legacy` `5°` hair keeping `StrictStill=0.0%`, `The Crest` `7°` hair keeping `StrictStill=0.0%`). This defeats naive stillness checks while still reading as a stiff statue to the human eye.
   - **Simultaneous Total-Dead Freezes & Tripod Camera Locks:** `Abbey Road` hits **`TotalDead=11.3%` (`0.73 s` where ALL 3 attackers, ball, and camera freeze 100% simultaneously)** inside a **`2.27 s` tripod lock (`CamMove=64.6%`)**; `Waga Ashimoto e` (`3.4%`), `Goose Cannon` (`1.8%`), and `The Garrison` (`1.7%`) also drop to literal zero-motion dead frames; `Gehenna the Hand` locks its Cut 2 camera to **`Move=38.2%`** (`0.70 s` frozen).
   - **Bloated Post-Climax Tails:** `1.20–2.50 s` static epilogues after the kick/block/catch is already resolved (`The Garrison` `2.50 s` Cut 6, `Twin Raion` `1.67 s` Cut 5 dead-stop, `Constructionman` `1.63 s` Cut 5, `Ultima Hand` `1.33 s` `90%`-still Cut 4, `Gehenna` `1.33 s` Cut 8, `Seven Seed Burn` `1.20 s` Cut 5, `Waga Ashimoto e` `1.97 s` Cut 3).

### 4.2 Worst Dead-Space & Pacing Offenders Across the Roster

| Move (`act`) | Type | Dur (`s`) | vs Vanilla | `BodyLow` | `StrictStill` | `CamMove` | Primary Dead-Space Failure Mode |
|---|---|---:|---:|---:|---:|---:|---|
| **Genjuu Storm** (`109740`) | 1P Block | **`10.87 s`** | `+145%` | `4.0%` | `4.0%` | `99.4%` | Longest move in roster; `3.17 s` Cut 3 slow-orbit filler + `2.17 s` `L1` float tail |
| **Raiou Inferno** (`109780`) | 3P Shoot | **`10.20 s`** | `+59%` | `9.7%` | `6.5%` | `99.3%` | `0.375` slow-mo bloat across `10.2 s`; `2.5+ s` redundant multi-shot setup |
| **Twin Raion** (`109790`) | 2P Dribble | **`10.00 s`** | `+108%` | `21.6%` | `1.7%` | `98.0%` | `4.20 s` repetitive lion gallop + `1.67 s` dead-stop ending after dismount |
| **Goose Cannon** (`109870`) | 1P Block | **`9.47 s`** | `+114%` | `26.5%` | `25.1%` | **`91.5%`** | `L2` frozen `5.6 s`; `L1` treadmill run; `TotalDead=1.8%`; `1.5+ s` dead tails |
| **Seven Seed Burn** (`109950`) | 1P Catch | **`9.08 s`** | `+89%` | **`62.5%`** | `3.3%` | `96.0%` | **`6.13 s` before ball contact**; `2.00 s` Cut 1 breathing statue + `1.20 s` Cut 5 |
| **The Garrison** (`109930`) | 3P Block | **`8.84 s`** | `+100%` | `26.7%` | `21.7%` | `99.2%` | `1.63 s` `1-kf` Cut 0–2 portraits + duplicate Cut 4→5 rise + **`2.50 s` Cut 6 statue** |
| **Raion** (`109960`) | 1P Dribble | **`8.47 s`** | `+76%` | `19.3%` | `0.0%` | **`93.7%`** | `0.375` slow-mo bloat + `1.4+ s` static camera/body gaps in Cuts 1–3 |
| **Zeal Beyond** (`109730`) | 1P Shoot | **`8.19 s`** | `+41%` | `22.0%` | `0.0%` | `96.3%` | Prolonged floaty hover & low-energy wind-up (`Roll=3.0°`, zero shake) |
| **Gehenna the Hand** (`109720`) | 1P Catch | **`8.18 s`** | `+70%` | **`37.4%`** | `6.5%` | **`90.2%`** | Cut 2 **`38.2%` cam move** (`0.70 s` frozen) + `0.87 s` Cut 6 + `2.23 s` Save tail |
| **Raiga** (`109890`) | 1P Shoot | **`8.00 s`** | `+38%` | **`32.1%`** | `0.0%` | **`92.9%`** | `2.5+ s` static stance/hover windows + locked camera stalls |
| **Ultima Hand** (`109920`) | 1P Catch | **`7.46 s`** | `+55%` | **`58.5%`** | `17.4%` | `99.1%` | `1.53 s` Cut 1–2 rigid body masked by `406°` hair + **`1.33 s` `90%`-still Cut 4** |
| **Dark Legacy** (`109940`) | 1P Shoot | **`7.11 s`** | `+23%` | **`33.8%`** | `0.0%` | `100.0%` | `0.93 s` freeze + `4 kf` `aJ=0` dead impact + `2.62 s` slow backward drift |
| **Constructionman** (`109770`) | 1P Block | **`6.97 s`** | `+57%` | **`54.4%`** | **`47.8%`** | `95.2%` | `L2` `100%` frozen Cut 3 (`avgAJ=0.0`) + **`1.63 s` double-freeze Cut 5 tail** |
| **Waga Ashimoto e** (`109880`) | 1P Block | **`6.84 s`** | `+54%` | **`63.9%`** | **`63.4%`** | **`94.6%`** | **Highest `BodyLow` & `StrictStill` in roster** (`TotalDead=3.4%`); `1.97 s` Cut 3 tail |
| **Abbey Road** (`109810`) | 3P Dribble | `6.06 s` | `+26%` | `11.3%` | `11.3%` | **`64.6%`** | **Worst `CamMove` (`64.6%`, `2.27 s` tripod lock) & worst `TotalDead` (`11.3%` / `0.73 s`)** |
| **The Crest** (`109980`) | 2P Shoot | `4.10 s` | `-36%` | **`42.3%`** | `0.0%` | `100.0%` | `0.87 s` dead-torso hit-stop + `1.66 s` frozen twin statues (`40%` of runtime) |

### 4.3 Master Catalog of Severe Technical & Continuity Bugs

Beyond pacing and aesthetics, forensic telemetry uncovered **five distinct classes of hard technical bugs** that directly break spatial continuity or impact readability:

| Bug Class | Affected Moves (Exact Verified Locations) | Observable Symptom & Root Cause |
|---|---|---|
| **1. Mid-Clip Unsplit Camera Teleports** (`14` instances across `8` moves) | **Kaen Ippitsu** (Cut 1 `kf 2` `125.6`, Cut 2 `kf 3` `56.7`, Cut 3 `kf 3` `157.8`); **Fire Pillar** (Cut 1 `34.3`, Cut 2 `73.4`, Cut 3 `149.5`); **The Crest** (Cut 2 `kf 1` `70.8`, Cut 3 `kf 1` `142.6`); **Seven Seed Burn** (Save Cut 5 `kf 2` `59.5`, Goal Cut 10 `kf 12` `34.4`); **Abbey Road** (Cut 1 `kf 14` `224.2`); **Gehenna** (Goal Cut 9 `kf 16` `184.2`); **Ultima Hand** (Cut 2 `kf 13–14` `182.6`); **Dark Legacy** (Cut 2 `kf 1` `84.5`) | Camera keyframes jump `34–224` units on `kf 1–16` *inside* a clip (often paired with a `0.0°` `CONT-SPLIT` boundary on `kf 0`), causing a 1–3 frame phantom flash of the old angle before snapping to the new shot. |
| **2. Backward Ball Teleports & Timeline Rewinds** (`7` moves) | **Seven Seed Burn** (Cut 0 `kf 22`: Ball teleports **`178.4 u` backward** `Z -453.4→-275.0` & freezes `4.80 s`); **Ultima Hand** (Cut 0 `kf 36`: Ball teleports **`71.0 u` backward** `Z -306→-235`); **Twin Raion** (`4` mid-shot teleports: `L1`/`L2` `106 u`/`164 u` & Ball `124 u`/`180 u` at Cut 3 `kf 8/15` & Cut 5 `kf 3/4`); **Royal Crest** (`3×` backward time-rewind across Cuts 2–4); **The Garrison** (Cut 4→5 duplicate fortress rise resetting `L2`/`L3`/`L4` from `Y=136` back to `Y=12`); **Fire Pillar** (Cut 1 `kf 1` `7.5 u` ball jump); **Dark Legacy** (ball vanishes between Cuts 3 & 4) | Clip start/end coordinates were authored independently rather than chained continuously across cuts, causing jarring resets of physical space and time. |
| **3. Rig Snaps & Euler Gimbal Flips** (`6` moves) | **Goose Cannon** (Cut 3 `kf 30`: `L1` `512°`/`757°` 1-frame snap + `14.6 u` Cut 3 `kf 0` snap); **Fire Pillar** (Cut 3 `kf 1`: `L1` `557°` arm / `698°` hair 1-frame snap); **Royal Crest** (`L2`/`L3` Cut 0 `kf 25` `233°` snap + Cut 1 `357°` thigh gimbal flips); **Constructionman** (Cut 5 `kf 16`: `L1` `360°` waist Euler flip + Cut 2 `kf 19` snap); **Dark Legacy** (Cut 2 `kf 5` `459°` arm spike); **Gehenna** (Save Cut 8 `kf 18`: `L1` `Y 9.3→-190.7` mid-clip underground hide snap, `FtSpd=400.0`) | Missing pose-matching across cut boundaries, un-unwrapped Euler curves (`±180°` wraparound), and mid-clip `Y=-190` hide offsets instead of cut-boundary visibility toggles. |
| **4. Broken / Unplayed Speedlines (`TP` Bug)** (`4` broken + `4` absent) | **Broken (`has_speedlines=True, played=False`):** `Tempest Break`, `Castle Wall`, `Waga Ashimoto e`, `The Garrison`. **Absent (`False`):** `Pacific State`, `Resonance`, `Penguin Glide`, `Abbey Road` | Speedline asset is loaded into the timeline, but its `TP` trigger fires on an invalid/out-of-range frame or mismatched slot so the effect never renders on screen. |
| **5. Zero Camera Shake (`Lookat=False & Eye=False`)** (`10` moves!) | `Pacific State`, `Resonance`, `Crown Head`, `Zeal Beyond`, `Raiou Inferno`, `The Crest`, `Miniature Heaven`, `Abbey Road`, `Fire Pillar`, `Cross Slide` | Almost **one-third (`32%`) of the entire custom roster** has ZERO camera shake on both channels — compared to vanilla IE3's **`96%` `lookat` shake rate** on Shoots (`Part 3.6`). |

---

## 5. Cross-Move Systemic Analysis

### 5.1 Quantitative Score Breakdown Across All 31 Moves

Aggregating all `341` individual category ratings (`31 moves × 11 categories`) produces a crystal-clear diagnostic profile of the custom move library:

| Evaluation Category | Mean (`/10`) | Median | Min | Max | Systemic Diagnosis |
|---|---:|---:|---:|---:|---|
| **Visual-effects synchronisation** | **`6.58`** | `7.0` | `4` | `9` | **#1 Highest** — VFX timing/layering is consistently stronger than the animation beneath it |
| **Physical weight and body mechanics** | `5.58` | `6.0` | `3` | `8` | Good individual athletic peaks, dragged down by frozen windows & neglected secondary rigs |
| **Anticipation** | `5.42` | `5.0` | `3` | `8` | Many moves have strong initial wind-ups that bleed tension due to slow follow-up pacing |
| **Momentum generation and transfer** | `4.94` | `5.0` | `2` | `9` | Kinetic chains repeatedly break between setup, contact, and follow-through |
| **Kick power** | `4.84` | `5.0` | `1` | `8` | `12/31` moves lack ball squash (`1.0×`); many launches decelerate or lack impact shake |
| **Impact and follow-through** | `4.81` | `5.0` | `1` | `8` | Climax impact is repeatedly undercut by zero shake, weak exit speed, or `1.2–2.5 s` dead tails |
| **Animation continuity** | `4.65` | `4.0` | `2` | `9` | Severely hurt by `14` mid-clip camera teleports, backward ball jumps, and rig/Euler snaps |
| **Adherence to vanilla animation principles** | `4.35` | `4.0` | `2` | `8` | Creative concepts are strong, but core IE3 cinematography & timing rules are bypassed |
| **Camera choreography** | **`4.32`** | `4.0` | `2` | `7` | **#3 Lowest** — flat roll (`14/31 <10°`), missing shake (`16/31` no `lookat`), `CONT-SPLIT` abuse |
| **Elimination of dead space** | **`3.94`** | `3.0` | `1` | `9` | **#2 Lowest** — `28.8%` mean `BodyLow`, `15/31 ≥30%`, hair-noise masking rigid bodies |
| **Timing and pacing** | **`3.90`** | `4.0` | `2` | `8` | **#1 Lowest** — `7.16 s` median (`17/31 ≥7.0 s`); bloated intros, `0.375` drag, endless tails |
| **OVERALL ROSTER AVERAGE (`n=31`)** | **`4.85`** | **`4.73`** | **`2.55`** | **`7.73`** | **Clear gap to vanilla IE3 (`~7.5–8.5` baseline), concentrated in 4 fixable systemic areas** |

**Performance by Move Type:**

| Move Type (`n`) | Mean Score | Custom Dur (Med) | Vanilla Dur (Med) | Duration Bloat | Mean `BodyLow` | Custom Roll (Med) | Vanilla Roll (Med) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Dribbles (`5`)** | **`5.16`** | `7.49 s` | `4.80 s` | **`+56%`** | `18.1%` | `9.7°` | `19.0°` |
| **1P Shoots (`10`)** | `4.95` | `6.99 s` | `5.80 s` | **`+21%`** | `23.5%` | `13.8°` | `25.6°` |
| **Multi-Player Shoots (`5`)** | `4.84` | `7.16 s` | `6.40 s` | **`+12%`** | `29.8%` | `13.0°` | `23.5°` |
| **Blocks (`8`)** | `4.80` | `6.90 s` | `4.43 s` | **`+56%`** | `32.5%` | `7.2°` | `18.5°` |
| **Catches (`3`)** | **`4.12`** | **`8.18 s`** | `4.80 s` | **`+70%`** | **`52.8%`** | **`6.0°`** | `20.5°` |

### 5.2 Seven Recurring Systemic Failures (vs Isolated Mistakes)

When the vanilla and custom moves are placed side by side, **seven systemic patterns** explain over `80%` of the perceived quality gap — distinct from one-off move mistakes:

1. **Systemic Pacing & Duration Bloat (`Timing and pacing = 3.90/10` — #1 Worst Deficit):**
   - `17 of 31` custom moves (`55%`) run **`≥ 7.0 s`**, and `6` exceed **`8.8 s`** (`Genjuu Storm 10.87 s`, `Raiou Inferno 10.20 s`, `Twin Raion 10.00 s`, `Goose Cannon 9.47 s`, `Seven Seed Burn 9.08 s`, `The Garrison 8.84 s`). Vanilla IE3 achieves its explosive anime rhythm through disciplined `4.4–6.4 s` budgets (`Part 2.1`, `Part 3.1`) where every shot earns its frames. Custom moves consistently let setups breathe `2–3×` too long, abuse uniform `0.375` playback speed (`Raion`, `Raiou Inferno`, `Dark Legacy`), and linger `1.2–2.5 s` after the climax is over.
2. **Systemic Dead Space & Hair-Noise Masking (`Elimination of dead space = 3.94/10` — #2 Worst Deficit):**
   - Almost half the roster (`15/31`) spends **`≥30%`** of its runtime in `BodyLow` (`<5°/4sf`). Worse, several scripts inject artificial hair oscillation (`5°–406°/4sf`) onto an otherwise frozen torso/limb rig (`Ultima Hand`, `Seven Seed Burn`, `Dark Legacy`, `The Crest`). Vanilla IE3 keeps the spine, knees, arms, and center of gravity alive with continuous anticipation, breathing, or recoil (`Part 3.2`), reserving stillness strictly for brief `2–6 kf` impact hit-stops.
3. **VFX Consistently Carrying Weak or Frozen Character Animation (`6.58/10` VFX vs `3.94/10` Dead Space — `+2.64`-Point Gap):**
   - This is the single starkest empirical finding of the audit. Visual effects (custom meshes, rings, beams, pits, explosions, and audio cues) are consistently the *highest-scoring* aspect of the custom moves (`6.58/10`). Yet in over half the roster (`Waga Ashimoto e`, `Seven Seed Burn`, `Ultima Hand`, `Constructionman`, `Goose Cannon`, `Dark Legacy`, `Zeal Beyond`, `The Garrison`), characters literally stop moving so the player can watch VFX play out. Passing the **"without VFX/shake" test** is what separates vanilla IE3 (and top custom moves like `Death Bloom`, `Cross Slide`, and `Crown Head`) from flashy-but-hollow sequences.
4. **Timid, Flat, and Unshaken Cameras (`Camera choreography = 4.32/10` — #3 Worst Deficit):**
   - Vanilla IE3 uses bold Dutch roll (`18°–26°`), aggressive `≥45°–73°` angle cuts across `1.5×–2.0×` distance ratios, `98%+` continuous camera motion, and near-universal dual-channel `lookat` + `eye` impact shake (`Part 3.5`, `Part 3.6`).
   - By contrast, **`14/31` custom moves stay under `10°` roll** (`7/31` under `5°`; `Abbey Road` is `0.0°` throughout!), **`16/31` lack `lookat` shake**, **`10/31` have ZERO shake on both channels**, and **`6/31` drop below `95%` camera movement** (`Abbey Road` `64.6%`, `Gehenna` `90.2%`). Even more damaging is the habit of authoring `CONT-SPLIT` timelines (`0.0°–1.5°` jump on `kf 0`) paired with mid-clip camera teleports (`kf 1–16`), which produces jarring visual stutters instead of crisp editorial cuts.
5. **Rigid Balls & Under-Powered Contact Physics (`Kick power = 4.84/10`, `Impact = 4.81/10`):**
   - **`12 of 31` custom moves (`39%`) leave the ball at `[1.0, 1.0, 1.0]` (`Aspect = 1.0×`) for their entire runtime** — including `Resonance`, `Zeal Beyond`, `Cross Slide`, `Castle Wall`, `Fire Pillar`, `Constructionman`, `The Garrison`, `Genjuu Storm`, `Gehenna the Hand`, and `3` Dribbles. In vanilla IE3, ball squash-on-impact (`1.4–2.5×`) transitioning into flight stretch (`Part 3.4`) is a primary visual communicator of kinetic energy. Even among Shoots that *do* deform the ball, several exhibit slow or decelerating post-kick velocities (`Kaen Ippitsu 17.1→15.3`, `The Crest 17.2`, `Pacific State` weak release, `Dark Legacy` zero-velocity vanishing ball) compared to vanilla's `49.0 u/4sf` median shoot peak.
6. **Chronic Neglect of Secondary, Partner, and Blocker Rigs:**
   - While `L1` (the lead attacker/GK) frequently receives expressive animation, secondary actors (`L2`/`L3`/`L4` in Blocks and Multi-Player moves) routinely suffer **`0°` hair locks**, **`0/0` frozen spines**, **`1-kf` statue clips**, and **missing reaction recoil** (`Constructionman L2`, `Goose Cannon L2`, `Royal Crest L2/L3`, `The Garrison L2/L3/L4`, `Castle Wall L2`, `Waga Ashimoto e L2`). In vanilla IE3, defenders and partners receive full athletic cycles and hair secondary motion (`Part 3.2`).
7. **Pipeline Root Causes (`tools/mods/hissatsu_kit.py`) vs Isolated Authoring Mistakes:**
   - **Systemic Pipeline Causes (fixable centrally in tooling):**
     - Camera helper defaults encourage `roll=0°` and low-amplitude orbits without automatic `lookat`+`eye` impact shake hooks.
     - Timeline splitting permits `CONT-SPLIT` clips and mid-clip camera jumps without warning, and lacks automated validation for `kf 0` continuity, Euler wraparound (`>180°/kf`), backward ball-Z teleports, or `TP` speedline trigger reachability.
     - Ball helpers default to rigid `[1.0, 1.0, 1.0]` scale unless manually animated, and character generators allow `0/0/0/0` holds + synthetic hair oscillation without flagging dead-body spans.
   - **Isolated Move-Specific Mistakes (require per-move re-authoring):**
     - `Dark Legacy`'s complete absence of a real kick (`FtSpd=8.2` tap + vanishing ball) and `Resonance`'s non-physical float kick.
     - `The Garrison`'s duplicated Cut 4→5 fortress ascent.
     - `Royal Crest`'s `3×` backward timeline rewind.
     - `Twin Raion`'s `4` mid-shot underground/sky teleports and truncated end-of-clip tracks.
     - `Cross Slide`'s barren `3`-SE soundscape (despite `7.55/10` top-tier body animation!).

### 5.3 Positive Custom Exemplars — Proof That Vanilla Parity Is Achievable

Critically, **the custom roster already contains standout moves and sub-sequences that match or approach vanilla IE3 quality.** Revising the weaker moves does not require inventing unfamiliar techniques — it requires applying the best practices already demonstrated internally:

| Custom Exemplar | Score | What It Nails (Adopt Across Roster) | Remaining Gap to Full Vanilla A-Tier |
|---|---:|---|---|
| **#9 Death Bloom** (`109910`) | **`7.73/10`** | **`5.96 s` vanilla-exact Shoot pacing**, `100%` camera movement, `4.94×` kick squash-to-stretch, blistering kick velocity, `15.3°` roll, `9/10` VFX sync. **Passes the "without VFX" test easily.** | Fix minor Cut 2 continuity snap and raise roll to `22°–25°`. |
| **#27 Cross Slide** (`109700`) | **`7.55/10`** | **Best body mechanics in the entire 31-move corpus:** `0.0%` dead space on `L1`, `0%` low on `L2`/`L3` through contact, **`0.3 u`/`1.9 u` pinpoint scissor contact**, `110°`/`113°` overhead cuts, `14.0°` roll, `5.30 s` pacing. | **Just add impact juice:** dual `lookat`+`eye` shake, `1.55×` ball squash, and `12–16` SE calls (currently `3`!). |
| **#3 Crown Head** (`109710`) | **`7.18/10`** | **`4.80 s` ultra-tight Shoot pacing**, `0.0%` dead space, `2.02×` ball squash, textbook `6 kf` live hit-stop, `15.0°` roll, `22` SE calls, authentic whole-body diving header momentum. | Add `lookat`+`eye` impact shake (currently `False/False`). |
| **#6 Multiply Drive** (`109760`) | **`6.91/10`** | **Best camera choreography in roster (`7/10`)**: `17.0°` roll, `99.6%` move, strong whole-body kick mechanics (`8/10`), `2.35×` squash, `8/10` VFX sync. | Trim `~1.0 s` (`6.86 s → 5.8 s`) and eliminate Cut 2 `bodyLow` pause. |
| **#13 Tempest Break** (`109690`) | **`6.45/10`** | **Highest roll in roster (`21.0°`)**, `5.19×` ball deformation, `2.0%` `BodyLow`, `25` SE calls, strong 3P teamwork feel. | Trim `~1.8 s` (`8.82 s → 7.0 s`) and fix broken Cut 3 `TP` speedlines (`played=False`). |
| **Best Isolated Sub-Techniques** | — | **Ultima Hand** Cut 2 (`1.95×` catch pancake + dual shake) & Goal Cut 8 (`1.55×` breakthrough stretch); **Fire Pillar** Cut 3 (`L2` sprint-steal); **Castle Wall** Cut 1 (`L2` stomp); **Gehenna** (`35` SE) & **Raion** (`32` SE) rich audio layering. | Transplant these exact impact/audio patterns into sibling moves. |

---

## 6. Consolidated Actionable Animation Improvement Checklist

Use this checklist as a **mandatory quality gate** before shipping any revised or newly authored custom hissatsu move. Every threshold is derived directly from `vanilla_ie3_animation_analysis.md`.

### A. Automated Pipeline / Linter Checks (Implement in `tools/mods/hissatsu_kit.py`)
- [ ] **Zero mid-clip camera teleports:** Fail build if `eyeSpd4 > 40 u/4sf` occurs inside a clip (`kf ≥ 1`) when `kf 0` had a `CONT-SPLIT` (`jump < 3°`); split into a true timeline cut on `kf 0` instead.
- [ ] **Zero backward ball teleports or spatial resets:** Validate monotonic ball progression toward target across cut boundaries (and flag any single-frame ball translation `> 30 u` outside explicit cut transitions).
- [ ] **Zero Euler gimbal flips or rig snaps:** Automatically unwrap Euler rotation curves (`Δ > 180°` in 1 kf) on all joints (`Waist`, `Chest`, `Thigh`, `Knee`, `Arm`, `Hair`) and assert pose continuity across every `CONT-SPLIT` boundary.
- [ ] **Active speedline validation:** When a speedline effect is attached, verify its `TP` trigger fires on an in-bounds frame (`speedlines_played == True`) and during an escalating/high-speed beat (never on a frozen `0°`-roll camera).
- [ ] **No mid-clip `Y=-190` hide teleports:** Perform character/ball offstage hiding exclusively on `kf 0` of a new camera cut, never mid-clip.

### B. Timing, Pacing & Dead-Space Budgets (`Part 2.1`, `Part 3.1`, `Part 3.2`)
- [ ] **Hard duration targets:**
  - `1P Shoot`: **`5.0–6.2 s`** (hard cap `6.5 s`)
  - `2P/3P Shoot`: **`5.8–7.2 s`** (hard cap `7.6 s`)
  - `Dribble` / `Block` / `Catch`: **`4.2–5.5 s`** (hard cap `6.0 s`)
- [ ] **Body-low ceiling:** Keep on-camera **`BodyLow` (`<5°/4sf`) ≤ `15%`** (excluding offstage-hidden frames) and **`TotalDead = 0.0%`** everywhere.
- [ ] **Ban hair-masked freezes:** Never rely on synthetic hair jitter (`>20°/4sf`) to hide a frozen torso (`w/c/arm/legs < 5°/4sf`) for more than `8 kf` (`0.27 s`).
- [ ] **Cap post-climax tails:** End every Shoot/Dribble/Block/Catch within **`0.55–0.85 s`** of climax resolution — zero `1.2–2.5 s` static diorama epilogues.
- [ ] **Ban uniform `0.375` playback speed:** Keep baseline playback at **`0.50`** (`30 fps` authoring cadence), using `0.375` or `0.625` strictly for intentional slow-to-fast contrast (`Part 3.1`).
- [ ] **Time-to-contact discipline:** Reach primary contact/climax by **`55%–70%`** of total duration (e.g. `t ≈ 2.6–3.4 s` on Catches/Blocks, never `6.13 s`).

### C. Body Mechanics, Momentum & Weight (`Part 2.2`, `Part 3.2`, `Part 3.3`)
- [ ] **Pass the "Without VFX/Shake" test:** Mute all effects and camera shake during review — the kick, tackle, dribble, or catch must still read as heavy, grounded, and kinetically motivated.
- [ ] **True kinetic chain on every kick:** Author a visible `Plant Foot → Deep Hip/Knee Coil → Torso Twist → Explosive Whip-Swing → High Follow-Through` sequence (`Thigh ≥ 90°/4sf`, `Knee ≥ 110°/4sf`, `Waist/Chest counter-rotation`, `Foot-to-Ball distance ≤ 2.5 u` at contact).
- [ ] **Animate ALL actors on screen:** Give every partner (`L2`/`L3`/`L4`) and opponent real spine rotation, stride cycles, recoil knockback, and active hair physics — ban `1-kf` statue clips, `0/0` frozen spines, and `0°` hair locks.
- [ ] **No floaty hovering:** Any airborne hang must show active limb wind-up, spin torque, or gravity arc (clear acceleration/deceleration rather than uniform linear drift).

### D. Impact, Ball Contact & Hit-Stop (`Part 3.3`, `Part 3.4`)
- [ ] **Mandatory ball squash-and-stretch:** Every Shoot, Catch, and impact Block must deform the ball at contact (`Aspect 1.45×–2.50×`, e.g., `[1.28, 1.28, 0.68]` squash on impact transitioning into `[0.85, 0.85, 1.35]` elongation on launch/breakthrough).
- [ ] **Disciplined live hit-stop:** Hold ball contact for **`3–6 kf` (`0.10–0.20 s`)** with active body vibration/strain (`ActJ ≥ 10`) — never `0.87 s` torso-dead pauses or `aJ=0` freezes.
- [ ] **Explosive launch velocity & spin:** Shoots must accelerate cleanly off the foot (`≥ 25–45 u/4sf` peak exit speed, `≥ 100°/4sf` spin) — never decelerate immediately post-contact or launch with `< 10°` spin.

### E. Camera Choreography, VFX & Audio (`Part 3.5`, `Part 3.6`, `Part 4`)
- [ ] **Continuous camera life (`≥ 98%` moving):** Eliminate `eSpd4 = 0.0` tripod locks; maintain purposeful dolly, crane, or orbit motion through every frame.
- [ ] **Vanilla-grade Dutch roll:** Target **`15°–25°` peak roll** on Shoots/Catches and **`12°–18°`** on Dribbles/Blocks, reversing roll polarity across cuts (`-14° → +12°`) for visual snap.
- [ ] **Bold editorial cuts (`4–6` real cuts):** Every cut boundary should shift camera angle by **`≥ 35°–60°`** and/or distance ratio by **`≥ 1.4×`** (`Part 3.5`) — eliminate meaningless `0.0°–2.0°` `CONT-SPLIT`s.
- [ ] **Universal dual-channel impact shake:** Trigger synchronized **`lookat` (`8–18`) + `eye` (`12–25`)** shake on every kick, tackle collision, ground stomp, catch impact, and Goal breakthrough.
- [ ] **Rich rhythmic audio (`12–25+` SE calls):** Layer footsteps, charge hums, wind-up whooshes, impact booms, and launch cracks — eliminate barren `3–5` SE tracks (`Cross Slide`, `Pacific State`, `Raiga`, `Dark Legacy`).

---

## 7. Final Assessment & Master Ranked Scorecard

### 7.1 The Central Question: Why Vanilla IE3 Still Feels Stronger Side-by-Side — and the Top 7 Fixes to Close the Gap

If the 31 custom moves and 346 vanilla IE3 moves are played side by side, **the gap is NOT a lack of creativity or visual spectacle.** The custom roster's visual concepts, custom 3D effects (`6.58/10`), and best body-animation moments (`Death Bloom`, `Cross Slide`, `Crown Head`, `Multiply Drive`, `Ultima Hand` Cut 2) prove the team has genuine artistic and technical capability.

Instead, vanilla IE3 consistently feels **more powerful, fluid, and professionally directed** for four interlocking reasons:
1. **Vanilla compresses every move into a tight `4.4–6.4 s` musical arc**, whereas the custom roster averages **`7.26 s`** with `1.2–2.5 s` dead tails and frozen VFX-watching pauses (`3.90/10` Timing, `3.94/10` Dead Space).
2. **Vanilla generates power in the skeleton *first* and amplifies it with camera/VFX**, whereas too many custom moves freeze the body (or hide stillness behind hair jitter) and ask effects to sell power alone.
3. **Vanilla treats the camera and ball as physical instruments** (`20°–25°` Dutch roll, `≥45°` editorial cuts, `96%` `lookat`+`eye` shake, `1.5–2.5×` ball squash/stretch), whereas `45%` of custom moves stay flat (`<10°` roll), `39%` leave the ball completely rigid (`1.0×`), and `32%` have zero camera shake.
4. **Vanilla maintains spotless spatial continuity**, whereas `14` mid-clip camera teleports, backward ball jumps, rig snaps, and unplayed speedlines break immersion across nearly half the custom roster.

**Top 7 Highest-Impact Interventions (Ranked by Quality Gain per Effort):**

1. **Global Pacing & Tail-Trimming Pass (`-1.5 s` to `-4.5 s` across the 17 moves `≥ 7.0 s`):** Single fastest leap in perceived polish. Cutting static epilogues (`The Garrison`, `Constructionman`, `Waga Ashimoto e`, `Ultima Hand`, `Gehenna`, `Seven Seed Burn`, `Twin Raion`) and compressing `0.375` drag (`Genjuu Storm`, `Raiou Inferno`, `Raion`) immediately restores IE3's punchy anime cadence.
2. **Add an Automated Continuity & Quality Linter to `hissatsu_kit.py`:** Automatically catch and fix all `14` mid-clip camera teleports, backward ball jumps (`Seven Seed Burn`, `Ultima Hand`), `4` broken speedlines (`Tempest Break`, `Castle Wall`, `Waga Ashimoto e`, `The Garrison`), and `6` rig/Euler snaps (`Goose Cannon`, `Fire Pillar`, `Royal Crest`, `Constructionman`).
3. **Universal Impact-Juice Injection (Dual Shake + Ball Squash + SE):** Adding synchronized `lookat`+`eye` shake to the `10` zero-shake moves, adding `1.5–2.2×` ball squash/stretch to the `12` rigid-ball moves, and adding SE to `Cross Slide` (`3` SE) / `Pacific State` (`5`) / `Raiga` (`5`) / `Dark Legacy` (`5`) will immediately boost `Cross Slide` and `Crown Head` into true vanilla A-tier (`8.5+/10`) and lift the entire mid-pack by `+1.5` points!
4. **Global Camera Roll & Editorial Cut Upgrade:** Raise Dutch roll to `15°–22°` across the `14` flat-camera moves (`Abbey Road 0°`, `Miniature Heaven 2.5°`, `Castle Wall 2.8°`, `Zeal Beyond 3.0°`, `Goose Cannon 3.1°`, `Waga Ashimoto e 3.5°`, `Seven Seed Burn 4.5°`, `The Crest 5.0°`, `The Garrison 5.5°`, `Ultima Hand 6.0°`), eliminate tripod locks (`Abbey Road`, `Gehenna`), and replace `CONT-SPLIT`s with bold `≥35°` cuts.
5. **Re-Animate Frozen Bodies & Secondary Rigs:** Replace `0/0/0/0` hair-masked freezes and neglected `L2`/`L3` statues (`Ultima Hand`, `Seven Seed Burn`, `Waga Ashimoto e`, `Constructionman`, `Goose Cannon`, `The Garrison`, `Royal Crest`) with active bracing, stride cycles, recoil, and natural hair motion.
6. **Rebuild Core Kick Mechanics on the Bottom-Tier Shoots:** Re-author physical hip-torso-leg kick chains and explosive ball exits on **`Dark Legacy` (`2.55`), `Resonance` (`3.00`), `Raiga` (`3.55`), `Zeal Beyond` (`3.64`), `Raiou Inferno` (`3.64`), and `Pacific State` (`4.82`)** so every kick passes the "without VFX" test.
7. **Standardize Catch Branch Polish:** Bring all 3 Catches (`4.12/10` — lowest group average) down from `7.46–9.08 s` to `~4.6–5.2 s`, fix both backward ball teleports, preserve `Ultima Hand`'s `1.95×` squash model across `Gehenna`, and match Save-branch energy to their stronger Goal branches.

---

### 7.2 Complete Ranked 31-Move Master Scorecard

*Column abbreviations match the 11 mandatory categories in exact order: **Mom** (Momentum generation & transfer), **Wgt** (Physical weight & body mechanics), **Kck** (Kick power), **Ant** (Anticipation), **Tim** (Timing & pacing), **Ded** (Elimination of dead space), **Con** (Animation continuity), **Imp** (Impact & follow-through), **Cam** (Camera choreography), **VFX** (Visual-effects synchronisation), **Van** (Adherence to vanilla animation principles).*

| Rank | # | Move Name | Type | Mom | Wgt | Kck | Ant | Tim | Ded | Con | Imp | Cam | VFX | Van | **Mean** | Dur | `BodyLow` | `Roll` | `Asp` | Tier / Action Priority |
|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **1** | 09 | **Death Bloom** | 1P Shoot | 8 | 8 | 8 | 8 | 8 | 8 | 6 | 8 | 6 | 9 | 8 | **`7.73`** | `5.96 s` | `36.3%`* | `15.3°` | `4.94×` | **A — Polish** (Exemplar) |
| **2** | 27 | **Cross Slide** | 2P Block | 9 | 8 | 7 | 8 | 8 | 9 | 9 | 6 | 6 | 6 | 7 | **`7.55`** | `5.30 s` | `0.0%` | `14.0°` | `1.00×` | **A — Polish** (+Shake/Squash/SE) |
| **3** | 03 | **Crown Head** | 1P Shoot | 8 | 7 | 6 | 8 | 7 | 9 | 8 | 6 | 6 | 7 | 7 | **`7.18`** | `4.80 s` | `0.0%` | `15.0°` | `2.02×` | **A — Polish** (+Camera Shake) |
| **4** | 06 | **Multiply Drive** | 1P Shoot | 7 | 8 | 7 | 7 | 5 | 6 | 7 | 7 | 7 | 8 | 7 | **`6.91`** | `6.86 s` | `20.3%` | `17.0°` | `2.35×` | **B+ — Light Trim** (`-1.0 s`) |
| **5** | 13 | **Tempest Break** | 3P Shoot | 6 | 7 | 6 | 7 | 6 | 6 | 7 | 6 | 6 | 7 | 7 | **`6.45`** | `8.82 s` | `2.0%` | `21.0°` | `5.19×` | **B+ — Trim + Fix TP** |
| **6** | 11 | **Koutei Penguin R** | 2P Shoot | 5 | 7 | 4 | 7 | 5 | 6 | 7 | 5 | 6 | 7 | 6 | **`5.91`** | `7.16 s` | `63.3%`* | `13.0°` | `2.28×` | **B — Kick & Pacing Tune** |
| **7** | 17 | **Miniature Heaven** | 1P Dribble | 6 | 8 | 6 | 5 | 4 | 5 | 7 | 6 | 4 | 7 | 6 | **`5.82`** | `7.49 s` | `38.3%` | `2.5°` | `1.00×` | **B — Trim + Roll/Shake** |
| **8** | 23 | **Castle Wall** | 1P Block | 7 | 6 | 6 | 7 | 5 | 4 | 5 | 6 | 5 | 6 | 6 | **`5.73`** | `5.53 s` | `41.6%` | `2.8°` | `1.00×` | **B — Roll + Fix TP + Squash** |
| **9** | 18 | **Raion** | 1P Dribble | 5 | 6 | 6 | 5 | 3 | 4 | 6 | 7 | 6 | 8 | 5 | **`5.55`** | `8.47 s` | `19.3%` | `13.4°` | `1.55×` | **C+ — Speed/Trim** (`-3.0 s`) |
| **10** | 16 | **Penguin Glide** | 1P Dribble | 6 | 6 | 5 | 6 | 4 | 6 | 6 | 5 | 5 | 6 | 5 | **`5.45`** | `6.65 s` | `0.0%` | `9.7°` | `1.00×` | **C+ — Trim + Speedlines** |
| **11** | 05 | **Gindan Meteor** | 1P Shoot | 5 | 6 | 5 | 6 | 4 | 4 | 5 | 6 | 6 | 7 | 5 | **`5.36`** | `7.38 s` | `28.5%` | `14.0°` | `2.36×` | **C+ — Trim + Kick Power** |
| **12** | 21 | **Genjuu Storm** | 1P Block | 5 | 7 | 5 | 6 | 2 | 3 | 5 | 6 | 6 | 7 | 4 | **`5.09`** | `10.87 s` | `4.0%` | `12.0°` | `1.00×` | **C+ — Heavy Trim** (`-5.4 s`) |
| **13** | 24 | **Fire Pillar** | 1P Block | 6 | 6 | 5 | 5 | 6 | 5 | 2 | 6 | 2 | 6 | 4 | **`4.82`** | `5.33 s` | `42.5%` | `12.0°` | `1.00×` | **C — Fix 3 Cam + `698°` Snap** |
| **14** | 01 | **Pacific State** | 1P Shoot | 5 | 6 | 3 | 7 | 6 | 4 | 6 | 3 | 4 | 5 | 4 | **`4.82`** | `4.66 s` | `31.4%` | `14.0°` | `1.67×` | **C — Rebuild Kick + Shake/SE** |
| **15** | 07 | **Kaen Ippitsu** | 1P Shoot | 5 | 6 | 5 | 5 | 5 | 4 | 4 | 6 | 2 | 7 | 4 | **`4.82`** | `6.20 s` | `12.9%` | `11.8°` | `2.22×` | **C — Fix 3 Cam Teleports + Launch** |
| **16** | 20 | **Abbey Road** | 3P Dribble | 5 | 7 | 6 | 6 | 4 | 3 | 5 | 4 | 2 | 6 | 4 | **`4.73`** | `6.06 s` | `11.3%` | `0.0°` | `1.00×` | **C — Fix Tripod + Roll + Freeze** |
| **17** | 29 | **Gehenna the Hand** | 1P Catch | 5 | 6 | 4 | 6 | 3 | 3 | 4 | 4 | 4 | 7 | 4 | **`4.55`** | `8.18 s` | `37.4%` | `12.7°` | `1.00×` | **C — Trim `3.1 s` + Squash + Cam** |
| **18** | 30 | **Ultima Hand** | 1P Catch | 5 | 4 | 7 | 5 | 3 | 2 | 3 | 5 | 4 | 7 | 4 | **`4.45`** | `7.46 s` | `58.5%` | `6.0°` | `1.95×` | **C — Trim `3.0 s` + Fix 2 Bugs** |
| **19** | 19 | **Twin Raion** | 2P Dribble | 4 | 6 | 5 | 4 | 2 | 3 | 2 | 5 | 6 | 7 | 3 | **`4.27`** | `10.00 s` | `21.6%` | `15.0°` | `1.59×` | **D+ — Fix 4 Teleports + Trim `4.8 s`** |
| **20** | 22 | **Constructionman** | 1P Block | 4 | 3 | 5 | 5 | 3 | 2 | 4 | 4 | 5 | 7 | 4 | **`4.18`** | `6.97 s` | `54.4%` | `9.0°` | `1.00×` | **D+ — Animate `L2` + Trim + Unwrap** |
| **21** | 12 | **The Crest** | 2P Shoot | 4 | 5 | 3 | 6 | 4 | 3 | 4 | 4 | 2 | 7 | 3 | **`4.09`** | `4.10 s` | `42.3%` | `5.0°` | `1.60×` | **D+ — Fix 2 Cam Bugs + Shake/Roll** |
| **22** | 15 | **Royal Crest** | 3P Shoot | 4 | 3 | 4 | 4 | 4 | 4 | 2 | 5 | 5 | 7 | 3 | **`4.09`** | `5.26 s` | `31.6%` | `14.0°` | `1.73×` | **D+ — Fix `L2`/`L3` Rigs + Rewinds** |
| **23** | 28 | **The Garrison** | 3P Block | 4 | 5 | 5 | 4 | 2 | 2 | 3 | 4 | 4 | 6 | 3 | **`3.82`** | `8.84 s` | `26.7%` | `5.5°` | `1.00×` | **D — Fix Double-Ascent + Trim `3.5 s`** |
| **24** | 26 | **Waga Ashimoto e** | 1P Block | 5 | 4 | 5 | 5 | 2 | 1 | 4 | 4 | 3 | 5 | 3 | **`3.73`** | `6.84 s` | `63.9%` | `3.5°` | `1.28×` | **D — Eliminate `63.9%` Dead + Roll** |
| **25** | 04 | **Zeal Beyond** | 1P Shoot | 4 | 4 | 3 | 4 | 3 | 3 | 4 | 3 | 3 | 6 | 3 | **`3.64`** | `8.19 s` | `22.0%` | `3.0°` | `1.00×` | **D — Overhaul Kick/Roll/Shake** |
| **26** | 14 | **Raiou Inferno** | 3P Shoot | 3 | 6 | 3 | 4 | 2 | 2 | 4 | 4 | 2 | 7 | 3 | **`3.64`** | `10.20 s` | `9.7%` | `8.5°` | `2.82×` | **D — Overhaul Pacing/Kick/Cam** |
| **27** | 08 | **Raiga** | 1P Shoot | 3 | 5 | 3 | 4 | 2 | 2 | 3 | 3 | 5 | 6 | 3 | **`3.55`** | `8.00 s` | `32.1%` | `13.5°` | `2.47×` | **D — Overhaul Kick/Dead Space/SE** |
| **28** | 25 | **Goose Cannon** | 1P Block | 3 | 3 | 5 | 4 | 2 | 2 | 2 | 4 | 3 | 7 | 3 | **`3.45`** | `9.47 s` | `26.5%` | `3.1°` | `1.94×` | **D — Overhaul `L2` + `757°` Snap** |
| **29** | 31 | **Seven Seed Burn** | 1P Catch | 3 | 4 | 5 | 3 | 2 | 2 | 2 | 4 | 3 | 6 | 3 | **`3.36`** | `9.08 s` | `62.5%` | `4.5°` | `1.52×` | **D — Trim `4.5 s` + Fix 3 Teleports** |
| **30** | 02 | **Resonance** | 1P Shoot | 2 | 3 | 2 | 4 | 3 | 3 | 5 | 2 | 3 | 4 | 2 | **`3.00`** | `7.93 s` | `18.1%` | `10.0°` | `1.00×` | **F — Full Kick & Pacing Rebuild** |
| **31** | 10 | **Dark Legacy** | 1P Shoot | 2 | 3 | 1 | 3 | 2 | 2 | 3 | 1 | 3 | 6 | 2 | **`2.55`** | `7.11 s` | `33.8%` | `7.5°` | `1.46×` | **F — Full Kick, Ball & Cam Rebuild** |
| — | — | **31-Move Mean** | **All** | **4.94** | **5.58** | **4.84** | **5.42** | **3.90** | **3.94** | **4.65** | **4.81** | **4.32** | **6.58** | **4.35** | **`4.85`** | **`7.26 s`** | **`28.8%`** | **`9.9°`** | — | **Target for Vanilla Parity: `≥ 7.50`** |

*\*Note: `Death Bloom` (`36.3%`) and `Koutei Penguin R` (`63.3%`) `BodyLow` figures include intentional offstage `L1` hiding during partner/projectile cuts and do not represent on-camera statue freezes.*
