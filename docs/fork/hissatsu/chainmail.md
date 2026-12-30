# Chainmail · チェインメイル

**Earth (山) · two-player dribble · 38 TP · 56 power · 10% base foul rate**

Great Valley’s Sanzou and Leo can demonstrate it. The Argentina shop sells manual 876 for 3,800 points beside Resonance. It teaches command 509, replacing Switchback in the same slot. Existing squad learnsets stay intact.

## A one-two with a missing jump

The [IE3 move catalogue](moves.md) has two Earth dribbles for a pair, じごくぐるま and ニニンサンキャク. Chainmail splits the pair across the defender. The lob, the long run around the outside and the short return draw Great Valley’s V. The defender supplies the trick’s rhythm by crouching for a jump that never leaves the ground.

The gold links around the clap lead straight into a view of two steel chains already stretched tight between the ankle cuffs and the pitch. The defender pushes up against them as the ball sails overhead. Two more pairs close in at the shoulders and waist while the attackers get away.

## Six cuts

| Animation frames | Staging |
| --- | --- |
| 0–34 | Track the approach from the side and drop low enough to separate the feet. The lead plants the left boot and scoops the ball up with the right instep at 24. The ball carries ordinary backspin and has no trail or contact light. |
| 35–59 | The banner slides in. The shoulders wind back and the elbows open. The camera pushes in and settles on the hands as they meet at chest height on 48. A dry clap marks contact. Fourteen gold links appear around the hands one key later and fade as the palms separate. The palms stay together through key 55, then open into the first stride. |
| 60–98 | In profile, the defender sinks at 69 and tries to spring up for the trap at 78. Four short links on each cuff hold the boots down throughout the attempt. A metallic jerk cuts through the pause as the ball clears the defender and the lead takes the outside lane. |
| 99–131 | The partner runs in from wide. The lob drops clear of the shoulder onto the left instep at 111. The ball bounces once as the partner strides forward. |
| 132–163 | Both players face upfield. The partner plants the right foot and uses the outside of the left instep to pass diagonally forward on 139. The lead takes it into stride with the right boot on 151. Between them the defender twists against the ankle chains and looks down. |
| 164–248 | A chain catches the left shoulder on 175. The defender throws out the free arm, pulls back and gets yanked the other way on 189. The knees buckle. A last effort to stand gives way as the waist chains cinch on 204 and the banner slides out. The defender reaches for the ground and hits the dirt on 218. A last wave travels back down the links before they settle in the dust. |

The six cuts advance 11 animation keys every 16 ticks, giving about six seconds of visible action. The ball rolls ahead of the approaching boot and slows through the plant. The lead settles onto both feet for the clap and leans into the run.

The close-up uses [Animation Mentor’s staging guidance](https://www.animationmentor.com/blog/staging-the-12-basic-principles-of-animation/) to keep the hands centered. The return uses the [outside-foot pass described by England Football](https://learn.englandfootball.com/articles-and-resources/coaching/resources/2023/Different-passing-techniques-in-football). The partner can redirect the ball while keeping the shoulders facing upfield.

The bank has 16 sounds and the act triggers 32 cues. Two running steps and a heavier plant set up the kick. A single clap starts the metal sounds. Each pull has a scrape, an abrupt low impact and a falling rattle. The steel layers come from the original Sound Foley take in `tools/mods/chainmail_steel.wav`, converted to mono at 22,050 Hz.

## Build and verification

Run `.venv/bin/python tools/mods/chainmail.py` to regenerate ACT 109570, the three body tracks, camera and ball tracks, four effect packs, lettering, bank `3D_9570` and the manual. Run `.venv/bin/python tools/mods/test_chainmail.py` and `make` on `custom-moves`.

The motion tests sample the body, face, hair and boots of both attackers against the moving ball at quarter-key intervals around the four touches. The palms meet relative to each player's shoulders. The open center of the gold chain keeps the contact visible on all three body sizes. The ring and restraints use the medium skeleton as their common reference. Test the three casts at stadium 23 with home wear 561.

| Size | Lead | Partner | Defender |
| --- | --- | --- | --- |
| Small | メイジ 3898 | ろぼてくす 3769 | くりまつ 5 |
| Medium | さんぞう 3844 | レオ 3802 | はんだ 6 |
| Large | よろい 485 | ライオン 65 (guest) | かべやま 3 |
