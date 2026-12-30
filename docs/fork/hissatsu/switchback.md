# Switchback · スイッチバック

**Mountain (山) · solo shot · 46 TP · 76 power**
Great Valley No. 11, Sanzou, demonstrates the move. The Argentina shop sells manual 876 for 3,800 points, beside Resonance. Anyone who can learn the shot can use it. Sanzou keeps his existing four techniques.

## The keeper's read

Sanzou turns his back on goal and runs the ball out of danger for the keeper. Even the signal is red. The trap is that a mountain train can reverse onto a climbing line without turning around. When the signal drops, only the ball changes direction.

That railway manoeuvre gives Great Valley its own finish. The runner takes the downhill leg of the team's Great V. The ball draws the other leg. Sanzou can sell it particularly well because Crown Head has already taught the keeper to look up.

## Five cuts

| Time in the act | Football and camera | Sound and colour |
| --- | --- | --- |
| 0.00–1.33 s | Track backwards ahead of the rolling ball. The goal shrinks behind Sanzou as he takes the downhill line. | Steel rails appear underfoot. The gaps between pairs of wheel clicks shorten. |
| 1.33–2.30 s | Drop to ankle height. He overtakes the slowing ball, steps over it with his left boot and digs in the right studs. His hips keep moving over the plant. | A high wheel squeal dies away. Grit skips past him in the sudden quiet. |
| 2.30–3.60 s | Open out to a side view. His raised left knee and reclining chest suggest a forward swing. His chest folds over the plant as the heel whips backwards. Keep the right foot down through the high trailing kick. | A bell rings at 2.60 s. The semaphore drops to green at 2.67 s. The heel lands at 2.87 s. Brass light, dust and a moving camera carry the compression until release at 3.10 s. |
| 3.60–4.53 s | Crane up. The steel line continues straight. The ball takes the brass branch across the pitch, low enough to throw a shadow on the sleepers. | The V is visible for one beat. The wheel clicks start again. |
| 4.53–5.93 s | Chase from ahead of the ball as the bend unwinds. The ball rises off the rails and runs at the lens. | Twin streaks peel away under a steam whistle. Cut to the game's normal keeper or goal resolution. |

The times are authored at 30 keys per second. The bend and change of pace are part of the cutscene. Normal solo shot rules resolve the attempt.

## Why this combination

Gemini's vanilla animation analysis measured a 5.8 s median solo shot with four cuts. Its kicking atlas covered 140 shots, with 129 contact estimates in the underlying taxonomy. All ten contacts with forward Z below −0.3 were airborne. Back Tornado already has the reverse silhouette. Horn Train already has the railway theme in a Mountain block. Here the points change what the **foot** has to do.

The older custom audit includes an airborne reverse-facing sample for Pacific State. At revision `9695830c9`, the command table had 20 custom shots including the later Gorgeous Ray. Only two were solo Mountain shots, Crown Head and Gindan Meteor. Both go up. The unused combination was a planted left backheel and a low, curving return.

A locomotive would hide the heel. The signal arm does the acting instead. The track bed uses Gaia's rock texture, the brake throws stock dust, and the sparks pick up the warm edge of the brass rails. The native 256×192 comparison was Horn Train with the same player, uniform and field.

## Build and check

Run `.venv/bin/python tools/mods/switchback.py`, then `make` on `custom-moves`. Run `.venv/bin/python tools/mods/test_switchback.py` and `.venv/bin/python tools/mods/test_midgame_shops.py`. The act is 109570 and the command is 509. Like other commands above 479 it has no separate seen bit in the save binder.

For a [local viewer build](../hissatsu-debug.md), reproduce the home take with the following command.

```sh
.venv/bin/python tools/mods/test_hissatsu_debug.py build/switchback.mp4 --cmd 509 --caster 3844 --home-wear 561 --shirts 11 0 0 0 --stadium 23 --tail-frames 16
```
