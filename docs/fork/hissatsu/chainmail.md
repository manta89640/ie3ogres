# Chainmail · チェインメイル

**Earth (山) · two-player dribble · 38 TP · 56 power · 10% base foul rate**

Great Valley’s Sanzou and Leo can demonstrate it. The Argentina shop sells manual 876 for 3,800 points beside Resonance. It teaches command 509, replacing Switchback in the same slot. Existing squad learnsets stay intact.

## A one-two with a missing jump

The [IE3 move catalogue](moves.md) has two Earth dribbles for a pair, じごくぐるま and ニニンサンキャク. Chainmail splits the pair across the defender. The lob, the long run around the outside and the short return draw Great Valley’s V. The defender supplies the trick’s rhythm by crouching for a jump that never leaves the ground.

The gold links around the clap cut to the defender rushing under the ball. A steel chain pins each ankle to the pitch as the boot lands. The defender pushes up against them as the ball sails overhead. Two more pairs close in at the shoulders and waist while the attackers get away.

## Six cuts

| Animation frames | Staging |
| --- | --- |
| 0–34 | Track the approach from the side and drop low enough to separate the feet. The lead plants the left boot and scoops the ball up with the right instep at 24. The ball carries ordinary backspin and has no trail or contact light. |
| 35–59 | The banner slides in. The shoulders wind back and the elbows open. The camera pushes in and settles on the hands as they meet at chest height on 48. A dry clap marks contact. Fourteen gold links appear around the hands one key later and fade as the palms separate. The palms stay together through key 55, then open into the first stride. |
| 60–80 | The defender closes in with eyes on the lob. The left boot hits the pitch at 64, the right at 67. Four links snap taut on each landing. The defender drives up against the chains on 72 as the ball crests just overhead. The lead takes the outside lane. |
| 81–113 | The ball accelerates down to the partner’s left instep at 93, half a second after the apex. The partner cushions the drop and strides into the bounce. |
| 114–145 | Both players face upfield. The partner plants the right foot and uses the outside of the left instep to pass diagonally forward on 121. The lead takes it into stride with the right boot on 133. Between them the defender twists against the ankle chains and looks down. |
| 146–230 | A chain catches the left shoulder on 157. The defender throws out the free arm, pulls back and gets yanked the other way on 171. The knees buckle. A last effort to stand gives way as the waist chains cinch on 186 and the banner slides out. The defender reaches for the ground and hits the dirt on 200. A last wave travels back down the links before they settle in the dust. |

The six cuts advance 11 animation keys every 16 ticks, giving about 5.6 seconds of action. The ball rolls ahead of the approaching boot and slows through the plant. The lead settles onto both feet for the clap and leans into the run. From the cut to the defender through the partner’s first touch, the ball travels at a constant forward speed along a parabolic arc.

The close-up uses [Animation Mentor’s staging guidance](https://www.animationmentor.com/blog/staging-the-12-basic-principles-of-animation/) to keep the hands centered. The return uses the [outside-foot pass described by England Football](https://learn.englandfootball.com/articles-and-resources/coaching/resources/2023/Different-passing-techniques-in-football). The partner can redirect the ball while keeping the shoulders facing upfield.

The bank has 16 sounds and the act triggers 32 cues. Two running steps and a heavier plant set up the kick. A single clap starts the metal sounds. Each pull has a scrape, an abrupt low impact and a falling rattle. The steel layers come from the original Sound Foley take in `tools/mods/chainmail_steel.wav`, converted to mono at 22,050 Hz.

## Build and verification

Run `.venv/bin/python tools/mods/chainmail.py` to regenerate ACT 109570, the three body tracks, camera and ball tracks, four effect packs, lettering, bank `3D_9570` and the manual. Run `.venv/bin/python tools/mods/test_chainmail.py` and `make` on `custom-moves`.

The motion tests sample the body, face, hair and boots of all three players against the moving ball at quarter-key intervals through the interception and around the four touches. The palms meet relative to each player's shoulders. The open center of the gold chain keeps the contact visible on all three body sizes. The ring and restraints use the medium skeleton as their common reference. Test the three casts at stadium 23 with home wear 561.

| Size | Lead | Partner | Defender |
| --- | --- | --- | --- |
| Small | メイジ 3898 | ろぼてくす 3769 | くりまつ 5 |
| Medium | さんぞう 3844 | レオ 3802 | はんだ 6 |
| Large | よろい 485 | ライオン 65 (guest) | かべやま 3 |
