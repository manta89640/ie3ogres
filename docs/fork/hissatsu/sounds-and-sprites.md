# Sound Effects (`SEW`) & 2D Script Sprites Catalog

## Common Sound Effects (Bank 0)

Played with `play_se 0, <index>` without loading a custom bank:

| Bank 0 Index | Act Script Uses | Typical Role |
|---:|---:|---|
| `31` | 152 | Hissatsu activation whoosh / chime (paired with 32) |
| `32` | 152 | Hissatsu name banner / cut-in sting (paired with 31) |
| `50` | 3 | Match transition / special cue |
| `51` | 45 | Impact / crowd / transition cue |

## 2D Sprites Referenced in Act Scripts

- `mbv_c<cmdId>` (e.g. `mbv_c259`): Cut-scene hissatsu name banner (white lettering, 5×5 black outline).
- `mbv_c000`..`mbv_c004`: Shared system tags (`mbv_c004` = red 「ブロック!!」 shoot-block tag).
- `tcv_c001`..`tcv_c022`: Hissatsu Tactics cut-in banners.
- `goalImg`: Goal celebration overlay.
- `mbvr233k`, `mbvr239`, `mbvr425`, `mbvr427`: Special variant/remake banners.

## Hissatsu Sound Banks (`load_se_bank 2, "<name>"`)

All 394 `.SEW` sound banks packed in `files/data_iz/sound/sound.pkb`, mapped to the moves that use them. You can either **reuse an existing bank** of matching element/vibe or **synthesize a custom cue bank** with `hissatsu_kit.install_cue_bank()`.

| SE Bank | Element | Category | Used By |
|---|---|---|---|
| `2D_000` | Tactics | Tactics | Route of Sky (400000), Box Lock Defense (400001), Dual Typhoon (400002) (+19) |
| `3D_000` | - | - | Act 10000, Act 10001, Act 10020 (+41) |
| `3D_000_b` | - | - | Act 121000 |
| `3D_001` | Wind | Shoot | Inazuma Drop (100000), Inazuma Drop (100009) |
| `3D_003_15` | - | - | Act 110000 |
| `3D_003_15b` | - | - | Act 110000 |
| `3D_003_16` | - | - | Act 110000 |
| `3D_003_17` | - | - | Act 110000 |
| `3D_003_80` | - | - | Act 110001, Act 110002 |
| `3D_003_81` | - | - | Act 110001, Act 110002 |
| `3D_003_82` | - | - | Act 110001, Act 110002 |
| `3D_003_83` | - | - | Act 110001, Act 110002 |
| `3D_003_90` | - | - | Act 110010, Act 110011, Act 110012 |
| `3D_003_91` | - | - | Act 110010, Act 110011, Act 110012 |
| `3D_003_92` | - | - | Act 110010, Act 110011, Act 110012 |
| `3D_003_93` | - | - | Act 110010, Act 110011, Act 110012 |
| `3D_004` | Wood | Dribble | Bunshinfeinto (101000) |
| `3D_005` | Wind | Dribble | Gale Dash (101010) |
| `3D_006` | Earth | Block | The Wall (102000), Act 102001, Act 102008 (+1) |
| `3D_007` | Wood | Block | Kira-suraido (102010) |
| `3D_008` | Earth | Catch | God Hand (103000), God Hand (103000), God Hand (103480) (+1) |
| `3D_009` | Fire | Catch | Pawa-Shield (103010), Pawa-Shield (103010) |
| `3D_010` | Fire | Shoot | Twin Boost (100010) |
| `3D_013` | Wood | Shoot | HyakuretsuShot (100030), HyakuretsuShot (100039) |
| `3D_014` | Fire | Shoot | Fire Tornado (100020), Fire Tornado (100029), Dark Tornado (100420) (+1) |
| `3D_015` | Wind | Shoot | Inazuma No. 1 (100040), Inazuma No. 1 (100049) |
| `3D_016` | Wind | Dribble | Tatsumakisenpuu (101020) |
| `3D_017` | Wood | Dribble | Illusion Ball (101030) |
| `3D_018` | Wind | Block | KoiruTurn (102020) |
| `3D_019` | Earth | Block | Earth Kueiku (102030) |
| `3D_020` | Wood | Shoot | Dragon Crash (100050), Dragon Crash (100059) |
| `3D_021` | Fire | Shoot | Gurene-doShot (100060) |
| `3D_022` | Wood | Shoot | Phantom Shoot (100080), Phantom Shoot (100089) |
| `3D_023` | Wood | Block | Kuikudorou (102040) |
| `3D_024` | Fire | Catch | Nekketsu Punch (103020), Nekketsu Punch (103020) |
| `3D_026` | Wood | Catch | Shoot Poketo (103030), Shoot Poketo (103030) |
| `3D_028` | Wood | Shoot | Death Zone (100070), BunshinDeath Zone (104480) |
| `3D_030` | Fire | Catch | Puresha-Punch (103080), Puresha-Punch (103080) |
| `3D_032` | Earth | Dribble | Dash Akuseru (101040) |
| `3D_033` | Wind | Shoot | Hawk Shot (100090), Hawk Shot (100099) |
| `3D_034` | Fire | Shoot | Meteor Ataku (100100) |
| `3D_035` | Earth | Shoot | Snake Shot (100110), Snake Shot (100119) |
| `3D_036` | Wind | Shoot | SupininguShoot (100120), SupininguShoot (100129) |
| `3D_037` | Wind | Shoot | SuiseiShoot (100130) |
| `3D_038` | Wood | Shoot | Rolling Kick (100140), Rolling Kick (100149) |
| `3D_039` | Wood | Shoot | BunshinShoot (100150), BunshinShoot (100159) |
| `3D_040` | Fire | Shoot | DainamaitoShoot (100160), DainamaitoShoot (100169) |
| `3D_041` | Fire | Shoot | PatoriotoShoot (100170) |
| `3D_042` | Wind | Shoot | Spiral Shot (100180) |
| `3D_043` | Wood | Shoot | Freeze Shot (100190) |
| `3D_044` | Wind | Shoot | Cross Drive (100200), Cross Drive (100209) |
| `3D_0440` | Fire | Shoot | Bakunetsu Storm (100440) |
| `3D_045` | Earth | Shoot | Kamikakushi (100210), Kamikakushi (100219) |
| `3D_0450` | Wind | Shoot | Tsunamibu-suto (100450) |
| `3D_046` | Wood | Shoot | SaikoShot (100220) |
| `3D_0460` | Wood | Shoot | Death Zone 2 (100460) |
| `3D_047` | Wind | Shoot | Condor Daibu (100230), Condor Daibu (100239) |
| `3D_0470` | Earth | Shoot | Ji Earth (100470) |
| `3D_048` | Wood | Shoot | Ran Ball Ran (100240) |
| `3D_0480` | Earth | Shoot | ReinBall-pu (100480) |
| `3D_049` | Fire | Shoot | ToraianguruZ (100250), Act 100252 |
| `3D_0490` | Wood | Shoot | Astro Break (100490) |
| `3D_050` | Fire | Shoot | Dokonjoubato (100260), Dokonjoubato (100269) |
| `3D_0500` | Fire | Shoot | Meteor Blade (100500), Meteor Blade (100509), Meteor Blade (100510) (+1) |
| `3D_051` | Earth | Shoot | RifurekutobaStar (100270) |
| `3D_052` | Wood | Shoot | Kunfu-hedo (100280) |
| `3D_0520` | Wood | Shoot | Tokachiefubonba- (100520), Tokachiefubonba- (100529) |
| `3D_053` | Fire | Shoot | ShainDrive (100290) |
| `3D_0530` | Earth | Shoot | Kunfu-ataku (100530), Kunfu-ataku (100539) |
| `3D_054` | Wind | Shoot | DibainArrow (100300) |
| `3D_055` | Wind | Shoot | BakuTornado (100310), BakuTornado (100319) |
| `3D_0550` | Fire | Shoot | Double Gurene-do (100550), Double Gurene-do (100559) |
| `3D_056` | Earth | Shoot | Ta-zanKick (100320), Ta-zanKick (100329) |
| `3D_0560` | Earth | Shoot | Kurukuruhedo (100560), Kurukuruhedo (100569) |
| `3D_057` | Wind | Shoot | God Knows (100330) |
| `3D_0570` | Wind | Shoot | Reboryu-shonV (100570) |
| `3D_058` | Fire | Shoot | Dragon Tornado (100340) |
| `3D_0580` | Fire | Shoot | Abisegeri (100580), Abisegeri (100589) |
| `3D_059` | Earth | Shoot | Tsuchidaruma (100350), Tsuchidaruma (100359) |
| `3D_0590` | Fire | Shoot | Dragon Cannon (100590), Dragon Cannon (100599) |
| `3D_060` | Fire | Shoot | Flame Nokazamidori (100360) |
| `3D_0600` | Wood | Shoot | Dual Strike (100600) |
| `3D_061` | Wind | Shoot | Inazuma Break (100370) |
| `3D_0610` | Wind | Shoot | Wolf Legend (100610), Act 905201 |
| `3D_062` | Fire | Shoot | The Phoenix (100400) |
| `3D_0620` | Wood | Shoot | 皇帝Penguin 1 No. (100620) |
| `3D_063` | Earth | Dribble | Jigokuguruma (101050) |
| `3D_0630` | Wood | Shoot | Ro-zuSplash (100630), Ro-zuSplash (100639) |
| `3D_064` | Fire | Dribble | Heat Takuru (101060) |
| `3D_0640` | Earth | Shoot | Dokonjoukurabu (100640) |
| `3D_065` | Wind | Dribble | JiguzaguSpark (101070) |
| `3D_0650` | Wood | Shoot | NihyakuretsuShot (100650), NihyakuretsuShot (100659) |
| `3D_066` | Wind | Dribble | Tamanoripiero (101080) |
| `3D_0660` | Wind | Shoot | Gunguniru (100660), Act 905206 |
| `3D_067` | Wood | Dribble | Noroi (101090) |
| `3D_068` | Earth | Dribble | Super Arumajiro (101100) |
| `3D_0680` | Earth | Shoot | Dragon Grand (100680) |
| `3D_069` | Wind | Dribble | Dokugirinojutsu (101110) |
| `3D_0690` | Wind | Shoot | Tri-Pegasus (100690) |
| `3D_070` | Wood | Dribble | Super Sukyan (101120), Super Sukyan (102130) |
| `3D_0700` | Wind | Shoot | Inazuma No. 1 Drop (100700) |
| `3D_071` | Earth | Dribble | Gorimuchuu (101130) |
| `3D_0710` | Wood | Shoot | Ganimedepuroton (100710) |
| `3D_072` | Fire | Dribble | Boost Glider (101140) |
| `3D_073` | Wood | Dribble | Zanzou (101150) |
| `3D_074` | Earth | Dribble | Mogurafeinto (101160) |
| `3D_0740` | Earth | Shoot | JanpinguThunder (100740) |
| `3D_075` | Wind | Dribble | Kamaitachi (101170) |
| `3D_076` | Earth | Dribble | Monki-Turn (101180) |
| `3D_0760` | Earth | Shoot | Eagle BaStar (100760) |
| `3D_077` | Wind | Dribble | Heaven's Time (101190) |
| `3D_0770` | Earth | Shoot | Batafuraidori-mu (100770), Batafuraidori-mu (100779) |
| `3D_078` | Fire | Dribble | Judge Through (101200) |
| `3D_0780` | Wood | Shoot | Universe Blast (100780), Universe Blast (100789) |
| `3D_079` | Wind | Dribble | Dash Storm (101210) |
| `3D_0790` | Earth | Shoot | Gaia Break (100790) |
| `3D_080` | Wind | Dribble | Moon Saruto (101220) |
| `3D_0800` | Earth | Shoot | Mega NeCrash (100800), Mega NeCrash (100809) |
| `3D_081` | Wood | Dribble | Majiku (101230) |
| `3D_0810` | Fire | Shoot | Twin Boost F (100810) |
| `3D_082` | Wood | Block | Kumonoito (102050) |
| `3D_0820` | Wood | Shoot | Double Tornado (100820), Double Tornado (100829) |
| `3D_083` | Wind | Block | Cyclone (102060) |
| `3D_0830` | Fire | Shoot | Atomic Flare (100830), Atomic Flare (100839) |
| `3D_084` | Wood | Block | FeikuBall (102070) |
| `3D_0840` | Wood | Shoot | SekyuritiShot (100840) |
| `3D_085` | Wood | Block | Kagenui (102080) |
| `3D_0850` | Wood | Shoot | Supernova (100850) |
| `3D_086` | Earth | Block | Shikofumi (102090) |
| `3D_0860` | Wind | Shoot | Space Penguin (100860) |
| `3D_087` | Earth | Block | Ho-ntorein (102100), Act 102108, Ho-ntorein (102109) |
| `3D_0870` | Wood | Shoot | Waiba-nCrash (100870) |
| `3D_088` | Wind | Block | Hurricane Arrow (102110) |
| `3D_0880` | Wind | Shoot | Waiba-nBlizzard (100880) |
| `3D_089` | Wind | Block | Supiningukato (102120), Act 102128, Supiningukato (102129) |
| `3D_0900` | Wood | Shoot | Dark Phoenix (100900) |
| `3D_091` | Wood | Block | Onryou (102140) |
| `3D_0910` | Fire | Shoot | Triple Bu-suto (100910) |
| `3D_092` | Wood | Block | Doperugenga- (102150) |
| `3D_0920` | Fire | Shoot | Neo Galaxy (100920) |
| `3D_093` | Earth | Block | Kagomekagome (102160) |
| `3D_0930` | Fire | Shoot | AsarutoShoot (100930) |
| `3D_094` | Wood | Block | Ha-vesuto (102170) |
| `3D_0940` | Wind | Shoot | God Break (100940) |
| `3D_095` | Fire | Block | SabakinoIron Hammer (102180), Act 102188, SabakinoIron Hammer (102189) |
| `3D_0950` | Earth | Shoot | Mega Tonhedo (100950), Mega Tonhedo (100959) |
| `3D_096` | Earth | Block | Mega Kueiku (102190) |
| `3D_0960` | Fire | Shoot | TsuutenkakuShoot (100960), TsuutenkakuShoot (100969) |
| `3D_097` | Wind | Block | Blade Ataku (102200) |
| `3D_0970` | Wind | Shoot | Northern Impact (100970), Northern Impact (100979) |
| `3D_098` | Earth | Block | Ushironoshoumen (102210) |
| `3D_0980` | Wind | Shoot | Fire Blizzard (100890), Fire Blizzard (100980) |
| `3D_099` | Wood | Catch | Yugamukuukan (103040), Yugamukuukan (103040) |
| `3D_0990` | Wind | Shoot | Crossfire (100750), Crossfire (100990) |
| `3D_100` | Fire | Catch | Kaunta-Strike (103050), Kaunta-Strike (103050) |
| `3D_101` | Earth | Catch | Go-ruzurashi (103060), Go-ruzurashi (103060) |
| `3D_102` | Earth | Catch | Triple Defense (103070), Triple Defense (103070) |
| `3D_103` | Wind | Catch | Tornado Catch (103090), Tornado Catch (103090) |
| `3D_104` | Earth | Catch | TafunesuBlock (103100), TafunesuBlock (103100) |
| `3D_105` | Fire | Catch | Furupawa-Shield (103110), Furupawa-Shield (103110) |
| `3D_106` | Earth | Catch | Makiwarichopu (103120), Makiwarichopu (103120) |
| `3D_107` | Wind | Catch | Tsumuji (103130), Tsumuji (103130) |
| `3D_108` | Fire | Catch | Rocket Kobushi (103140), Rocket Kobushi (103140) |
| `3D_109` | Earth | Catch | WairudoClaw (103150), WairudoClaw (103150) |
| `3D_110` | Earth | Catch | Giga NtoWall (103160), Giga NtoWall (103160) |
| `3D_111` | Wind | Catch | Kogarashi (103170), Kogarashi (103170) |
| `3D_112` | Wood | Catch | Kira-Blade (103180), Kira-Blade (103180) |
| `3D_113` | Wind | Catch | TsunamiWall (103190), TsunamiWall (103190) |
| `3D_114` | Fire | Catch | Explosive Punch (103200), Explosive Punch (103200) |
| `3D_115` | Earth | Catch | Majin The Hand (103210), Majin The Hand (103210), Majin The Hand (103470) (+1) |
| `3D_116` | Wood | Shoot | 皇帝Penguin 2 No. (100390), BunshinPenguin (104490) |
| `3D_117` | Fire | Shoot | The Galaxy (100380) |
| `3D_118` | Wind | Shoot | KorodoraShoot (100410) |
| `3D_120` | Wind | Shoot | Eternal Blizzard (100430), Act 100431 |
| `3D_1240` | Wood | Dribble | Maboroshidoriburu (101240) |
| `3D_1250` | Earth | Dribble | Toumeifeinto (101250) |
| `3D_1260` | Fire | Dribble | RepuuDash (101260) |
| `3D_1270` | Earth | Dribble | NininSun Kyaku (101270) |
| `3D_1280` | Wind | Dribble | O-roradoriburu (101280) |
| `3D_1290` | Fire | Dribble | Hitoriwantsu- (101290) |
| `3D_1300` | Wood | Dribble | Dual Pasu (101300) |
| `3D_1310` | Fire | Dribble | Fu-sengamu (101310) |
| `3D_1320` | Earth | Dribble | Purimadonna (101320) |
| `3D_1330` | Fire | Dribble | Arumajirosa-kasu (101330) |
| `3D_1340` | Fire | Dribble | Judge Through 2 (101340) |
| `3D_1350` | Earth | Dribble | Triple Dash (101350) |
| `3D_1360` | Fire | Dribble | Lightning Accel (101360) |
| `3D_1370` | Wind | Dribble | Aikidou (101370) |
| `3D_1380` | Earth | Dribble | Mogurashafuru (101380) |
| `3D_1390` | Wood | Dribble | Tatsumakidokugiri (101390) |
| `3D_1400` | Wood | Dribble | Wa-puDrive (101400) |
| `3D_1410` | Fire | Dribble | Meteor Shawa- (101410) |
| `3D_1420` | Wood | Dribble | SazanCross Kato (101420) |
| `3D_1430` | Wind | Dribble | Ribonshawa- (101430) |
| `3D_1440` | Wind | Dribble | Oouchiwa (101440) |
| `3D_1450` | Fire | Dribble | Flame Be-ru (101450) |
| `3D_1460` | Wind | Dribble | Wo-ta-be-ru (101460) |
| `3D_1470` | Wood | Dribble | Killer Fields (101470), Act 900404 |
| `3D_1480` | Earth | Dribble | Kangaru-Kick (101480) |
| `3D_1490` | Fire | Dribble | NarakuDrop (101490) |
| `3D_1500` | Earth | Dribble | Shiza-su Bomb (101500) |
| `3D_1510` | Fire | Dribble | Ji Ikarosu (101510) |
| `3D_1530` | Wind | Dribble | Wind God's Dance (101530) |
| `3D_1540` | Wind | Dribble | Biguka-do (101540) |
| `3D_1550` | Wood | Dribble | Matador Feint (101550) |
| `3D_1560` | Earth | Dribble | Super Erashiko (101560) |
| `3D_1570` | Wood | Dribble | Eko-Ball (101570) |
| `3D_1580` | Fire | Dribble | Raia-Shot (101580) |
| `3D_1590` | Wind | Dribble | Air Raido (101590) |
| `3D_1600` | Fire | Dribble | Judge Through 3 (101600) |
| `3D_1610` | Fire | Dribble | Doguran (101610) |
| `3D_1620` | Earth | Dribble | Ｕ Bo-to (101620) |
| `3D_1630` | Wood | Dribble | UrutoraMoon (101630) |
| `3D_1640` | Wind | Dribble | EnzeruBall (101640) |
| `3D_1650` | Wood | Dribble | Devil Ball (101650) |
| `3D_2220` | Fire | Block | Shu-tinguStar (102220), Act 102228, Shu-tinguStar (102229) |
| `3D_2230` | Wind | Block | Ice Ground (102230) |
| `3D_2240` | Wood | Block | Bunshindifensu (102240) |
| `3D_2250` | Earth | Block | Block Sa-kasu (102250) |
| `3D_2260` | Earth | Block | Hebi-beibi- (102260), Act 102268, Hebi-beibi- (102269) |
| `3D_2270` | Wind | Block | The Tower (102270), Act 102278, The Tower (102279) |
| `3D_2280` | Fire | Block | FotonFlash (102280) |
| `3D_2290` | Earth | Block | Gurabiteishon (102290), Act 102298, Gurabiteishon (102299) |
| `3D_2300` | Wood | Block | Dual Storm (102300) |
| `3D_2310` | Fire | Block | JaiantoSpin (102310), Act 102318, JaiantoSpin (102319) |
| `3D_2320` | Fire | Block | Feikubonba- (102320) |
| `3D_2330` | Fire | Block | Borukeinokato (102330), Act 102338, Borukeinokato (102339) |
| `3D_2340` | Wood | Block | Rock Wall Damu (102340), Act 102348, Rock Wall Damu (102349) |
| `3D_2350` | Fire | Block | Super Shikofumi (102350), Act 102358, Super Shikofumi (102359) |
| `3D_2360` | Fire | Block | PuraNet Shield (102360) |
| `3D_2370` | Wood | Block | Sigma Zone (102370) |
| `3D_2380` | Wind | Block | Double Cyclone (102380) |
| `3D_2390` | Earth | Block | No-esukeipu (102390) |
| `3D_2400` | Fire | Block | Flame Dance (102400) |
| `3D_2410` | Wood | Block | Asuteroidoberuto (102410), Act 102418, Asuteroidoberuto (102419) |
| `3D_2420` | Earth | Block | BodiShield (102420) |
| `3D_2430` | Wind | Block | PurofairuZone (102430) |
| `3D_2440` | Earth | Block | Mega Wall (102440), Act 102448, Mega Wall (102449) |
| `3D_2450` | Earth | Block | Ro-doro-ratakuru (102450), Act 102458, Ro-doro-ratakuru (102459) |
| `3D_2460` | Wood | Block | Gudosumeru (102460) |
| `3D_2470` | Fire | Block | Igunaitosuti-ru (102470) |
| `3D_2480` | Wind | Block | Whale Guard (102480) |
| `3D_2490` | Wind | Block | Senpuujin (102490), Act 102498, Senpuujin (102499) |
| `3D_2500` | Fire | Block | Madoekusupuresu (102500) |
| `3D_2510` | Wind | Block | Furo-zunsuti-ru (102510) |
| `3D_2520` | Wind | Block | Pa-fekuto Tower (102520) |
| `3D_2530` | Wood | Block | Demon Kato (102530), Act 102538, Demon Kato (102539) |
| `3D_2540` | Wind | Block | Snow Angel (102540) |
| `3D_2550` | Earth | Block | Ba-Barrier Nnotate (102550), Act 102558, Ba-Barrier Nnotate (102559) |
| `3D_2560` | Earth | Block | Grand Kueiku (102560), Act 102568, Grand Kueiku (102569) |
| `3D_2570` | Wind | Block | Deza-toStorm (102570) |
| `3D_2580` | Wood | Block | Suni-kingureido (102580) |
| `3D_2590` | Earth | Block | GureibuStone (102590) |
| `3D_2600` | Fire | Block | Ground Fire (Jibashiri Kaen) (102600) |
| `3D_2610` | Earth | Block | Heavy/Iron Wall (102610), Act 102618, Heavy/Iron Wall (102619) |
| `3D_2620` | Earth | Block | Pawa-cha-ji (102620) |
| `3D_2630` | Wind | Block | Vacuum Demon (Shinkuuma) (102630), Act 102638, Vacuum Demon (Shinkuuma) (102639) |
| `3D_2640` | Wood | Block | Werukamubaku (102640) |
| `3D_2650` | Fire | Block | Rolling Suraido (102650) |
| `3D_2670` | Earth | Block | Stone Purizun (102670) |
| `3D_2680` | Earth | Block | The Mountain (102680), Act 102688, The Mountain (102689) |
| `3D_2690` | Fire | Block | JiguzaguFlame (102690) |
| `3D_2700` | Wind | Block | Go-tou Heaven (102700) |
| `3D_2710` | Wood | Block | Go-tou Heru (102710) |
| `3D_3230` | Wood | Catch | Mugen The Hand (103230), Mugen The Hand (103230), Act 905301 |
| `3D_3240` | Earth | Catch | DokonjouCatch (103240), DokonjouCatch (103240) |
| `3D_3250` | Fire | Catch | Hot-Blooded Hedo (103250), Hot-Blooded Hedo (103250) |
| `3D_3260` | Wind | Catch | O-roraka-ten (103260), O-roraka-ten (103260) |
| `3D_3270` | Earth | Catch | Chabudaigaeshi (103270), Chabudaigaeshi (103270) |
| `3D_3280` | Fire | Catch | Kaenhousha (103280), Kaenhousha (103280) |
| `3D_3290` | Fire | Catch | Beast Fang (103290), Beast Fang (103290) |
| `3D_3300` | Fire | Catch | Drill Sumasha- (103300), Drill Sumasha- (103300) |
| `3D_3310` | Wood | Catch | BunshinBlock (103310), BunshinBlock (103310) |
| `3D_3330` | Wood | Catch | Surashuneiru (103330), Surashuneiru (103330) |
| `3D_3340` | Wood | Catch | Dual Smash (103340), Dual Smash (103340) |
| `3D_3350` | Fire | Catch | Double Rocket (103350), Double Rocket (103350) |
| `3D_3360` | Wind | Catch | Hanafubuki (103360), Hanafubuki (103360) |
| `3D_3370` | Wind | Catch | Suwandaibu (103370), Suwandaibu (103370) |
| `3D_3380` | Fire | Catch | God Hand Triple (103380), God Hand Triple (103380) |
| `3D_3390` | Wood | Catch | Black Hole (103390), Black Hole (103390) |
| `3D_3400` | Wind | Catch | Se-futipurotekuto (103400), Se-futipurotekuto (103400) |
| `3D_3410` | Wood | Catch | Wormhole (103410), Wormhole (103410) |
| `3D_3420` | Wind | Catch | Wall of Spacetime (103420), Wall of Spacetime (103420) |
| `3D_3430` | Wind | Catch | Procyon Net (103430), Procyon Net (103430) |
| `3D_3440` | Wind | Catch | Fist of Justice (103440), Fist of Justice (103440) |
| `3D_3450` | Fire | Catch | Ba-nauto (103450), Ba-nauto (103450) |
| `3D_3460` | Wind | Catch | Ice Block (103460), Ice Block (103460) |
| `3D_3490` | Earth | Catch | God Hand (103000), God Hand (103000), Act 103490 (+1) |
| `3D_3500` | Wood | Catch | Ijigen The Hand (103500), Ijigen The Hand (103500), Act 905305 |
| `3D_3510` | Earth | Catch | Hammer of Wrath (103510), Hammer of Wrath (103510), Act 905303 (+1) |
| `3D_3520` | Fire | Catch | Tamashii The Hand (103520), Tamashii The Hand (103520), Act 905307 |
| `3D_3530` | Fire | Catch | God Hand X (103530), God Hand X (103530), Act 905308 |
| `3D_3540` | Wood | Catch | Maou the Hand (103540), Maou the Hand (103540), Act 905309 |
| `3D_3550` | Earth | Catch | God Catch (103550), God Catch (103550), Act 905306 |
| `3D_3560` | Wind | Catch | Storm Raida- (103560), Storm Raida- (103560) |
| `3D_3570` | Earth | Catch | Flash Apa- (103570), Flash Apa- (103570) |
| `3D_3580` | Fire | Catch | Daibakuhatsuharite (103580), Daibakuhatsuharite (103580) |
| `3D_3590` | Wind | Catch | Great Barrier Ri-fu (103590), Great Barrier Ri-fu (103590), Act 905302 |
| `3D_3600` | Wood | Catch | Bigusupaida- (103600), Bigusupaida- (103600) |
| `3D_3610` | Wind | Catch | Garati-n (103610), Garati-n (103610) |
| `3D_3620` | Earth | Catch | Colosseo Guard (103620), Colosseo Guard (103620) |
| `3D_3630` | Fire | Catch | Mirionhanzu (103630), Mirionhanzu (103630) |
| `3D_3640` | Earth | Catch | Kapoeirasunachi (103640), Kapoeirasunachi (103640) |
| `3D_3650` | Wood | Catch | Sutinga- (103650), Sutinga- (103650) |
| `3D_3660` | Fire | Catch | Shoot Rapu (103660), Shoot Rapu (103660) |
| `3D_3670` | Earth | Catch | Ka-dopurotekuto (103670), Ka-dopurotekuto (103670) |
| `3D_3680` | Wind | Catch | Haiborute-ji (103680), Haiborute-ji (103680) |
| `3D_3690` | Earth | Catch | Omega the Hand (103690), Omega the Hand (103690) |
| `3D_3700` | Wind | Catch | Electric Trap (103700), Electric Trap (103700) |
| `3D_3710` | Wind | Catch | Ho-ri-Zone (103710), Ho-ri-Zone (103710) |
| `3D_3720` | Wood | Catch | Ji Endo (103720), Ji Endo (103720) |
| `3D_3730` | Wind | Catch | Ni-doruHammer (103730), Ni-doruHammer (103730) |
| `3D_4000` | Earth | Shoot | Tiger Drive (104000) |
| `3D_4010` | Wind | Shoot | Excalibur (104010), Act 905203 |
| `3D_4020` | Fire | Shoot | HeruFire (104020) |
| `3D_4030` | Wind | Shoot | The Typhoon (104030) |
| `3D_4040` | Wind | Shoot | TatsumakiDrop (104040), TatsumakiDrop (104049) |
| `3D_4050` | Wind | Shoot | Thunder Beast (104050) |
| `3D_4060` | Fire | Shoot | Tiger Storm (104060) |
| `3D_4070` | Wood | Shoot | Dragon Slayer (104070), Dragon Slayer (104079), Act 905204 |
| `3D_4080` | Earth | Shoot | Guradiusua-chi (104080) |
| `3D_4090` | Wood | Shoot | 皇帝Penguin 3 No. (104090) |
| `3D_4100` | Wood | Shoot | Guranfenriru (104100), Act 900701 |
| `3D_4110` | Earth | Shoot | Odin Sword (104110), Odin Sword (104119) |
| `3D_4120` | Earth | Shoot | Heaven Drive (104120) |
| `3D_4130` | Earth | Shoot | Strike Samba (104130), Act 905207 |
| `3D_4140` | Wind | Shoot | The Birth (104140) |
| `3D_4150` | Fire | Shoot | Big Bang (104150) |
| `3D_4160` | Wind | Shoot | The Hurricane (104160) |
| `3D_4170` | Wind | Shoot | Mega Rodon (104170), Act 905202 |
| `3D_4180` | Earth | Shoot | Paladin Strike (104180), Paladin Strike (104189), Act 905205 |
| `3D_4190` | Wood | Shoot | Banana Shoot (104190), Act 104191, Banana Shoot (400020) |
| `3D_4200` | Wind | Shoot | The Tube (104200), Act 104201, The Tube (400021) |
| `3D_4210` | Fire | Shoot | GanShot (104210) |
| `3D_4220` | Fire | Shoot | Bakunetsu Screw (104220), Bakunetsu Screw (104229), Act 905208 |
| `3D_4230` | Wood | Shoot | Mirage Shoot (104230), Mirage Shoot (104239) |
| `3D_4240` | Wood | Shoot | Pegasus Shot (104240), Pegasus Shot (104249) |
| `3D_4250` | Earth | Shoot | Unicorn Boost (104250), Unicorn Boost (104259) |
| `3D_4260` | Earth | Shoot | Jet Stream (104260) |
| `3D_4270` | Fire | Shoot | Grand Fire (104270) |
| `3D_4280` | Earth | Shoot | Brave Shot (104280) |
| `3D_4290` | Wood | Shoot | Chaos Break (104290), Act 900401, Act 900402 (+1) |
| `3D_4300` | Wood | Shoot | Astro Gate (104300), Astro Gate (104309) |
| `3D_4310` | Fire | Shoot | Double Jo- (104310) |
| `3D_4320` | Earth | Shoot | EferuDrive (104320), EferuDrive (104329) |
| `3D_4330` | Earth | Shoot | SuRing Shot (104330) |
| `3D_4340` | Wood | Shoot | Ka-dobaStar (104340) |
| `3D_4350` | Fire | Shoot | 皇帝Penguin X (104350), Act 905209 |
| `3D_4360` | Fire | Shoot | ＲCShoot (104360) |
| `3D_4370` | Fire | Shoot | X Blast (104370) |
| `3D_4380` | Earth | Shoot | God Cannon (104380), God Cannon (104389) |
| `3D_4390` | Wood | Shoot | Dark Matter (104390) |
| `3D_4400` | Earth | Shoot | Shadow Rei (104400), Shadow Rei (104460) |
| `3D_4410` | Fire | Shoot | MakishimamuFire (104410), MakishimamuFire (104419) |
| `3D_4420` | Wind | Shoot | Puraimurejiendo (104420), Puraimurejiendo (104429) |
| `3D_4430` | Fire | Shoot | Death Rain (104430) |
| `3D_4440` | Wood | Shoot | Death Spear (104440) |
| `3D_4450` | Earth | Shoot | Death Break (104450) |
| `3D_4470` | Fire | Shoot | Celestial Smash (Tenkuu Otoshi) (104470), Celestial Smash (Tenkuu Otoshi) (104479) |
| `3D_770` | None | BasicCatch | Catch (21000), Punching (21010), Act 100001 (+8) |
| `3D_771` | - | - | Act 100001, Act 100006, Act 100007 (+2) |
| `3D_775` | - | - | Act 70000, Act 70004, Act 70005 |
| `3D_776` | - | - | Act 71000, Act 71002, Act 71002 |
| `3D_780` | Earth | Catch | Infinite NoWall (103220), Infinite NoWall (103220), Act 103221 (+1) |
| `3D_800` | - | - | Act 130040, Act 130041 |
| `3D_801` | - | - | Act 130140, Act 130141 |
| `3D_802` | - | - | Act 130240, Act 130241 |
| `3D_803` | - | - | Act 130340, Act 130341 |
| `3D_804` | - | - | Act 130440, Act 130441 |
| `3D_805` | - | - | Act 130540, Act 130541 |
| `3D_806` | - | - | Act 130640, Act 130641 |
| `3D_807` | - | - | Act 130700, Act 130701 |
| `3D_808` | - | - | Act 130800, Act 130801 |
| `3D_9000` | Tactics | Tactics | Route of Sky (400000) |
| `3D_9001` | Tactics | Tactics | Box Lock Defense (400001) |
| `3D_9002` | Tactics | Tactics | Dual Typhoon (400002) |
| `3D_9003` | Tactics | Tactics | Absolute Knights (400003) |
| `3D_9004` | Tactics | Tactics | Perfect Zone Press (400004) |
| `3D_9005` | Tactics | Tactics | Invincible Lance (400005) |
| `3D_9006` | Tactics | Tactics | Andes Antlion (400006) |
| `3D_9007` | Tactics | Tactics | Ghost Lock (400007), Act 410007 |
| `3D_9008` | Tactics | Tactics | Crescent Moon Formation (400008) |
| `3D_9009` | Tactics | Tactics | Rolling Thunder (400009) |
| `3D_9010` | Tactics | Tactics | Emperor Road (400010) |
| `3D_9011` | Tactics | Tactics | Catenaccio Counter (400011) |
| `3D_9012` | Tactics | Tactics | Amazon River Wave (400012) |
| `3D_9013` | Tactics | Tactics | Circle Play Drive (400013) |
| `3D_9014` | Tactics | Tactics | Saint Flash (400014) |
| `3D_9015` | Tactics | Tactics | Black Thunder (400015) |
| `3D_9016` | Tactics | Tactics | Slow Time (400016) |
| `3D_9017` | Tactics | Tactics | Quick Time (400017) |
| `3D_9018` | Tactics | Tactics | Dancing Ball Escape (400018) |
| `3D_998` | Earth | Shoot | The Crest (Mod) (109980), The Crest (Mod) (109989) |
| `3D_999` | Wind | Shoot | 技tesuto1 (109990) |
