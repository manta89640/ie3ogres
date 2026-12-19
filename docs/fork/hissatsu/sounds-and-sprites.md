# Sound Effects (`SEW`), BGM/Jingles (`SAD`) & 2D Sprites Catalog

Every sound effect cue in the hissatsu system, with meaningful names, audio vibe tags, and exact `load_se_bank` / `play_se` usage.
You can **reuse any existing bank & cue** directly in an act script, or **synthesize custom cues** with `hissatsu_kit.install_cue_bank(bank, notes)`.

## 1. Common System Sound Effects (Bank 0 — `play_se 0, <index>`)

Always loaded in Bank 0 (`SY_000`/`SY_001`/`SY_002.SEW`); no `load_se_bank` needed:

| Bank 0 Index | Meaningful Name | Act Script Uses | Role |
|---:|---|---:|---|
| `31` | Hissatsu Activation Whoosh / Chime | 152 | Played at cutscene start on move activation (paired with #32) |
| `32` | Hissatsu Name Banner Cut-In Sting | 152 | Played when the hissatsu name banner slides in (paired with #31) |
| `50` | Special Event / Match Transition Cue | 9 | Played during special match transition cutscenes |
| `51` | Match Crowd / Heavy Impact Cue | 259 | Played on major match/tactics beats and transitions |

## 2. Shared 3D Match Action Sound Effects (`load_se_bank 2, "3D_000"`)

General-purpose football & impact cues reusable in any custom hissatsu or match cutscene:

| Cue Index | Meaningful Name | Role / Where Used |
|---:|---|---|
| `1` | Shared 3D Action Primary Cue | General 3D match event cue |
| `2` | Shared 3D Action Secondary Cue | General 3D match event outcome cue |
| `298` | Goal Crowd Cheer & Celebration Roar | Played right after the ball hits the net in goal scenes (`act00120000/1`) |
| `299` | Goal Whistle / Celebration Fanfare | Played on goal confirmation (`act00120000`, `act00905101`) |
| `300` | Footstep / Sprint Approach | Player running/approaching in basic dribbles, blocks, and shoots |
| `301` | Dribble / Feint Whoosh | Quick dash, feint, or wind-up swoosh paired with #300 |
| `302` | Body Clash / Tackle Contact | Player-to-player collision or duel contact |
| `303` | Ball Impact / Kick / Catch Thud | Standard ball kick, catch glove thud, or deflection impact |
| `304` | Sliding Tackle Ground Skid | Grass/dirt scrape during sliding tackles (`act00010020`) |
| `305` | Power Kick / Keeper Punch Strike | Heavy shoot kick (`act00020000`) or keeper punch (`act00021010`) |
| `306` | Goal Net Rip / Ball Hitting Net | First cue of every goal scored cutscene (`act00120000/1/2`) |
| `307` | Aerial Dive / Leap Whoosh | Diving save, jump, or dodge swoosh (`act00030000/1`) |
| `308` | Landing / Ground Roll / Bounce | Body landing or ball bouncing on turf (`act00030000/1`, `act00040000`) |
| `309` | Header Ball Impact | Head-to-ball strike (`act00020004/5`) |
| `671` | Keeper Save / Deflect Ring | Glove stop / deflection accent (`act00021000`, `act00021010`, `3D_770`) |

## 3. Shared Tactics Sound Effects (`load_se_bank 2, "2D_000"`)

| Cue Index | Meaningful Name | Role / Where Used |
|---:|---|---|
| `1` | Hissatsu Tactics Activation Chime / Swoosh | Played on all 21 hissatsu tactics (`act00400000`–`400021`) |

## 4. All Hissatsu & Event Sound Effect Cues (`load_se_bank 2, "<bank>"`)

Every individual `(bank, cue)` pair used across all hissatsu moves and cutscenes. Keeper moves have separate cues for **Breakthrough / Goal Conceded** vs **Catch / Save Success**; Shoot-Chain and Shoot-Block moves have dedicated variant cues (`#4` / `#5`).

| SE Bank | Cue | Meaningful Sound Name | Audio Vibe | Elem | Cat | Size |
|---|---:|---|---|---|---|---:|
| `3D_000_b` | `295` | Act 121000 — Main Cutscene Soundtrack | action/impact | - | - | - |
| `3D_000_b` | `296` | Act 121000 — Main Cutscene Soundtrack | action/impact | - | - | - |
| `3D_000_b` | `298` | Act 121000 — Main Cutscene Soundtrack | action/impact | - | - | - |
| `3D_000_b` | `304` | Act 121000 — Main Cutscene Soundtrack | action/impact | - | - | - |
| `3D_001` | `310` | Inazuma Drop — Main Cutscene Soundtrack | electric/crackle | Wind | Shoot | 83.4 KB |
| `3D_004` | `320` | Bunshinfeinto — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 82.9 KB |
| `3D_005` | `325` | Gale Dash — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 69.2 KB |
| `3D_006` | `5` | The Wall — Shoot-Block Variant Soundtrack | earth/rumble | Earth | Block | 118.0 KB |
| `3D_006` | `330` | The Wall — Main Cutscene Soundtrack | earth/rumble | Earth | Block | 118.0 KB |
| `3D_007` | `335` | Kira-suraido — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 40.5 KB |
| `3D_008` | `340` | God Hand — Breakthrough / Goal Conceded Soundtrack | holy/chime | Earth | Catch | 119.1 KB |
| `3D_008` | `341` | God Hand — Catch / Save Success Soundtrack | holy/chime | Earth | Catch | 119.1 KB |
| `3D_009` | `345` | Pawa-Shield — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 79.5 KB |
| `3D_009` | `346` | Pawa-Shield — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 79.5 KB |
| `3D_010` | `350` | Twin Boost — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 105.1 KB |
| `3D_013` | `355` | HyakuretsuShot — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 79.0 KB |
| `3D_014` | `360` | Fire Tornado — Main Cutscene Soundtrack | fire/roar, wind/whoosh | Fire | Shoot | 77.4 KB |
| `3D_015` | `365` | Inazuma No. 1 — Main Cutscene Soundtrack | electric/crackle | Wind | Shoot | 47.9 KB |
| `3D_016` | `370` | Tatsumakisenpuu — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 74.4 KB |
| `3D_017` | `375` | Illusion Ball — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 83.1 KB |
| `3D_018` | `380` | KoiruTurn — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 57.3 KB |
| `3D_019` | `385` | Earth Kueiku — Main Cutscene Soundtrack | earth/rumble | Earth | Block | 83.7 KB |
| `3D_020` | `387` | Dragon Crash — Main Cutscene Soundtrack | creature/spirit | Wood | Shoot | 83.8 KB |
| `3D_021` | `389` | Gurene-doShot — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 62.7 KB |
| `3D_022` | `4` | Phantom Shoot — Shoot-Chain Variant Soundtrack | dark/ominous | Wood | Shoot | 49.5 KB |
| `3D_022` | `391` | Phantom Shoot — Main Cutscene Soundtrack | dark/ominous | Wood | Shoot | 49.5 KB |
| `3D_023` | `393` | Kuikudorou — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 44.0 KB |
| `3D_024` | `395` | Nekketsu Punch — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 77.9 KB |
| `3D_024` | `397` | Nekketsu Punch — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 77.9 KB |
| `3D_026` | `399` | Shoot Poketo — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 72.4 KB |
| `3D_026` | `401` | Shoot Poketo — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 72.4 KB |
| `3D_028` | `403` | Death Zone — Main Cutscene Soundtrack | dark/ominous | Wood | Shoot | 121.4 KB |
| `3D_030` | `407` | Puresha-Punch — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 112.3 KB |
| `3D_030` | `409` | Puresha-Punch — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 112.3 KB |
| `3D_032` | `411` | Dash Akuseru — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 52.5 KB |
| `3D_033` | `413` | Hawk Shot — Main Cutscene Soundtrack | creature/spirit | Wind | Shoot | 100.0 KB |
| `3D_034` | `415` | Meteor Ataku — Main Cutscene Soundtrack | cosmic/sci-fi | Fire | Shoot | 112.0 KB |
| `3D_035` | `417` | Snake Shot — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 53.6 KB |
| `3D_036` | `419` | SupininguShoot — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 88.9 KB |
| `3D_037` | `421` | SuiseiShoot — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 94.7 KB |
| `3D_038` | `423` | Rolling Kick — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 76.2 KB |
| `3D_039` | `425` | BunshinShoot — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 126.2 KB |
| `3D_040` | `427` | DainamaitoShoot — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 97.4 KB |
| `3D_041` | `429` | PatoriotoShoot — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 114.8 KB |
| `3D_042` | `431` | Spiral Shot — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 68.1 KB |
| `3D_043` | `433` | Freeze Shot — Main Cutscene Soundtrack | ice/water | Wood | Shoot | 85.2 KB |
| `3D_044` | `435` | Cross Drive — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 89.2 KB |
| `3D_0440` | `1` | Bakunetsu Storm — Main Cutscene Soundtrack | fire/roar, wind/whoosh | Fire | Shoot | 115.8 KB |
| `3D_045` | `437` | Kamikakushi — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 91.9 KB |
| `3D_0450` | `1` | Tsunamibu-suto — Main Cutscene Soundtrack | fire/roar | Wind | Shoot | 135.5 KB |
| `3D_046` | `439` | SaikoShot — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 97.3 KB |
| `3D_0460` | `1` | Death Zone 2 — Main Cutscene Soundtrack | dark/ominous | Wood | Shoot | 129.8 KB |
| `3D_047` | `441` | Condor Daibu — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 83.1 KB |
| `3D_0470` | `1` | Ji Earth — Main Cutscene Soundtrack | earth/rumble | Earth | Shoot | 132.4 KB |
| `3D_048` | `443` | Ran Ball Ran — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 103.2 KB |
| `3D_0480` | `1` | ReinBall-pu — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 90.7 KB |
| `3D_049` | `445` | ToraianguruZ — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 123.2 KB |
| `3D_0490` | `1` | Astro Break — Main Cutscene Soundtrack | cosmic/sci-fi | Wood | Shoot | 89.2 KB |
| `3D_050` | `447` | Dokonjoubato — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 71.3 KB |
| `3D_0500` | `1` | Meteor Blade — Main Cutscene Soundtrack | cosmic/sci-fi, blade/slash | Fire | Shoot | 102.5 KB |
| `3D_051` | `449` | RifurekutobaStar — Main Cutscene Soundtrack | cosmic/sci-fi | Earth | Shoot | 119.3 KB |
| `3D_052` | `451` | Kunfu-hedo — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 85.3 KB |
| `3D_0520` | `1` | Tokachiefubonba- — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 83.4 KB |
| `3D_053` | `453` | ShainDrive — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 69.0 KB |
| `3D_0530` | `1` | Kunfu-ataku — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 104.2 KB |
| `3D_054` | `455` | DibainArrow — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 98.7 KB |
| `3D_055` | `457` | BakuTornado — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 90.1 KB |
| `3D_0550` | `1` | Double Gurene-do — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 100.0 KB |
| `3D_056` | `459` | Ta-zanKick — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 89.0 KB |
| `3D_0560` | `1` | Kurukuruhedo — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 80.0 KB |
| `3D_057` | `461` | God Knows — Main Cutscene Soundtrack | holy/chime | Wind | Shoot | 128.5 KB |
| `3D_0570` | `1` | Reboryu-shonV — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 107.8 KB |
| `3D_058` | `463` | Dragon Tornado — Main Cutscene Soundtrack | wind/whoosh, creature/spirit | Fire | Shoot | 120.3 KB |
| `3D_0580` | `1` | Abisegeri — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 81.8 KB |
| `3D_0580` | `4` | Abisegeri — Shoot-Chain Variant Soundtrack | fire/impact | Fire | Shoot | 81.8 KB |
| `3D_059` | `465` | Tsuchidaruma — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 104.4 KB |
| `3D_0590` | `1` | Dragon Cannon — Main Cutscene Soundtrack | creature/spirit | Fire | Shoot | 84.7 KB |
| `3D_0590` | `5` | Dragon Cannon — Shoot-Block Variant Soundtrack | creature/spirit | Fire | Shoot | 84.7 KB |
| `3D_060` | `467` | Flame Nokazamidori — Main Cutscene Soundtrack | fire/roar | Fire | Shoot | 97.0 KB |
| `3D_0600` | `1` | Dual Strike — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 129.5 KB |
| `3D_061` | `469` | Inazuma Break — Main Cutscene Soundtrack | electric/crackle | Wind | Shoot | 114.6 KB |
| `3D_0610` | `1` | Wolf Legend — Main Cutscene Soundtrack | creature/spirit | Wind | Shoot | 96.2 KB |
| `3D_062` | `471` | The Phoenix — Main Cutscene Soundtrack | fire/roar | Fire | Shoot | 130.5 KB |
| `3D_0620` | `1` | 皇帝Penguin 1 No. — Main Cutscene Soundtrack | creature/spirit | Wood | Shoot | 131.1 KB |
| `3D_063` | `473` | Jigokuguruma — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 77.2 KB |
| `3D_0630` | `1` | Ro-zuSplash — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 85.3 KB |
| `3D_064` | `475` | Heat Takuru — Main Cutscene Soundtrack | fire/roar | Fire | Dribble | 92.2 KB |
| `3D_0640` | `1` | Dokonjoukurabu — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 82.0 KB |
| `3D_065` | `477` | JiguzaguSpark — Main Cutscene Soundtrack | electric/crackle | Wind | Dribble | 86.5 KB |
| `3D_0650` | `1` | NihyakuretsuShot — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 117.9 KB |
| `3D_066` | `479` | Tamanoripiero — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 51.3 KB |
| `3D_0660` | `1` | Gunguniru — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 125.9 KB |
| `3D_067` | `481` | Noroi — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 86.9 KB |
| `3D_068` | `483` | Super Arumajiro — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 72.8 KB |
| `3D_0680` | `1` | Dragon Grand — Main Cutscene Soundtrack | creature/spirit | Earth | Shoot | 109.0 KB |
| `3D_069` | `485` | Dokugirinojutsu — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 88.8 KB |
| `3D_0690` | `1` | Tri-Pegasus — Main Cutscene Soundtrack | creature/spirit | Wind | Shoot | 130.9 KB |
| `3D_070` | `487` | Super Sukyan — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 85.5 KB |
| `3D_070` | `488` | Super Sukyan — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 85.5 KB |
| `3D_0700` | `1` | Inazuma No. 1 Drop — Main Cutscene Soundtrack | electric/crackle | Wind | Shoot | 102.2 KB |
| `3D_071` | `489` | Gorimuchuu — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 83.4 KB |
| `3D_0710` | `1` | Ganimedepuroton — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 85.8 KB |
| `3D_072` | `491` | Boost Glider — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 127.4 KB |
| `3D_073` | `493` | Zanzou — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 82.9 KB |
| `3D_074` | `495` | Mogurafeinto — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 64.0 KB |
| `3D_0740` | `1` | JanpinguThunder — Main Cutscene Soundtrack | electric/crackle | Earth | Shoot | 108.6 KB |
| `3D_075` | `497` | Kamaitachi — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 76.6 KB |
| `3D_076` | `499` | Monki-Turn — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 57.6 KB |
| `3D_0760` | `1` | Eagle BaStar — Main Cutscene Soundtrack | cosmic/sci-fi, creature/spirit | Earth | Shoot | 122.3 KB |
| `3D_077` | `501` | Heaven's Time — Main Cutscene Soundtrack | holy/chime | Wind | Dribble | 122.2 KB |
| `3D_0770` | `1` | Batafuraidori-mu — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 81.5 KB |
| `3D_078` | `503` | Judge Through — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 82.7 KB |
| `3D_0780` | `1` | Universe Blast — Main Cutscene Soundtrack | cosmic/sci-fi | Wood | Shoot | 122.1 KB |
| `3D_079` | `505` | Dash Storm — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 83.5 KB |
| `3D_0790` | `1` | Gaia Break — Main Cutscene Soundtrack | earth/rumble | Earth | Shoot | 115.1 KB |
| `3D_080` | `507` | Moon Saruto — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 74.3 KB |
| `3D_0800` | `1` | Mega NeCrash — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 104.5 KB |
| `3D_0800` | `4` | Mega NeCrash — Shoot-Chain Variant Soundtrack | earth/heavy | Earth | Shoot | 104.5 KB |
| `3D_081` | `509` | Majiku — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 76.8 KB |
| `3D_0810` | `1` | Twin Boost F — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 114.7 KB |
| `3D_082` | `511` | Kumonoito — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 106.9 KB |
| `3D_0820` | `1` | Double Tornado — Main Cutscene Soundtrack | wind/whoosh | Wood | Shoot | 94.1 KB |
| `3D_083` | `513` | Cyclone — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 78.5 KB |
| `3D_0830` | `1` | Atomic Flare — Main Cutscene Soundtrack | fire/roar | Fire | Shoot | 95.4 KB |
| `3D_084` | `515` | FeikuBall — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 58.0 KB |
| `3D_0840` | `1` | SekyuritiShot — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 129.7 KB |
| `3D_085` | `517` | Kagenui — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 78.0 KB |
| `3D_0850` | `1` | Supernova — Main Cutscene Soundtrack | cosmic/sci-fi | Wood | Shoot | 131.7 KB |
| `3D_086` | `519` | Shikofumi — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 83.5 KB |
| `3D_0860` | `1` | Space Penguin — Main Cutscene Soundtrack | cosmic/sci-fi, creature/spirit | Wind | Shoot | 132.6 KB |
| `3D_087` | `5` | Ho-ntorein — Shoot-Block Variant Soundtrack | earth/heavy | Earth | Block | 106.2 KB |
| `3D_087` | `521` | Ho-ntorein — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 106.2 KB |
| `3D_0870` | `1` | Waiba-nCrash — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 120.9 KB |
| `3D_088` | `523` | Hurricane Arrow — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 121.8 KB |
| `3D_0880` | `1` | Waiba-nBlizzard — Main Cutscene Soundtrack | ice/water | Wind | Shoot | 129.4 KB |
| `3D_089` | `5` | Supiningukato — Shoot-Block Variant Soundtrack | wind/whoosh | Wind | Block | 95.3 KB |
| `3D_089` | `525` | Supiningukato — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 95.3 KB |
| `3D_0900` | `1` | Dark Phoenix — Main Cutscene Soundtrack | fire/roar, dark/ominous | Wood | Shoot | 130.8 KB |
| `3D_091` | `529` | Onryou — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 117.6 KB |
| `3D_0910` | `1` | Triple Bu-suto — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 100.2 KB |
| `3D_092` | `531` | Doperugenga- — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 92.6 KB |
| `3D_0920` | `1` | Neo Galaxy — Main Cutscene Soundtrack | cosmic/sci-fi | Fire | Shoot | 124.0 KB |
| `3D_093` | `533` | Kagomekagome — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 76.3 KB |
| `3D_0930` | `1` | AsarutoShoot — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 123.9 KB |
| `3D_094` | `535` | Ha-vesuto — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 68.2 KB |
| `3D_0940` | `1` | God Break — Main Cutscene Soundtrack | holy/chime | Wind | Shoot | 130.8 KB |
| `3D_095` | `5` | SabakinoIron Hammer — Shoot-Block Variant Soundtrack | earth/rumble | Fire | Block | 126.3 KB |
| `3D_095` | `537` | SabakinoIron Hammer — Main Cutscene Soundtrack | earth/rumble | Fire | Block | 126.3 KB |
| `3D_0950` | `1` | Mega Tonhedo — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 89.0 KB |
| `3D_096` | `539` | Mega Kueiku — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 99.7 KB |
| `3D_0960` | `1` | TsuutenkakuShoot — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 89.9 KB |
| `3D_097` | `541` | Blade Ataku — Main Cutscene Soundtrack | blade/slash | Wind | Block | 91.7 KB |
| `3D_0970` | `1` | Northern Impact — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 95.6 KB |
| `3D_098` | `543` | Ushironoshoumen — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 56.5 KB |
| `3D_0980` | `1` | Fire Blizzard — Main Cutscene Soundtrack | fire/roar, ice/water | Wind | Shoot | 106.4 KB |
| `3D_099` | `545` | Yugamukuukan — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 105.4 KB |
| `3D_099` | `546` | Yugamukuukan — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 105.4 KB |
| `3D_0990` | `1` | Crossfire — Main Cutscene Soundtrack | fire/roar | Wind | Shoot | 114.6 KB |
| `3D_100` | `547` | Kaunta-Strike — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 90.1 KB |
| `3D_100` | `548` | Kaunta-Strike — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 90.1 KB |
| `3D_101` | `549` | Go-ruzurashi — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 103.5 KB |
| `3D_101` | `550` | Go-ruzurashi — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 103.5 KB |
| `3D_102` | `551` | Triple Defense — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 123.9 KB |
| `3D_102` | `552` | Triple Defense — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 123.9 KB |
| `3D_103` | `553` | Tornado Catch — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 117.8 KB |
| `3D_103` | `554` | Tornado Catch — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 117.8 KB |
| `3D_104` | `555` | TafunesuBlock — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 104.1 KB |
| `3D_104` | `556` | TafunesuBlock — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 104.1 KB |
| `3D_105` | `557` | Furupawa-Shield — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 118.6 KB |
| `3D_105` | `558` | Furupawa-Shield — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 118.6 KB |
| `3D_106` | `559` | Makiwarichopu — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 98.1 KB |
| `3D_106` | `560` | Makiwarichopu — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 98.1 KB |
| `3D_107` | `561` | Tsumuji — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 131.9 KB |
| `3D_107` | `562` | Tsumuji — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 131.9 KB |
| `3D_108` | `563` | Rocket Kobushi — Breakthrough / Goal Conceded Soundtrack | earth/rumble | Fire | Catch | 127.9 KB |
| `3D_108` | `564` | Rocket Kobushi — Catch / Save Success Soundtrack | earth/rumble | Fire | Catch | 127.9 KB |
| `3D_109` | `565` | WairudoClaw — Breakthrough / Goal Conceded Soundtrack | blade/slash | Earth | Catch | 89.0 KB |
| `3D_109` | `566` | WairudoClaw — Catch / Save Success Soundtrack | blade/slash | Earth | Catch | 89.0 KB |
| `3D_110` | `567` | Giga NtoWall — Breakthrough / Goal Conceded Soundtrack | earth/rumble | Earth | Catch | 127.3 KB |
| `3D_110` | `568` | Giga NtoWall — Catch / Save Success Soundtrack | earth/rumble | Earth | Catch | 127.3 KB |
| `3D_111` | `569` | Kogarashi — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 114.2 KB |
| `3D_111` | `570` | Kogarashi — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 114.2 KB |
| `3D_112` | `571` | Kira-Blade — Breakthrough / Goal Conceded Soundtrack | blade/slash | Wood | Catch | 115.2 KB |
| `3D_112` | `572` | Kira-Blade — Catch / Save Success Soundtrack | blade/slash | Wood | Catch | 115.2 KB |
| `3D_113` | `573` | TsunamiWall — Breakthrough / Goal Conceded Soundtrack | fire/roar, earth/rumble | Wind | Catch | 108.9 KB |
| `3D_113` | `574` | TsunamiWall — Catch / Save Success Soundtrack | fire/roar, earth/rumble | Wind | Catch | 108.9 KB |
| `3D_114` | `575` | Explosive Punch — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 112.1 KB |
| `3D_114` | `576` | Explosive Punch — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 112.1 KB |
| `3D_115` | `577` | Majin The Hand — Breakthrough / Goal Conceded Soundtrack | creature/spirit | Earth | Catch | 126.6 KB |
| `3D_115` | `578` | Majin The Hand — Catch / Save Success Soundtrack | creature/spirit | Earth | Catch | 126.6 KB |
| `3D_116` | `579` | 皇帝Penguin 2 No. — Main Cutscene Soundtrack | creature/spirit | Wood | Shoot | 125.5 KB |
| `3D_117` | `581` | The Galaxy — Main Cutscene Soundtrack | cosmic/sci-fi | Fire | Shoot | 121.9 KB |
| `3D_118` | `583` | KorodoraShoot — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 97.0 KB |
| `3D_120` | `585` | Eternal Blizzard — Main Cutscene Soundtrack | ice/water | Wind | Shoot | 101.6 KB |
| `3D_1240` | `1` | Maboroshidoriburu — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 122.7 KB |
| `3D_1250` | `1` | Toumeifeinto — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 71.7 KB |
| `3D_1260` | `1` | RepuuDash — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 97.5 KB |
| `3D_1270` | `1` | NininSun Kyaku — Main Cutscene Soundtrack | fire/roar | Earth | Dribble | 105.3 KB |
| `3D_1280` | `1` | O-roradoriburu — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 134.4 KB |
| `3D_1290` | `1` | Hitoriwantsu- — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 83.2 KB |
| `3D_1300` | `1` | Dual Pasu — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 107.2 KB |
| `3D_1310` | `1` | Fu-sengamu — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 104.2 KB |
| `3D_1320` | `1` | Purimadonna — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 130.6 KB |
| `3D_1330` | `1` | Arumajirosa-kasu — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 89.8 KB |
| `3D_1340` | `1` | Judge Through 2 — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 132.0 KB |
| `3D_1350` | `1` | Triple Dash — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 83.7 KB |
| `3D_1360` | `1` | Lightning Accel — Main Cutscene Soundtrack | electric/crackle | Fire | Dribble | 82.2 KB |
| `3D_1370` | `1` | Aikidou — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 128.0 KB |
| `3D_1380` | `1` | Mogurashafuru — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 89.4 KB |
| `3D_1390` | `1` | Tatsumakidokugiri — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 72.0 KB |
| `3D_1400` | `1` | Wa-puDrive — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 108.2 KB |
| `3D_1410` | `1` | Meteor Shawa- — Main Cutscene Soundtrack | cosmic/sci-fi | Fire | Dribble | 124.0 KB |
| `3D_1420` | `1` | SazanCross Kato — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 119.8 KB |
| `3D_1430` | `1` | Ribonshawa- — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 97.5 KB |
| `3D_1440` | `1` | Oouchiwa — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 72.0 KB |
| `3D_1450` | `1` | Flame Be-ru — Main Cutscene Soundtrack | fire/roar | Fire | Dribble | 75.3 KB |
| `3D_1460` | `1` | Wo-ta-be-ru — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 75.5 KB |
| `3D_1470` | `1` | Killer Fields — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 103.6 KB |
| `3D_1480` | `1` | Kangaru-Kick — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 70.3 KB |
| `3D_1490` | `1` | NarakuDrop — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 79.4 KB |
| `3D_1500` | `1` | Shiza-su Bomb — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 107.1 KB |
| `3D_1510` | `1` | Ji Ikarosu — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 121.8 KB |
| `3D_1530` | `1` | Wind God's Dance — Main Cutscene Soundtrack | wind/whoosh, holy/chime | Wind | Dribble | 117.8 KB |
| `3D_1540` | `1` | Biguka-do — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 56.1 KB |
| `3D_1550` | `1` | Matador Feint — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 117.7 KB |
| `3D_1560` | `1` | Super Erashiko — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 92.1 KB |
| `3D_1570` | `1` | Eko-Ball — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 109.4 KB |
| `3D_1580` | `1` | Raia-Shot — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 62.4 KB |
| `3D_1590` | `1` | Air Raido — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 121.7 KB |
| `3D_1600` | `1` | Judge Through 3 — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 107.4 KB |
| `3D_1610` | `1` | Doguran — Main Cutscene Soundtrack | fire/impact | Fire | Dribble | 97.5 KB |
| `3D_1620` | `1` | Ｕ Bo-to — Main Cutscene Soundtrack | earth/heavy | Earth | Dribble | 104.4 KB |
| `3D_1630` | `1` | UrutoraMoon — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 93.1 KB |
| `3D_1640` | `1` | EnzeruBall — Main Cutscene Soundtrack | wind/whoosh | Wind | Dribble | 113.9 KB |
| `3D_1650` | `1` | Devil Ball — Main Cutscene Soundtrack | energy/mystic | Wood | Dribble | 107.1 KB |
| `3D_2220` | `1` | Shu-tinguStar — Main Cutscene Soundtrack | cosmic/sci-fi | Fire | Block | 108.4 KB |
| `3D_2220` | `5` | Shu-tinguStar — Shoot-Block Variant Soundtrack | cosmic/sci-fi | Fire | Block | 108.4 KB |
| `3D_2230` | `1` | Ice Ground — Main Cutscene Soundtrack | ice/water, earth/rumble | Wind | Block | 126.2 KB |
| `3D_2240` | `1` | Bunshindifensu — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 100.0 KB |
| `3D_2250` | `1` | Block Sa-kasu — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 72.3 KB |
| `3D_2260` | `1` | Hebi-beibi- — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 131.8 KB |
| `3D_2260` | `5` | Hebi-beibi- — Shoot-Block Variant Soundtrack | earth/heavy | Earth | Block | 131.8 KB |
| `3D_2270` | `1` | The Tower — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 134.4 KB |
| `3D_2270` | `5` | The Tower — Shoot-Block Variant Soundtrack | wind/whoosh | Wind | Block | 134.4 KB |
| `3D_2280` | `1` | FotonFlash — Main Cutscene Soundtrack | fire/impact | Fire | Block | 97.5 KB |
| `3D_2290` | `1` | Gurabiteishon — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 125.5 KB |
| `3D_2290` | `5` | Gurabiteishon — Shoot-Block Variant Soundtrack | earth/heavy | Earth | Block | 125.5 KB |
| `3D_2300` | `1` | Dual Storm — Main Cutscene Soundtrack | wind/whoosh | Wood | Block | 98.8 KB |
| `3D_2310` | `1` | JaiantoSpin — Main Cutscene Soundtrack | fire/impact | Fire | Block | 89.1 KB |
| `3D_2310` | `5` | JaiantoSpin — Shoot-Block Variant Soundtrack | fire/impact | Fire | Block | 89.1 KB |
| `3D_2320` | `1` | Feikubonba- — Main Cutscene Soundtrack | fire/impact | Fire | Block | 88.6 KB |
| `3D_2330` | `1` | Borukeinokato — Main Cutscene Soundtrack | fire/impact | Fire | Block | 107.0 KB |
| `3D_2330` | `5` | Borukeinokato — Shoot-Block Variant Soundtrack | fire/impact | Fire | Block | 107.0 KB |
| `3D_2340` | `1` | Rock Wall Damu — Main Cutscene Soundtrack | earth/rumble | Wood | Block | 132.7 KB |
| `3D_2340` | `5` | Rock Wall Damu — Shoot-Block Variant Soundtrack | earth/rumble | Wood | Block | 132.7 KB |
| `3D_2350` | `1` | Super Shikofumi — Main Cutscene Soundtrack | fire/impact | Fire | Block | 129.7 KB |
| `3D_2350` | `5` | Super Shikofumi — Shoot-Block Variant Soundtrack | fire/impact | Fire | Block | 129.7 KB |
| `3D_2360` | `1` | PuraNet Shield — Main Cutscene Soundtrack | fire/impact | Fire | Block | 116.3 KB |
| `3D_2370` | `1` | Sigma Zone — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 103.0 KB |
| `3D_2380` | `1` | Double Cyclone — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 72.1 KB |
| `3D_2390` | `1` | No-esukeipu — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 98.9 KB |
| `3D_2400` | `1` | Flame Dance — Main Cutscene Soundtrack | fire/roar | Fire | Block | 104.9 KB |
| `3D_2410` | `1` | Asuteroidoberuto — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 109.6 KB |
| `3D_2410` | `5` | Asuteroidoberuto — Shoot-Block Variant Soundtrack | energy/mystic | Wood | Block | 109.6 KB |
| `3D_2420` | `1` | BodiShield — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 107.7 KB |
| `3D_2430` | `1` | PurofairuZone — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 74.4 KB |
| `3D_2440` | `1` | Mega Wall — Main Cutscene Soundtrack | earth/rumble | Earth | Block | 106.8 KB |
| `3D_2440` | `5` | Mega Wall — Shoot-Block Variant Soundtrack | earth/rumble | Earth | Block | 106.8 KB |
| `3D_2450` | `1` | Ro-doro-ratakuru — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 117.9 KB |
| `3D_2450` | `5` | Ro-doro-ratakuru — Shoot-Block Variant Soundtrack | earth/heavy | Earth | Block | 117.9 KB |
| `3D_2460` | `1` | Gudosumeru — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 91.0 KB |
| `3D_2470` | `1` | Igunaitosuti-ru — Main Cutscene Soundtrack | fire/impact | Fire | Block | 67.5 KB |
| `3D_2480` | `1` | Whale Guard — Main Cutscene Soundtrack | ice/water | Wind | Block | 128.1 KB |
| `3D_2490` | `1` | Senpuujin — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 118.1 KB |
| `3D_2490` | `5` | Senpuujin — Shoot-Block Variant Soundtrack | wind/whoosh | Wind | Block | 118.1 KB |
| `3D_2500` | `1` | Madoekusupuresu — Main Cutscene Soundtrack | fire/impact | Fire | Block | 131.4 KB |
| `3D_2510` | `1` | Furo-zunsuti-ru — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 74.3 KB |
| `3D_2520` | `1` | Pa-fekuto Tower — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 117.6 KB |
| `3D_2530` | `1` | Demon Kato — Main Cutscene Soundtrack | creature/spirit | Wood | Block | 96.0 KB |
| `3D_2530` | `5` | Demon Kato — Shoot-Block Variant Soundtrack | creature/spirit | Wood | Block | 96.0 KB |
| `3D_2540` | `1` | Snow Angel — Main Cutscene Soundtrack | ice/water, holy/chime | Wind | Block | 83.2 KB |
| `3D_2550` | `1` | Ba-Barrier Nnotate — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 98.8 KB |
| `3D_2550` | `5` | Ba-Barrier Nnotate — Shoot-Block Variant Soundtrack | earth/heavy | Earth | Block | 98.8 KB |
| `3D_2560` | `1` | Grand Kueiku — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 105.8 KB |
| `3D_2560` | `5` | Grand Kueiku — Shoot-Block Variant Soundtrack | earth/heavy | Earth | Block | 105.8 KB |
| `3D_2570` | `1` | Deza-toStorm — Main Cutscene Soundtrack | wind/whoosh | Wind | Block | 65.5 KB |
| `3D_2580` | `1` | Suni-kingureido — Main Cutscene Soundtrack | fire/roar | Wood | Block | 90.7 KB |
| `3D_2590` | `1` | GureibuStone — Main Cutscene Soundtrack | earth/rumble | Earth | Block | 112.5 KB |
| `3D_2600` | `1` | Ground Fire (Jibashiri Kaen) — Main Cutscene Soundtrack | fire/roar, earth/rumble | Fire | Block | 65.1 KB |
| `3D_2610` | `1` | Heavy/Iron Wall — Main Cutscene Soundtrack | earth/rumble | Earth | Block | 127.8 KB |
| `3D_2610` | `5` | Heavy/Iron Wall — Shoot-Block Variant Soundtrack | earth/rumble | Earth | Block | 127.8 KB |
| `3D_2620` | `1` | Pawa-cha-ji — Main Cutscene Soundtrack | earth/heavy | Earth | Block | 85.0 KB |
| `3D_2630` | `1` | Vacuum Demon (Shinkuuma) — Main Cutscene Soundtrack | wind/whoosh, creature/spirit | Wind | Block | 127.5 KB |
| `3D_2630` | `5` | Vacuum Demon (Shinkuuma) — Shoot-Block Variant Soundtrack | wind/whoosh, creature/spirit | Wind | Block | 127.5 KB |
| `3D_2640` | `1` | Werukamubaku — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 83.0 KB |
| `3D_2650` | `1` | Rolling Suraido — Main Cutscene Soundtrack | fire/impact | Fire | Block | 98.0 KB |
| `3D_2670` | `1` | Stone Purizun — Main Cutscene Soundtrack | earth/rumble | Earth | Block | 97.9 KB |
| `3D_2680` | `1` | The Mountain — Main Cutscene Soundtrack | earth/rumble | Earth | Block | 132.3 KB |
| `3D_2680` | `5` | The Mountain — Shoot-Block Variant Soundtrack | earth/rumble | Earth | Block | 132.3 KB |
| `3D_2690` | `1` | JiguzaguFlame — Main Cutscene Soundtrack | fire/roar | Fire | Block | 83.9 KB |
| `3D_2700` | `1` | Go-tou Heaven — Main Cutscene Soundtrack | holy/chime | Wind | Block | 88.4 KB |
| `3D_2710` | `1` | Go-tou Heru — Main Cutscene Soundtrack | energy/mystic | Wood | Block | 71.9 KB |
| `3D_3230` | `1` | Mugen The Hand — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 136.8 KB |
| `3D_3230` | `2` | Mugen The Hand — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 136.8 KB |
| `3D_3240` | `1` | DokonjouCatch — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 131.6 KB |
| `3D_3240` | `2` | DokonjouCatch — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 131.6 KB |
| `3D_3250` | `1` | Hot-Blooded Hedo — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 100.1 KB |
| `3D_3250` | `2` | Hot-Blooded Hedo — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 100.1 KB |
| `3D_3260` | `1` | O-roraka-ten — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 130.9 KB |
| `3D_3260` | `2` | O-roraka-ten — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 130.9 KB |
| `3D_3270` | `1` | Chabudaigaeshi — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 106.8 KB |
| `3D_3270` | `2` | Chabudaigaeshi — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 106.8 KB |
| `3D_3280` | `1` | Kaenhousha — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 130.2 KB |
| `3D_3280` | `2` | Kaenhousha — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 130.2 KB |
| `3D_3290` | `1` | Beast Fang — Breakthrough / Goal Conceded Soundtrack | creature/spirit, blade/slash | Fire | Catch | 127.4 KB |
| `3D_3290` | `2` | Beast Fang — Catch / Save Success Soundtrack | creature/spirit, blade/slash | Fire | Catch | 127.4 KB |
| `3D_3300` | `1` | Drill Sumasha- — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 112.0 KB |
| `3D_3300` | `2` | Drill Sumasha- — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 112.0 KB |
| `3D_3310` | `1` | BunshinBlock — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 132.1 KB |
| `3D_3310` | `2` | BunshinBlock — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 132.1 KB |
| `3D_3330` | `1` | Surashuneiru — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 130.2 KB |
| `3D_3330` | `2` | Surashuneiru — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 130.2 KB |
| `3D_3340` | `1` | Dual Smash — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 103.5 KB |
| `3D_3340` | `2` | Dual Smash — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 103.5 KB |
| `3D_3350` | `1` | Double Rocket — Breakthrough / Goal Conceded Soundtrack | earth/rumble | Fire | Catch | 119.9 KB |
| `3D_3350` | `2` | Double Rocket — Catch / Save Success Soundtrack | earth/rumble | Fire | Catch | 119.9 KB |
| `3D_3360` | `1` | Hanafubuki — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 129.9 KB |
| `3D_3360` | `2` | Hanafubuki — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 129.9 KB |
| `3D_3370` | `1` | Suwandaibu — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 129.8 KB |
| `3D_3370` | `2` | Suwandaibu — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 129.8 KB |
| `3D_3380` | `1` | God Hand Triple — Breakthrough / Goal Conceded Soundtrack | holy/chime | Fire | Catch | 122.5 KB |
| `3D_3380` | `2` | God Hand Triple — Catch / Save Success Soundtrack | holy/chime | Fire | Catch | 122.5 KB |
| `3D_3390` | `1` | Black Hole — Breakthrough / Goal Conceded Soundtrack | cosmic/sci-fi | Wood | Catch | 123.5 KB |
| `3D_3390` | `2` | Black Hole — Catch / Save Success Soundtrack | cosmic/sci-fi | Wood | Catch | 123.5 KB |
| `3D_3400` | `1` | Se-futipurotekuto — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 115.8 KB |
| `3D_3400` | `2` | Se-futipurotekuto — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 115.8 KB |
| `3D_3410` | `1` | Wormhole — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 127.0 KB |
| `3D_3410` | `2` | Wormhole — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 127.0 KB |
| `3D_3420` | `1` | Wall of Spacetime — Breakthrough / Goal Conceded Soundtrack | earth/rumble, cosmic/sci-fi | Wind | Catch | 134.0 KB |
| `3D_3420` | `2` | Wall of Spacetime — Catch / Save Success Soundtrack | earth/rumble, cosmic/sci-fi | Wind | Catch | 134.0 KB |
| `3D_3430` | `1` | Procyon Net — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 124.2 KB |
| `3D_3430` | `2` | Procyon Net — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 124.2 KB |
| `3D_3440` | `1` | Fist of Justice — Breakthrough / Goal Conceded Soundtrack | ice/water, holy/chime | Wind | Catch | 133.9 KB |
| `3D_3440` | `2` | Fist of Justice — Catch / Save Success Soundtrack | ice/water, holy/chime | Wind | Catch | 133.9 KB |
| `3D_3450` | `1` | Ba-nauto — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 105.6 KB |
| `3D_3450` | `2` | Ba-nauto — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 105.6 KB |
| `3D_3460` | `1` | Ice Block — Breakthrough / Goal Conceded Soundtrack | ice/water | Wind | Catch | 45.0 KB |
| `3D_3460` | `2` | Ice Block — Catch / Save Success Soundtrack | ice/water | Wind | Catch | 45.0 KB |
| `3D_3490` | `1` | God Hand — Breakthrough / Goal Conceded Soundtrack | holy/chime | Earth | Catch | 121.6 KB |
| `3D_3490` | `2` | God Hand — Catch / Save Success Soundtrack | holy/chime | Earth | Catch | 121.6 KB |
| `3D_3500` | `1` | Ijigen The Hand — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 115.9 KB |
| `3D_3500` | `2` | Ijigen The Hand — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 115.9 KB |
| `3D_3510` | `1` | Hammer of Wrath — Breakthrough / Goal Conceded Soundtrack | earth/rumble | Earth | Catch | 121.0 KB |
| `3D_3510` | `2` | Hammer of Wrath — Catch / Save Success Soundtrack | earth/rumble | Earth | Catch | 121.0 KB |
| `3D_3520` | `1` | Tamashii The Hand — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 133.7 KB |
| `3D_3520` | `2` | Tamashii The Hand — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 133.7 KB |
| `3D_3530` | `1` | God Hand X — Breakthrough / Goal Conceded Soundtrack | holy/chime | Fire | Catch | 125.0 KB |
| `3D_3530` | `2` | God Hand X — Catch / Save Success Soundtrack | holy/chime | Fire | Catch | 125.0 KB |
| `3D_3540` | `1` | Maou the Hand — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 127.7 KB |
| `3D_3540` | `2` | Maou the Hand — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 127.7 KB |
| `3D_3550` | `1` | God Catch — Breakthrough / Goal Conceded Soundtrack | holy/chime | Earth | Catch | 111.9 KB |
| `3D_3550` | `2` | God Catch — Catch / Save Success Soundtrack | holy/chime | Earth | Catch | 111.9 KB |
| `3D_3560` | `1` | Storm Raida- — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 125.1 KB |
| `3D_3560` | `2` | Storm Raida- — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 125.1 KB |
| `3D_3570` | `1` | Flash Apa- — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 126.9 KB |
| `3D_3570` | `2` | Flash Apa- — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 126.9 KB |
| `3D_3580` | `1` | Daibakuhatsuharite — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 126.5 KB |
| `3D_3580` | `2` | Daibakuhatsuharite — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 126.5 KB |
| `3D_3590` | `1` | Great Barrier Ri-fu — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 126.1 KB |
| `3D_3590` | `2` | Great Barrier Ri-fu — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 126.1 KB |
| `3D_3600` | `1` | Bigusupaida- — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 103.6 KB |
| `3D_3600` | `2` | Bigusupaida- — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 103.6 KB |
| `3D_3610` | `1` | Garati-n — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 118.8 KB |
| `3D_3610` | `2` | Garati-n — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 118.8 KB |
| `3D_3620` | `1` | Colosseo Guard — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 109.4 KB |
| `3D_3620` | `2` | Colosseo Guard — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 109.4 KB |
| `3D_3630` | `1` | Mirionhanzu — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 129.5 KB |
| `3D_3630` | `2` | Mirionhanzu — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 129.5 KB |
| `3D_3640` | `1` | Kapoeirasunachi — Breakthrough / Goal Conceded Soundtrack | fire/roar | Earth | Catch | 115.1 KB |
| `3D_3640` | `2` | Kapoeirasunachi — Catch / Save Success Soundtrack | fire/roar | Earth | Catch | 115.1 KB |
| `3D_3650` | `1` | Sutinga- — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 128.9 KB |
| `3D_3650` | `2` | Sutinga- — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 128.9 KB |
| `3D_3660` | `1` | Shoot Rapu — Breakthrough / Goal Conceded Soundtrack | fire/impact | Fire | Catch | 133.3 KB |
| `3D_3660` | `2` | Shoot Rapu — Catch / Save Success Soundtrack | fire/impact | Fire | Catch | 133.3 KB |
| `3D_3670` | `1` | Ka-dopurotekuto — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 127.0 KB |
| `3D_3670` | `2` | Ka-dopurotekuto — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 127.0 KB |
| `3D_3680` | `1` | Haiborute-ji — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 123.1 KB |
| `3D_3680` | `2` | Haiborute-ji — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 123.1 KB |
| `3D_3690` | `1` | Omega the Hand — Breakthrough / Goal Conceded Soundtrack | earth/heavy | Earth | Catch | 128.1 KB |
| `3D_3690` | `2` | Omega the Hand — Catch / Save Success Soundtrack | earth/heavy | Earth | Catch | 128.1 KB |
| `3D_3700` | `1` | Electric Trap — Breakthrough / Goal Conceded Soundtrack | electric/crackle | Wind | Catch | 135.3 KB |
| `3D_3700` | `2` | Electric Trap — Catch / Save Success Soundtrack | electric/crackle | Wind | Catch | 135.3 KB |
| `3D_3710` | `1` | Ho-ri-Zone — Breakthrough / Goal Conceded Soundtrack | wind/whoosh | Wind | Catch | 121.9 KB |
| `3D_3710` | `2` | Ho-ri-Zone — Catch / Save Success Soundtrack | wind/whoosh | Wind | Catch | 121.9 KB |
| `3D_3720` | `1` | Ji Endo — Breakthrough / Goal Conceded Soundtrack | energy/mystic | Wood | Catch | 124.9 KB |
| `3D_3720` | `2` | Ji Endo — Catch / Save Success Soundtrack | energy/mystic | Wood | Catch | 124.9 KB |
| `3D_3730` | `1` | Ni-doruHammer — Breakthrough / Goal Conceded Soundtrack | earth/rumble | Wind | Catch | 118.0 KB |
| `3D_3730` | `2` | Ni-doruHammer — Catch / Save Success Soundtrack | earth/rumble | Wind | Catch | 118.0 KB |
| `3D_4000` | `1` | Tiger Drive — Main Cutscene Soundtrack | creature/spirit | Earth | Shoot | 104.2 KB |
| `3D_4010` | `1` | Excalibur — Main Cutscene Soundtrack | blade/slash | Wind | Shoot | 97.5 KB |
| `3D_4020` | `1` | HeruFire — Main Cutscene Soundtrack | fire/roar | Fire | Shoot | 83.9 KB |
| `3D_4030` | `1` | The Typhoon — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 101.0 KB |
| `3D_4040` | `1` | TatsumakiDrop — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 124.7 KB |
| `3D_4050` | `1` | Thunder Beast — Main Cutscene Soundtrack | electric/crackle, creature/spirit | Wind | Shoot | 125.7 KB |
| `3D_4060` | `1` | Tiger Storm — Main Cutscene Soundtrack | wind/whoosh, creature/spirit | Fire | Shoot | 134.2 KB |
| `3D_4070` | `1` | Dragon Slayer — Main Cutscene Soundtrack | creature/spirit | Wood | Shoot | 111.2 KB |
| `3D_4080` | `1` | Guradiusua-chi — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 95.3 KB |
| `3D_4090` | `1` | 皇帝Penguin 3 No. — Main Cutscene Soundtrack | creature/spirit | Wood | Shoot | 128.8 KB |
| `3D_4100` | `1` | Guranfenriru — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 134.2 KB |
| `3D_4110` | `1` | Odin Sword — Main Cutscene Soundtrack | blade/slash | Earth | Shoot | 86.7 KB |
| `3D_4120` | `1` | Heaven Drive — Main Cutscene Soundtrack | holy/chime | Earth | Shoot | 121.7 KB |
| `3D_4130` | `1` | Strike Samba — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 99.5 KB |
| `3D_4140` | `1` | The Birth — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 130.4 KB |
| `3D_4150` | `1` | Big Bang — Main Cutscene Soundtrack | cosmic/sci-fi | Fire | Shoot | 135.7 KB |
| `3D_4160` | `1` | The Hurricane — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 123.6 KB |
| `3D_4170` | `1` | Mega Rodon — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 105.3 KB |
| `3D_4180` | `1` | Paladin Strike — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 68.0 KB |
| `3D_4190` | `1` | Banana Shoot — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 55.5 KB |
| `3D_4200` | `1` | The Tube — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 81.5 KB |
| `3D_4210` | `1` | GanShot — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 91.5 KB |
| `3D_4220` | `1` | Bakunetsu Screw — Main Cutscene Soundtrack | fire/roar | Fire | Shoot | 98.6 KB |
| `3D_4230` | `1` | Mirage Shoot — Main Cutscene Soundtrack | energy/mystic | Wood | Shoot | 91.6 KB |
| `3D_4240` | `1` | Pegasus Shot — Main Cutscene Soundtrack | creature/spirit | Wood | Shoot | 107.5 KB |
| `3D_4250` | `1` | Unicorn Boost — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 109.2 KB |
| `3D_4260` | `1` | Jet Stream — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 131.6 KB |
| `3D_4270` | `1` | Grand Fire — Main Cutscene Soundtrack | fire/roar | Fire | Shoot | 103.4 KB |
| `3D_4280` | `1` | Brave Shot — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 125.2 KB |
| `3D_4290` | `1` | Chaos Break — Main Cutscene Soundtrack | dark/ominous | Wood | Shoot | 128.0 KB |
| `3D_4300` | `1` | Astro Gate — Main Cutscene Soundtrack | cosmic/sci-fi | Wood | Shoot | 109.6 KB |
| `3D_4310` | `1` | Double Jo- — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 106.5 KB |
| `3D_4320` | `1` | EferuDrive — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 91.6 KB |
| `3D_4330` | `1` | SuRing Shot — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 109.2 KB |
| `3D_4340` | `1` | Ka-dobaStar — Main Cutscene Soundtrack | cosmic/sci-fi | Wood | Shoot | 130.9 KB |
| `3D_4350` | `1` | 皇帝Penguin X — Main Cutscene Soundtrack | creature/spirit | Fire | Shoot | 136.0 KB |
| `3D_4360` | `1` | ＲCShoot — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 113.9 KB |
| `3D_4370` | `1` | X Blast — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 106.2 KB |
| `3D_4380` | `1` | God Cannon — Main Cutscene Soundtrack | holy/chime | Earth | Shoot | 100.1 KB |
| `3D_4380` | `4` | God Cannon — Shoot-Chain Variant Soundtrack | holy/chime | Earth | Shoot | 100.1 KB |
| `3D_4390` | `1` | Dark Matter — Main Cutscene Soundtrack | dark/ominous | Wood | Shoot | 99.1 KB |
| `3D_4400` | `1` | Shadow Rei — Main Cutscene Soundtrack | dark/ominous | Earth | Shoot | 110.5 KB |
| `3D_4410` | `1` | MakishimamuFire — Main Cutscene Soundtrack | fire/roar | Fire | Shoot | 107.0 KB |
| `3D_4420` | `1` | Puraimurejiendo — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 127.9 KB |
| `3D_4430` | `1` | Death Rain — Main Cutscene Soundtrack | dark/ominous | Fire | Shoot | 115.0 KB |
| `3D_4440` | `1` | Death Spear — Main Cutscene Soundtrack | blade/slash, dark/ominous | Wood | Shoot | 91.2 KB |
| `3D_4450` | `1` | Death Break — Main Cutscene Soundtrack | dark/ominous | Earth | Shoot | 134.5 KB |
| `3D_4470` | `1` | Celestial Smash (Tenkuu Otoshi) — Main Cutscene Soundtrack | fire/impact | Fire | Shoot | 113.1 KB |
| `3D_770` | `303` | Catch — Main Cutscene Soundtrack | action/impact | None | BasicCatch | 83.8 KB |
| `3D_770` | `304` | Catch — Main Cutscene Soundtrack | action/impact | None | BasicCatch | 83.8 KB |
| `3D_770` | `305` | Punching — Main Cutscene Soundtrack | action/impact | None | BasicCatch | 83.8 KB |
| `3D_770` | `671` | Catch — Keeper Deflect / Impact Accent | action/impact | None | BasicCatch | 83.8 KB |
| `3D_771` | `1` | Inazuma Drop — Main Cutscene Soundtrack | electric/crackle | Wind | Shoot | 59.5 KB |
| `3D_771` | `671` | Inazuma Drop — Keeper Deflect / Impact Accent | electric/crackle | Wind | Shoot | 59.5 KB |
| `3D_775` | `1` | Act 70000 — Main Cutscene Soundtrack | action/impact | - | - | 24.5 KB |
| `3D_775` | `2` | Act 70000 — Main Cutscene Soundtrack | action/impact | - | - | 24.5 KB |
| `3D_776` | `1` | Act 71002 — Main Cutscene Soundtrack | action/impact | - | - | 66.6 KB |
| `3D_776` | `2` | Act 71002 — Main Cutscene Soundtrack | action/impact | - | - | 66.6 KB |
| `3D_780` | `680` | Infinite NoWall — Breakthrough / Goal Conceded Soundtrack | earth/rumble | Earth | Catch | 114.2 KB |
| `3D_780` | `681` | Infinite NoWall — Catch / Save Success Soundtrack | earth/rumble | Earth | Catch | 114.2 KB |
| `3D_800` | `1` | Act 130040 — Main Cutscene Soundtrack | action/impact | - | - | 79.8 KB |
| `3D_801` | `1` | Act 130140 — Main Cutscene Soundtrack | action/impact | - | - | 88.3 KB |
| `3D_802` | `1` | Act 130240 — Main Cutscene Soundtrack | action/impact | - | - | 69.2 KB |
| `3D_803` | `1` | Act 130340 — Main Cutscene Soundtrack | action/impact | - | - | 55.7 KB |
| `3D_804` | `1` | Act 130440 — Main Cutscene Soundtrack | action/impact | - | - | 61.4 KB |
| `3D_805` | `1` | Act 130540 — Main Cutscene Soundtrack | action/impact | - | - | 84.0 KB |
| `3D_806` | `1` | Act 130640 — Main Cutscene Soundtrack | action/impact | - | - | 86.3 KB |
| `3D_807` | `1` | Act 130700 — Main Cutscene Soundtrack | action/impact | - | - | 67.9 KB |
| `3D_808` | `1` | Act 130800 — Main Cutscene Soundtrack | action/impact | - | - | 93.4 KB |
| `3D_9000` | `1` | Route of Sky — Main Cutscene Soundtrack | wind/whoosh | Tactics | Tactics | 67.2 KB |
| `3D_9001` | `1` | Box Lock Defense — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 59.6 KB |
| `3D_9002` | `1` | Dual Typhoon — Main Cutscene Soundtrack | wind/whoosh | Tactics | Tactics | 125.3 KB |
| `3D_9003` | `1` | Absolute Knights — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 79.5 KB |
| `3D_9004` | `1` | Perfect Zone Press — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 128.6 KB |
| `3D_9005` | `1` | Invincible Lance — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 80.9 KB |
| `3D_9006` | `1` | Andes Antlion — Main Cutscene Soundtrack | creature/spirit | Tactics | Tactics | 104.1 KB |
| `3D_9007` | `1` | Ghost Lock — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 38.8 KB |
| `3D_9008` | `1` | Crescent Moon Formation — Alternate Outcome Soundtrack | action/impact | Tactics | Tactics | 65.0 KB |
| `3D_9009` | `1` | Rolling Thunder — Shoot-Block / Chain Variant Soundtrack | electric/crackle | Tactics | Tactics | 103.8 KB |
| `3D_9010` | `1` | Emperor Road — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 119.6 KB |
| `3D_9011` | `1` | Catenaccio Counter — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 89.3 KB |
| `3D_9012` | `1` | Amazon River Wave — Main Cutscene Soundtrack | ice/water | Tactics | Tactics | 83.6 KB |
| `3D_9013` | `1` | Circle Play Drive — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 130.4 KB |
| `3D_9014` | `1` | Saint Flash — Main Cutscene Soundtrack | holy/chime | Tactics | Tactics | 101.9 KB |
| `3D_9015` | `1` | Black Thunder — Main Cutscene Soundtrack | electric/crackle | Tactics | Tactics | 43.1 KB |
| `3D_9016` | `1` | Slow Time — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 61.6 KB |
| `3D_9017` | `1` | Quick Time — Main Cutscene Soundtrack | action/impact | Tactics | Tactics | 66.9 KB |
| `3D_9018` | `1` | Dancing Ball Escape — Alternate Outcome Soundtrack | action/impact | Tactics | Tactics | 115.9 KB |
| `3D_997` | `1` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `2` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `3` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `4` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `5` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `6` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `7` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `8` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_997` | `9` | Act 109970 — Main Cutscene Soundtrack | action/impact | - | - | 127.9 KB |
| `3D_998` | `1` | The Crest (Mod) — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 112.0 KB |
| `3D_998` | `2` | The Crest (Mod) — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 112.0 KB |
| `3D_998` | `3` | The Crest (Mod) — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 112.0 KB |
| `3D_998` | `4` | The Crest (Mod) — Shoot-Chain Variant Soundtrack | earth/heavy | Earth | Shoot | 112.0 KB |
| `3D_998` | `5` | The Crest (Mod) — Shoot-Block Variant Soundtrack | earth/heavy | Earth | Shoot | 112.0 KB |
| `3D_998` | `6` | The Crest (Mod) — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 112.0 KB |
| `3D_998` | `7` | The Crest (Mod) — Main Cutscene Soundtrack | earth/heavy | Earth | Shoot | 112.0 KB |
| `3D_999` | `1` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |
| `3D_999` | `2` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |
| `3D_999` | `3` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |
| `3D_999` | `4` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |
| `3D_999` | `5` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |
| `3D_999` | `6` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |
| `3D_999` | `7` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |
| `3D_999` | `8` | 技tesuto1 — Main Cutscene Soundtrack | wind/whoosh | Wind | Shoot | 112.0 KB |

## 5. Streamed Audio (`files/data_iz/sound/*.SAD`)

- `J01.SAD`–`J21.SAD` (14 files): Match jingles (e.g. `J06`/`J18`/`J19.SAD` played by `play_result_jingle` `0x30F2`, `J17_LOOP.SAD` looping fanfare).
- `a*.SAD` (60 files): Background music tracks (BGM).
- `V*.SAD` (472 files): Story & event character voice clips.
- `TITLE.SAD`, `op.SAD`, `end.SAD`, `pv_o*.SAD`: Title, opening, ending, and PV streams.

## 6. 2D Sprites Referenced in Act Scripts

- `mbv_c<cmdId>` (e.g. `mbv_c259`): Cut-scene hissatsu name banner (white lettering, 5×5 black outline).
- `mbv_c000`–`mbv_c004`: Shared system tags (`mbv_c004` = red 「ブロック!!」 shoot-block tag).
- `tcv_c001`–`tcv_c022`: Hissatsu Tactics cut-in banners.
- `goalImg`: Goal celebration & PK scoreboard overlay.
- `mbvr233k`, `mbvr239`, `mbvr425`, `mbvr427`: Special variant/remake banners.
