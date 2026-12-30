# Chainmail · チェインメイル

**Earth (山) · two-player dribble · 38 TP · 56 power · 10% base foul rate**

Great Valley’s Sanzou and Leo can demonstrate it. The Argentina shop sells manual 876 for 3,800 points beside Resonance. It teaches command 509, replacing Switchback in the same slot. Existing squad learnsets stay intact.

## A one-two with a missing jump

The [IE3 move catalogue](moves.md) has two Earth dribbles for a pair, じごくぐるま and ニニンサンキャク. Chainmail splits the pair across the defender. The lob, the long run around the outside and the short return draw Great Valley’s V. The defender supplies the trick’s rhythm by crouching for a jump that never leaves the ground.

The first clue is a metal sound at the top of that effort. Keep the camera on the ball. Only when the two attackers meet again can the viewer see what caught the defender. The six chains spread in pairs like the rows of links in a shirt of mail.

## Six cuts

| Animation frames | Staging |
| --- | --- |
| 0–34 | Track the approach from the front, then sweep low. The lead plants the left boot and scoops the ball up with the right instep at 24. The ball carries ordinary backspin and has no trail or contact light. |
| 35–59 | The banner slides in. The shoulders wind back and the elbows open. The palms accelerate inward and meet at chest height on 48. A dry clap marks contact. Fourteen gold links appear around the hands one key later and fade as the palms separate. The hands recoil straight into the first running stride. |
| 60–98 | In profile, the defender sinks at 69 and tries to spring up for the trap at 78. The boots stay planted. A metallic jerk cuts through the pause as the ball clears the defender and the lead takes the outside lane. |
| 99–131 | The partner cushions the descending ball on the right foot at 111, lets it bounce once, then opens the hips across the pitch. |
| 132–163 | Look back along the run. The partner plays a short square pass on 139 and the lead takes it forward on 151. Two slack ankle chains are now visible between them. |
| 164–248 | The first chain snaps taut on 175 and wrenches the left shoulder sideways. The second pulls the defender back the other way on 189. The knees buckle. The banner slides out as the waist chains cinch on 204. The defender braces, then hits the dirt on 218. A last wave travels back down the links before they settle in the dust. |

The six cuts advance 11 animation keys every 16 ticks, giving about six seconds of visible action. The ball rolls through the plant. Both kickers load the hip over the left boot, lead with the right thigh and unfold the knee through contact. The lead scoops upward while the partner pivots into a low square pass. The lead settles onto both feet for the clap and leans into the run.

The bank has 16 sounds and the act triggers 32 cues. Two running steps and a heavier plant set up the kick. A single clap starts the metal sounds. Each pull has a scrape, an abrupt low impact and a falling rattle. The steel layers come from the original Sound Foley take in `tools/mods/chainmail_steel.wav`, converted to mono at 22,050 Hz.

## Build and verification

Run `.venv/bin/python tools/mods/chainmail.py` to regenerate ACT 109570, the three body tracks, camera and ball tracks, four effect packs, lettering, bank `3D_9570` and the manual. Run `.venv/bin/python tools/mods/test_chainmail.py` and `make` on `custom-moves`.

The palms meet relative to each player's shoulders. The open center of the gold chain keeps the contact visible on all three body sizes. The ring and restraints use the medium skeleton as their common reference. Test the three casts at stadium 23 with home wear 561.

| Size | Lead | Partner | Defender |
| --- | --- | --- | --- |
| Small | メイジ 3898 | ろぼてくす 3769 | くりまつ 5 |
| Medium | さんぞう 3844 | レオ 3802 | はんだ 6 |
| Large | よろい 485 | ライオン 65 (guest) | かべやま 3 |
