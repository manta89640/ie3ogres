# Pacific State water timing

Tsunami Boost starts one sequence before the first camera clip. Its eight notes carry across camera changes. The opening swell grows for over half a second before its loudest point. The foam, contact, release and tube have separate attacks. Pacific State uses those eight sounds with shorter intervals to fit its faster animation.

## Measuring Tsunami Boost

[Act 100450](../../files/data_iz/script/act/act00100450.act) loads `3D_0450` and calls `play_se 2, 1` once. The bank's SED sequence waits five ticks and plays eight notes. Its waits are 85, 102, 177, 88, 125, 70, 53 and 105 ticks. The SWD instrument maps these notes in order to samples 0 through 7 at 32728 Hz. The [DSE event reference](https://projectpokemon.org/home/docs/mystery-dungeon-nds/dse-smdl-format-r13/) describes the note and wait encoding.

I matched the decoded samples against the left channel of a melonDS capture with command 263 and caster 2404. The measured rate is 96 ticks per second. All eight starts fall within 0.3 video frames of a common clock. The last sample continues into the fade.

The table uses zero-based video frames at 59.8261 Hz. The first one is the first frame saved by `tools/mods/test_hissatsu_debug.py`. The mesh key is the value of `NNSG3dAnmObj.frame` on the nearest emulator frame, read through the two effect animation resources. The renderer can present a change a few frames later. Peak means the loudest 10 ms window in the isolated sample. Sound names describe what I heard.

| Sample | Sequence tick | Video start / peak | Mesh key at start | Mesh motion and visible action |
| --- | ---: | ---: | ---: | --- |
| 0 · Incoming swell | 5 | 70.7 / 105 | 2.5 | The opening sea advances. The vertical scale of `nami_sea5` grows from 11.5 at key 2 to 26.4 at 11. |
| 1 · Breaking water | 90 | 123.3 / 143 | 15.5 | `nami_awa12` switches on at 16. Its local height rises from −24.1 to −3.4 by 19. The crash peaks after the spray starts. |
| 2 · Sustained wash | 192 | 187.2 / 211 | 32.5 | The rider enters over `nami_sea2`. The wash continues as the camera reveals the full face and the rider climbs. |
| 3 · Crest spray | 369 | 297.2 / 313 | 60 | The rider reaches the lip. The depth scale of `nami_awa2` grows from 8.2 to 10 between keys 60 and 64. |
| 4 · Rising sweep | 457 | 352.4 / 377 | 74 | The rider leaves the foam and rotates. The ring on `Material19` is visible over keys 76–81. |
| 5 · Contact | 582 | 430.3 / 436 | 93.5 | The three radial meshes on materials 24–26 turn on at 92. The compressed ball stays at the foot. |
| 6 · Release | 652 | 474.0 / 475 | 104.5 | The radial mesh depth passes through zero at key 104. The ball starts moving away as the water opens. |
| 7 · Tube rush | 705 | 506.7 / 518 | 114 | The two tube meshes on materials 30 and 32 start at 111. Their local Z crosses from −4.9 at key 114 to 117.4 at 116. |

The source meshes, joint keys and material alpha tracks are in [effect 1](../../files/data_iz/effect3d/eff/eff10045001.pac) and [effect 2](../../files/data_iz/effect3d/eff/eff10045002.pac). The four clip ranges are 1–26, 27–69, 70–110 and 111–123 at quarter speed. The table describes measured timing relationships. The game does not trigger samples by querying mesh positions.

## Applying the timing to Pacific State

[The move generator](../../tools/mods/pacific_state.py) keeps the sustained wash under the break and uses the shorter rising sweep for the rotation. The eight source sounds share one 4.2-second surf track. Triggering them independently caused the music to stop 2.1 seconds into the phrase during a test capture. The final bank keeps the music, surf, flick, tap and strike on five separate cues.

Pacific State advances at half speed. The effect keys skip ahead at the later clip boundaries. `surf_frame` subtracts those skipped intervals before converting keys to sample offsets. The table gives the estimated peak in the full debug recording, calculated from the recorded onset of the packed surf cue and each isolated layer's strongest 10 ms window. A frame is about 17 ms. The two captures have different starting frames.

| Sample | Animation start key | Video peak | What to watch |
| --- | ---: | ---: | --- |
| 0 · Swell | 16 | 146 | The grass changes to the blue sea and sleeve at frame 147. |
| 2 · Wash | 39 | 181 | The floor rolls under the deck. The wash continues under takeoff. |
| 1 · Break | 48 | 191 | The face rises and the first plumes peel away. |
| 3 · Spray | 62 | 217 | The deck throws spray as the player lifts off. |
| 4 · Curl | 70 | 233 | The crest pitches over the rotating player. |
| 5 · Burst | 87 | 255 | The ball flattens into the heel and the impact rays expand. |
| 6 · Launch | 93 | 262 | The ball clears the boot and leaves a pressure ring. |
| 7 · Tube | 111 | 309 | The ball skims the sea. The rush continues as the wake widens into the tube. |

### Rechecking the mix

Run `.venv/bin/python tools/mods/test_pacific_state.py` to rebuild the surf in memory, compare the packed audio, check the layer peaks and verify the sample budget. For listening tests, capture both commands with the same caster and the same ROM.

```sh
.venv/bin/python tools/mods/test_hissatsu_debug.py build/boost.mp4 --cmd 263 --caster 2404 --tail-frames 0
.venv/bin/python tools/mods/test_hissatsu_debug.py build/pacific.mp4 --cmd 503 --caster 2404 --tail-frames 0
```

Check the full music phrase through the release. For a different load time or player size, measure relative to the first visible sea frame. Keep the two impact sounds separated so the kick has a clear contact and follow-through.
