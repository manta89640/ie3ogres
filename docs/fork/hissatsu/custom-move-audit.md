# Custom move review after the December 30 animation pass

**Reviewed revision** `736a39107` against `96ad90b30` on `custom-moves`. The tables below describe those two revisions.

## Follow-up on four moves

Dark Legacy holds a steady stance as the five voids open. The ball contracts evenly at impact and the beam settles to a constant width. The original five sound cues are back, with the landing aligned to the current animation. The Crest's gold trail curves into the ball across all five layers.

Gehenna and Ultima project three lightning bolts from the glove into the giant wrist. The camera keeps both ends visible during the hold. Gehenna's crater rises once, with debris moving above the settled rim. Ultima uses a 256×128, 32-color aurora texture.

The staging suite has 13 checks including trail contact, crater height, both hand connections and the timing of Ultima’s catch rings. The rings start on the first effect frame after the giant hand disappears. The lightning tests use the medium player rig that drives the shared effects. The melonDS review included the four main moves, The Crest's alternate shot and both keeper failures.

Gehenna and Ultima scroll God Hand's forked lightning texture along three curved strips. The material animation matches God Hand's summon speed, then accelerates at Gehenna's grip or Ultima's impact. The regression test compares the packed texture motion per screen tick with `eff10300001`, accounting for the different playback rates.

## Second review of 15 moves

The 31 main sequences now total 201.32 seconds before loading and fades. The median remains 6.43 seconds. The second review used fresh melonDS recordings of all 15 revised moves and eight alternate outcomes.

* Zeal Beyond and Cross Slide use their original choreography and timing. Twin Raion returns to the original lead-in and keeps the newer dismount.
* Raiou Inferno keeps the lions running through takeoff. Its shot, Dark Legacy and Raiga use their earlier camera paths. Dark Legacy still converts the ball into the beam.
* Both Crest variants now compress the ball by at most 9% along its depth axis. Goose Cannon holds the grooming shot another half-second.
* Castle Wall keeps the support foot planted. Constructionman settles on impact. Fire Pillar holds a steady chamber and The Garrison's helpers turn their heads without rocking their torsos.
* Gehenna holds one angle through the hammer strikes. Ultima follows the summon through contact and into either result.

The second review brought the staging suite to eight checks. It covered the lion run, Crest ball shape, keeper camera transitions and blocking poses on all three body sizes in addition to the original checks.

## First repairs at `fd7dd8a51`

The first repairs brought the 31 primary camera sequences to 197.79 seconds. Their median was 6.43 seconds, with individual durations from 4.00 to 9.43 seconds. These measurements exclude loading and fades. Resonance uses the original 476 screen ticks for its four phrases. Pacific State finishes at Z 536 with a close camera inside the barrel. In Dark Legacy the ball collapses at contact and the beam carries the shot from there.

The 41 checks listed below pass again. Run `.venv/bin/python tools/mods/test_custom_move_staging.py` for four additional checks on the packed field shots, wave chase, beam handoff and timing. The field check follows the last played clip, including alternate commands. Its height and distance limits catch runaway trajectories. Camera framing still needs a visual check.

The melonDS review covered 31 main moves, eight command alternatives, Penguin Glide's second act and all three keeper failures. All 15 main shots were also recorded on the away side at stadium 23. These isolated recordings do not cover every live match transition.

## What went wrong

**The edit removed time from the action itself.** Across the 31 primary sequences, 225.21 seconds became 161.11. The median fell from 7.17 to 5.13 seconds. There are now 193 camera clips in place of 187, with 39 under 600 ms, up from 24. Of the 28 moves that got shorter, 17 lost at least a quarter of their running time. Nineteen now fall between 4.5 and 5.5 seconds, up from five.

The clearest example is **Penguin Glide**. Gemini's own baseline reported zero low-body-motion samples and zero fully still samples. Seven of its eight clips got shorter. The ride, opponent's fall and exit are different pieces of information, and the viewer lost 1.70 seconds across them. **Genjuu Storm** lost a whole shot. **Royal Crest** gives two teammates 333 and 267 ms for their individual shots. These are staging decisions, even if the summary numbers improve.

**Flight speed was increased without budgeting the distance to the set.** Gemini's measured median peak shot speed went from 22.8 to 55.8 units per four screen frames. In several cases the ball now spends the last cut beyond the goal. The shoot animation should hand off to a separate keeper or goal scene while the shot still threatens the goal. Passing the net, exposing the stadium exterior or showing a miss preempts the match result.

| Primary path | Median before | Median now | Camera clips before → now |
|---|---:|---:|---:|
| 15 shots | 7.11 s | 5.60 s | 94 → 97 |
| 5 dribbles | 7.50 s | 5.13 s | 28 → 32 |
| 8 blocks | 6.90 s | 4.90 s | 45 → 44 |
| 3 saves | 8.20 s | 4.87 s | 20 → 20 |

### How this relates to Gemini's critique

[Gemini's original review](../../../custom_ie3_animation_audit.md) describes the **earlier** moves. Sections 4.1 and 4.2 distinguish a held pose, an offstage actor, and an actual freeze. That distinction matters. The earlier telemetry flagged simultaneous player, camera and ball stillness in just four moves, Abbey Road, Goose Cannon, Waga Ashimoto e and The Garrison. It misses repetitive travel and cannot judge whether a beat has landed. Low motion in one player can also coincide with another player, the ball or a creature doing the important work.

The vanilla reference itself gives different medians for solo, pair and trio shots (5.80, 6.67 and 9.07 s). No single duration follows from that evidence. The useful changes to preserve are cleaner cut boundaries, readable anticipation, compression at contact, recoil and removal of actual stalls. Added shake, spin and hair movement are weak substitutes for time to read a pose.

For the next edit, start with the original timing of each action and keep the improved poses where they still connect. Abbey Road's old freeze was roughly 700 ms. That is a specific place to trim. The Garrison's final 2.50 s tableau had room to shorten, but cutting the three introductory portraits at the same time made the defenders harder to recognize. In contrast, Death Bloom needs a spatial repair with no change to its overall rhythm.

## Fix first

1. **Pacific State** loses its subject. The packed leading curl follows the ball at Z minus 2 to within 0.001 units. The ocean mesh ends at Z 605. The ball skips at frame 122 at Z 594 and reaches 617 one frame later. Camera distance grows from 84 at the skip to 250 at frame 135 and 663 at frame 158. The camera-facing sky plane sits 240 units out. The camera sees a receding strip of water and then sky as the subject passes behind the backdrop. In [pacific_state.py](../../../tools/mods/pacific_state.py), bring the skip back into the body of the wave and derive the chase camera from the same curve. Keep the final wake inside the [water and backdrop](../../../tools/mods/pacific_state_art.py) through the fade. Preserve the kick's speed in the first few samples, then cut to a closer tracking view.
2. **The Crest, Royal Crest, Zeal Beyond, Koutei Penguin R, Kaen Ippitsu, Gindan Meteor, Death Bloom and Tempest Break** all show the net crossing the shot, the projectile sailing above it, or continued flight behind it. **Raiou Inferno** exposes the field edge and black space. Restore each shot's earlier usable end position first. Adjust the launch curve, camera and effect together. Never freeze a fast ball at a hard limit. The Crest's [flight equation](../../../tools/mods/the_crest.py) changed from `175t + 18t²` to `520t + 150t²` after the press. Its final cut already starts at Z 934. Trimming only the fade will leave the whole cut outside the play area.
3. **Dark Legacy** has two projectiles in its data. The old ball shrank away as the void took over. The new [ball track](../../../tools/mods/dark_legacy.py) stays full size and leaves at 3.57 s. The beam still starts at 3.83 s on an independent, slower curve. At the end the beam has advanced about 216 units from impact while the ball has gone about 996 and fallen below the field. Restore the absorption or use one shared path. The visible beam masks much of the error.
4. **Contact and sound** need a separate pass. Resonance's bracing wrist sits at Y 5.32–5.89 across the three body sizes against the authored 1.05. Pacific State's right heel starts 2.04 units from the ball center but drifts to 4.22–6.76 by release, outside its original 1.99–2.09 contact band. Re-solve the hand plant and heel drive against the moving ball. Preserve Resonance's continuous turn. Its four packed audio samples last 1.93, 2.13, 2.13 and 1.70 s against new authored spans of 1.67, 1.20, 1.53 and 1.27 s. Pacific State's 4.83 s sample covers less than its 5.27 s authored span. Recheck cue boundaries after picture timing settles.

## Edit list for all 31

Times are authored camera seconds. Clip numbers are zero-based. Suggested changes are editorial judgments. Test each change in isolation, in increments of roughly 100–300 ms. Restore missing actions as complete beats. Avoid stretching the entire sequence or setting a common runtime.

### Shots

Z is the last sample in the played ball clip, rounded to game units. Stage offsets, camera direction, fades and backgrounds affect what is visible. Z alone cannot establish a net crossing.

| Move · command | Before → now (s) | End Z before → now | Finding and next edit |
|---|---:|---:|---|
| Pacific State · 503 | 4.67 → 5.13 | 536 → 1560 | Empty sky at the end. Keep the juggle and board takeoff. Redistribute the 1.50 s chase between the skip and a close barrel view. |
| Resonance · 500 | 7.93 → 5.47 | 758 → 782 | The notes stay with the shot on the abstract stage. Restore the rhythm of the touches and the hand plant before the spin. The turn needs room to follow the footwork. |
| Crown Head · 494 | 4.80 → 4.91 | 90 → 160 | The header reads. A wide field view briefly loses the ball after launch. Reframe the transition into the trail, including the shot block. Leave the header timing alone. |
| Zeal Beyond · 492 | 8.20 → 5.63 | 450 → 1050 | The beam clears the bar at Y 62 and continues into the stands. Restore some of the opening stare and charge, formerly 1.43 s and now 0.57 s for the first shot. Remove only repeated hovering. |
| Gindan Meteor · 490 | 7.38 → 5.64 | 285 → 690 | Netting flashes through the descent. The ball ends at Y −20.3. Green field also intrudes on the planet view. Reframe the space shot and let the apex register before a shorter dive. |
| Multiply Drive · 489 | 6.86 → 5.83 | 522 → 680 | The equation sequence reads. The 0.32 s last view jumps from the plotted arc into an extreme close-up. Keep the doubling rhythm and let the final result register. No clear net crossing in this view. |
| Kaen Ippitsu · 483 | 6.20 → 5.20 | 452 → 805 | The fire stroke arcs over the crossbar and away, including the chain. Re-aim the curve and restore the brush wind-up. Preserve the fast stroke. |
| Raiga · 477 | 8.00 → 5.53 | 404 → 966 | The lion-to-lightning conversion fell from 1.87 to 0.80 s. The trailing bolts obscure the shrinking head against the goal. Restore the conversion in stages and shorten the path. A net crossing is hard to isolate. |
| Death Bloom · 475 | 5.97 → 5.97 | 476 → 835 | Net bars pass between camera and flower before the bloom. Keep the existing timing and heel strike. Re-anchor the root chase and bloom on the near side of the goal. |
| Dark Legacy · 470 | 7.11 → 5.60 | 4 → 999 | The beam dominates the right edge while the live ball outruns it. Restore the absorption handoff and give the five swirls time to converge. The old Z is the hidden ball. |
| Koutei Penguin R · 484 | 7.17 → 6.03 | 455 → 1492 | Penguins escort the shot past the goal into black space and the stadium perimeter. Keep the group visible in one field-relative tracking shot. Protect the receiver's setup. |
| The Crest · 466 | 4.10 → 3.40 | 504 → 1836 | The ball goes through the mesh and flies along the wall in both versions. Rebuild the shared finish and give the synchronized approach and combined press more time. |
| Tempest Break · 496 | 8.82 → 6.65 | 523 → 1090 | The vortex crosses the net and continues outside. The last two partner exchanges are condensed. Let each redirect show its receiver before the next cut. Keep the final strike quick. |
| Raiou Inferno · 487 | 10.20 → 6.80 | 458 → 1280 | Field edge and black space replace the stadium behind the fireball. Restore the pass, lion convergence and aerial strike as separate beats. Preserve the shorter run-in. |
| Royal Crest · 467 | 5.27 → 3.90 | 449 → 998 | Net fills the camera as the crest travels through. Restore the 0.63 and 0.53 s individual setups before the joined kick, now 0.33 and 0.27 s. Keep the strike simultaneous. |

### Dribbles

| Move · command | Before → now (s) | Finding and next edit |
|---|---:|---|
| Penguin Glide · 499 | 6.66 → 4.96 | The whistle, dive and wrong-footed defender come in rapid succession. Restore the glide past the defender and some of the old 1.10 s exit, now 0.61 s. Keep the abrupt fall. |
| Miniature Heaven · 481 | 7.50 → 5.13 | Black areas appear at the sides of the temple as the camera rolls. Give the backdrop more coverage. Let the defender notice the change of location before tipping back, while keeping the white transition short. |
| Raion · 468 | 8.47 → 5.33 | All six shots now last 0.83–0.97 s. The ball entering the jaws and returning to the runner need more space than the collision. Keep the impact short and linger on those two transfers. |
| Twin Raion · 486 | 10.00 → 5.40 | Every cut got shorter. Reinstate the paired approach, dismount and ball recovery. Keep one complete gallop cycle and remove repeated cycles and idle standing after the landing. |
| Abbey Road · 485 | 6.05 → 4.99 | The old simultaneous freeze justified a cut. Preserve the new motion. The transition from the trio's run to the crossing is now six clips in place of three. Let the formation settle before the synchronized walk and hold the last stride. |

### Blocks

| Move · command | Before → now (s) | Finding and next edit |
|---|---:|---|
| Genjuu Storm · 491 | 10.87 → 5.17 | [Cut 03 ends at 106 and 05 starts at 171](../../../tools/mods/genjuu_storm.py). The [eye glint](../../../tools/mods/genjuu_storm_art.py) at 151 and its sound are skipped entirely. Restore a short eye insert, the crest of the surge and the greeting. Only three keyed intervals remain after GREET at 290. Trim the old orbit where it repeats. |
| Constructionman · 488 | 6.97 → 5.10 | The brick assembly and face reveal nearly run together. Give the face and raised boot separate holds. Preserve the quick stomp and shorten only the dust after the opponent lands. |
| Castle Wall · 482 | 5.53 → 4.43 | Impact and rebound are clear in both paths. Give the defender's planted stance and first row of rising stones a little more time. Leave the rubble recovery compact. |
| Fire Pillar · 480 | 5.33 → 4.53 | Opening falls from 1.53 to 0.90 s. Show the foot tracing the ignition before the column rises. The shot-block ball is swallowed by the column, so keep its leading edge visible at impact. |
| Goose Cannon · 479 | 9.47 → 5.20 | The reveal, blast and recoil work. The final salute and cat landing share only 0.70 s. Restore the gag and a short aiming pause. Keep the old empty wait and repetitive run out. |
| Waga Ashimoto e · 478 | 6.83 → 4.83 | The fall and boot trap read. Halving the final 3.20 s hold is defensible. Let the butterfly reveal settle before fading and keep the planted foot steady. |
| Cross Slide · 495 | 5.30 → 4.77 | The crossing slides, deflection and recovery remain clear. Keep the 0.27 s impact insert. Restore a fraction of the two-player run-up if the defenders are hard to distinguish. Low priority. |
| The Garrison · 473 | 8.83 → 4.97 | Three portraits flash by in 0.93 s total. Give each defender time to finish turning and show the gate reaching full height. Retain the single rise and shorter aftermath. Check the motion file budget before adding keys. |

### Keepers

| Move · command | Save before → now (s) | Goal before → now (s) | Finding and next edit |
|---|---:|---:|---|
| Gehenna the Hand · 493 | 8.20 → 4.93 | 7.57 → 5.43 | The first five shots are each 0.43–0.53 s. The fiery hand is cropped at the top and the drilling effect hides the ball. Hold the open silhouette, then show resistance and a distinct stop or breakthrough. |
| Ultima Hand · 474 | 7.47 → 4.80 | 5.47 → 4.60 | The hand closes clearly. The transfer to the keeper and final presentation get little time. Restore a controlled squeeze and the reveal in the save. On failure, show the ball leaving the shards before the keeper falls. |
| Seven Seed Burn · 469 | 9.07 → 4.87 | 7.60 → 4.77 | The summon, convergence and catch lost their spacing. Give the seven seeds time to form a readable ring and separate the collapse from the keeper's recoil. Keep the shorter initial wait. On a goal, the burst hides the ball's exit. |

## Coverage and verification

- Matched all 31 command IDs to the pre/post reports and sampled the saved melonDS footage for each main move at four frames per second, with denser review of suspect finishes. Reviewed the late frames against exported tracks. The visual findings describe stadium 3 on the home side. They do not establish behavior on every pitch, body size, side or live match transition.
- Built the mod ROM and recorded the eight command-table alternatives in melonDS, plus Penguin Glide's separate act 109681 and all three keeper failures. The Crest and Kaen Ippitsu reproduce their main-path errors. Crown Head keeps the field cut. The five defensive alternatives reach their impact or power-down scenes. Penguin Glide's separate act follows the same rapid sequence.
- To reproduce, use `.venv/bin/python tools/mods/test_hissatsu_debug.py /tmp/crest.mp4 --cmd 466 --stadium 3 --caster 485 --partner1 3844 --home-wear 561 --tail-frames 24`. Add `--variant 1 --outcome 1` for shot blocks, use outcome 2 for the chain, and use 2 or 0 for keeper save or goal.
- For each path, follow the played `op_3048` camera clips in the act script and sum `(end − start) / (60 × speed)` from the camera CTB. These times exclude loading, fade overhead and recording padding. Computing before rounding accounts for small differences from Gemini's reports. Check the matching ball CTB's last played sample against its NSBCA. Some files contain unused keys and alternate paths after the main ending.
- The two empirical baselines from Gemini are its vanilla study of 346 moves and the custom critique linked above. The old and new measurements were cross-checked against each revision's camera clips. The peak-speed and inactivity comparisons use Gemini's saved telemetry. No audio listening judgment is implied by the sample lengths.

### Regression checks

Ran every top-level `test_*` function independently in the five modules below against the same revision's generators and files. Before the pass **41/41 passed**. After it **26/41 passed**. Each function stops at its first failure, so these counts are a lower bound on broken assertions. Some encode superseded edit choices.

| Module in tools/mods | Failed / total | What needs attention |
|---|---:|---|
| test_pacific_state.py | 6 / 9 | Bank length, breaker shape, lift boundary, missing sixth clip, strike duration, whirl fade. Several assertions assume six cuts. Recheck geometry and visibility independently. |
| test_resonance.py | 4 / 10 | Charge growth, deleted speed helper, support height and audio phrase lengths. The helper failure is a stale test. |
| test_penguin_glide.py | 3 / 8 | Total time, dive and exit. The 102.7-unit eye jump is at the 50→51 cut boundary. The dive spans 33.78 screen frames against the old minimum of 34. Neither proves a mid-shot glitch. |
| test_the_garrison.py | 1 / 2 | All three player tracks exceed the 86,016-byte ceiling at 96,888, 95,480 and 95,064 bytes. Both debug paths completed. Confirm headroom with mixed body sizes. |
| test_hissatsu_goals.py | 1 / 12 | Raiou Inferno's bolt1 scroll rate differs from its impact counterpart. The separate keeper and net clearance checks passed. They do not inspect the preceding shoot scene. |

### Acceptance for the next pass

Compare side by side at normal speed before looking at slow motion. Mark the first readable anticipation, contact, release and recovery. Trim a few frames only where that information repeats or waits. For timing-only changes keep contact poses, camera cuts, effect peaks, sound triggers and fades synchronized. For shots, verify ball, camera and effect together through the last visible frame and then play the keeper or goal transition. Repeat on the other side and an open stadium. Revisit outdated assertions only after the new behavior is verified.
