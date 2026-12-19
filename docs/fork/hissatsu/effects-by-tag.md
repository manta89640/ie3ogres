# 3D Effects & Particles Catalog (By Visual Motif)

> **Important:** IE3 has no separate particle (`.spa`) engine — **every particle, burst, trail, aura, creature, and weather effect is a 3D effect pac** (`files/data_iz/effect3d/eff/effXXXXXXXX.pac`) containing an NSBMD mesh + TEX0 textures + NSBCA joint animation + NSBMA material fade + NSBTA UV scroll + NSBTP texture swap.

Pick any effect below to **borrow its meshes directly** (`MESH_SOURCES` in a mod recipe, re-animated with custom NSBCA/NSBMA) or **study its part hierarchy** when building custom procedural meshes with `effectmodel.py`.

Animation flags: `A` = NSBCA (joint motion), `M` = NSBMA (alpha/color fade), `T` = NSBTA (UV scroll/scale), `P` = NSBTP (texture swap).

## Shared Utility Effects (`eff00000100`..`eff00000600`) (6)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff00000100` | Keeper / Inazuma Hit Flash | yellow, cyan, magenta | `AM--` | world | 2 nodes |
| `eff00000200` | Common Hit Impact Spark | yellow, magenta | `AM--` | world | 2 nodes |
| `eff00000300` | Sliding Tackle Dust & Sparks | red, orange, yellow | `AM--` | world | 13 nodes |
| `eff00000400` | Fullscreen Anime Speed Lines (Black/White) | white | `AM--` | hidden,screen-2D | 3 nodes |
| `eff00000500` | Common Kick Impact Burst | red, yellow, orange | `AM--` | world | 9 nodes |
| `eff00000600` | Hissatsu Activation Cut-In Shine | blue, cyan | `AM--` | world | 6 nodes |

## Creatures, Spirits & Giant Hands (Dragons, Penguins, Phoenixes, Wolves, Majin, Hands, Wings) (193)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10005001` | Dragon Crash — Energy Aura & Impact Flash | cyan, blue, green | `AMT-` | world | `_11_d_aura_19` (energy-aura), `_60_hit_20` (impact-flash), `_61_hit_20` (impact-flash), `_70_hit_21` (impact-flash), `_71_hit_21` (impact-flash) |
| `eff10005010` | Dragon Crash — Creature Head & Beast Jaw | blue, red, cyan | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff10009010` | Hawk Shot — Wing | red, magenta, orange | `A---` | world | 11 nodes |
| `eff10010010` | Meteor Ataku — Dragon | blue, cyan, green | `AMT-` | world | `ryuhai` (dragon) |
| `eff10011001` | Snake Shot — Impact Flash & Serpent | cyan, green, red | `AMT-` | world | `_05_hit_16` (impact-flash) |
| `eff10023001` | Condor Daibu — Energy Aura & Impact Flash | yellow, cyan, green | `AMT-` | world | `aura` (energy-aura), `aura_16` (energy-aura), `aura_17` (energy-aura), `aura_18` (energy-aura), `b_hit1` (impact-flash) |
| `eff10024010` | Ran Ball Ran — Dragon | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10033001` | God Knows — Core Glow & Energy Aura | magenta, cyan | `AMT-` | world | `_30_sin_17` (core-glow), `_30_sin_18` (core-glow), `_31_aura_19` (energy-aura), `_90_hitray_24` (light-ray), `_94_ray_18` (light-ray) |
| `eff10033010` | God Knows — Wing | green | `A---` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing) |
| `eff10034010` | Dragon Tornado — Creature Head & Beast Jaw | blue, red, cyan | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff10034011` | Dragon Tornado — Creature Head & Beast Jaw | red, orange, yellow | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff10034012` | Dragon Tornado — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10036010` | Flame Nokazamidori — Wing | red, yellow, orange | `AM--` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing), `wing` (wing) |
| `eff10038010` | The Galaxy — Giant Hand | green, cyan | `A---` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand) |
| `eff10039010` | 皇帝Penguin 2 No. — Penguin | blue, red, orange | `A---` | world | `penguin1` (penguin), `penguin2` (penguin), `penguin3` (penguin), `penguin4` (penguin), `penguin5` (penguin) |
| `eff10040001` | The Phoenix — Energy Aura & Motion Trail | red, orange, yellow | `AMT-` | world | `_00_aura_30` (energy-aura), `_00_aura_31` (energy-aura), `_10_kiseki_17` (motion-trail), `_10_kiseki_18` (motion-trail), `_11_kiseki_16` (motion-trail) |
| `eff10040002` | The Phoenix — Phoenix | red, orange, yellow | `AMT-` | world | 6 nodes |
| `eff10040010` | The Phoenix — Wing & Creature Tail | red, yellow, orange | `A---` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing), `tail1` (creature-tail) |
| `eff10040011` | The Phoenix — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10041010` | KorodoraShoot — Beast Jaw & Lightning Bolt | red, yellow, magenta | `A---` | world | `jaw` (beast-jaw), `inazuma` (lightning-bolt) |
| `eff10044010` | Bakunetsu Storm — Creature Head | red, orange, yellow | `AM--` | world | `head` (creature-head) |
| `eff10050010` | Meteor Blade — Dragon | red, magenta | `A-T-` | world | `ryuhai` (dragon) |
| `eff10053010` | Kunfu-ataku — Dragon | blue, cyan | `AMT-` | world | `a_tetsu_ryuhai` (dragon) |
| `eff10056001` | Kurukuruhedo — Dragon & Vortex Swirl | blue, yellow, red | `AMT-` | world | `_00_ryuhai` (dragon), `_13_uzu_18` (vortex-swirl), `_20_kasa_19` (halo-dome), `_60_line_21` (speed-line), `_65_sin_18` (core-glow) |
| `eff10058010` | Abisegeri — Dragon & Scrolling Tube | blue, red, green | `A-T-` | world | `a_abise_ryuhai` (dragon) |
| `eff10059010` | Dragon Cannon — Creature Head & Beast Jaw | red, orange, yellow | `AM--` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw1` (beast-jaw) |
| `eff10059011` | Dragon Cannon — Speed Line | red, orange | `A-T-` | world | `a_w00_sen` (speed-line) |
| `eff10060011` | Dual Strike — Dragon | red, green, blue | `AMT-` | world | `g_st_ryu_01` (dragon), `g_st_ryu_02` (dragon), `g_st_ryu_03` (dragon) |
| `eff10061001` | Wolf Legend — Jump Burst & Wind Gust | yellow, red, orange | `AMT-` | world | `a_jump_01` (jump-burst), `c_wind_root` (wind-gust), `d_cylinder1` (energy-pillar), `d_cylinder2` (energy-pillar), `d_cylinder3` (energy-pillar) |
| `eff10061002` | Wolf Legend — Crescent Moon & Energy Aura | yellow, red, magenta | `AMT-` | world | `b_moon` (crescent-moon), `c_aura` (energy-aura), `f_impact1` (impact-burst) |
| `eff10061010` | Wolf Legend — Beast Jaw & Wolf | red, orange | `AM--` | world | `jaw` (beast-jaw) |
| `eff10062010` | 皇帝Penguin 1 No. — Penguin | red, orange, yellow | `A---` | world | `penguin1` (penguin), `penguin2` (penguin), `penguin3` (penguin), `penguin4` (penguin), `penguin5` (penguin) |
| `eff10068001` | Dragon Grand — Ground Crack & Smoke Puff | red, orange, yellow | `AMT-` | world | `_01_hibi_172122` (ground-crack), `_1_hibi_1_17` (ground-crack), `_1_hibi_2_21` (ground-crack), `_1_hibi_3_22` (ground-crack), `_03_hibi_1819` (ground-crack) |
| `eff10068010` | Dragon Grand — Creature Head & Beast Jaw | red, blue, green | `AM--` | world | `b_head` (creature-head), `jaw` (beast-jaw), `b_jaw` (beast-jaw) |
| `eff10068011` | Dragon Grand — Dragon | red, orange, yellow | `A-T-` | world | `a_ryuhai` (dragon) |
| `eff10069002` | Tri-Pegasus — Core Glow & Shockwave Ring | cyan, blue, green | `AMT-` | world | `_56_sin_25` (core-glow), `_70_ring_21` (shockwave-ring), `_71_ring_20` (shockwave-ring), `_76_hit_29` (impact-flash) |
| `eff10069003` | Tri-Pegasus — Energy Aura | cyan, blue | `AMT-` | world | `_00_aura_c3_31` (energy-aura), `_02_aura_c3_32` (energy-aura) |
| `eff10069010` | Tri-Pegasus — Wing & Creature Tail | cyan, blue | `AM--` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing), `tail1` (creature-tail) |
| `eff10069012` | Tri-Pegasus — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10076001` | Eagle BaStar — Smoke Puff & Impact Flash | yellow, magenta, red | `AMT-` | world | `_10_kem_28` (smoke-puff), `_10_kem_29` (smoke-puff), `_15_kem_30` (smoke-puff), `_15_kem_31` (smoke-puff), `_40_hit_16` (impact-flash) |
| `eff10076010` | Eagle BaStar — Eagle | red, yellow, magenta | `A---` | world | 11 nodes |
| `eff10076011` | Eagle BaStar — Dragon | blue, red, green | `AMT-` | world | `a_eagle_ryuhai` (dragon) |
| `eff10077010` | Batafuraidori-mu — Wing & Sonic Wave | magenta, cyan, blue | `AMT-` | world | `l_wing` (wing), `r_wing` (wing), `e_sonic_01` (sonic-wave), `e_sonic_02` (sonic-wave), `e_sonic_3` (sonic-wave) |
| `eff10079010` | Gaia Break — Dragon & Boulder | orange, red, yellow | `AMT-` | world | `a_ryuhai_null` (dragon), `b_ryuhai` (dragon), `rock_set` (boulder), `g_rock_01` (boulder), `g_rock_02` (boulder) |
| `eff10080010` | Mega NeCrash — Dragon | blue, red, green | `AMT-` | world | `a_megahe_ryuhai` (dragon) |
| `eff10084010` | SekyuritiShot — Dragon | blue | `AMT-` | world | `secu_ryuhai` (dragon) |
| `eff10085010` | Supernova — Dragon | blue | `A-T-` | world | `nova_ryuhai` (dragon) |
| `eff10086010` | Space Penguin — Spark | cyan, green | `AM--` | world | `test_space11` (spark), `test_space12` (spark), `test_space13` (spark), `test_space14` (spark), `test_space15` (spark) |
| `eff10087010` | Waiba-nCrash — Creature Head & Beast Jaw | blue, red, yellow | `AM--` | world | `head` (creature-head), `jaw` (beast-jaw) |
| `eff10087011` | Waiba-nCrash — Creature Head | white | `AM--` | world | `head` (creature-head) |
| `eff10088010` | Waiba-nBlizzard — Creature Head & Beast Jaw | blue, red, yellow | `AM--` | world | `head` (creature-head), `jaw` (beast-jaw) |
| `eff10090001` | Dark Phoenix — Phoenix & Shockwave Ring | blue, purple, magenta | `AMT-` | world | `_10_phenix_24` (phoenix), `_15_phenix_25` (phoenix), `_30_ring_16` (shockwave-ring), `_50_phenix_2930` (phoenix), `d_phenix_u_29` (phoenix) |
| `eff10090010` | Dark Phoenix — Wing & Creature Tail | blue, purple, magenta | `AM--` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing), `tail1` (creature-tail) |
| `eff10090011` | Dark Phoenix — Speed Line | red, magenta | `AMT-` | world | `a_w00_sen_01` (speed-line), `a_w00_sen_02` (speed-line) |
| `eff10091001` | Triple Bu-suto — Impact Flash & Creature Tail | yellow, orange, red | `AMT-` | world | `_05_hit1_18` (impact-flash), `_06_hit2_20` (impact-flash), `_07_hit3_27` (impact-flash), `_07_hit3_28` (impact-flash), `_08_tail_26` (creature-tail) |
| `eff10092010` | Neo Galaxy — Dragon | red, orange, yellow | `A-T-` | world | `a_ryuhai` (dragon) |
| `eff10094002` | God Break — Feather/Wing | magenta, yellow, red | `AMT-` | world | `_99_hane_1925` (feather/wing), `hane19` (feather/wing), `hane20` (feather/wing), `hane21` (feather/wing), `hane22` (feather/wing) |
| `eff10094010` | God Break — Wing | yellow, red, magenta | `AM--` | world | `a_wing_r1` (wing), `a_wing_r2` (wing), `b_wing_l1` (wing), `b_wing_l2` (wing), `wing_1` (wing) |
| `eff10094011` | God Break — Dragon | green, cyan, lime | `A-T-` | world | 2 nodes |
| `eff10095001` | Mega Tonhedo — Lightning Bolt & Light Glow | yellow, magenta, orange | `AMT-` | world | `_10_ina_18` (lightning-bolt), `_10_ina_19` (lightning-bolt), `_10_ina_20` (lightning-bolt), `_10_ina_21` (lightning-bolt), `_10_ina_22` (lightning-bolt) |
| `eff10095010` | Mega Tonhedo — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand) |
| `eff10096010` | TsuutenkakuShoot — Dragon & Scrolling Tube | red, orange, yellow | `AMT-` | world | `a_ryuhai` (dragon) |
| `eff10098010` | Fire Blizzard — Dragon | blue, cyan, green | `A-T-` | world | `ryuhai` (dragon) |
| `eff10112010` | Super Sukyan — Dragon | blue, cyan | `A-T-` | world | `ryuuhai_c` (dragon) |
| `eff10120010` | Judge Through — Dragon | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10130011` | Dual Pasu — Dragon | red, green, blue | `A-T-` | world | `g_p_ryu_01` (dragon), `g_p_ryu_02` (dragon), `g_p_ryu_03` (dragon) |
| `eff10132001` | Purimadonna — Slash Cut & Dragon | magenta, red, cyan | `AMT-` | world | `null_a_cut1_2` (slash-cut), `g_cut01_02_1` (slash-cut), `null_b_cut1_2` (slash-cut), `g_cut01_02_2` (slash-cut), `g_cut01_02_3` (slash-cut) |
| `eff10132003` | Purimadonna — Wing | magenta, red, cyan | `AMT-` | world | `u_wing_l1` (wing), `u_wing_l2` (wing), `u_wing_r1` (wing), `u_wing_r2` (wing), `u_wing_l3` (wing) |
| `eff10135010` | Triple Dash — Dragon | red, yellow, orange | `A-T-` | world | `j_t_d_ryu_1` (dragon) |
| `eff10136010` | Lightning Accel — Dragon | blue, cyan | `A-T-` | world | `ryuhai` (dragon) |
| `eff10141010` | Meteor Shawa- — Dragon & Meteor | blue, red, orange | `AMT-` | world | `a_ryuhai_all` (dragon) |
| `eff10147001` | Killer Fields — Kick Burst & Impact Flash | purple, blue, yellow | `AMT-` | world | `_10_kickB_17` (kick-burst), `_11_kickF_18` (kick-burst), `_15_hit_19` (impact-flash), `_20_uzu_null` (vortex-swirl), `_21_uzu_22` (vortex-swirl) |
| `eff10151001` | Ji Ikarosu — Smoke Puff & Impact Flash | orange, yellow, red | `AMT-` | world | `_10_kem_28` (smoke-puff), `_10_kem_29` (smoke-puff), `_15_kem_30` (smoke-puff), `_15_kem_31` (smoke-puff), `hit` (impact-flash) |
| `eff10151002` | Ji Ikarosu — Winged Spirit & Flash Burst | cyan, blue | `AMT-` | world | `icarus_A_l` (winged-spirit), `icarus_A_r` (winged-spirit), `c_flash3` (flash-burst), `y_sun_position` (solar-orb), `c_flash2` (flash-burst) |
| `eff10151003` | Ji Ikarosu — Winged Spirit | magenta, cyan | `AMT-` | world | `x_icarus_h_2` (winged-spirit), `x_icarus_h_3` (winged-spirit), `x_icarus_h_4` (winged-spirit), `x_icarus_h_5` (winged-spirit), `x_icarus_h_6` (winged-spirit) |
| `eff10151010` | Ji Ikarosu — Wing & Winged Spirit | cyan, blue | `AMT-` | world | `a_wing_r1` (wing), `a_wing_r2` (wing), `b_wing_l1` (wing), `b_wing_l2` (wing), `icarus_A_l` (winged-spirit) |
| `eff10164010` | EnzeruBall — Wing | yellow, red, magenta | `AM--` | world | `wing` (wing), `wing1` (wing) |
| `eff10165010` | Devil Ball — Creature Tail & Wing | dark-gray, gray | `AM--` | world | `tail` (creature-tail), `wing` (wing) |
| `eff10203001` | Earth Kueiku — Rock Debris & Shockwave | yellow, orange, red | `AMT-` | world | `_g_isi1` (rock-debris), `_g_isi2` (rock-debris), `_g_isi3` (rock-debris), `a_shock3` (shockwave), `b_shock1` (shockwave) |
| `eff10203010` | Earth Kueiku — Speed Line & Dragon | blue, cyan, green | `A-T-` | world | `line_center` (speed-line), `line1` (speed-line), `line2` (speed-line), `ryuhai` (dragon) |
| `eff10208001` | Kagenui — Energy Ribbon & Giant Hand | white, black | `AM--` | world | `c_17_sha_nobi_17` (energy-ribbon), `c_19_sha_hand_19` (giant-hand) |
| `eff10213010` | Super Sukyan — Dragon | blue, cyan | `A-T-` | world | `ryuhai` (dragon) |
| `eff10214001` | Onryou — Flash Burst & Giant Hand | blue, purple, magenta | `AMT-` | world | `b_flash` (flash-burst), `b_flash1` (flash-burst), `x_hand1` (giant-hand), `x_hand2` (giant-hand), `y_hand_null2` (giant-hand) |
| `eff10222001` | Shu-tinguStar — Energy Pillar & Dragon | yellow, orange, red | `AMT-` | world | `a_cylinder` (energy-pillar), `f_ryusei_aura2_3` (dragon), `b_ryusei_tail` (dragon), `d_ryusei_aura1` (dragon), `e_ryusei_aura2_1` (dragon) |
| `eff10223010` | Ice Ground — Dragon | blue, red, green | `AMT-` | world | `b_ryuhai` (dragon) |
| `eff10225001` | Block Sa-kasu — Creature Tail & Energy Disc | yellow, red, orange | `AMT-` | world | `a_bc_tailsmoke1` (creature-tail), `a_bc_tailsmoke2` (creature-tail), `a_disc` (energy-disc), `b_disc` (energy-disc), `last_smoke_null` (smoke-puff) |
| `eff10230010` | Dual Storm — Dragon | blue, red, green | `A-T-` | world | `a_ryuhai` (dragon) |
| `eff10234010` | Rock Wall Damu — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand) |
| `eff10234011` | Rock Wall Damu — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `z_hand1` (giant-hand) |
| `eff10237010` | Sigma Zone — Dragon | blue | `A-T-` | world | `nova_ryuhai` (dragon) |
| `eff10241010` | Asuteroidoberuto — Dragon | blue, cyan | `AMT-` | world | `b_ryuhai_cone1` (dragon), `ryuhai_plane_nul` (dragon), `b_ryuhai_plane1` (dragon) |
| `eff10248010` | Whale Guard — Whale | red, blue, yellow | `A---` | world | 7 nodes |
| `eff10253001` | Demon Kato — Primary VFX | blue, purple, cyan | `AMT-` | world | 15 nodes |
| `eff10256010` | Grand Kueiku — Dragon | red, magenta | `AMT-` | world | `a_gq_ryuhai` (dragon) |
| `eff10263001` | Vacuum Demon (Shinkuuma) — Impact Flash | blue, cyan, yellow | `AMT-` | world | `z_47_white1` (impact-flash) |
| `eff10264001` | Werukamubaku — Smoke Puff & Kick Burst | yellow, magenta, cyan | `AMT-` | world | `_05_smo_sc` (smoke-puff), `_05_smosc_17` (smoke-puff), `_05_smosc_18` (smoke-puff), `_05_smosc_19` (smoke-puff), `_15_kick_f_20` (kick-burst) |
| `eff10300001` | God Hand — Giant Hand & Energy Aura | yellow, orange, magenta | `AMT-` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand), `aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10300002` | God Hand — Giant Hand & Energy Aura | cyan, green, blue | `AMT-` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand), `aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10311001` | Furupawa-Shield — Giant Hand & Impact Burst | yellow, cyan, orange | `AMT-` | world | `l_hand` (giant-hand), `e_impact3` (impact-burst), `f_aura_5` (energy-aura), `f_aura_6` (energy-aura), `r_hand` (giant-hand) |
| `eff10314001` | Rocket Kobushi — Impact Flash & Energy Aura | yellow, orange, cyan | `AMT-` | world | `_00_hit1` (impact-flash), `_10_aura1` (energy-aura), `_10_aura_25` (energy-aura), `_11_aura_24` (energy-aura), `_20_aura_27` (energy-aura) |
| `eff10314010` | Rocket Kobushi — Giant Hand | yellow, orange, magenta | `AM--` | world | `Hand_SRT_null` (giant-hand), `hand_null` (giant-hand), `ak_hand_32` (giant-hand), `rk_hand_20` (giant-hand), `rk_hand_31` (giant-hand) |
| `eff10315011` | WairudoClaw — Dragon | magenta, blue, purple | `A-T-` | world | `ryuuhai_a` (dragon) |
| `eff10320010` | Explosive Punch — Giant Hand | yellow, orange, magenta | `AM--` | world | `hand_group1` (giant-hand), `hand_1` (giant-hand), `hand_2` (giant-hand), `hand_3` (giant-hand), `hand_group2` (giant-hand) |
| `eff10321001` | Majin The Hand — Energy Aura & Lightning | yellow, cyan, orange | `AMT-` | world | `_01_aura_17` (energy-aura), `_05_aura_18` (energy-aura), `_10_aura_16` (energy-aura), `_20_kami_24` (lightning), `_21_kami_25` (lightning) |
| `eff10321002` | Majin The Hand — Energy Aura & Lightning | cyan, blue, yellow | `AMT-` | world | `_01_aura_17` (energy-aura), `_05_aura_18` (energy-aura), `_10_aura_16` (energy-aura), `_20_kami_24` (lightning), `_21_kami_25` (lightning) |
| `eff10321010` | Majin The Hand — Creature Head | red, orange, yellow | `A---` | world | `head` (creature-head) |
| `eff10321011` | Majin The Hand — Creature Head | green, blue, cyan | `A---` | world | `head` (creature-head) |
| `eff10323001` | Mugen The Hand — Energy Pillar & Giant Hand | yellow, orange, red | `AMT-` | world | `cylinder10` (energy-pillar), `cylinder11` (energy-pillar), `cylinder12` (energy-pillar), `cylinder7` (energy-pillar), `cylinder8` (energy-pillar) |
| `eff10323002` | Mugen The Hand — Speed Line & Impact Flash | cyan, blue, yellow | `AMT-` | world | `a3_bg_whiteline` (speed-line), `a4_bg_white` (impact-flash), `b_bck_hands_kari` (giant-hand), `d_hand_null` (giant-hand), `hand24` (giant-hand) |
| `eff10323011` | Mugen The Hand — Giant Hand | orange, yellow | `AM--` | world | `m_handR2` (giant-hand), `hand2` (giant-hand), `m_hand2` (giant-hand), `n_handR1` (giant-hand), `hand` (giant-hand) |
| `eff10323012` | Mugen The Hand — Giant Hand | orange, yellow | `AM--` | world | `j_hand5` (giant-hand), `m_handL2` (giant-hand), `hand3` (giant-hand), `m_hand4` (giant-hand), `n_handL1` (giant-hand) |
| `eff10329010` | Beast Fang — Beast Jaw | red, magenta | `AM--` | world | `jaw` (beast-jaw) |
| `eff10329011` | Beast Fang — Speed Line | red, orange | `A-T-` | world | `a_w00_sen` (speed-line) |
| `eff10330010` | Drill Sumasha- — Dragon | red, yellow | `AMT-` | world | `z_ryuuhai` (dragon) |
| `eff10334010` | Dual Smash — Dragon | blue, red, green | `A-T-` | world | `a_Gsmash_ryuhai` (dragon) |
| `eff10335002` | Double Rocket — Energy Aura & Giant Hand | cyan, yellow, orange | `AMT-` | world | `_08_aura_31` (energy-aura), `_09_aura_16` (energy-aura), `_10_hand_16a` (giant-hand), `_10_hand_16b` (giant-hand), `_10_imp_17` (impact-burst) |
| `eff10338001` | God Hand Triple — Electric Spark & Light Glow | orange, yellow, red | `AMT-` | world | `b_spark3` (electric-spark), `f_spark4` (electric-spark), `h_te_hikari1_1` (light-glow), `h_te_hikari2_1` (light-glow), `h_te_hikari3_1` (light-glow) |
| `eff10338002` | God Hand Triple — Smoke Puff & Impact Flash | magenta, cyan, red | `AMT-` | world | `_70_smoke2` (smoke-puff), `w_hit1` (impact-flash), `x_hit5` (impact-flash), `x_hit6` (impact-flash) |
| `eff10338010` | God Hand Triple — Giant Hand | yellow, magenta, red | `AM--` | world | `_1_hand1` (giant-hand), `n_hand` (giant-hand) |
| `eff10339010` | Black Hole — Dragon | blue | `A-T-` | world | `nova_ryuhai` (dragon) |
| `eff10343001` | Procyon Net — Star Particle & Lion | blue | `AMT-` | world | `b_star_root` (star-particle), `star_01` (star-particle), `star_03` (star-particle), `star_04` (star-particle), `star_05` (star-particle) |
| `eff10344001` | Fist of Justice — Giant Hand | yellow, red, magenta | `AMT-` | world | `a_hand_spk1` (giant-hand), `a_hand_spk2` (giant-hand), `a_hand_spk3` (giant-hand), `e_hand_cns` (giant-hand) |
| `eff10344002` | Fist of Justice — Giant Hand & Smoke Puff | yellow, red, orange | `AMT-` | world | `f_hand_cns1` (giant-hand), `a_hand_hikari1` (giant-hand), `b_hand_hikari2` (giant-hand), `f_hand_cns2` (giant-hand), `c_hand_smo1` (giant-hand) |
| `eff10344011` | Fist of Justice — Giant Hand | yellow, magenta, orange | `AM--` | world | `d_Output_hand` (giant-hand), `out_hand` (giant-hand), `hand_c1` (giant-hand), `z_hand` (giant-hand), `hand_c4` (giant-hand) |
| `eff10349001` | Act 103490 (103490) — Giant Hand & Energy Aura | yellow, orange, magenta | `AMT-` | world | `c_hand1` (giant-hand), `z_hand` (giant-hand), `e_aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10350001` | Ijigen The Hand — Giant Hand & Electric Spark | yellow, orange, red | `AMT-` | world | `a_hand_cns` (giant-hand), `_3_spark1` (electric-spark), `_3_spark2` (electric-spark), `_3_spark3` (electric-spark), `_3_spark4` (electric-spark) |
| `eff10350002` | Ijigen The Hand — Energy Sphere & Shockwave Ring | yellow, red, magenta | `AMT-` | world | `c_sphere1_3` (energy-sphere), `e3_ring` (shockwave-ring), `s_sphere3_1` (energy-sphere), `t_slash_c4` (slash-arc), `v_slash_ring_pos` (slash-arc) |
| `eff10350010` | Ijigen The Hand — Secondary VFX (#10) | blue, red | `AMT-` | world | 2 nodes |
| `eff10351001` | Hammer of Wrath — Giant Hand & Electric Spark | yellow, orange, red | `AMT-` | world | `f1_hand1_1` (giant-hand), `g1_spark1` (electric-spark), `g2_spark2` (electric-spark), `g3_spark3` (electric-spark), `g4_spark4` (electric-spark) |
| `eff10351011` | Hammer of Wrath — Creature Head | red, orange, yellow | `AM--` | world | `head` (creature-head) |
| `eff10352010` | Tamashii The Hand — Secondary VFX (#10) | blue, cyan | `AMT-` | world | 2 nodes |
| `eff10352011` | Tamashii The Hand — Giant Hand | red, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand) |
| `eff10353001` | God Hand X — Smoke Puff & Giant Hand | red, magenta, cyan | `AMT-` | world | `a1_smoke2` (smoke-puff), `f_hand_cns1` (giant-hand), `a_hand_hikr_1` (giant-hand), `b_sparkr_1` (electric-spark), `b_sparkr_2` (electric-spark) |
| `eff10353002` | God Hand X — Energy Pillar & Electric Spark | red, magenta, cyan | `AMT-` | world | `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder4` (energy-pillar), `b_spark21` (electric-spark) |
| `eff10353011` | God Hand X — Secondary VFX (#11) | blue, cyan, green | `AMT-` | world | 2 nodes |
| `eff10354001` | Maou the Hand — Vortex & Smoke Puff | magenta, purple, blue | `AMT-` | world | `c_storm3_1` (vortex), `c_storm4_1` (vortex), `c_storm5_1` (vortex), `j2_smo_21` (smoke-puff), `j2_smo_23` (smoke-puff) |
| `eff10354002` | Maou the Hand — Impact Flash & Shockwave Ring | yellow, orange, cyan | `AMT-` | world | `x2_hit1` (impact-flash), `x3_hit2` (impact-flash), `y2_ring1` (shockwave-ring), `z2_flash` (flash-burst) |
| `eff10354010` | Maou the Hand — Creature Head | red, purple, blue | `AMT-` | world | 18 nodes |
| `eff10355010` | God Catch — Creature Head | red, yellow, orange | `AM--` | world | `g_head_03` (creature-head), `g_head_01` (creature-head), `g_head_02` (creature-head) |
| `eff10368010` | Haiborute-ji — Dragon | orange, red, yellow | `AMT-` | world | `ryuhai` (dragon) |
| `eff10369001` | Omega the Hand — Ground Impact & Vortex Swirl | red, orange, yellow | `AMT-` | world | `a_16_ground1` (ground-impact), `b_20_uzu1` (vortex-swirl), `c_21_smokw1` (smoke-puff), `c_22_smoke1` (smoke-puff), `c_23_smokw2` (smoke-puff) |
| `eff10369002` | Omega the Hand — Lightning Bolt & Shockwave Ring | yellow, magenta, orange | `AMT-` | world | `c_28_ina1` (lightning-bolt), `c_28_ina2` (lightning-bolt), `c_44_ring1` (shockwave-ring), `c_45_ina_a2` (lightning-bolt), `z_47_white` (impact-flash) |
| `eff10369010` | Omega the Hand — Dragon | green, cyan | `AMT-` | world | `unicB_ryuhai` (dragon) |
| `eff10369011` | Omega the Hand — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `n_hand` (giant-hand) |
| `eff10400001` | Tiger Drive — Vortex Swirl & Smoke Puff | yellow, red, magenta | `AMT-` | world | `c_18_uzu2` (vortex-swirl), `c_21_smoke3` (smoke-puff), `c_21_smoke4` (smoke-puff), `c_22_smoke4` (smoke-puff), `c_22_smoke5` (smoke-puff) |
| `eff10400010` | Tiger Drive — Tiger & Beast Jaw | red, orange, green | `AM--` | world | `e_tiger_d_A` (tiger), `jaw` (beast-jaw) |
| `eff10404010` | TatsumakiDrop — Slash Cut & Dragon | green, orange, red | `AMT-` | world | `cutin` (slash-cut), `ryuhaiA` (dragon), `ryuhaiB` (dragon) |
| `eff10405002` | Thunder Beast — Shockwave Ring & Electric Spark | cyan, blue, green | `AMT-` | world | `h_ring_ba1` (shockwave-ring), `z_ring1` (shockwave-ring), `j_sparkr_1` (electric-spark), `j_sparkr_2` (electric-spark), `j_sparkr_5` (electric-spark) |
| `eff10405010` | Thunder Beast — Beast Jaw & Thunderbolt | blue, cyan, lime | `AM--` | world | `jaw` (beast-jaw), `thunder_fur` (thunderbolt), `thunder_wolf` (wolf) |
| `eff10405011` | Thunder Beast — Dragon | blue, cyan, magenta | `A-T-` | world | `a_ryuhai_01` (dragon) |
| `eff10406001` | Tiger Storm — Energy Aura & Speed Line | yellow, red, orange | `AMT-` | world | `a_bodyaura1_1` (energy-aura), `b1_senpu11a` (speed-line), `b2_senpu13a` (speed-line), `b3_senpu12a` (speed-line), `b4_senpu11b` (speed-line) |
| `eff10406002` | Tiger Storm — Energy Aura & Flame | yellow, red, magenta | `AMT-` | world | `a1_aura1` (energy-aura), `a1_aura2` (energy-aura), `a2_kickfire1` (flame), `d1_ballaura_y2_1` (energy-aura), `e4_ballaura_y1_2` (energy-aura) |
| `eff10406010` | Tiger Storm — Tiger | red, orange, magenta | `AMT-` | world | `a_tiger_storm_B` (tiger) |
| `eff10406011` | Tiger Storm — Beast Jaw & Tiger | red, green, yellow | `AM--` | world | `jaw` (beast-jaw), `tiger_storm_F` (tiger) |
| `eff10406012` | Tiger Storm — Creature Head & Tiger | red, orange, yellow | `AM--` | world | `head` (creature-head) |
| `eff10407001` | Dragon Slayer — Dragon | black, white | `AMT-` | world | `a_drg_sl_bg` (dragon) |
| `eff10407002` | Dragon Slayer — Dragon & Impact Burst | blue, cyan, red | `AMT-` | world | `c_drg_sl_smoke1` (dragon), `d_drg_sl_smoke1` (dragon), `d_drg_sl_smoke2` (dragon), `e_drg_sl_smoke` (dragon), `f_drg_sl_smoke` (dragon) |
| `eff10407010` | Dragon Slayer — Dragon | red, orange | `AMT-` | world | `k_drgS_ryuhai` (dragon) |
| `eff10407011` | Dragon Slayer — Creature Head & Beast Jaw | blue, red, orange | `A---` | world | `l_d_head` (creature-head), `l_d_jaw` (beast-jaw), `l_d_wing` (wing), `L_hand` (giant-hand), `L_wing1` (wing) |
| `eff10409001` | 皇帝Penguin 3 No. — Smoke Puff & Impact Flash | yellow, orange | `AMT-` | world | `_11_smo_f17` (smoke-puff), `_12_smo_f17` (smoke-puff), `_13_smo_b17` (smoke-puff), `_14_smo_17` (smoke-puff), `_16_smo_f20` (smoke-puff) |
| `eff10409002` | 皇帝Penguin 3 No. — Core Glow & Slash Cut | purple, blue, magenta | `AMT-` | world | `_26_last_sin_16` (core-glow), `_29_last_sin_18` (core-glow), `_30_last_sin_17` (core-glow), `_31_ring_f22cut1` (slash-cut), `_45_imp_22cut2` (slash-cut) |
| `eff10409010` | 皇帝Penguin 3 No. — Slash Cut | purple, blue, red | `AM--` | world | `peng_cut3` (slash-cut) |
| `eff10410011` | Guranfenriru — Creature Head & Creature Tail | blue, cyan, magenta | `A---` | world | `head1` (creature-head), `head2` (creature-head) |
| `eff10417001` | Mega Rodon — Wave Ripple & Shark | blue, cyan, green | `AMT-` | world | `c_16_nami_02` (wave-ripple), `c_16_nami_05` (wave-ripple), `c_17_nami_05` (wave-ripple), `c_18_nami_00` (wave-ripple), `c_18_nami_01` (wave-ripple) |
| `eff10417010` | Mega Rodon — Shark | blue, red, cyan | `A---` | world | `shark` (shark) |
| `eff10417011` | Mega Rodon — Dragon | red, orange, yellow | `AMT-` | world | `u_ryuuhai` (dragon) |
| `eff10418001` | Paladin Strike — Flash Burst & Shockwave Ring | magenta, red, green | `AM--` | world | `flash_dummy` (flash-burst), `flash_null` (flash-burst), `b_flashball1` (flash-burst), `c_ring3` (shockwave-ring), `c_ring4` (shockwave-ring) |
| `eff10421001` | GanShot — Magic Circle & Light Glow | yellow, cyan, orange | `AMT-` | world | `c_circle` (magic-circle), `e_hikari3` (light-glow), `a_fire1_1` (flame), `a_fire2_1` (flame), `p_hit1` (impact-flash) |
| `eff10424001` | Pegasus Shot — Pegasus & Core Glow | cyan, yellow, blue | `AMT-` | world | `_1516_pegasus` (pegasus), `_55_sin_27` (core-glow), `_56_sin_25` (core-glow), `_70_ring_20` (shockwave-ring), `_70_ring_22` (shockwave-ring) |
| `eff10424002` | Pegasus Shot — Energy Aura | cyan, blue | `AMT-` | world | `_00_aura_32` (energy-aura), `_02_aura_33` (energy-aura) |
| `eff10424010` | Pegasus Shot — Secondary VFX (#10) | blue, red, green | `AMT-` | world | 2 nodes |
| `eff10424011` | Pegasus Shot — Creature Tail & Creature Head | cyan, blue | `AM--` | world | `tail1` (creature-tail), `head` (creature-head), `wing_root` (wing), `wing_l1` (wing), `wing_l2` (wing) |
| `eff10425001` | Unicorn Boost — Primary VFX | blue, purple, cyan | `AMT-` | world | 24 nodes |
| `eff10425010` | Unicorn Boost — Dragon | green, cyan | `A-T-` | world | `a_unicB_ryuhai` (dragon) |
| `eff10425011` | Unicorn Boost — Creature Tail & Creature Head | blue, cyan, purple | `AM--` | world | `tail1` (creature-tail), `head` (creature-head) |
| `eff10426001` | Jet Stream — Dragon & Energy Pillar | yellow, magenta, red | `AMT-` | world | `a_ryuhai_01` (dragon), `a_ryuhai_02` (dragon), `a_ryuhai_03` (dragon), `a_ryuhai_04` (dragon), `a_cylinder1` (energy-pillar) |
| `eff10426002` | Jet Stream — Energy Disc & Thunderbolt | cyan, yellow, blue | `AMT-` | world | `a_disc1` (energy-disc), `a_thunder1` (thunderbolt), `a_thunder2` (thunderbolt), `b_disc1` (energy-disc), `e_disc2` (energy-disc) |
| `eff10426010` | Jet Stream — Dragon & Slash Cut | red, magenta | `A-T-` | world | `a_ryuhai_01A` (dragon), `a_ryuhai_01B` (dragon), `a_ryuhai_01C` (dragon), `cutin` (slash-cut), `cutin1` (slash-cut) |
| `eff10427010` | Grand Fire — Dragon | blue, red | `AMT-` | world | `grandF_ryuhai` (dragon) |
| `eff10429003` | Chaos Break — Flash Burst & Scrolling Tube | yellow, red, magenta | `AMT-` | world | `flash03` (flash-burst), `flash04` (flash-burst), `g_scroll1` (scrolling-tube), `g_scroll2` (scrolling-tube), `e01_circle1_c` (magic-circle) |
| `eff10429010` | Chaos Break — Wing | yellow, red, magenta | `AM--` | world | `a_wing_r1` (wing), `a_wing_r2` (wing), `b_wing_l1` (wing), `b_wing_l2` (wing), `wing_1` (wing) |
| `eff10429011` | Chaos Break — Dragon | orange, red, yellow | `A-T-` | world | `ryuhai` (dragon) |
| `eff10431001` | Double Jo- — Beast Jaw & Impact Flash | red, magenta, cyan | `AMT-` | world | `_20_jawB1_47` (beast-jaw), `_21_jawA1_46` (beast-jaw), `_22_jawB2_45` (beast-jaw), `_23_jawA2_44` (beast-jaw), `_30_hit_28` (impact-flash) |
| `eff10432010` | EferuDrive — Dragon | red, orange, yellow | `AMT-` | world | `ryuhai` (dragon) |
| `eff10435010` | 皇帝Penguin X — Penguin | red, orange, yellow | `A---` | world | `penguin1` (penguin), `penguin2` (penguin), `penguin3` (penguin), `penguin4` (penguin), `penguin5` (penguin) |
| `eff10436010` | ＲCShoot — Dragon | green, cyan | `AMT-` | world | `unicB_ryuhai` (dragon) |
| `eff10440010` | Shadow Rei — Slash Cut & Dragon | green, orange, red | `AMT-` | world | `cutin` (slash-cut), `ryuhaiA` (dragon), `ryuhaiB` (dragon) |
| `eff10441010` | MakishimamuFire — Dragon | green, cyan | `AMT-` | world | `unicB_ryuhai` (dragon) |
| `eff10442010` | Puraimurejiendo — Dragon | green, cyan | `AMT-` | world | `unicB_ryuhai` (dragon) |
| `eff10999010` | 技tesuto1 — Creature Head & Beast Jaw | blue, red, cyan | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff10999011` | 技tesuto1 — Penguin | red, orange, yellow | `A---` | world | `penguin1` (penguin), `penguin2` (penguin), `penguin3` (penguin), `penguin4` (penguin), `penguin5` (penguin) |
| `eff40000601` | Andes Antlion — Energy Disc | red, magenta, yellow | `AMT-` | player-attached | `a_disc` (energy-disc), `a_disc1` (energy-disc), `b_disc3` (energy-disc), `b_disc4` (energy-disc), `e_disc1` (energy-disc) |
| `eff40000602` | Andes Antlion — Impact Flash | yellow, red, orange | `AM--` | player-attached | `d_hit_l2` (impact-flash) |

## Fire, Flames & Heat (56)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10002001` | Fire Tornado — Energy Aura & Fire Vortex | yellow, red, orange | `AM-P` | world | `a_aura1_null_cns` (energy-aura), `fuzu_1` (fire-vortex), `fuzu_1_1` (fire-vortex), `fuzu_1_2` (fire-vortex), `fuzu_3_1` (fire-vortex) |
| `eff10016001` | DainamaitoShoot — Flame & Explosion | yellow, red, orange | `AMT-` | world | `a_ballfire2_1` (flame), `a_ballfire2_2` (flame), `b_firetele1` (flame), `c_ballfire1_1` (flame), `c_ballfire1_2` (flame) |
| `eff10017001` | PatoriotoShoot — Flame & Light Glow | red, orange, yellow | `AMT-` | world | `_85_fira_20` (flame), `_85_fira_21` (flame), `_95_light_18` (light-glow), `_99_light_17` (light-glow), `_10_smo_20` (smoke-puff) |
| `eff10029001` | ShainDrive — Primary VFX | magenta | `AMT-` | world | 30 nodes |
| `eff10031001` | BakuTornado — Energy Aura & Flame | cyan, blue, yellow | `AMTP` | world | `_10_aura_cns` (energy-aura), `_10_af_aura_25` (energy-aura), `_11_af_aura_27` (energy-aura), `_12_af_aura_26` (energy-aura), `_15_fire_null1` (flame) |
| `eff10036001` | Flame Nokazamidori — Energy Sphere & Impact Flash | yellow, orange, cyan | `AMT-` | world | `sphere1_1` (energy-sphere), `sphere1_2` (energy-sphere), `sphere2_1` (energy-sphere), `sphere2_2` (energy-sphere), `l_hit1_1` (impact-flash) |
| `eff10036010` | Flame Nokazamidori — Wing | red, yellow, orange | `AM--` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing), `wing` (wing) |
| `eff10042001` | Dark Tornado — Energy Aura & Fire Vortex | blue, yellow, orange | `AM-P` | world | `a_aura1_null_cns` (energy-aura), `fuzu_1` (fire-vortex), `fuzu_1_1` (fire-vortex), `fuzu_1_2` (fire-vortex), `fuzu_3_1` (fire-vortex) |
| `eff10044001` | Bakunetsu Storm — Vortex Swirl & Flame | red, yellow, orange | `AMT-` | world | `b_uzu1_1` (vortex-swirl), `b_uzu2_1` (vortex-swirl), `d_bodyframe1` (flame), `f_bodyframe3` (flame), `h_uzu1_2` (vortex-swirl) |
| `eff10044002` | Bakunetsu Storm — Speed Line & Flame | red, yellow, orange | `AMT-` | world | `a_senpu20a` (speed-line), `b_senpu11a` (speed-line), `b_senpu12a` (speed-line), `b_senpu13a` (speed-line), `k_punchframe1` (flame) |
| `eff10044010` | Bakunetsu Storm — Creature Head | red, orange, yellow | `AM--` | world | `head` (creature-head) |
| `eff10045001` | Tsunamibu-suto — Wave Ripple | cyan, blue | `AMT-` | world | 10 nodes |
| `eff10045002` | Tsunamibu-suto — Wave Ripple | cyan, blue | `AMT-` | world | 25 nodes |
| `eff10081001` | Twin Boost F — Kick Burst & Impact Burst | yellow, red, purple | `AMTP` | world | `a02_kick_h1` (kick-burst), `a03_impact_16` (impact-burst), `a_frame01_1` (flame), `b_frame02_1` (flame), `c_frame03_1` (flame) |
| `eff10081010` | Twin Boost F — Secondary VFX (#10) | blue, red | `A-T-` | world | 2 nodes |
| `eff10083001` | Atomic Flare — Solar Orb & Flame | yellow, red, orange | `AMT-` | world | `c_17_sun1` (solar-orb), `c_19_sun4` (solar-orb), `c_20_sun3` (solar-orb), `c_26_sun5` (solar-orb), `c_28_sun1` (solar-orb) |
| `eff10093010` | AsarutoShoot — Secondary VFX (#10) | dark-gray, black | `A---` | world | 19 nodes |
| `eff10093011` | AsarutoShoot — Secondary VFX (#11) | gray, white | `AM--` | world | 15 nodes |
| `eff10098001` | Fire Blizzard — Impact Flash & Energy Pillar | yellow, red, cyan | `AMT-` | world | `_30_white` (impact-flash), `_30_white1` (impact-flash), `b_cylinder2` (energy-pillar), `b_cylinder3` (energy-pillar), `c_impact1` (impact-burst) |
| `eff10098010` | Fire Blizzard — Dragon | blue, cyan, green | `A-T-` | world | `ryuhai` (dragon) |
| `eff10099001` | Crossfire — Energy Pillar & Energy Disc | blue, red, cyan | `AMT-` | world | `b_cylinder` (energy-pillar), `c_disc_a3` (energy-disc), `c_disc_a4` (energy-disc), `d_disc_a1` (energy-disc), `d_disc_a2` (energy-disc) |
| `eff10099010` | Crossfire — Scrolling Tube | blue, red, green | `A-T-` | world | 3 nodes |
| `eff10106001` | Heat Takuru — Flame & Impact Flash | red, yellow, orange | `AM--` | world | `_010_hit_fire` (flame), `_010_hit_f1` (impact-flash), `_010_hit_f2` (impact-flash), `_010_hit_fire_ro` (flame), `sphere` (energy-sphere) |
| `eff10120001` | Judge Through — Primary VFX | yellow, orange, magenta | `AMT-` | world | 11 nodes |
| `eff10126001` | RepuuDash — Primary VFX | orange, yellow | `AMT-` | world | 8 nodes |
| `eff10126002` | RepuuDash — Secondary VFX (#02) | yellow, orange, red | `AMT-` | world | 29 nodes |
| `eff10145001` | Flame Be-ru — Energy Disc & Flame | red, orange, yellow | `AMT-` | world | `b_disc` (energy-disc), `c_bodyframe8` (flame), `ia_cylinder1` (energy-pillar), `ib_cylinder1` (energy-pillar), `ic_cylinder1` (energy-pillar) |
| `eff10155001` | Matador Feint — Flame & Smoke Puff | red, orange, yellow | `AMT-` | world | `_21_fire_30` (flame), `_30_smoke` (smoke-puff), `_01_smoke_22` (smoke-puff), `_02_smoke_23` (smoke-puff), `_03_smoke_24` (smoke-puff) |
| `eff10218010` | SabakinoIron Hammer — Secondary VFX (#10) | yellow, orange, red | `AM--` | world | 8 nodes |
| `eff10232010` | Feikubonba- — Explosion & Flame | red, orange | `A---` | world | `bom` (explosion), `bomber` (explosion), `p_fire` (flame) |
| `eff10235010` | Super Shikofumi — Secondary VFX (#10) | yellow, orange, red | `AM--` | world | 11 nodes |
| `eff10240001` | Flame Dance — Flame & Vortex | red, yellow, orange | `AMT-` | world | `a_frame1_1` (flame), `a_tor1_1` (vortex), `a_tor2_1` (vortex), `c_tor10_1` (vortex), `c_tor11_1` (vortex) |
| `eff10247001` | Igunaitosuti-ru — Jump Burst & Energy Disc | red, yellow, orange | `AMT-` | world | `a_jump` (jump-burst), `y_disc` (energy-disc), `f_bodyframe2` (flame), `f_bodyframe8` (flame) |
| `eff10258001` | Suni-kingureido — Smoke Puff | green, orange, yellow | `AM--` | world | `_84_smo_20` (smoke-puff), `_85_smo_21` (smoke-puff), `_86_smo_19` (smoke-puff), `_87_smo_18` (smoke-puff), `_88_smo_16` (smoke-puff) |
| `eff10258010` | Suni-kingureido — Secondary VFX (#10) | red, green | `AM--` | world | 27 nodes |
| `eff10260001` | Ground Fire (Jibashiri Kaen) — Flame & Energy Aura | yellow, orange, red | `AMT-` | world | `a1_bfire2` (flame), `a2_aura2` (energy-aura), `a3_frame` (flame), `a3_frame_c7` (flame), `a3_kickaura1_nul` (energy-aura) |
| `eff10269001` | JiguzaguFlame — Flame | yellow, red, orange | `AMT-` | world | `a_fire_pos2` (flame), `a2_bodyframe4` (flame), `a4_bodyframe9` (flame), `b_fire1_1` (flame), `c_fire2_1` (flame) |
| `eff10302001` | Nekketsu Punch — Flame | orange, red, yellow | `AMT-` | world | `_01_fira_f18` (flame), `_02_fira_b19` (flame), `_05_fira_f20` (flame), `_20_fira_b23` (flame), `_30_fira_24last` (flame) |
| `eff10319010` | TsunamiWall — Wave Ripple | cyan, blue, green | `AMT-` | world | `tsunami1_under20` (wave-ripple), `tsunami2_1718` (wave-ripple), `tsunami_obj0_18` (wave-ripple), `tsunami_obj1_19` (wave-ripple), `tsunami3_over22` (wave-ripple) |
| `eff10325001` | Hot-Blooded Hedo — Flame & Energy Aura | red, orange, yellow | `AMT-` | world | `_20_fira_23` (flame), `_20_fira_24` (flame), `_60_fira_25` (flame), `_62_fira_27` (flame), `_63_fira_28` (flame) |
| `eff10328001` | Kaenhousha — Smoke Puff & Flame | red, yellow, orange | `AMT-` | world | `e_smoke1` (smoke-puff), `f_ballframe2` (flame), `f_ballframe3` (flame), `f_ballframe4` (flame), `i_hit1` (impact-flash) |
| `eff10345001` | Ba-nauto — Flame & Speed Line | yellow, red, orange | `AMT-` | world | `c_17_fire6` (flame), `c_18_fire5` (flame), `c_20_line1` (speed-line), `c_20_line2` (speed-line), `c_20_line5` (speed-line) |
| `eff10358001` | Daibakuhatsuharite — Flame | red, orange, yellow | `AMT-` | world | `c_17_fire6` (flame), `c_31_fire5` (flame) |
| `eff10363001` | Mirionhanzu — Primary VFX | red | `AMT-` | world | 26 nodes |
| `eff10363002` | Mirionhanzu — Secondary VFX (#02) | red, cyan, green | `AMT-` | world | 17 nodes |
| `eff10364001` | Kapoeirasunachi — Energy Sphere & Wind Gust | yellow, orange, green | `AMT-` | world | `b_sphere` (energy-sphere), `d_wind_set` (wind-gust), `a_wind` (wind-gust), `b_wind` (wind-gust), `o_ball_aura_1` (energy-aura) |
| `eff10366001` | Shoot Rapu — Primary VFX | red, magenta, orange | `AMT-` | world | 28 nodes |
| `eff10402001` | HeruFire — Impact Burst & Solar Orb | red, yellow, orange | `AMT-` | world | `_00_impact_21s1` (impact-burst), `q_28_sun0_2` (solar-orb), `s_29_sun2_3` (solar-orb), `a_28_sun0_1` (solar-orb), `c_29_sun1_1` (solar-orb) |
| `eff10421001` | GanShot — Magic Circle & Light Glow | yellow, cyan, orange | `AMT-` | world | `c_circle` (magic-circle), `e_hikari3` (light-glow), `a_fire1_1` (flame), `a_fire2_1` (flame), `p_hit1` (impact-flash) |
| `eff10422001` | Bakunetsu Screw — Flame & Motion Trail | red, yellow, orange | `AMTP` | world | `g1_framebar1` (flame), `g2_kiseki2` (motion-trail), `g4_framebar2` (flame), `g5_framehit1_2` (flame) |
| `eff10427001` | Grand Fire — Ground Crater & Ground Flame | yellow, orange, red | `AMT-` | world | `a1_egure_` (ground-crater), `a2_gframe1_4` (ground-flame), `b_risesmoke2` (smoke-puff), `b_risesmoke3` (smoke-puff), `c1_zan1` (afterimage-slash) |
| `eff10427010` | Grand Fire — Dragon | blue, red | `AMT-` | world | `grandF_ryuhai` (dragon) |
| `eff10436001` | ＲCShoot — Primary VFX | yellow, magenta, red | `AMT-` | world | 31 nodes |
| `eff10441010` | MakishimamuFire — Dragon | green, cyan | `AMT-` | world | `unicB_ryuhai` (dragon) |
| `eff10444001` | Death Spear — Flame & Impact Flash | red, yellow, orange | `AMT-` | world | `a_fire1_1` (flame), `a_fire2_1` (flame), `p_hit2` (impact-flash) |
| `eff40000402` | Perfect Zone Press — Flame | red, yellow, orange | `AMT-` | screen-2D | `d_fire` (flame) |

## Lightning, Electricity & Energy Beams (68)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10000001` | Inazuma Drop — Electric Spark & Energy Ribbon | blue, cyan, yellow | `AMT-` | world | `_00_spark1` (electric-spark), `_00_spark2` (electric-spark), `_01_obi_2` (energy-ribbon), `_01_obi_3` (energy-ribbon), `_02_spark1` (electric-spark) |
| `eff10000010` | Inazuma Drop — Speed Line & Rain Streaks | white | `A---` | world | `line_brack1` (speed-line), `line_brack2` (speed-line), `line_white` (speed-line), `rain1` (rain-streaks), `rain2` (rain-streaks) |
| `eff10000011` | Inazuma Drop — Scrolling Tube | red, orange, yellow | `A-T-` | world | 2 nodes |
| `eff10004001` | Inazuma No. 1 — Energy Pillar & Spark | yellow, orange, magenta | `AMT-` | world | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `za_spa1` (spark), `za_spa2` (spark) |
| `eff10013010` | SuiseiShoot — Spark | blue | `AMT-` | world | `space` (spark) |
| `eff10021001` | Kamikakushi — Energy Aura & Smoke Puff | blue, purple, yellow | `AMT-` | world | `bodyaura1` (energy-aura), `bodyaura2` (energy-aura), `bodyaura3` (energy-aura), `e_smoke1` (smoke-puff), `e_smoke2` (smoke-puff) |
| `eff10030001` | DibainArrow — Wind Gust & Vortex | cyan, blue, green | `AMT-` | world | `_00_wind_00` (wind-gust), `torus` (vortex), `wind_19` (wind-gust), `_00_wind_01` (wind-gust), `wind_17` (wind-gust) |
| `eff10037001` | Inazuma Break — Kick Burst & Thunderbolt | purple, yellow, blue | `AMT-` | world | `_00_kick_h_16` (kick-burst), `_01_kick_h_17` (kick-burst), `_02_kick_h_18` (kick-burst), `_11_thunder_23` (thunderbolt), `_12_thunder_24` (thunderbolt) |
| `eff10037010` | Inazuma Break — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10038011` | The Galaxy — Spark & Star Particle | cyan, blue | `AM--` | world | `_02_space` (spark), `ctr_space` (spark), `_00_space` (spark), `e08_star` (star-particle), `_00_space_31` (spark) |
| `eff10041001` | KorodoraShoot — Lightning & Impact Flash | yellow, orange, magenta | `AMT-` | world | `_00_kami_25` (lightning), `_00_kami_26` (lightning), `_00_kami_27` (lightning), `_00_kami_28` (lightning), `_10_kami_25` (lightning) |
| `eff10041010` | KorodoraShoot — Beast Jaw & Lightning Bolt | red, yellow, magenta | `A---` | world | `jaw` (beast-jaw), `inazuma` (lightning-bolt) |
| `eff10046001` | Death Zone 2 — Energy Aura & Impact Flash | purple, blue, yellow | `AMT-` | world | `c_16_triaura1` (energy-aura), `c_17_hit2` (impact-flash), `c_18_trisin1` (rock-debris), `c_18_trisin2` (rock-debris), `c_18_trisin3` (rock-debris) |
| `eff10046002` | Death Zone 2 — Energy Aura & Wave | purple, blue, cyan | `AMT-` | world | `c_22_aura` (energy-aura), `c_24_aura` (energy-aura), `c_26_aura1` (energy-aura), `c_27_wave2` (wave), `c_28_ring5` (shockwave-ring) |
| `eff10050001` | Meteor Blade — Spark & Star Particle | blue, yellow, magenta | `AMT-` | world | `a_16_space_01` (spark), `b_star_a01` (star-particle) |
| `eff10070001` | Inazuma No. 1 Drop — Primary VFX | yellow, cyan, blue | `AMT-` | world | 26 nodes |
| `eff10070010` | Inazuma No. 1 Drop — Speed Line & Scrolling Tube | red, orange, yellow | `AMT-` | world | `line_brack1` (speed-line), `line_brack2` (speed-line), `line_white` (speed-line) |
| `eff10074010` | JanpinguThunder — Slash Cut & Scrolling Tube | yellow, red, green | `AMT-` | world | `CutIN_line` (slash-cut) |
| `eff10086010` | Space Penguin — Spark | cyan, green | `AM--` | world | `test_space11` (spark), `test_space12` (spark), `test_space13` (spark), `test_space14` (spark), `test_space15` (spark) |
| `eff10094001` | God Break — Shockwave Ring & Electric Spark | magenta, green | `AMT-` | world | `a03_ring7` (shockwave-ring), `a05_ring3` (shockwave-ring), `a05_ring6` (shockwave-ring), `b00_ring1` (shockwave-ring), `a01_spark10` (electric-spark) |
| `eff10095001` | Mega Tonhedo — Lightning Bolt & Light Glow | yellow, magenta, orange | `AMT-` | world | `_10_ina_18` (lightning-bolt), `_10_ina_19` (lightning-bolt), `_10_ina_20` (lightning-bolt), `_10_ina_21` (lightning-bolt), `_10_ina_22` (lightning-bolt) |
| `eff10107001` | JiguzaguSpark — Impact Flash & Spark | cyan, yellow, green | `AMT-` | world | `hit1` (impact-flash), `hit_teri1` (impact-flash), `roadsub_spa1` (spark), `roadsub_spa2` (spark), `roadsub_spa3` (spark) |
| `eff10121001` | Dash Storm — Star Particle & Wind Gust | yellow, red, magenta | `AMT-` | world | `Star1` (star-particle), `Wind_set` (wind-gust), `softwind` (wind-gust), `wind_01` (wind-gust), `wind_02` (wind-gust) |
| `eff10136010` | Lightning Accel — Dragon | blue, cyan | `A-T-` | world | `ryuhai` (dragon) |
| `eff10140001` | Wa-puDrive — Lightning Bolt & Speed Line | cyan, blue, purple | `AMT-` | world | `c_20_ina2` (lightning-bolt), `c_21_ina3` (lightning-bolt), `c_22_ina1` (lightning-bolt), `c_31_line5` (speed-line), `c_31_line6` (speed-line) |
| `eff10142001` | SazanCross Kato — Spark & Star Particle | blue, red, magenta | `AMT-` | world | `a_space_01` (spark), `b_star_02` (star-particle), `b_star_04` (star-particle), `b_star_05` (star-particle), `b_star_07` (star-particle) |
| `eff10153001` | Wind God's Dance — Shockwave Ring & Wind Gust | cyan, blue | `AMT-` | world | `a1_ring1_1` (shockwave-ring), `a1_ring2_1` (shockwave-ring), `a3_wind1_1` (wind-gust), `a4_sphere_c_ba` (energy-sphere), `sphere_center1` (energy-sphere) |
| `eff10220001` | Blade Ataku — Lightning Bolt & Spark | yellow, magenta, orange | `AMT-` | world | `_00_inazuma` (lightning-bolt), `_10_ina_21` (lightning-bolt), `_11_ina_22` (lightning-bolt), `_12_ina_23` (lightning-bolt), `_13_ina_24` (lightning-bolt) |
| `eff10227001` | The Tower — Smoke Puff & Energy Orb | cyan, orange, blue | `AMT-` | world | `c_17_crater_smok` (smoke-puff), `c_18_crater_smok` (smoke-puff), `c_20_tama` (energy-orb), `c_21_tama1` (energy-orb), `c_22_tama1` (energy-orb) |
| `eff10227002` | The Tower — Shockwave Ring & Smoke Puff | cyan, blue, green | `AMT-` | world | `c_16_ring1` (shockwave-ring), `c_17_ring2` (shockwave-ring), `c_18_ring5` (shockwave-ring), `c_19_ring4` (shockwave-ring), `c_20_smoke2` (smoke-puff) |
| `eff10234002` | Rock Wall Damu — Smoke Puff & Electric Spark | orange, yellow, green | `AMT-` | world | `_20_1_smoke2` (smoke-puff), `_30_1_smoke2` (smoke-puff), `_40_3_smoke3` (smoke-puff), `_52_spark1_0` (electric-spark), `_52_spark2_0` (electric-spark) |
| `eff10248001` | Whale Guard — Spark & Wave Ripple | cyan, blue, yellow | `AMT-` | world | `a_space` (spark), `b_45_nami7` (wave-ripple), `c_16_nami10` (wave-ripple), `c_17_hit2` (impact-flash), `c_17_nami11` (wave-ripple) |
| `eff10255001` | Ba-Barrier Nnotate — Energy Aura & Lightning Bolt | purple, blue, yellow | `AMT-` | world | `_20_Raura_17` (energy-aura), `_21_Laura_18` (energy-aura), `_30_Rina_null` (lightning-bolt), `_31_ina_19` (lightning-bolt), `_32_ina_20` (lightning-bolt) |
| `eff10321001` | Majin The Hand — Energy Aura & Lightning | yellow, cyan, orange | `AMT-` | world | `_01_aura_17` (energy-aura), `_05_aura_18` (energy-aura), `_10_aura_16` (energy-aura), `_20_kami_24` (lightning), `_21_kami_25` (lightning) |
| `eff10321002` | Majin The Hand — Energy Aura & Lightning | cyan, blue, yellow | `AMT-` | world | `_01_aura_17` (energy-aura), `_05_aura_18` (energy-aura), `_10_aura_16` (energy-aura), `_20_kami_24` (lightning), `_21_kami_25` (lightning) |
| `eff10334001` | Dual Smash — Dragon & Electric Spark | yellow, cyan, red | `AMT-` | world | `a_Gsmash_ryuhai1` (dragon), `b_a_spark_03` (electric-spark), `b_s_spark_01` (electric-spark), `b_s_spark_02` (electric-spark), `b_s_spark_03` (electric-spark) |
| `eff10338001` | God Hand Triple — Electric Spark & Light Glow | orange, yellow, red | `AMT-` | world | `b_spark3` (electric-spark), `f_spark4` (electric-spark), `h_te_hikari1_1` (light-glow), `h_te_hikari2_1` (light-glow), `h_te_hikari3_1` (light-glow) |
| `eff10342001` | Wall of Spacetime — Spark & Smoke Puff | blue, cyan, yellow | `AMT-` | world | `c_16_space` (spark), `c_16_space_cylin` (spark), `c_17_smoke` (smoke-puff), `c_18_star_4` (star-particle), `c_18_star_5` (star-particle) |
| `eff10344003` | Fist of Justice — Giant Hand & Spark | yellow, orange, magenta | `AMT-` | world | `d_hand_cns1` (giant-hand), `g_spak1` (spark), `g_spak2` (spark), `g_spak3` (spark), `g_spak4` (spark) |
| `eff10349001` | Act 103490 (103490) — Giant Hand & Energy Aura | yellow, orange, magenta | `AMT-` | world | `c_hand1` (giant-hand), `z_hand` (giant-hand), `e_aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10350001` | Ijigen The Hand — Giant Hand & Electric Spark | yellow, orange, red | `AMT-` | world | `a_hand_cns` (giant-hand), `_3_spark1` (electric-spark), `_3_spark2` (electric-spark), `_3_spark3` (electric-spark), `_3_spark4` (electric-spark) |
| `eff10351001` | Hammer of Wrath — Giant Hand & Electric Spark | yellow, orange, red | `AMT-` | world | `f1_hand1_1` (giant-hand), `g1_spark1` (electric-spark), `g2_spark2` (electric-spark), `g3_spark3` (electric-spark), `g4_spark4` (electric-spark) |
| `eff10352001` | Tamashii The Hand — Spark & Vortex | blue, magenta, red | `AMT-` | world | `a_spacebg` (spark), `c_storm1_1` (vortex), `c_storm2_1` (vortex), `c_storm3_1` (vortex), `c_storm4_1` (vortex) |
| `eff10352002` | Tamashii The Hand — Vortex & Electric Spark | red, magenta, cyan | `AMT-` | world | `d_storm1_2` (vortex), `d_storm2_2` (vortex), `d_storm3_2` (vortex), `d_storm4_2` (vortex), `d_storm5_2` (vortex) |
| `eff10353001` | God Hand X — Smoke Puff & Giant Hand | red, magenta, cyan | `AMT-` | world | `a1_smoke2` (smoke-puff), `f_hand_cns1` (giant-hand), `a_hand_hikr_1` (giant-hand), `b_sparkr_1` (electric-spark), `b_sparkr_2` (electric-spark) |
| `eff10353002` | God Hand X — Energy Pillar & Electric Spark | red, magenta, cyan | `AMT-` | world | `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder4` (energy-pillar), `b_spark21` (electric-spark) |
| `eff10355001` | God Catch — Smoke Puff & Electric Spark | yellow, orange, magenta | `AMT-` | world | `c_21_smoke5` (smoke-puff), `c_21_smoke6` (smoke-puff), `c_22_smoke5` (smoke-puff), `c_22_smoke6` (smoke-puff), `c_23_smoke1` (smoke-puff) |
| `eff10355002` | God Catch — Electric Spark & Shockwave Ring | yellow, magenta, red | `AMT-` | world | `a1_hspark1` (electric-spark), `a1_hspark2` (electric-spark), `a1_hspark3` (electric-spark), `b1_spark1` (electric-spark), `b1_spark2` (electric-spark) |
| `eff10360001` | Bigusupaida- — Lightning Bolt & Smoke Puff | red, blue, yellow | `AMT-` | world | `c_inazuma3` (lightning-bolt), `d_inazuma4` (lightning-bolt), `e_inazuma5` (lightning-bolt), `w_kem_b` (smoke-puff), `w_kem_c` (smoke-puff) |
| `eff10362001` | Colosseo Guard — Smoke Puff & Slash Cut | blue, cyan, yellow | `AMT-` | world | `_05_smo_sc_23` (smoke-puff), `_10_smo_sc_21cut` (slash-cut), `_15_smo_sc_21` (smoke-puff), `_16_smo_sc_22` (smoke-puff), `_20_smo_sc_21te` (smoke-puff) |
| `eff10368001` | Haiborute-ji — Smoke Puff & Lightning Bolt | blue, cyan, green | `AMT-` | world | `_20_smo_16` (smoke-puff), `_21_smo_17` (smoke-puff), `_22_smo_18` (smoke-puff), `_23_smo_19` (smoke-puff), `_24_smo_20` (smoke-puff) |
| `eff10368002` | Haiborute-ji — Impact Flash & Lightning Bolt | blue, cyan, yellow | `AMT-` | world | `_10_hit_18` (impact-flash), `_40_inaR1_26` (lightning-bolt), `_41_inaR2_27` (lightning-bolt), `_42_inaL1_26` (lightning-bolt), `_43_inaL2_27` (lightning-bolt) |
| `eff10369001` | Omega the Hand — Ground Impact & Vortex Swirl | red, orange, yellow | `AMT-` | world | `a_16_ground1` (ground-impact), `b_20_uzu1` (vortex-swirl), `c_21_smokw1` (smoke-puff), `c_22_smoke1` (smoke-puff), `c_23_smokw2` (smoke-puff) |
| `eff10369002` | Omega the Hand — Lightning Bolt & Shockwave Ring | yellow, magenta, orange | `AMT-` | world | `c_28_ina1` (lightning-bolt), `c_28_ina2` (lightning-bolt), `c_44_ring1` (shockwave-ring), `c_45_ina_a2` (lightning-bolt), `z_47_white` (impact-flash) |
| `eff10370001` | Electric Trap — Light Glow & Lightning Bolt | blue, green, cyan | `AMT-` | world | `_10_lightR_44` (light-glow), `_11_lightL_45` (light-glow), `_12_lightR_46` (light-glow), `_13_lightL_47` (light-glow), `_25_ina_33` (lightning-bolt) |
| `eff10370002` | Electric Trap — Lightning Bolt & Smoke Puff | blue, cyan, orange | `AMT-` | world | `_10_ina_17` (lightning-bolt), `_11_ina_18` (lightning-bolt), `_12_ina_19` (lightning-bolt), `_15_smo_20` (smoke-puff), `_16_smo_21` (smoke-puff) |
| `eff10373001` | Ni-doruHammer — Impact Flash & Smoke Puff | cyan, blue, yellow | `AMT-` | world | `a_hit1` (impact-flash), `a1_smoke1` (smoke-puff), `b_ball_aura1_01` (energy-aura), `c_ball_aura1_02` (energy-aura), `c_hit_null` (impact-flash) |
| `eff10405001` | Thunder Beast — Energy Pillar & Electric Spark | cyan, yellow, blue | `AMT-` | world | `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder4` (energy-pillar), `j_sparkr_10` (electric-spark) |
| `eff10405002` | Thunder Beast — Shockwave Ring & Electric Spark | cyan, blue, green | `AMT-` | world | `h_ring_ba1` (shockwave-ring), `z_ring1` (shockwave-ring), `j_sparkr_1` (electric-spark), `j_sparkr_2` (electric-spark), `j_sparkr_5` (electric-spark) |
| `eff10405010` | Thunder Beast — Beast Jaw & Thunderbolt | blue, cyan, lime | `AM--` | world | `jaw` (beast-jaw), `thunder_fur` (thunderbolt), `thunder_wolf` (wolf) |
| `eff10405011` | Thunder Beast — Dragon | blue, cyan, magenta | `A-T-` | world | `a_ryuhai_01` (dragon) |
| `eff10426002` | Jet Stream — Energy Disc & Thunderbolt | cyan, yellow, blue | `AMT-` | world | `a_disc1` (energy-disc), `a_thunder1` (thunderbolt), `a_thunder2` (thunderbolt), `b_disc1` (energy-disc), `e_disc2` (energy-disc) |
| `eff10438001` | God Cannon — Impact Flash & Slash Cut | yellow, orange, magenta | `AMT-` | world | `_01_hit_31test` (impact-flash), `_10_sonic_29cut` (slash-cut), `_11_sonic_28cut` (slash-cut), `_20_bool_light_2` (light-glow), `_25_bool_light_2` (light-glow) |
| `eff10447001` | Celestial Smash (Tenkuu Otoshi) — Spark | blue, magenta, yellow | `AMT-` | world | `a_16_space_1` (spark) |
| `eff10998001` | The Crest (Mod) — Light Ray & Shockwave Ring | red, yellow, magenta | `AM--` | world | `rays_a` (light-ray), `rays_b` (light-ray), `ring0` (shockwave-ring), `ring1` (shockwave-ring), `ring2` (shockwave-ring) |
| `eff10999001` | 技tesuto1 — Spark & Star Particle | blue, cyan, green | `AM--` | world | `a_16_space_01` (spark), `b_star_a01` (star-particle) |
| `eff40000901` | Rolling Thunder — Thunderbolt | blue, cyan, green | `AMT-` | screen-2D | 12 nodes |
| `eff40001501` | Black Thunder — Thunderbolt | blue | `AMT-` | screen-2D | `a_thunder_1` (thunderbolt), `a_thunder_2_1` (thunderbolt), `a_thunder_2_2` (thunderbolt), `b_thunder_1` (thunderbolt), `b_thunder_2_1` (thunderbolt) |

## Wind, Tornadoes & Vortexes (109)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10002001` | Fire Tornado — Energy Aura & Fire Vortex | yellow, red, orange | `AM-P` | world | `a_aura1_null_cns` (energy-aura), `fuzu_1` (fire-vortex), `fuzu_1_1` (fire-vortex), `fuzu_1_2` (fire-vortex), `fuzu_3_1` (fire-vortex) |
| `eff10007001` | Death Zone — Kick Burst & Energy Aura | blue, purple, yellow | `AMT-` | world | `_00_kick_h_18` (kick-burst), `_01_kick_h_19` (kick-burst), `_02_kick_h_20` (kick-burst), `_10_triaura_31` (energy-aura), `_16_aura_boll` (energy-aura) |
| `eff10012001` | SupininguShoot — Primary VFX | yellow, red, orange | `AMT-` | world | 17 nodes |
| `eff10021010` | Kamikakushi — Vortex | red, orange | `A---` | world | `tori` (vortex) |
| `eff10030001` | DibainArrow — Wind Gust & Vortex | cyan, blue, green | `AMT-` | world | `_00_wind_00` (wind-gust), `torus` (vortex), `wind_19` (wind-gust), `_00_wind_01` (wind-gust), `wind_17` (wind-gust) |
| `eff10031001` | BakuTornado — Energy Aura & Flame | cyan, blue, yellow | `AMTP` | world | `_10_aura_cns` (energy-aura), `_10_af_aura_25` (energy-aura), `_11_af_aura_27` (energy-aura), `_12_af_aura_26` (energy-aura), `_15_fire_null1` (flame) |
| `eff10031010` | BakuTornado — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10034001` | Dragon Tornado — Energy Aura & Motion Trail | cyan, red, blue | `AMT-` | world | `_10_aura_29` (energy-aura), `_20_kiseki_28` (motion-trail), `_21_kiseki_30` (motion-trail), `_30_sin_27` (core-glow), `_35_disc_24` (energy-disc) |
| `eff10034010` | Dragon Tornado — Creature Head & Beast Jaw | blue, red, cyan | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff10034011` | Dragon Tornado — Creature Head & Beast Jaw | red, orange, yellow | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff10034012` | Dragon Tornado — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10042001` | Dark Tornado — Energy Aura & Fire Vortex | blue, yellow, orange | `AM-P` | world | `a_aura1_null_cns` (energy-aura), `fuzu_1` (fire-vortex), `fuzu_1_1` (fire-vortex), `fuzu_1_2` (fire-vortex), `fuzu_3_1` (fire-vortex) |
| `eff10044001` | Bakunetsu Storm — Vortex Swirl & Flame | red, yellow, orange | `AMT-` | world | `b_uzu1_1` (vortex-swirl), `b_uzu2_1` (vortex-swirl), `d_bodyframe1` (flame), `f_bodyframe3` (flame), `h_uzu1_2` (vortex-swirl) |
| `eff10044002` | Bakunetsu Storm — Speed Line & Flame | red, yellow, orange | `AMT-` | world | `a_senpu20a` (speed-line), `b_senpu11a` (speed-line), `b_senpu12a` (speed-line), `b_senpu13a` (speed-line), `k_punchframe1` (flame) |
| `eff10044010` | Bakunetsu Storm — Creature Head | red, orange, yellow | `AM--` | world | `head` (creature-head) |
| `eff10046001` | Death Zone 2 — Energy Aura & Impact Flash | purple, blue, yellow | `AMT-` | world | `c_16_triaura1` (energy-aura), `c_17_hit2` (impact-flash), `c_18_trisin1` (rock-debris), `c_18_trisin2` (rock-debris), `c_18_trisin3` (rock-debris) |
| `eff10056001` | Kurukuruhedo — Dragon & Vortex Swirl | blue, yellow, red | `AMT-` | world | `_00_ryuhai` (dragon), `_13_uzu_18` (vortex-swirl), `_20_kasa_19` (halo-dome), `_60_line_21` (speed-line), `_65_sin_18` (core-glow) |
| `eff10058001` | Abisegeri — Impact Flash & Impact Burst | yellow, orange, cyan | `AMT-` | world | `b_abise_hit` (impact-flash), `c_abise_impact` (impact-burst), `d_abise_sonic` (sonic-wave), `e_abisse_aura` (energy-aura), `e_abisse_aura2` (energy-aura) |
| `eff10059001` | Dragon Cannon — Impact Flash & Energy Aura | yellow, red, orange | `AMT-` | world | `hit_pos1` (impact-flash), `hit1` (impact-flash), `x_aura_01` (energy-aura), `x_aura_02_01` (energy-aura), `z_aura_02` (energy-aura) |
| `eff10063001` | Ro-zuSplash — Energy Cone & Sonic Wave | red, magenta, green | `AMT-` | world | `a_cone` (energy-cone), `e__smash_sonic4` (sonic-wave), `e_smash_sonic1` (sonic-wave), `e_smash_sonic2` (sonic-wave), `e_smash_sonic5` (sonic-wave) |
| `eff10077010` | Batafuraidori-mu — Wing & Sonic Wave | magenta, cyan, blue | `AMT-` | world | `l_wing` (wing), `r_wing` (wing), `e_sonic_01` (sonic-wave), `e_sonic_02` (sonic-wave), `e_sonic_3` (sonic-wave) |
| `eff10082001` | Double Tornado — Impact Flash & Core Glow | blue, red, orange | `AMTP` | world | `_41_bhit_30` (impact-flash), `_42_fhit_31` (impact-flash), `_50_f_sin_28` (core-glow), `_11_fuzu_21` (fire-vortex), `_35_fuzu_16` (fire-vortex) |
| `eff10082010` | Double Tornado — Speed Line | red, orange | `A-T-` | world | `sen` (speed-line) |
| `eff10101010` | Gale Dash — Secondary VFX (#10) | green, cyan | `AM--` | world | 2 nodes |
| `eff10101011` | Gale Dash — Secondary VFX (#11) | green, cyan | `AM--` | world | 6 nodes |
| `eff10117001` | Kamaitachi — Wind Gust & Energy Pillar | green, cyan, blue | `AMT-` | world | `a_windtube1` (wind-gust), `a_windtube2` (wind-gust), `a_windtube3` (wind-gust), `c_round_wind0` (wind-gust), `c_round_wind2` (wind-gust) |
| `eff10121001` | Dash Storm — Star Particle & Wind Gust | yellow, red, magenta | `AMT-` | world | `Star1` (star-particle), `Wind_set` (wind-gust), `softwind` (wind-gust), `wind_01` (wind-gust), `wind_02` (wind-gust) |
| `eff10122001` | Moon Saruto — Primary VFX | red, orange, yellow | `AM--` | world | 23 nodes |
| `eff10139001` | Tatsumakidokugiri — Wind Gust & Light Glow | blue, purple, cyan | `AMT-` | world | `c_20_wind` (wind-gust), `c_21_wind` (wind-gust), `c_22_light` (light-glow), `c_23_light3` (light-glow), `c_23_wind` (wind-gust) |
| `eff10140001` | Wa-puDrive — Lightning Bolt & Speed Line | cyan, blue, purple | `AMT-` | world | `c_20_ina2` (lightning-bolt), `c_21_ina3` (lightning-bolt), `c_22_ina1` (lightning-bolt), `c_31_line5` (speed-line), `c_31_line6` (speed-line) |
| `eff10143001` | Ribonshawa- — Impact Flash & Sparkle | magenta, red, yellow | `AMT-` | world | `c_Gsmash_hit` (impact-flash), `c_Gsmash_hit1` (impact-flash), `n_a_kirakira` (sparkle), `y_Gsmash_sonic6` (sonic-wave), `y_Gsmash_sonic7` (sonic-wave) |
| `eff10143010` | Ribonshawa- — Secondary VFX (#10) | red | `AM--` | world | 10 nodes |
| `eff10144010` | Oouchiwa — Secondary VFX (#10) | red, magenta, orange | `A---` | world | 5 nodes |
| `eff10147001` | Killer Fields — Kick Burst & Impact Flash | purple, blue, yellow | `AMT-` | world | `_10_kickB_17` (kick-burst), `_11_kickF_18` (kick-burst), `_15_hit_19` (impact-flash), `_20_uzu_null` (vortex-swirl), `_21_uzu_22` (vortex-swirl) |
| `eff10153001` | Wind God's Dance — Shockwave Ring & Wind Gust | cyan, blue | `AMT-` | world | `a1_ring1_1` (shockwave-ring), `a1_ring2_1` (shockwave-ring), `a3_wind1_1` (wind-gust), `a4_sphere_c_ba` (energy-sphere), `sphere_center1` (energy-sphere) |
| `eff10153002` | Wind God's Dance — Afterimage Slash & Slash Cut | cyan, blue, orange | `AMT-` | world | `d_zanzo1` (afterimage-slash), `d_zanzo2` (afterimage-slash), `d_zanzo3_cut` (slash-cut), `d_zanzo5` (afterimage-slash), `e1_obi` (energy-ribbon) |
| `eff10154010` | Biguka-do — Secondary VFX (#10) | red, blue, orange | `A---` | world | 4 nodes |
| `eff10159001` | Air Raido — Kick Burst & Smoke Puff | yellow, red, orange | `AMT-` | world | `_00_kick_16` (kick-burst), `_34_smo_26` (smoke-puff), `_35_smo_28` (smoke-puff), `_36_smo_27` (smoke-puff), `_37_smo_29` (smoke-puff) |
| `eff10161001` | Doguran — Kick Burst & Smoke Puff | yellow, orange, red | `AMT-` | world | `_00_kick_17` (kick-burst), `_00_kick_18` (kick-burst), `_04_smo_20` (smoke-puff), `_05_smo_19` (smoke-puff), `_06_smo_21` (smoke-puff) |
| `eff10163001` | UrutoraMoon — Shockwave Ring & Vortex | yellow, green, red | `AM--` | world | `_10_ring` (shockwave-ring), `_11_torus_b22` (vortex), `_11_torus_f23` (vortex), `_14_torus_20` (vortex), `_15_torus_c25te` (vortex) |
| `eff10206001` | Cyclone — Wind Gust | cyan | `AMT-` | world | `_30_un_wind_25` (wind-gust), `_40_wind_16` (wind-gust), `_42_wind_17` (wind-gust), `_43_wind_18` (wind-gust), `_44_wind_19` (wind-gust) |
| `eff10209001` | Shikofumi — Vortex & Ground Impact | yellow, orange, red | `AMT-` | world | `torus1_30` (vortex), `torus2_31` (vortex), `torus3_29` (vortex), `_70_ground_17` (ground-impact), `_80_shock_16` (shockwave) |
| `eff10211001` | Hurricane Arrow — Vortex & Wind Gust | cyan, yellow, orange | `AMT-` | world | `_00_storm` (vortex), `_00_wind_31` (wind-gust), `_01_wind_25` (wind-gust), `_11_cut_air_16` (slash-cut), `_23_c_storm_22` (vortex) |
| `eff10217001` | Ha-vesuto — Smoke Puff & Vortex | yellow, red, cyan | `AMT-` | world | `_10_smoke_con` (smoke-puff), `smoke_16` (smoke-puff), `smoke_17` (smoke-puff), `smoke_18` (smoke-puff), `smoke_19` (smoke-puff) |
| `eff10223001` | Ice Ground — Ice Crystal & Wind Gust | cyan, blue | `AMT-` | world | `a_ice_kiseki` (ice-crystal), `b_ice_kiseki` (ice-crystal), `c_ice_kiseki` (ice-crystal), `d1_ice_kesshou` (ice-crystal), `d1_ice_kesshou1` (ice-crystal) |
| `eff10226001` | Hebi-beibi- — Ground Crack & Shockwave | blue, yellow, orange | `AMT-` | world | `b_hb_hibi_circle` (ground-crack), `b_shock` (shockwave), `disc` (energy-disc), `disc1` (energy-disc), `disc2` (energy-disc) |
| `eff10228001` | FotonFlash — Wind Gust & Light Glow | yellow, magenta, blue | `AMT-` | world | `_05_wind` (wind-gust), `_20_wind_22` (wind-gust), `_20_wind_23` (wind-gust), `_20_wind_24` (wind-gust), `_20_wind_25` (wind-gust) |
| `eff10230001` | Dual Storm — Tornado & Vortex | red, orange, yellow | `AMT-` | world | `n_tornade3_2` (tornado), `o_tornade1_1` (tornado), `p_torcore1_1` (vortex), `q_tornade1_2` (tornado), `r_wind1` (wind-gust) |
| `eff10230010` | Dual Storm — Dragon | blue, red, green | `A-T-` | world | `a_ryuhai` (dragon) |
| `eff10238001` | Double Cyclone — Wind Gust | cyan | `AMT-` | world | `_10_wind_27` (wind-gust), `_11_wind_28` (wind-gust), `_15_wind_22` (wind-gust), `_16_wind_24` (wind-gust) |
| `eff10238002` | Double Cyclone — Wind Gust | cyan | `AMT-` | world | `_50_un_wind_b25` (wind-gust) |
| `eff10239002` | No-esukeipu — Sonic Wave & Impact Flash | yellow, green, orange | `AM--` | world | `a_Gsmash_sonic6` (sonic-wave), `c_90_hit_28` (impact-flash), `c_95_hit_30` (impact-flash), `smoke_10` (smoke-puff), `smoke_11` (smoke-puff) |
| `eff10240001` | Flame Dance — Flame & Vortex | red, yellow, orange | `AMT-` | world | `a_frame1_1` (flame), `a_tor1_1` (vortex), `a_tor2_1` (vortex), `c_tor10_1` (vortex), `c_tor11_1` (vortex) |
| `eff10243001` | PurofairuZone — Ground Impact & Explosion | green, red, yellow | `AMT-` | world | `_00_ground_25tes` (ground-impact), `_30_ground_29` (ground-impact), `_70_bom_204` (explosion), `expls_21` (explosion), `expls_22` (explosion) |
| `eff10249001` | Senpuujin — Energy Pillar & Wind Gust | red, cyan, yellow | `AMT-` | world | `c_30_cylinder` (energy-pillar), `c_31_cylinder1` (energy-pillar), `c_31_cylinder2` (energy-pillar), `c_60_cylinder_se` (energy-pillar), `c_60_cylinder14` (energy-pillar) |
| `eff10249002` | Senpuujin — Wind Gust | white, gray | `AM--` | world | `c_95_wind_set` (wind-gust), `c_50_wind` (wind-gust), `c_51_wind` (wind-gust) |
| `eff10249003` | Senpuujin — Secondary VFX (#03) | yellow, magenta, red | `AMT-` | world | 7 nodes |
| `eff10251002` | Furo-zunsuti-ru — Secondary VFX (#02) | cyan | `AM--` | world | 7 nodes |
| `eff10254002` | Snow Angel — Wind Gust & Kick Burst | yellow, orange | `AMT-` | world | `a_wind12_1` (wind-gust), `u_kick1` (kick-burst), `u_kick2` (kick-burst), `v_wind01_1` (wind-gust), `v_wind02_1` (wind-gust) |
| `eff10257001` | Deza-toStorm — Kick Burst & Ground Impact | red, yellow, magenta | `AMT-` | world | `_00_kick_16` (kick-burst), `_10_ground_17` (ground-impact), `_15_a_smoke_29` (smoke-puff), `_20_a_smoke_18` (smoke-puff), `_21_b_smoke_19` (smoke-puff) |
| `eff10263001` | Vacuum Demon (Shinkuuma) — Impact Flash | blue, cyan, yellow | `AMT-` | world | `z_47_white1` (impact-flash) |
| `eff10264001` | Werukamubaku — Smoke Puff & Kick Burst | yellow, magenta, cyan | `AMT-` | world | `_05_smo_sc` (smoke-puff), `_05_smosc_17` (smoke-puff), `_05_smosc_18` (smoke-puff), `_05_smosc_19` (smoke-puff), `_15_kick_f_20` (kick-burst) |
| `eff10304001` | Yugamukuukan — Mist Aura & Vortex Swirl | blue, purple | `AMT-` | world | `_05_moya_31` (mist-aura), `_31_moya_28` (mist-aura), `_34_moya_31` (mist-aura), `_80_uzu` (vortex-swirl), `_10_uzu_17` (vortex-swirl) |
| `eff10309001` | Tornado Catch — Smoke Cloud & Sand Cloud | yellow, cyan, magenta | `AMT-` | world | `_11_kemuri_26` (smoke-cloud), `_13_kemuri_24` (smoke-cloud), `_14_kemuri_23` (smoke-cloud), `_20_sand_31` (sand-cloud), `_21_sand_30` (sand-cloud) |
| `eff10309010` | Tornado Catch — Secondary VFX (#10) | blue, cyan | `AMT-` | world | 2 nodes |
| `eff10313001` | Tsumuji — Vortex | green, yellow, magenta | `AMT-` | world | `e_c_tor_l1` (vortex), `e_c_tor_l2` (vortex), `e_c_tor_s1` (vortex), `e_c_tor_s2` (vortex), `e_c_tor_s3` (vortex) |
| `eff10315010` | WairudoClaw — Claw Slash | yellow, red, orange | `AM--` | world | `claw_c` (claw-slash) |
| `eff10315011` | WairudoClaw — Dragon | magenta, blue, purple | `A-T-` | world | `ryuuhai_a` (dragon) |
| `eff10317001` | Kogarashi — Primary VFX | orange, cyan, red | `AMT-` | world | 29 nodes |
| `eff10329001` | Beast Fang — Wind Gust & Claw Slash | yellow, green, orange | `AMT-` | world | `v_wind_01` (wind-gust), `v_wind_01_ab` (wind-gust), `v_wind_01_a` (wind-gust), `v_wind_01_b` (wind-gust), `v_wind_02` (wind-gust) |
| `eff10334001` | Dual Smash — Dragon & Electric Spark | yellow, cyan, red | `AMT-` | world | `a_Gsmash_ryuhai1` (dragon), `b_a_spark_03` (electric-spark), `b_s_spark_01` (electric-spark), `b_s_spark_02` (electric-spark), `b_s_spark_03` (electric-spark) |
| `eff10336001` | Hanafubuki — Primary VFX | magenta, red | `AMT-` | world | 27 nodes |
| `eff10340001` | Se-futipurotekuto — Energy Disc & Energy Shield | cyan, yellow, blue | `AMT-` | world | `a_disc` (energy-disc), `b_shield_all_nul` (energy-shield), `a_shield_null7` (energy-shield), `g_shield7` (energy-shield), `b_shield_null6` (energy-shield) |
| `eff10346001` | Ice Block — Energy Disc & Impact Burst | cyan, yellow, green | `AMT-` | world | `a_disc` (energy-disc), `a_disc1` (energy-disc), `b_impact3` (impact-burst), `ice_wind1` (wind-gust), `ice_wind2` (wind-gust) |
| `eff10352001` | Tamashii The Hand — Spark & Vortex | blue, magenta, red | `AMT-` | world | `a_spacebg` (spark), `c_storm1_1` (vortex), `c_storm2_1` (vortex), `c_storm3_1` (vortex), `c_storm4_1` (vortex) |
| `eff10352002` | Tamashii The Hand — Vortex & Electric Spark | red, magenta, cyan | `AMT-` | world | `d_storm1_2` (vortex), `d_storm2_2` (vortex), `d_storm3_2` (vortex), `d_storm4_2` (vortex), `d_storm5_2` (vortex) |
| `eff10354001` | Maou the Hand — Vortex & Smoke Puff | magenta, purple, blue | `AMT-` | world | `c_storm3_1` (vortex), `c_storm4_1` (vortex), `c_storm5_1` (vortex), `j2_smo_21` (smoke-puff), `j2_smo_23` (smoke-puff) |
| `eff10356001` | Storm Raida- — Primary VFX | red, yellow, cyan | `AMT-` | world | 27 nodes |
| `eff10361010` | Garati-n — Secondary VFX (#10) | gray, white | `A---` | world | 3 nodes |
| `eff10364001` | Kapoeirasunachi — Energy Sphere & Wind Gust | yellow, orange, green | `AMT-` | world | `b_sphere` (energy-sphere), `d_wind_set` (wind-gust), `a_wind` (wind-gust), `b_wind` (wind-gust), `o_ball_aura_1` (energy-aura) |
| `eff10373010` | Ni-doruHammer — Secondary VFX (#10) | green | `AMT-` | world | 2 nodes |
| `eff10400001` | Tiger Drive — Vortex Swirl & Smoke Puff | yellow, red, magenta | `AMT-` | world | `c_18_uzu2` (vortex-swirl), `c_21_smoke3` (smoke-puff), `c_21_smoke4` (smoke-puff), `c_22_smoke4` (smoke-puff), `c_22_smoke5` (smoke-puff) |
| `eff10403001` | The Typhoon — Wave Ripple & Vortex Swirl | cyan, blue, green | `AMT-` | world | `c_17_nami13` (wave-ripple), `c_18_nami13` (wave-ripple), `c_40_uzu1` (vortex-swirl) |
| `eff10404001` | TatsumakiDrop — Impact Flash & Vortex Swirl | yellow, cyan, orange | `AMT-` | world | `b_17_hit5` (impact-flash), `b_17_hit6` (impact-flash), `c_27_uzu3` (vortex-swirl), `d_40_uzu1` (vortex-swirl) |
| `eff10406001` | Tiger Storm — Energy Aura & Speed Line | yellow, red, orange | `AMT-` | world | `a_bodyaura1_1` (energy-aura), `b1_senpu11a` (speed-line), `b2_senpu13a` (speed-line), `b3_senpu12a` (speed-line), `b4_senpu11b` (speed-line) |
| `eff10406002` | Tiger Storm — Energy Aura & Flame | yellow, red, magenta | `AMT-` | world | `a1_aura1` (energy-aura), `a1_aura2` (energy-aura), `a2_kickfire1` (flame), `d1_ballaura_y2_1` (energy-aura), `e4_ballaura_y1_2` (energy-aura) |
| `eff10406010` | Tiger Storm — Tiger | red, orange, magenta | `AMT-` | world | `a_tiger_storm_B` (tiger) |
| `eff10406011` | Tiger Storm — Beast Jaw & Tiger | red, green, yellow | `AM--` | world | `jaw` (beast-jaw), `tiger_storm_F` (tiger) |
| `eff10406012` | Tiger Storm — Creature Head & Tiger | red, orange, yellow | `AM--` | world | `head` (creature-head) |
| `eff10410002` | Guranfenriru — Smoke Puff & Wind Gust | yellow, magenta, purple | `AMT-` | world | `h_smoke_01` (smoke-puff), `h_smoke_02` (smoke-puff), `a_wind1` (wind-gust), `a_wind2` (wind-gust), `c_disc` (energy-disc) |
| `eff10414001` | The Birth — Primary VFX | cyan, red, orange | `AMT-` | world | 32 nodes |
| `eff10414002` | The Birth — Secondary VFX (#02) | cyan, red, magenta | `AMT-` | world | 18 nodes |
| `eff10414003` | The Birth — Secondary VFX (#03) | cyan, red, orange | `AMT-` | world | 8 nodes |
| `eff10416001` | The Hurricane — Primary VFX | cyan | `AMT-` | world | 13 nodes |
| `eff10416002` | The Hurricane — Secondary VFX (#02) | cyan | `AMT-` | world | 30 nodes |
| `eff10416010` | The Hurricane — Secondary VFX (#10) | blue, cyan, green | `AMT-` | world | 3 nodes |
| `eff10419001` | Banana Shoot — Impact Flash & Energy Disc | yellow, magenta, orange | `AMT-` | world | `c_31_hit1` (impact-flash), `disc` (energy-disc), `disc1` (energy-disc), `g_tornado` (tornado) |
| `eff10426001` | Jet Stream — Dragon & Energy Pillar | yellow, magenta, red | `AMT-` | world | `a_ryuhai_01` (dragon), `a_ryuhai_02` (dragon), `a_ryuhai_03` (dragon), `a_ryuhai_04` (dragon), `a_cylinder1` (energy-pillar) |
| `eff10427001` | Grand Fire — Ground Crater & Ground Flame | yellow, orange, red | `AMT-` | world | `a1_egure_` (ground-crater), `a2_gframe1_4` (ground-flame), `b_risesmoke2` (smoke-puff), `b_risesmoke3` (smoke-puff), `c1_zan1` (afterimage-slash) |
| `eff10431001` | Double Jo- — Beast Jaw & Impact Flash | red, magenta, cyan | `AMT-` | world | `_20_jawB1_47` (beast-jaw), `_21_jawA1_46` (beast-jaw), `_22_jawB2_45` (beast-jaw), `_23_jawA2_44` (beast-jaw), `_30_hit_28` (impact-flash) |
| `eff10437001` | X Blast — Energy Pillar & Wind Gust | red, yellow, magenta | `AMT-` | world | `a_cylinder3` (energy-pillar), `b_wind_null_1` (wind-gust), `a_krkr_wind2` (wind-gust), `b_krkr_wind4` (wind-gust), `c_krkr_wind5` (wind-gust) |
| `eff10441001` | MakishimamuFire — Ground Crater & Fire Vortex | red, orange, yellow | `AMT-` | world | `a1_egure_` (ground-crater), `a_fuzu` (fire-vortex), `b_fuzu` (fire-vortex), `c_fuzu` (fire-vortex), `d_fuzu` (fire-vortex) |
| `eff10442001` | Puraimurejiendo — Primary VFX | cyan, yellow, blue | `AMT-` | world | 31 nodes |
| `eff10442002` | Puraimurejiendo — Secondary VFX (#02) | cyan, green, blue | `AMT-` | world | 21 nodes |
| `eff40000001` | Route of Sky — Speed Line | white | `AMT-` | screen-2D | `line2` (speed-line) |
| `eff40000002` | Route of Sky — Energy Pillar | cyan, blue | `AMT-` | player-attached,screen-2D | `cylinder` (energy-pillar), `cylinder2` (energy-pillar) |
| `eff40000201` | Dual Typhoon — Energy Pillar | white, gray | `AMT-` | player-attached | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar) |
| `eff40000701` | Ghost Lock — Wind Gust & Mist Aura | yellow, blue, red | `AMT-` | world | `a_wind12_1` (wind-gust), `a_wind13_1` (wind-gust), `c_wind12_2` (wind-gust), `c_wind13_2` (wind-gust), `f_bmoya3` (mist-aura) |
| `eff40001301` | Circle Play Drive — Vortex Swirl & Magic Circle | yellow, green | `AM--` | player-attached | `b_uzu1_1` (vortex-swirl), `c_uzu1_2` (vortex-swirl), `d_uzu2_1` (vortex-swirl), `d_uzu2_2` (vortex-swirl), `f_uzu4_1` (vortex-swirl) |

## Ice, Snow & Water (47)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10000010` | Inazuma Drop — Speed Line & Rain Streaks | white | `A---` | world | `line_brack1` (speed-line), `line_brack2` (speed-line), `line_white` (speed-line), `rain1` (rain-streaks), `rain2` (rain-streaks) |
| `eff10016001` | DainamaitoShoot — Flame & Explosion | yellow, red, orange | `AMT-` | world | `a_ballfire2_1` (flame), `a_ballfire2_2` (flame), `b_firetele1` (flame), `c_ballfire1_1` (flame), `c_ballfire1_2` (flame) |
| `eff10019001` | Freeze Shot — Smoke Puff & Wave | cyan, green, yellow | `AMT-` | world | `c_20_smoke1` (smoke-puff), `c_20_smoke2` (smoke-puff), `c_20_smoke3` (smoke-puff), `c_20_wave1` (wave), `c_21_smoke1` (smoke-puff) |
| `eff10039001` | 皇帝Penguin 2 No. — Ice Crystal & Motion Trail | yellow, orange, magenta | `AMT-` | world | `_11_ice2_16` (ice-crystal), `_11_ice2_17` (ice-crystal), `_11_ice2_18` (ice-crystal), `_20_kiseki_16` (motion-trail), `_21_kiseki_17` (motion-trail) |
| `eff10043001` | Eternal Blizzard — Mist Aura & Smoke Puff | cyan | `AMT-` | world | `a_moya1` (mist-aura), `f_smoke_dum1` (smoke-puff), `f_smoke0` (smoke-puff), `f_smoke8` (smoke-puff), `f_smoke_dum3` (smoke-puff) |
| `eff10045001` | Tsunamibu-suto — Wave Ripple | cyan, blue | `AMT-` | world | 10 nodes |
| `eff10045002` | Tsunamibu-suto — Wave Ripple | cyan, blue | `AMT-` | world | 25 nodes |
| `eff10062001` | 皇帝Penguin 1 No. — Impact Flash & Core Glow | yellow, red, orange | `AMT-` | world | `_00_hit_con` (impact-flash), `_00_sin_25` (core-glow), `_05_hit_32` (impact-flash), `_00_hit_con1` (impact-flash), `_96_sin_25` (core-glow) |
| `eff10063002` | Ro-zuSplash — Secondary VFX (#02) | red, green, orange | `AMT-` | world | 23 nodes |
| `eff10079001` | Gaia Break — Impact Flash & Speed Line | red, magenta, yellow | `AMT-` | world | `a_16_white1` (impact-flash), `c_16_line2` (speed-line), `c_16_smoke1` (smoke-puff), `c_17_smoke2` (smoke-puff), `c_18_light_a1` (light-glow) |
| `eff10086001` | Space Penguin — Spark & Kick Burst | blue, cyan, purple | `AMT-` | world | `_00_space_ball_3` (spark), `_01_kick_1617` (kick-burst), `_02_kick_1617` (kick-burst), `_11_ice1_f18` (ice-crystal), `_11_ice1_f31` (ice-crystal) |
| `eff10088001` | Waiba-nBlizzard — Jump Burst & Fog Mist | cyan, blue, yellow | `AMT-` | world | `a_jump` (jump-burst), `b_kiri5` (fog-mist), `c_wy_light` (light-glow), `a_smoke0` (smoke-puff), `a_smoke8` (smoke-puff) |
| `eff10088010` | Waiba-nBlizzard — Creature Head & Beast Jaw | blue, red, yellow | `AM--` | world | `head` (creature-head), `jaw` (beast-jaw) |
| `eff10088011` | Waiba-nBlizzard — Secondary VFX (#11) | blue, cyan, green | `AMT-` | world | 2 nodes |
| `eff10097001` | Northern Impact — Energy Pillar & Fog Mist | cyan, blue, green | `AMT-` | world | `e_cylinder` (energy-pillar), `f_cylinder` (energy-pillar), `c_kiri100` (fog-mist), `c_kiri101` (fog-mist), `d_kiri101` (fog-mist) |
| `eff10098010` | Fire Blizzard — Dragon | blue, cyan, green | `A-T-` | world | `ryuhai` (dragon) |
| `eff10128002` | O-roradoriburu — Ice Crystal | cyan, blue | `AMT-` | world | `a_ice_floor` (ice-crystal), `ice_stone_set` (ice-crystal), `a_ice_stone` (ice-crystal), `a_ice_stone1` (ice-crystal), `a_ice_stone2` (ice-crystal) |
| `eff10137001` | Aikidou — Wave & Smoke Puff | magenta, yellow, red | `AMT-` | world | `c_16_wave3` (wave), `c_21_smoke6` (smoke-puff), `c_22_smoke5` (smoke-puff), `c_23_smoke4` (smoke-puff), `c_24_smoke2` (smoke-puff) |
| `eff10210001` | Ho-ntorein — Smoke Puff & Sand Cloud | orange, yellow, red | `AMT-` | world | `_00_smo_25` (smoke-puff), `_00_smo_26` (smoke-puff), `_00_smo_27` (smoke-puff), `_00_smo_28` (smoke-puff), `_00_smo_29` (smoke-puff) |
| `eff10223001` | Ice Ground — Ice Crystal & Wind Gust | cyan, blue | `AMT-` | world | `a_ice_kiseki` (ice-crystal), `b_ice_kiseki` (ice-crystal), `c_ice_kiseki` (ice-crystal), `d1_ice_kesshou` (ice-crystal), `d1_ice_kesshou1` (ice-crystal) |
| `eff10223002` | Ice Ground — Ice Crystal & Blade | cyan, blue | `AMT-` | world | `_a_ice_floer1` (ice-crystal), `a_ice_floer` (ice-crystal), `_ice_block_man` (ice-crystal), `b_ice_block` (ice-crystal), `b_ice_block_1` (ice-crystal) |
| `eff10223010` | Ice Ground — Dragon | blue, red, green | `AMT-` | world | `b_ryuhai` (dragon) |
| `eff10227001` | The Tower — Smoke Puff & Energy Orb | cyan, orange, blue | `AMT-` | world | `c_17_crater_smok` (smoke-puff), `c_18_crater_smok` (smoke-puff), `c_20_tama` (energy-orb), `c_21_tama1` (energy-orb), `c_22_tama1` (energy-orb) |
| `eff10248001` | Whale Guard — Spark & Wave Ripple | cyan, blue, yellow | `AMT-` | world | `a_space` (spark), `b_45_nami7` (wave-ripple), `c_16_nami10` (wave-ripple), `c_17_hit2` (impact-flash), `c_17_nami11` (wave-ripple) |
| `eff10248010` | Whale Guard — Whale | red, blue, yellow | `A---` | world | 7 nodes |
| `eff10248011` | Whale Guard — Secondary VFX (#11) | red, orange | `A---` | world | 2 nodes |
| `eff10250010` | Madoekusupuresu — Fog Mist & Rain Streaks | red, yellow, blue | `A-T-` | world | `fumikiri00` (fog-mist), `fumikiri01` (fog-mist), `fumikiri02` (fog-mist), `fumikiri_down` (fog-mist), `fumikiri_down1` (fog-mist) |
| `eff10251001` | Furo-zunsuti-ru — Jump Burst & Ice Crystal | cyan, yellow, orange | `AMT-` | world | `a_jump` (jump-burst), `h_ice_block1` (ice-crystal), `h_ice_block2` (ice-crystal), `h_ice_block3` (ice-crystal), `h_ice_block4` (ice-crystal) |
| `eff10254001` | Snow Angel — Ground Impact & Ice Crystal | cyan, blue | `AMT-` | world | `a_ground` (ground-impact), `d_ice1` (ice-crystal), `e_ice2` (ice-crystal), `e_ice3` (ice-crystal), `e_smoke2` (smoke-puff) |
| `eff10254002` | Snow Angel — Wind Gust & Kick Burst | yellow, orange | `AMT-` | world | `a_wind12_1` (wind-gust), `u_kick1` (kick-burst), `u_kick2` (kick-burst), `v_wind01_1` (wind-gust), `v_wind02_1` (wind-gust) |
| `eff10254010` | Snow Angel — Snowflakes | blue, cyan, green | `A-T-` | world | `snow_a_B` (snowflakes) |
| `eff10319001` | TsunamiWall — Core Glow & Impact Flash | cyan, yellow, green | `AMT-` | world | `_60_sin_18` (core-glow), `_70_hit_23` (impact-flash), `_71_hit_24` (impact-flash), `_70_sin_16` (core-glow), `_80_kiseki_30` (motion-trail) |
| `eff10319010` | TsunamiWall — Wave Ripple | cyan, blue, green | `AMT-` | world | `tsunami1_under20` (wave-ripple), `tsunami2_1718` (wave-ripple), `tsunami_obj0_18` (wave-ripple), `tsunami_obj1_19` (wave-ripple), `tsunami3_over22` (wave-ripple) |
| `eff10344001` | Fist of Justice — Giant Hand | yellow, red, magenta | `AMT-` | world | `a_hand_spk1` (giant-hand), `a_hand_spk2` (giant-hand), `a_hand_spk3` (giant-hand), `e_hand_cns` (giant-hand) |
| `eff10344002` | Fist of Justice — Giant Hand & Smoke Puff | yellow, red, orange | `AMT-` | world | `f_hand_cns1` (giant-hand), `a_hand_hikari1` (giant-hand), `b_hand_hikari2` (giant-hand), `f_hand_cns2` (giant-hand), `c_hand_smo1` (giant-hand) |
| `eff10344010` | Fist of Justice — Scrolling Tube | red, orange, yellow | `A-T-` | world | `scroll` (scrolling-tube) |
| `eff10344011` | Fist of Justice — Giant Hand | yellow, magenta, orange | `AM--` | world | `d_Output_hand` (giant-hand), `out_hand` (giant-hand), `hand_c1` (giant-hand), `z_hand` (giant-hand), `hand_c4` (giant-hand) |
| `eff10346001` | Ice Block — Energy Disc & Impact Burst | cyan, yellow, green | `AMT-` | world | `a_disc` (energy-disc), `a_disc1` (energy-disc), `b_impact3` (impact-burst), `ice_wind1` (wind-gust), `ice_wind2` (wind-gust) |
| `eff10403001` | The Typhoon — Wave Ripple & Vortex Swirl | cyan, blue, green | `AMT-` | world | `c_17_nami13` (wave-ripple), `c_18_nami13` (wave-ripple), `c_40_uzu1` (vortex-swirl) |
| `eff10405001` | Thunder Beast — Energy Pillar & Electric Spark | cyan, yellow, blue | `AMT-` | world | `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder4` (energy-pillar), `j_sparkr_10` (electric-spark) |
| `eff10417001` | Mega Rodon — Wave Ripple & Shark | blue, cyan, green | `AMT-` | world | `c_16_nami_02` (wave-ripple), `c_16_nami_05` (wave-ripple), `c_17_nami_05` (wave-ripple), `c_18_nami_00` (wave-ripple), `c_18_nami_01` (wave-ripple) |
| `eff10419010` | Banana Shoot — Snowflakes | blue, cyan, green | `A-T-` | world | 2 nodes |
| `eff10420001` | The Tube — Wave Ripple | cyan, blue, orange | `AMT-` | world | `c_17_nami_01` (wave-ripple), `c_17_nami_02` (wave-ripple), `c_17_nami_03` (wave-ripple), `c_18_nami_6` (wave-ripple), `c_18_nami_7` (wave-ripple) |
| `eff10420002` | The Tube — Wave Ripple | cyan, blue, orange | `AMT-` | world | `c_17_nami_001` (wave-ripple), `c_17_nami_002` (wave-ripple), `c_17_nami_003` (wave-ripple), `c_18_nami_006` (wave-ripple), `c_18_nami_007` (wave-ripple) |
| `eff10435001` | 皇帝Penguin X — Impact Flash & Core Glow | red, orange, yellow | `AMT-` | world | `_00_hit_con` (impact-flash), `_00_sin_25` (core-glow), `_05_hit_32` (impact-flash), `_00_hit_con1` (impact-flash), `_96_sin_25` (core-glow) |
| `eff13014001` | Match Event (130140) — Wave Ripple | green, cyan | `AMT-` | world | 28 nodes |
| `eff40001201` | Amazon River Wave — Wave | green, cyan | `AM--` | screen-2D | `w1_wave1_3` (wave), `w1_wave2_3` (wave), `w1_wave3_3` (wave), `w1_wave4_3` (wave), `x1_wave1_1` (wave) |

## Earth, Rocks, Boulders & Ground Craters (87)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10000205` | Act 100002 (100002) — Ground Impact | red, orange, yellow | `AMT-` | world | `a_17_ground6` (ground-impact), `a_17_ground7` (ground-impact) |
| `eff10009001` | Hawk Shot — Shockwave Ring & Core Glow | yellow, magenta, red | `AMT-` | world | `_30_ring_28` (shockwave-ring), `_32_ring_29` (shockwave-ring), `_34_ring_30` (shockwave-ring), `_75_sin_20` (core-glow), `_90_sin_16` (core-glow) |
| `eff10027010` | RifurekutobaStar — Boulder | orange, yellow, red | `A---` | world | `rock_1` (boulder), `rock_10` (boulder), `rock_13` (boulder), `rock_14` (boulder), `rock_15` (boulder) |
| `eff10032010` | Ta-zanKick — Secondary VFX (#10) | green | `A---` | world | 8 nodes |
| `eff10032011` | Ta-zanKick — Secondary VFX (#11) | green | `A---` | world | 8 nodes |
| `eff10032012` | Ta-zanKick — Secondary VFX (#12) | green | `A---` | world | 8 nodes |
| `eff10046001` | Death Zone 2 — Energy Aura & Impact Flash | purple, blue, yellow | `AMT-` | world | `c_16_triaura1` (energy-aura), `c_17_hit2` (impact-flash), `c_18_trisin1` (rock-debris), `c_18_trisin2` (rock-debris), `c_18_trisin3` (rock-debris) |
| `eff10047001` | Ji Earth — Energy Orb & Shockwave Ring | cyan, green, yellow | `AMT-` | world | `c_17_tama11` (energy-orb), `c_18_ring` (shockwave-ring), `c_20_aura4` (energy-aura), `c_21_line_a1` (speed-line), `c_22_tama` (energy-orb) |
| `eff10047002` | Ji Earth — Energy Orb & Shockwave Ring | orange, red, yellow | `AMT-` | world | `d_17-19_tama10` (energy-orb), `d_17_ring2` (shockwave-ring), `d_17_ring3` (shockwave-ring), `d_18_ring1` (shockwave-ring), `d_31_ring4` (shockwave-ring) |
| `eff10047003` | Ji Earth — Speed Line & Energy Orb | cyan, green | `AMT-` | world | `c_32_line1` (speed-line), `c_33_line2` (speed-line), `c_33_line5` (speed-line), `c_34_line6` (speed-line), `c_34_line9` (speed-line) |
| `eff10047010` | Ji Earth — Secondary VFX (#10) | blue, red | `AMT-` | world | 2 nodes |
| `eff10048001` | ReinBall-pu — Primary VFX | green, yellow, cyan | `AMT-` | world | 31 nodes |
| `eff10052001` | Tokachiefubonba- — Energy Aura & Sand Cloud | yellow, orange, red | `AM--` | world | `aura_12` (energy-aura), `aura_13` (energy-aura), `aura_14` (energy-aura), `ball_aura_null2` (energy-aura), `n_ball_aura_1` (energy-aura) |
| `eff10053001` | Kunfu-ataku — Primary VFX | yellow, orange, magenta | `AMT-` | world | 17 nodes |
| `eff10068001` | Dragon Grand — Ground Crack & Smoke Puff | red, orange, yellow | `AMT-` | world | `_01_hibi_172122` (ground-crack), `_1_hibi_1_17` (ground-crack), `_1_hibi_2_21` (ground-crack), `_1_hibi_3_22` (ground-crack), `_03_hibi_1819` (ground-crack) |
| `eff10071001` | Ganimedepuroton — Boulder & Energy Disc | blue, cyan, purple | `AMT-` | world | `_00_revo_rock_24` (boulder), `_00_revo_rock_25` (boulder), `ca_disc2` (energy-disc), `ca_disc4` (energy-disc), `cb_disc` (energy-disc) |
| `eff10079010` | Gaia Break — Dragon & Boulder | orange, red, yellow | `AMT-` | world | `a_ryuhai_null` (dragon), `b_ryuhai` (dragon), `rock_set` (boulder), `g_rock_01` (boulder), `g_rock_02` (boulder) |
| `eff10093001` | AsarutoShoot — Ground Impact & Impact Flash | yellow, red, orange | `AMT-` | world | `_00_ground_16` (ground-impact), `_00_ground_31` (ground-impact), `_00_hit_32` (impact-flash), `_01_ahit_30` (impact-flash), `_01_smo_16` (smoke-puff) |
| `eff10113010` | Gorimuchuu — Secondary VFX (#10) | red, magenta | `AM--` | world | 11 nodes |
| `eff10116010` | Mogurafeinto — Earth Clod | orange, red, yellow | `AM--` | world | `soil_bump` (earth-clod), `soil_bump1` (earth-clod), `soil_bump2` (earth-clod), `soil_bump3` (earth-clod), `soil_bump4` (earth-clod) |
| `eff10118001` | Monki-Turn — Primary VFX | yellow, red, orange | `AM--` | world | 14 nodes |
| `eff10119001` | Heaven's Time — Ground Impact & Dark Energy | yellow, red, green | `AMT-` | world | `_70_ground_20` (ground-impact), `_81_dark_18` (dark-energy), `_82_dark_18` (dark-energy), `_90_ring_16` (shockwave-ring), `_90_ring_17` (shockwave-ring) |
| `eff10125001` | Toumeifeinto — Primary VFX | green, lime, yellow | `AMT-` | world | 25 nodes |
| `eff10138010` | Mogurashafuru — Earth Clod | green, orange, red | `A---` | world | `soil_bump` (earth-clod), `soil_bump1` (earth-clod), `soil_bump19` (earth-clod), `soil_bump22` (earth-clod), `soil_bump23` (earth-clod) |
| `eff10145001` | Flame Be-ru — Energy Disc & Flame | red, orange, yellow | `AMT-` | world | `b_disc` (energy-disc), `c_bodyframe8` (flame), `ia_cylinder1` (energy-pillar), `ib_cylinder1` (energy-pillar), `ic_cylinder1` (energy-pillar) |
| `eff10146001` | Wo-ta-be-ru — Energy Disc & Energy Pillar | cyan, orange, red | `AMT-` | world | `b_disc` (energy-disc), `ia_cylinder1` (energy-pillar), `ib_cylinder1` (energy-pillar), `ic_cylinder1` (energy-pillar), `ja_cylinder2` (energy-pillar) |
| `eff10150001` | Shiza-su Bomb — Smoke Puff & Explosion | red, orange, yellow | `AMT-` | world | `a2_smokeshu1` (smoke-puff), `h1_bom_rotpos` (explosion), `h1_bomb00` (explosion), `h1_bomb01` (explosion), `h1_bomb02` (explosion) |
| `eff10156001` | Super Erashiko — Primary VFX | yellow, cyan, orange | `AMT-` | world | 21 nodes |
| `eff10159001` | Air Raido — Kick Burst & Smoke Puff | yellow, red, orange | `AMT-` | world | `_00_kick_16` (kick-burst), `_34_smo_26` (smoke-puff), `_35_smo_28` (smoke-puff), `_36_smo_27` (smoke-puff), `_37_smo_29` (smoke-puff) |
| `eff10200001` | The Wall — Smoke Cloud & Solar Orb | cyan, green, red | `AMT-` | world | `kemuri_1` (smoke-cloud), `kemuri_2` (smoke-cloud), `kemuri_3` (smoke-cloud), `kemuri_4` (smoke-cloud), `kemuri_5` (smoke-cloud) |
| `eff10200010` | The Wall — Earth Wall | orange, yellow, red | `AM--` | world | `wall` (earth-wall) |
| `eff10203001` | Earth Kueiku — Rock Debris & Shockwave | yellow, orange, red | `AMT-` | world | `_g_isi1` (rock-debris), `_g_isi2` (rock-debris), `_g_isi3` (rock-debris), `a_shock3` (shockwave), `b_shock1` (shockwave) |
| `eff10203010` | Earth Kueiku — Speed Line & Dragon | blue, cyan, green | `A-T-` | world | `line_center` (speed-line), `line1` (speed-line), `line2` (speed-line), `ryuhai` (dragon) |
| `eff10209001` | Shikofumi — Vortex & Ground Impact | yellow, orange, red | `AMT-` | world | `torus1_30` (vortex), `torus2_31` (vortex), `torus3_29` (vortex), `_70_ground_17` (ground-impact), `_80_shock_16` (shockwave) |
| `eff10218001` | SabakinoIron Hammer — Shadow Aura & Shockwave | yellow, red, magenta | `AMT-` | world | `a_Foot_Shadow` (shadow-aura), `shock1` (shockwave), `shock2` (shockwave), `shock3_pos` (shockwave), `shock3` (shockwave) |
| `eff10218002` | SabakinoIron Hammer — Shockwave & Energy Aura | red, yellow, magenta | `AMT-` | world | `shock3_pos1` (shockwave), `shock5` (shockwave), `shock7` (shockwave), `shock8` (shockwave), `shock9` (shockwave) |
| `eff10219001` | Mega Kueiku — Ground Crack & Smoke Puff | yellow, red, orange | `AMT-` | world | `_10_hibi_19` (ground-crack), `_10_hibi_20` (ground-crack), `_11_hibi_18` (ground-crack), `_11_hibi_19` (ground-crack), `_15_hibi_22` (ground-crack) |
| `eff10223001` | Ice Ground — Ice Crystal & Wind Gust | cyan, blue | `AMT-` | world | `a_ice_kiseki` (ice-crystal), `b_ice_kiseki` (ice-crystal), `c_ice_kiseki` (ice-crystal), `d1_ice_kesshou` (ice-crystal), `d1_ice_kesshou1` (ice-crystal) |
| `eff10223002` | Ice Ground — Ice Crystal & Blade | cyan, blue | `AMT-` | world | `_a_ice_floer1` (ice-crystal), `a_ice_floer` (ice-crystal), `_ice_block_man` (ice-crystal), `b_ice_block` (ice-crystal), `b_ice_block_1` (ice-crystal) |
| `eff10223010` | Ice Ground — Dragon | blue, red, green | `AMT-` | world | `b_ryuhai` (dragon) |
| `eff10226001` | Hebi-beibi- — Ground Crack & Shockwave | blue, yellow, orange | `AMT-` | world | `b_hb_hibi_circle` (ground-crack), `b_shock` (shockwave), `disc` (energy-disc), `disc1` (energy-disc), `disc2` (energy-disc) |
| `eff10231001` | JaiantoSpin — Smoke Puff & Stone | yellow, red, magenta | `AMT-` | world | `_20_smo_test1` (smoke-puff), `_77_stone_31` (stone), `_78_stone_1` (stone), `_78_stone_2` (stone), `_78_stone_3` (stone) |
| `eff10233001` | Borukeinokato — Core Glow & Ground Impact | red, orange, yellow | `AMT-` | world | `_10_sin_21` (core-glow), `_20_sin_22` (core-glow), `_00_ground_24` (ground-impact), `_10_aura_16` (energy-aura), `_10_aura_17` (energy-aura) |
| `eff10233002` | Borukeinokato — Core Glow & Boulder | yellow, red, orange | `AMT-` | world | `_39_gro_sin_b_17` (core-glow), `_61_rock_b_26` (boulder), `_62_rock_b_27` (boulder), `_63_rock_b_28` (boulder), `_64_rock_b_29` (boulder) |
| `eff10234001` | Rock Wall Damu — Barrier Block & Smoke Puff | red, orange, yellow | `AMT-` | world | `_05_1_gripblock` (barrier-block), `_20_1_smoke1` (smoke-puff) |
| `eff10234002` | Rock Wall Damu — Smoke Puff & Electric Spark | orange, yellow, green | `AMT-` | world | `_20_1_smoke2` (smoke-puff), `_30_1_smoke2` (smoke-puff), `_40_3_smoke3` (smoke-puff), `_52_spark1_0` (electric-spark), `_52_spark2_0` (electric-spark) |
| `eff10234003` | Rock Wall Damu — Stone & Smoke Puff | orange, red, yellow | `AMT-` | world | `_33_1_stone2` (stone), `z20_1_smoke2` (smoke-puff) |
| `eff10234010` | Rock Wall Damu — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand) |
| `eff10234011` | Rock Wall Damu — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `z_hand1` (giant-hand) |
| `eff10235001` | Super Shikofumi — Shadow Aura & Shockwave | yellow, red, magenta | `AMT-` | world | `a_Foot_Shadow` (shadow-aura), `c_30_shock` (shockwave), `c_30_suna_set` (solar-orb), `c_31_torus` (vortex), `c_32_torus` (vortex) |
| `eff10239010` | No-esukeipu — Boulder | orange, yellow, red | `AM--` | world | `n_e_rock_03` (boulder), `n_e_rock_04` (boulder), `n_e_rock_06` (boulder), `n_e_rock_08` (boulder), `n_e_rock_10` (boulder) |
| `eff10243001` | PurofairuZone — Ground Impact & Explosion | green, red, yellow | `AMT-` | world | `_00_ground_25tes` (ground-impact), `_30_ground_29` (ground-impact), `_70_bom_204` (explosion), `expls_21` (explosion), `expls_22` (explosion) |
| `eff10244001` | Mega Wall — Impact Burst & Ground Crack | yellow, orange, red | `AM--` | world | `_10_imp_16` (impact-burst), `_10_imp_17` (impact-burst), `_27_hibi_28` (ground-crack), `_28_hibi_29` (ground-crack), `_29_hibi_30` (ground-crack) |
| `eff10244002` | Mega Wall — Earth Wall | cyan, green | `AMT-` | world | 7 nodes |
| `eff10245010` | Ro-doro-ratakuru — Secondary VFX (#10) | orange, yellow, red | `AM--` | world | 5 nodes |
| `eff10256001` | Grand Kueiku — Boulder | red, orange, yellow | `AMT-` | world | `gq_rock28` (boulder), `gq_rock29` (boulder), `gq_rock30` (boulder), `gq_rock31` (boulder), `gq_rock32` (boulder) |
| `eff10259001` | GureibuStone — Shockwave & Smoke Puff | yellow, red, green | `AMTP` | world | `G_shock_01a` (shockwave), `G_shock_01b` (shockwave), `G_shock_01c` (shockwave), `G_shock_02a` (shockwave), `G_shock_02a1` (shockwave) |
| `eff10259002` | GureibuStone — Ground Crack & Boulder | red, yellow, orange | `AMT-` | world | `G_hibi_b` (ground-crack), `G_hibi_c` (ground-crack), `G_hibi_d` (ground-crack), `G_hibi_e` (ground-crack), `G_hibi_e1` (ground-crack) |
| `eff10260001` | Ground Fire (Jibashiri Kaen) — Flame & Energy Aura | yellow, orange, red | `AMT-` | world | `a1_bfire2` (flame), `a2_aura2` (energy-aura), `a3_frame` (flame), `a3_frame_c7` (flame), `a3_kickaura1_nul` (energy-aura) |
| `eff10261001` | Heavy/Iron Wall — Smoke Puff & Sand Cloud | red, yellow, orange | `AMT-` | world | `_03_smo_18` (smoke-puff), `_04_smo_19` (smoke-puff), `_05_smo_20` (smoke-puff), `_10_smo2223` (smoke-puff), `_10_smock_22` (smoke-puff) |
| `eff10261010` | Heavy/Iron Wall — Earth Wall & Sand Cloud | blue | `AM--` | world | `wall` (earth-wall), `p_sand` (sand-cloud) |
| `eff10262001` | Pawa-cha-ji — Ground Impact & Smoke Puff | yellow, red, magenta | `AMT-` | world | `b_ground_01` (ground-impact), `_81_smo_30` (smoke-puff), `f_aura` (energy-aura), `g_aura` (energy-aura), `h_aura` (energy-aura) |
| `eff10267001` | Stone Purizun — Smoke Puff | yellow, orange, red | `AM--` | world | `_20_smo_16` (smoke-puff), `_20_smo_18` (smoke-puff), `_20_smo_20` (smoke-puff), `_20_smo_21` (smoke-puff), `z10_smo_16` (smoke-puff) |
| `eff10267010` | Stone Purizun — Secondary VFX (#10) | dark-gray, gray | `A---` | world | 21 nodes |
| `eff10268001` | The Mountain — Ground Crack & Stone | red, orange, green | `AMT-` | world | `_03_hibi_30` (ground-crack), `_04_hibi_29` (ground-crack), `_05_stone_30` (stone), `_05_stone_31` (stone), `_05_stone_32` (stone) |
| `eff10268010` | The Mountain — Secondary VFX (#10) | red, orange, magenta | `AM--` | world | 6 nodes |
| `eff10271001` | Go-tou Heru — Motion Trail & Smoke Puff | orange, red, blue | `AMT-` | world | `_05_kiseki_17` (motion-trail), `_06_kiseki_16` (motion-trail), `_20_smo_19` (smoke-puff), `_20_smo_20` (smoke-puff), `_20_smo_21` (smoke-puff) |
| `eff10306010` | Go-ruzurashi — Secondary VFX (#10) | red, magenta | `A---` | world | 3 nodes |
| `eff10309001` | Tornado Catch — Smoke Cloud & Sand Cloud | yellow, cyan, magenta | `AMT-` | world | `_11_kemuri_26` (smoke-cloud), `_13_kemuri_24` (smoke-cloud), `_14_kemuri_23` (smoke-cloud), `_20_sand_31` (sand-cloud), `_21_sand_30` (sand-cloud) |
| `eff10312001` | Makiwarichopu — Speed Line & Kick Burst | yellow, cyan, green | `AMT-` | world | `_00_line_16` (speed-line), `_00_line_17` (speed-line), `_10_kick_18` (kick-burst), `_11_kick_19` (kick-burst), `_15_hit_28` (impact-flash) |
| `eff10314010` | Rocket Kobushi — Giant Hand | yellow, orange, magenta | `AM--` | world | `Hand_SRT_null` (giant-hand), `hand_null` (giant-hand), `ak_hand_32` (giant-hand), `rk_hand_20` (giant-hand), `rk_hand_31` (giant-hand) |
| `eff10316001` | Giga NtoWall — Primary VFX | yellow, red, magenta | `AMT-` | world | 18 nodes |
| `eff10319010` | TsunamiWall — Wave Ripple | cyan, blue, green | `AMT-` | world | `tsunami1_under20` (wave-ripple), `tsunami2_1718` (wave-ripple), `tsunami_obj0_18` (wave-ripple), `tsunami_obj1_19` (wave-ripple), `tsunami3_over22` (wave-ripple) |
| `eff10322001` | Infinite NoWall — Smoke Puff & Impact Flash | cyan, green, yellow | `AMT-` | world | `smoke_01` (smoke-puff), `smoke_02` (smoke-puff), `smoke_03` (smoke-puff), `x_hit_01` (impact-flash) |
| `eff10322010` | Infinite NoWall — Earth Wall | green, lime | `AM--` | world | `wall1` (earth-wall), `wall2` (earth-wall), `wall3` (earth-wall), `wall4` (earth-wall), `wall5` (earth-wall) |
| `eff10327010` | Chabudaigaeshi — Boulder | orange, red, yellow | `AMT-` | world | `a_rock_hontai1` (boulder), `a_rock_hontai2` (boulder), `a_rock_hontai3` (boulder), `a_rock_hontai4` (boulder), `a_rock_hontai5` (boulder) |
| `eff10335001` | Double Rocket — Impact Burst & Energy Aura | yellow, orange, red | `AMT-` | world | `_15_imp_17` (impact-burst), `_15_imp_18` (impact-burst), `_20_aura_25` (energy-aura), `_21_aura_24` (energy-aura), `_23_aura_26` (energy-aura) |
| `eff10335002` | Double Rocket — Energy Aura & Giant Hand | cyan, yellow, orange | `AMT-` | world | `_08_aura_31` (energy-aura), `_09_aura_16` (energy-aura), `_10_hand_16a` (giant-hand), `_10_hand_16b` (giant-hand), `_10_imp_17` (impact-burst) |
| `eff10342010` | Wall of Spacetime — Core Glow | orange, red, magenta | `AM--` | world | `h_clock_tyousin` (core-glow), `i_clock_byousin` (core-glow), `j_clock_tansin` (core-glow) |
| `eff10367010` | Ka-dopurotekuto — Secondary VFX (#10) | red, blue, orange | `AM--` | world | 9 nodes |
| `eff10408001` | Guradiusua-chi — Primary VFX | magenta, red, yellow | `AMT-` | world | 22 nodes |
| `eff10408002` | Guradiusua-chi — Secondary VFX (#02) | magenta, red, blue | `AMT-` | world | 28 nodes |
| `eff10410010` | Guranfenriru — Boulder | blue, orange, red | `AMT-` | world | `c_rock_01` (boulder), `c_rock_02n` (boulder), `c_rock_03n` (boulder), `e_u_rock` (boulder) |
| `eff10430001` | Astro Gate — Spark & Star Particle | blue, purple, orange | `AMT-` | world | `_00_space_17` (spark), `_02_star_b18` (star-particle), `_10_hit_31` (impact-flash), `_90_isi_a16` (rock-debris), `_94_isi_a16` (rock-debris) |
| `eff10432001` | EferuDrive — Primary VFX | red, cyan, yellow | `AMT-` | world | 22 nodes |
| `eff10433010` | SuRing Shot — Secondary VFX (#10) | gray, white | `AM--` | world | 4 nodes |
| `eff10436011` | ＲCShoot — Ground Impact | red, orange, yellow | `A---` | world | `ground` (ground-impact) |

## Cosmic, Meteors, Stars & Galaxies (51)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10010001` | Meteor Ataku — Core Glow & Halo Dome | yellow, red, orange | `AMT-` | world | `_50_sin_20` (core-glow), `_70_sin_21` (core-glow), `_87_kasa_f21` (halo-dome), `_88_kasa_b16` (halo-dome), `_90_star_dum2` (star-particle) |
| `eff10010010` | Meteor Ataku — Dragon | blue, cyan, green | `AMT-` | world | `ryuhai` (dragon) |
| `eff10013001` | SuiseiShoot — Impact Flash & Star Particle | cyan, yellow, green | `AMT-` | world | `hit1` (impact-flash), `hit2` (impact-flash), `z_star1_1` (star-particle), `z_star1_2` (star-particle), `z_star1_3` (star-particle) |
| `eff10027010` | RifurekutobaStar — Boulder | orange, yellow, red | `A---` | world | `rock_1` (boulder), `rock_10` (boulder), `rock_13` (boulder), `rock_14` (boulder), `rock_15` (boulder) |
| `eff10038001` | The Galaxy — Giant Hand & Core Glow | green, yellow, cyan | `AMT-` | world | `_05_hand1620` (giant-hand), `_30_sin_16` (core-glow), `_35_sin_17` (core-glow), `_10_aura_b25` (energy-aura), `_11_aura_f24` (energy-aura) |
| `eff10038002` | The Galaxy — Impact Flash & Energy Aura | red, yellow, orange | `AMT-` | world | `_01_hit_f22` (impact-flash), `_10_aura_b25` (energy-aura), `_11_aura_f24` (energy-aura), `_20_aura_b27` (energy-aura), `_21_aura_f26` (energy-aura) |
| `eff10038010` | The Galaxy — Giant Hand | green, cyan | `A---` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand) |
| `eff10038011` | The Galaxy — Spark & Star Particle | cyan, blue | `AM--` | world | `_02_space` (spark), `ctr_space` (spark), `_00_space` (spark), `e08_star` (star-particle), `_00_space_31` (spark) |
| `eff10041001` | KorodoraShoot — Lightning & Impact Flash | yellow, orange, magenta | `AMT-` | world | `_00_kami_25` (lightning), `_00_kami_26` (lightning), `_00_kami_27` (lightning), `_00_kami_28` (lightning), `_10_kami_25` (lightning) |
| `eff10050001` | Meteor Blade — Spark & Star Particle | blue, yellow, magenta | `AMT-` | world | `a_16_space_01` (spark), `b_star_a01` (star-particle) |
| `eff10050002` | Meteor Blade — Impact Flash | magenta, yellow, blue | `AMT-` | world | `z_47_white_01` (impact-flash) |
| `eff10050010` | Meteor Blade — Dragon | red, magenta | `A-T-` | world | `ryuhai` (dragon) |
| `eff10061002` | Wolf Legend — Crescent Moon & Energy Aura | yellow, red, magenta | `AMT-` | world | `b_moon` (crescent-moon), `c_aura` (energy-aura), `f_impact1` (impact-burst) |
| `eff10066001` | Gunguniru — Spark & Star Particle | blue, purple, magenta | `AMT-` | world | `b1_space` (spark), `c1_star` (star-particle), `c2_star` (star-particle), `c3_star` (star-particle), `c4_star` (star-particle) |
| `eff10076010` | Eagle BaStar — Eagle | red, yellow, magenta | `A---` | world | 11 nodes |
| `eff10076011` | Eagle BaStar — Dragon | blue, red, green | `AMT-` | world | `a_eagle_ryuhai` (dragon) |
| `eff10078001` | Universe Blast — Primary VFX | blue, green, purple | `AMT-` | world | 30 nodes |
| `eff10083001` | Atomic Flare — Solar Orb & Flame | yellow, red, orange | `AMT-` | world | `c_17_sun1` (solar-orb), `c_19_sun4` (solar-orb), `c_20_sun3` (solar-orb), `c_26_sun5` (solar-orb), `c_28_sun1` (solar-orb) |
| `eff10085001` | Supernova — Primary VFX | red, yellow, blue | `AMT-` | world | 19 nodes |
| `eff10085002` | Supernova — Secondary VFX (#02) | blue, red, purple | `AMT-` | world | 31 nodes |
| `eff10085010` | Supernova — Dragon | blue | `A-T-` | world | `nova_ryuhai` (dragon) |
| `eff10086010` | Space Penguin — Spark | cyan, green | `AM--` | world | `test_space11` (spark), `test_space12` (spark), `test_space13` (spark), `test_space14` (spark), `test_space15` (spark) |
| `eff10092010` | Neo Galaxy — Dragon | red, orange, yellow | `A-T-` | world | `a_ryuhai` (dragon) |
| `eff10102010` | Tatsumakisenpuu — Smoke Cloud & Solar Orb | red, orange, yellow | `AM--` | world | `kemuri` (smoke-cloud), `kemuri_center` (smoke-cloud), `kemuri_1` (smoke-cloud), `kemuri_2` (smoke-cloud), `kemuri_3` (smoke-cloud) |
| `eff10121001` | Dash Storm — Star Particle & Wind Gust | yellow, red, magenta | `AMT-` | world | `Star1` (star-particle), `Wind_set` (wind-gust), `softwind` (wind-gust), `wind_01` (wind-gust), `wind_02` (wind-gust) |
| `eff10128001` | O-roradoriburu — Energy Pillar & Impact Flash | blue, cyan | `AMT-` | world | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `e_white_out` (impact-flash) |
| `eff10141001` | Meteor Shawa- — Star Particle & Explosion | red, yellow, orange | `AMT-` | world | `_01_star_16test1` (star-particle), `_05_bom_21` (explosion), `_06_bom_22` (explosion), `_07_bom_23` (explosion), `_12_bom_19` (explosion) |
| `eff10141002` | Meteor Shawa- — Meteor & Energy Aura | red, yellow, orange | `AMT-` | world | `_2_meteor_5` (meteor), `_08_e_aura_25` (energy-aura), `_18_e_aura_29` (energy-aura), `_28_i_aura_30` (energy-aura), `_38_g_sin_31` (core-glow) |
| `eff10141010` | Meteor Shawa- — Dragon & Meteor | blue, red, orange | `AMT-` | world | `a_ryuhai_all` (dragon) |
| `eff10142001` | SazanCross Kato — Spark & Star Particle | blue, red, magenta | `AMT-` | world | `a_space_01` (spark), `b_star_02` (star-particle), `b_star_04` (star-particle), `b_star_05` (star-particle), `b_star_07` (star-particle) |
| `eff10151001` | Ji Ikarosu — Smoke Puff & Impact Flash | orange, yellow, red | `AMT-` | world | `_10_kem_28` (smoke-puff), `_10_kem_29` (smoke-puff), `_15_kem_30` (smoke-puff), `_15_kem_31` (smoke-puff), `hit` (impact-flash) |
| `eff10200001` | The Wall — Smoke Cloud & Solar Orb | cyan, green, red | `AMT-` | world | `kemuri_1` (smoke-cloud), `kemuri_2` (smoke-cloud), `kemuri_3` (smoke-cloud), `kemuri_4` (smoke-cloud), `kemuri_5` (smoke-cloud) |
| `eff10222001` | Shu-tinguStar — Energy Pillar & Dragon | yellow, orange, red | `AMT-` | world | `a_cylinder` (energy-pillar), `f_ryusei_aura2_3` (dragon), `b_ryusei_tail` (dragon), `d_ryusei_aura1` (dragon), `e_ryusei_aura2_1` (dragon) |
| `eff10241001` | Asuteroidoberuto — Light Glow & Star Particle | blue, red, purple | `AMT-` | world | `c_16_hikari1` (light-glow), `c_17_star_null` (star-particle), `c_17_star1` (star-particle), `c_17_star2` (star-particle), `c_18_p_light` (light-glow) |
| `eff10257001` | Deza-toStorm — Kick Burst & Ground Impact | red, yellow, magenta | `AMT-` | world | `_00_kick_16` (kick-burst), `_10_ground_17` (ground-impact), `_15_a_smoke_29` (smoke-puff), `_20_a_smoke_18` (smoke-puff), `_21_b_smoke_19` (smoke-puff) |
| `eff10306001` | Go-ruzurashi — Sonic Wave & Impact Flash | cyan, yellow, red | `AMT-` | world | `_03_sonic_31` (sonic-wave), `_05_sonic_30` (sonic-wave), `_10_hit_16` (impact-flash), `_10_hit_17` (impact-flash), `_11_hit_19` (impact-flash) |
| `eff10339001` | Black Hole — Primary VFX | yellow, blue, cyan | `AMT-` | world | 31 nodes |
| `eff10339010` | Black Hole — Dragon | blue | `A-T-` | world | `nova_ryuhai` (dragon) |
| `eff10341001` | Wormhole — Star Particle & Light Glow | green, orange, red | `AMT-` | world | `_05_star_null` (star-particle), `_10_star_16` (star-particle), `_20_star_17` (star-particle), `_30_light_20` (light-glow), `_30_light_21` (light-glow) |
| `eff10342001` | Wall of Spacetime — Spark & Smoke Puff | blue, cyan, yellow | `AMT-` | world | `c_16_space` (spark), `c_16_space_cylin` (spark), `c_17_smoke` (smoke-puff), `c_18_star_4` (star-particle), `c_18_star_5` (star-particle) |
| `eff10342010` | Wall of Spacetime — Core Glow | orange, red, magenta | `AM--` | world | `h_clock_tyousin` (core-glow), `i_clock_byousin` (core-glow), `j_clock_tansin` (core-glow) |
| `eff10343001` | Procyon Net — Star Particle & Lion | blue | `AMT-` | world | `b_star_root` (star-particle), `star_01` (star-particle), `star_03` (star-particle), `star_04` (star-particle), `star_05` (star-particle) |
| `eff10402001` | HeruFire — Impact Burst & Solar Orb | red, yellow, orange | `AMT-` | world | `_00_impact_21s1` (impact-burst), `q_28_sun0_2` (solar-orb), `s_29_sun2_3` (solar-orb), `a_28_sun0_1` (solar-orb), `c_29_sun1_1` (solar-orb) |
| `eff10410001` | Guranfenriru — Star Particle | blue | `AMT-` | world | `b_star_01` (star-particle), `b_star_02` (star-particle), `c_n_star_set` (star-particle), `c_n_star2` (star-particle) |
| `eff10415001` | Big Bang — Primary VFX | cyan, magenta, yellow | `AMT-` | world | 26 nodes |
| `eff10415002` | Big Bang — Secondary VFX (#02) | yellow, orange, red | `AMT-` | world | 18 nodes |
| `eff10423001` | Mirage Shoot — Impact Flash & Solar Orb | yellow, orange, red | `AMT-` | world | `c_17_hit3` (impact-flash), `c_18_sun_m5` (solar-orb), `c_39_suna5` (solar-orb) |
| `eff10434010` | Ka-dobaStar — Secondary VFX (#10) | red, blue, orange | `A---` | world | 7 nodes |
| `eff10447001` | Celestial Smash (Tenkuu Otoshi) — Spark | blue, magenta, yellow | `AMT-` | world | `a_16_space_1` (spark) |
| `eff10447002` | Celestial Smash (Tenkuu Otoshi) — Secondary VFX (#02) | blue, red, purple | `AMT-` | world | 17 nodes |
| `eff10999001` | 技tesuto1 — Spark & Star Particle | blue, cyan, green | `AM--` | world | `a_16_space_01` (spark), `b_star_a01` (star-particle) |

## Light, Holy, Dark & Shadow (86)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff00000600` | Hissatsu Activation Cut-In Shine | blue, cyan | `AM--` | world | 6 nodes |
| `eff10001001` | Twin Boost — Impact Flash & Kick Burst | yellow, orange, red | `AMTP` | world | `kick_eff_hit2` (impact-flash), `kick_h_2_1_18` (kick-burst), `kick_h_2_2_19` (kick-burst), `z_hit1_f21` (impact-flash), `z_hit_light_22` (light-glow) |
| `eff10008001` | Phantom Shoot — Impact Flash | blue, magenta, purple | `AMT-` | world | `_0080_hit_20` (impact-flash), `_0081_hit_19` (impact-flash), `_0090_hit_sin_18` (impact-flash), `_0091_hit_sin_17` (impact-flash), `_0092_hit_sin_16` (impact-flash) |
| `eff10013001` | SuiseiShoot — Impact Flash & Star Particle | cyan, yellow, green | `AMT-` | world | `hit1` (impact-flash), `hit2` (impact-flash), `z_star1_1` (star-particle), `z_star1_2` (star-particle), `z_star1_3` (star-particle) |
| `eff10017001` | PatoriotoShoot — Flame & Light Glow | red, orange, yellow | `AMT-` | world | `_85_fira_20` (flame), `_85_fira_21` (flame), `_95_light_18` (light-glow), `_99_light_17` (light-glow), `_10_smo_20` (smoke-puff) |
| `eff10019001` | Freeze Shot — Smoke Puff & Wave | cyan, green, yellow | `AMT-` | world | `c_20_smoke1` (smoke-puff), `c_20_smoke2` (smoke-puff), `c_20_smoke3` (smoke-puff), `c_20_wave1` (wave), `c_21_smoke1` (smoke-puff) |
| `eff10033001` | God Knows — Core Glow & Energy Aura | magenta, cyan | `AMT-` | world | `_30_sin_17` (core-glow), `_30_sin_18` (core-glow), `_31_aura_19` (energy-aura), `_90_hitray_24` (light-ray), `_94_ray_18` (light-ray) |
| `eff10033010` | God Knows — Wing | green | `A---` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing) |
| `eff10060010` | Dual Strike — Secondary VFX (#10) | gray, white | `AM--` | world | 13 nodes |
| `eff10063001` | Ro-zuSplash — Energy Cone & Sonic Wave | red, magenta, green | `AMT-` | world | `a_cone` (energy-cone), `e__smash_sonic4` (sonic-wave), `e_smash_sonic1` (sonic-wave), `e_smash_sonic2` (sonic-wave), `e_smash_sonic5` (sonic-wave) |
| `eff10080001` | Mega NeCrash — Sparkle & Impact Burst | yellow, orange, red | `AMT-` | world | `_10_kira_16` (sparkle), `_20_impact_17` (impact-burst), `_20_impact_18` (impact-burst), `_20_impact_19` (impact-burst), `_60_aura_22` (energy-aura) |
| `eff10084002` | SekyuritiShot — Energy Disc & Impact Flash | yellow, red, magenta | `AMT-` | world | `c_16_discA_1` (energy-disc), `c_16_discA_6` (energy-disc), `c_16_discA_7` (energy-disc), `c_16_discA_8` (energy-disc), `c_16_discB_1` (energy-disc) |
| `eff10087012` | Waiba-nCrash — Secondary VFX (#12) | blue, cyan, green | `AMT-` | world | 2 nodes |
| `eff10090010` | Dark Phoenix — Wing & Creature Tail | blue, purple, magenta | `AM--` | world | `wing_l1` (wing), `wing_l2` (wing), `wing_r1` (wing), `wing_r2` (wing), `tail1` (creature-tail) |
| `eff10090011` | Dark Phoenix — Speed Line | red, magenta | `AMT-` | world | `a_w00_sen_01` (speed-line), `a_w00_sen_02` (speed-line) |
| `eff10094001` | God Break — Shockwave Ring & Electric Spark | magenta, green | `AMT-` | world | `a03_ring7` (shockwave-ring), `a05_ring3` (shockwave-ring), `a05_ring6` (shockwave-ring), `b00_ring1` (shockwave-ring), `a01_spark10` (electric-spark) |
| `eff10094002` | God Break — Feather/Wing | magenta, yellow, red | `AMT-` | world | `_99_hane_1925` (feather/wing), `hane19` (feather/wing), `hane20` (feather/wing), `hane21` (feather/wing), `hane22` (feather/wing) |
| `eff10094010` | God Break — Wing | yellow, red, magenta | `AM--` | world | `a_wing_r1` (wing), `a_wing_r2` (wing), `b_wing_l1` (wing), `b_wing_l2` (wing), `wing_1` (wing) |
| `eff10094011` | God Break — Dragon | green, cyan, lime | `A-T-` | world | 2 nodes |
| `eff10096011` | TsuutenkakuShoot — Light Glow | red, blue, yellow | `AMT-` | world | `m_20_light1` (light-glow), `m_20_light2` (light-glow) |
| `eff10100000` | Bunshinfeinto — VFX | white | `AM--` | world | 9 nodes |
| `eff10109010` | Noroi — Secondary VFX (#10) | white | `AM--` | world | 28 nodes |
| `eff10109011` | Noroi — Secondary VFX (#11) | white | `AM--` | world | 9 nodes |
| `eff10109012` | Noroi — Secondary VFX (#12) | white | `AM--` | world | 27 nodes |
| `eff10112001` | Super Sukyan — Light Glow | cyan, yellow, orange | `AMT-` | world | `c_30_hikari1` (light-glow) |
| `eff10115001` | Zanzou — Primary VFX | dark-gray, gray | `AMT-` | world | 4 nodes |
| `eff10119001` | Heaven's Time — Ground Impact & Dark Energy | yellow, red, green | `AMT-` | world | `_70_ground_20` (ground-impact), `_81_dark_18` (dark-energy), `_82_dark_18` (dark-energy), `_90_ring_16` (shockwave-ring), `_90_ring_17` (shockwave-ring) |
| `eff10123010` | Majiku — Secondary VFX (#10) | red | `A---` | world | 7 nodes |
| `eff10124001` | Maboroshidoriburu — Light Glow & Mist Aura | cyan, blue | `AMT-` | world | `_05_light_23` (light-glow), `_30_moya_25` (mist-aura), `_30_moya_26` (mist-aura), `_30_moya_27` (mist-aura), `_30_moya_28` (mist-aura) |
| `eff10130010` | Dual Pasu — Secondary VFX (#10) | gray, white | `AM--` | world | 17 nodes |
| `eff10135001` | Triple Dash — Energy Disc & Energy Aura | cyan, green, blue | `AMT-` | world | `_20_disc_27` (energy-disc), `_46_aura12` (energy-aura), `_56_aura14` (energy-aura), `_57_aura14` (energy-aura), `_60_aura13` (energy-aura) |
| `eff10136001` | Lightning Accel — Speed Line & Energy Aura | cyan, blue | `AMT-` | world | `_10_sen_22` (speed-line), `_10_sen_23` (speed-line), `_15_sen_24` (speed-line), `_20_aura` (energy-aura), `_30_aura_17a` (energy-aura) |
| `eff10136010` | Lightning Accel — Dragon | blue, cyan | `A-T-` | world | `ryuhai` (dragon) |
| `eff10139001` | Tatsumakidokugiri — Wind Gust & Light Glow | blue, purple, cyan | `AMT-` | world | `c_20_wind` (wind-gust), `c_21_wind` (wind-gust), `c_22_light` (light-glow), `c_23_light3` (light-glow), `c_23_wind` (wind-gust) |
| `eff10143001` | Ribonshawa- — Impact Flash & Sparkle | magenta, red, yellow | `AMT-` | world | `c_Gsmash_hit` (impact-flash), `c_Gsmash_hit1` (impact-flash), `n_a_kirakira` (sparkle), `y_Gsmash_sonic6` (sonic-wave), `y_Gsmash_sonic7` (sonic-wave) |
| `eff10151002` | Ji Ikarosu — Winged Spirit & Flash Burst | cyan, blue | `AMT-` | world | `icarus_A_l` (winged-spirit), `icarus_A_r` (winged-spirit), `c_flash3` (flash-burst), `y_sun_position` (solar-orb), `c_flash2` (flash-burst) |
| `eff10154001` | Biguka-do — Light Glow & Kick Burst | yellow, cyan, orange | `AMT-` | world | `_00_light_16` (light-glow), `_14_kick_b_21` (kick-burst), `_15_kick_f_20` (kick-burst), `_52_smoke_18` (smoke-puff), `_53_smoke_22` (smoke-puff) |
| `eff10155010` | Matador Feint — Secondary VFX (#10) | red | `A---` | world | 8 nodes |
| `eff10157010` | Eko-Ball — Secondary VFX (#10) | gray, white | `AM--` | world | 5 nodes |
| `eff10164001` | EnzeruBall — Light Glow & Shockwave Ring | yellow, magenta, orange | `AMT-` | world | `a_light3` (light-glow), `b_light4` (light-glow), `c_ring` (shockwave-ring), `c_circle` (magic-circle), `c_ring1` (shockwave-ring) |
| `eff10201010` | Kira-suraido — Secondary VFX (#10) | blue, orange, red | `A---` | world | 3 nodes |
| `eff10205001` | Kumonoito — Light Glow | green | `AM--` | world | `c_20_light1` (light-glow), `c_20_light2` (light-glow), `c_20_light3` (light-glow), `c_20_light4` (light-glow), `c_20_light5` (light-glow) |
| `eff10207010` | FeikuBall — Secondary VFX (#10) | green | `A---` | world | 3 nodes |
| `eff10213001` | Super Sukyan — Light Glow | cyan, orange, yellow | `AMT-` | world | `c_30_hikari` (light-glow) |
| `eff10218001` | SabakinoIron Hammer — Shadow Aura & Shockwave | yellow, red, magenta | `AMT-` | world | `a_Foot_Shadow` (shadow-aura), `shock1` (shockwave), `shock2` (shockwave), `shock3_pos` (shockwave), `shock3` (shockwave) |
| `eff10228001` | FotonFlash — Wind Gust & Light Glow | yellow, magenta, blue | `AMT-` | world | `_05_wind` (wind-gust), `_20_wind_22` (wind-gust), `_20_wind_23` (wind-gust), `_20_wind_24` (wind-gust), `_20_wind_25` (wind-gust) |
| `eff10237001` | Sigma Zone — Primary VFX | blue, yellow, orange | `AMT-` | world | 27 nodes |
| `eff10241001` | Asuteroidoberuto — Light Glow & Star Particle | blue, red, purple | `AMT-` | world | `c_16_hikari1` (light-glow), `c_17_star_null` (star-particle), `c_17_star1` (star-particle), `c_17_star2` (star-particle), `c_18_p_light` (light-glow) |
| `eff10250001` | Madoekusupuresu — Energy Sphere & Light Glow | blue, yellow, magenta | `AM--` | world | `a_black_sphere` (energy-sphere), `c_20_light7` (light-glow), `c_20_light8` (light-glow), `c_20_light9` (light-glow), `c_40_light_set` (light-glow) |
| `eff10254001` | Snow Angel — Ground Impact & Ice Crystal | cyan, blue | `AMT-` | world | `a_ground` (ground-impact), `d_ice1` (ice-crystal), `e_ice2` (ice-crystal), `e_ice3` (ice-crystal), `e_smoke2` (smoke-puff) |
| `eff10254010` | Snow Angel — Snowflakes | blue, cyan, green | `A-T-` | world | `snow_a_B` (snowflakes) |
| `eff10255001` | Ba-Barrier Nnotate — Energy Aura & Lightning Bolt | purple, blue, yellow | `AMT-` | world | `_20_Raura_17` (energy-aura), `_21_Laura_18` (energy-aura), `_30_Rina_null` (lightning-bolt), `_31_ina_19` (lightning-bolt), `_32_ina_20` (lightning-bolt) |
| `eff10261001` | Heavy/Iron Wall — Smoke Puff & Sand Cloud | red, yellow, orange | `AMT-` | world | `_03_smo_18` (smoke-puff), `_04_smo_19` (smoke-puff), `_05_smo_20` (smoke-puff), `_10_smo2223` (smoke-puff), `_10_smock_22` (smoke-puff) |
| `eff10270001` | Go-tou Heaven — Light Glow & Impact Burst | magenta | `AMT-` | world | `_00_g_light_16` (light-glow), `_00_g_light_17` (light-glow), `_05_imp_30` (impact-burst), `_10_g_ray_19cut` (slash-cut), `_40_ray_b20cut` (slash-cut) |
| `eff10323003` | Mugen The Hand — Magic Circle & Light Glow | yellow, red, magenta | `AMT-` | world | `b2_circle1` (magic-circle), `c2_circle1` (magic-circle), `c2_light1_2` (light-glow), `c3_line1_2` (speed-line), `c4_light1_2` (light-glow) |
| `eff10326001` | O-roraka-ten — Light Glow & Energy Disc | cyan, green, yellow | `AMT-` | world | `hikari_white` (light-glow), `b_disc1` (energy-disc), `c_disc` (energy-disc), `d_hikari_white2` (light-glow), `f_hikari_white` (light-glow) |
| `eff10338001` | God Hand Triple — Electric Spark & Light Glow | orange, yellow, red | `AMT-` | world | `b_spark3` (electric-spark), `f_spark4` (electric-spark), `h_te_hikari1_1` (light-glow), `h_te_hikari2_1` (light-glow), `h_te_hikari3_1` (light-glow) |
| `eff10338010` | God Hand Triple — Giant Hand | yellow, magenta, red | `AM--` | world | `_1_hand1` (giant-hand), `n_hand` (giant-hand) |
| `eff10341001` | Wormhole — Star Particle & Light Glow | green, orange, red | `AMT-` | world | `_05_star_null` (star-particle), `_10_star_16` (star-particle), `_20_star_17` (star-particle), `_30_light_20` (light-glow), `_30_light_21` (light-glow) |
| `eff10343002` | Procyon Net — Energy Aura & Speed Line | blue, green, cyan | `AMT-` | world | `ball_aura` (energy-aura), `e_line_set_01` (speed-line), `tri_line_01` (speed-line), `tri_line_04` (speed-line), `e_line_set_02` (speed-line) |
| `eff10353011` | God Hand X — Secondary VFX (#11) | blue, cyan, green | `AMT-` | world | 2 nodes |
| `eff10355010` | God Catch — Creature Head | red, yellow, orange | `AM--` | world | `g_head_03` (creature-head), `g_head_01` (creature-head), `g_head_02` (creature-head) |
| `eff10359002` | Great Barrier Ri-fu — Light Glow | blue, cyan, lime | `AMT-` | world | `c_24_light8` (light-glow), `c_25_light8` (light-glow) |
| `eff10365010` | Sutinga- — Secondary VFX (#10) | blue, cyan, green | `AMT-` | world | 2 nodes |
| `eff10367001` | Ka-dopurotekuto — Light Glow & Core Glow | yellow, cyan, green | `AMT-` | world | `_10_light_17` (light-glow), `_11_light_17` (light-glow), `_20_light_18` (light-glow), `_62_sin_21` (core-glow), `_70_shield_25oya` (energy-shield) |
| `eff10370001` | Electric Trap — Light Glow & Lightning Bolt | blue, green, cyan | `AMT-` | world | `_10_lightR_44` (light-glow), `_11_lightL_45` (light-glow), `_12_lightR_46` (light-glow), `_13_lightL_47` (light-glow), `_25_ina_33` (lightning-bolt) |
| `eff10412001` | Heaven Drive — Primary VFX | magenta, red, yellow | `AMT-` | world | 27 nodes |
| `eff10412002` | Heaven Drive — Secondary VFX (#02) | magenta, red, green | `AMT-` | world | 29 nodes |
| `eff10429001` | Chaos Break — Primary VFX | magenta, red | `AMT-` | world | 2 nodes |
| `eff10429002` | Chaos Break — Energy Pillar & Fog Mist | red, yellow, orange | `AMT-` | world | `a_cylinder` (energy-pillar), `b_cylinder` (energy-pillar), `c_cylinder` (energy-pillar), `d_cylinder` (energy-pillar), `n_kiri11` (fog-mist) |
| `eff10429010` | Chaos Break — Wing | yellow, red, magenta | `AM--` | world | `a_wing_r1` (wing), `a_wing_r2` (wing), `b_wing_l1` (wing), `b_wing_l2` (wing), `wing_1` (wing) |
| `eff10429011` | Chaos Break — Dragon | orange, red, yellow | `A-T-` | world | `ryuhai` (dragon) |
| `eff10434001` | Ka-dobaStar — Light Glow & Impact Flash | cyan, blue, yellow | `AMT-` | world | `_01_light_20` (light-glow), `_01_light_21` (light-glow), `_01_light_22` (light-glow), `_01_light_23` (light-glow), `_01_light_24` (light-glow) |
| `eff10438001` | God Cannon — Impact Flash & Slash Cut | yellow, orange, magenta | `AMT-` | world | `_01_hit_31test` (impact-flash), `_10_sonic_29cut` (slash-cut), `_11_sonic_28cut` (slash-cut), `_20_bool_light_2` (light-glow), `_25_bool_light_2` (light-glow) |
| `eff10439001` | Dark Matter — Impact Flash & Kick Burst | orange, yellow, red | `AMT-` | world | `_09_hit_25` (impact-flash), `_10_kick_24` (kick-burst), `_16_bool_sin_24` (core-glow), `_20_wind` (wind-gust), `_20_aura_b16t` (energy-aura) |
| `eff10439010` | Dark Matter — Secondary VFX (#10) | dark-gray, black | `AM--` | world | 4 nodes |
| `eff10440001` | Shadow Rei — Energy Pillar & Light Ray | magenta | `AMT-` | world | `_a_cylinder2` (energy-pillar) |
| `eff10440002` | Shadow Rei — Energy Disc & Flash Burst | magenta, green | `AMT-` | world | `c_disc` (energy-disc), `c_disc1` (energy-disc), `flash03` (flash-burst), `flash04` (flash-burst), `y_light` (light-glow) |
| `eff10440010` | Shadow Rei — Slash Cut & Dragon | green, orange, red | `AMT-` | world | `cutin` (slash-cut), `ryuhaiA` (dragon), `ryuhaiB` (dragon) |
| `eff10440011` | Shadow Rei — Secondary VFX (#11) | dark-gray, black | `AM--` | world | 4 nodes |
| `eff10443001` | Death Rain — Energy Disc & Explosion | red, orange, yellow | `AMT-` | world | `_00_disc5` (energy-disc), `_11_bom_s_17` (explosion), `_12_bom_t_18` (explosion), `_13_bom_t_19` (explosion), `_14_bom_s_23` (explosion) |
| `eff10443002` | Death Rain — Light Ray & Core Glow | red, orange, yellow | `AMT-` | world | `_51_ray2_r_20` (light-ray), `_51_ray_r_20new` (light-ray), `_52_sin_25` (core-glow), `_53_ray2_s_21` (light-ray), `_53_ray_s_21new` (light-ray) |
| `eff10443010` | Death Rain — Secondary VFX (#10) | red, magenta | `AM--` | world | 19 nodes |
| `eff10443011` | Death Rain — Secondary VFX (#11) | gray, white | `AM--` | world | 15 nodes |
| `eff10998001` | The Crest (Mod) — Light Ray & Shockwave Ring | red, yellow, magenta | `AM--` | world | `rays_a` (light-ray), `rays_b` (light-ray), `ring0` (shockwave-ring), `ring1` (shockwave-ring), `ring2` (shockwave-ring) |
| `eff40001401` | Saint Flash — Scrolling Tube & Light Glow | yellow, red | `AMT-` | screen-2D | `e_scroll1_1` (scrolling-tube), `g_scroll2_1` (scrolling-tube), `i_highlight1_1` (light-glow), `i_highlight1_2` (light-glow), `k_highlight2_1` (light-glow) |

## Shockwave Rings, Discs & Halos (112)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff02100001` | Catch — Shockwave Ring & Impact Flash | cyan, green | `AM--` | world | `a1_ring1` (shockwave-ring), `e1_hit` (impact-flash), `g1_ring2` (shockwave-ring) |
| `eff02101001` | Punching — Shockwave Ring & Impact Flash | orange, yellow, red | `AM--` | world | `a2_ring3` (shockwave-ring), `c1_hit1` (impact-flash) |
| `eff03000001` | Basic Catch (30000) — Shockwave Ring & Impact Flash | orange, yellow, red | `AM--` | world | `a2_ring3` (shockwave-ring), `c1_hit1` (impact-flash), `e_kick` (kick-burst) |
| `eff07100001` | Basic Duel (71000) — Shockwave Ring & Impact Flash | yellow, orange, cyan | `AM--` | world | `a1_ring1` (shockwave-ring), `a2_ring3` (shockwave-ring), `c1_hit1` (impact-flash), `e1_hit` (impact-flash), `g1_ring2` (shockwave-ring) |
| `eff10000001` | Inazuma Drop — Electric Spark & Energy Ribbon | blue, cyan, yellow | `AMT-` | world | `_00_spark1` (electric-spark), `_00_spark2` (electric-spark), `_01_obi_2` (energy-ribbon), `_01_obi_3` (energy-ribbon), `_02_spark1` (electric-spark) |
| `eff10000101` | Act 100001 (100001) — Impact Flash & Shockwave Ring | cyan, blue, green | `AMT-` | world | `c_18_bul_hit4` (impact-flash), `c_19_bul_ring8` (shockwave-ring) |
| `eff10000102` | Act 100001 (100001) — Impact Flash & Shockwave Ring | magenta, blue, red | `AMT-` | world | `c_18_pur_hit3` (impact-flash), `c_19_pur_ring7` (shockwave-ring) |
| `eff10000103` | Act 100001 (100001) — Impact Flash & Shockwave Ring | yellow, red, orange | `AMT-` | world | `c_18_red_hit2` (impact-flash), `c_19_red_ring6` (shockwave-ring) |
| `eff10000104` | Act 100001 (100001) — Impact Flash & Shockwave Ring | green, lime, red | `AMT-` | world | `c_18_gre_hit5` (impact-flash), `c_19_gre_ring9` (shockwave-ring) |
| `eff10000201` | Act 100002 (100002) — Shockwave Ring | cyan, blue, green | `AMT-` | world | `c_18_red_ring` (shockwave-ring), `c_18_red_ring4` (shockwave-ring), `c_25_red_ring3` (shockwave-ring), `c_26_red_ring5` (shockwave-ring) |
| `eff10000202` | Act 100002 (100002) — Shockwave Ring | magenta, blue, purple | `AMT-` | world | `c_18_red_ring2` (shockwave-ring), `c_18_red_ring3` (shockwave-ring), `c_25_red_ring5` (shockwave-ring), `c_26_red_ring4` (shockwave-ring) |
| `eff10000203` | Act 100002 (100002) — Shockwave Ring | yellow, red, orange | `AMT-` | world | `c_18_red_ring1` (shockwave-ring), `c_18_red_ring5` (shockwave-ring), `c_25_red_ring4` (shockwave-ring), `c_26_red_ring3` (shockwave-ring) |
| `eff10000204` | Act 100002 (100002) — Shockwave Ring | green, lime | `AMT-` | world | `c_18_red_ring6` (shockwave-ring), `c_18_red_ring7` (shockwave-ring), `c_25_red_ring6` (shockwave-ring), `c_26_red_ring6` (shockwave-ring) |
| `eff10009001` | Hawk Shot — Shockwave Ring & Core Glow | yellow, magenta, red | `AMT-` | world | `_30_ring_28` (shockwave-ring), `_32_ring_29` (shockwave-ring), `_34_ring_30` (shockwave-ring), `_75_sin_20` (core-glow), `_90_sin_16` (core-glow) |
| `eff10035001` | Tsuchidaruma — Light Glow & Smoke Puff | yellow, red, magenta | `AM--` | world | `_01_light` (light-glow), `_05_smo_1` (smoke-puff), `_05_smo_2` (smoke-puff), `_05_smo_3` (smoke-puff), `_05_smo_4` (smoke-puff) |
| `eff10046002` | Death Zone 2 — Energy Aura & Wave | purple, blue, cyan | `AMT-` | world | `c_22_aura` (energy-aura), `c_24_aura` (energy-aura), `c_26_aura1` (energy-aura), `c_27_wave2` (wave), `c_28_ring5` (shockwave-ring) |
| `eff10047001` | Ji Earth — Energy Orb & Shockwave Ring | cyan, green, yellow | `AMT-` | world | `c_17_tama11` (energy-orb), `c_18_ring` (shockwave-ring), `c_20_aura4` (energy-aura), `c_21_line_a1` (speed-line), `c_22_tama` (energy-orb) |
| `eff10047002` | Ji Earth — Energy Orb & Shockwave Ring | orange, red, yellow | `AMT-` | world | `d_17-19_tama10` (energy-orb), `d_17_ring2` (shockwave-ring), `d_17_ring3` (shockwave-ring), `d_18_ring1` (shockwave-ring), `d_31_ring4` (shockwave-ring) |
| `eff10049001` | Astro Break — Impact Flash & Scattered Debris | blue, orange, purple | `AMT-` | world | `_00_hit_31` (impact-flash), `_10_chiri_c21` (scattered-debris), `_10_chiri_c22` (scattered-debris), `_15_chiri_c23` (scattered-debris), `_15_chiri_c24` (scattered-debris) |
| `eff10056001` | Kurukuruhedo — Dragon & Vortex Swirl | blue, yellow, red | `AMT-` | world | `_00_ryuhai` (dragon), `_13_uzu_18` (vortex-swirl), `_20_kasa_19` (halo-dome), `_60_line_21` (speed-line), `_65_sin_18` (core-glow) |
| `eff10060001` | Dual Strike — Impact Flash & Speed Line | yellow, red, magenta | `AMT-` | world | `_05_hit_16` (impact-flash), `_05_hit_17` (impact-flash), `_10_st_line_16` (speed-line), `_11_st_line_17` (speed-line), `_12_st_line_18` (speed-line) |
| `eff10061001` | Wolf Legend — Jump Burst & Wind Gust | yellow, red, orange | `AMT-` | world | `a_jump_01` (jump-burst), `c_wind_root` (wind-gust), `d_cylinder1` (energy-pillar), `d_cylinder2` (energy-pillar), `d_cylinder3` (energy-pillar) |
| `eff10065001` | NihyakuretsuShot — Energy Pillar & Energy Disc | yellow, orange, magenta | `AMT-` | world | `_30_cylinder` (energy-pillar), `_50_cylinder2` (energy-pillar), `_70_disc` (energy-disc), `_20_cylinder1` (energy-pillar), `_20_cylinder2` (energy-pillar) |
| `eff10066001` | Gunguniru — Spark & Star Particle | blue, purple, magenta | `AMT-` | world | `b1_space` (spark), `c1_star` (star-particle), `c2_star` (star-particle), `c3_star` (star-particle), `c4_star` (star-particle) |
| `eff10066002` | Gunguniru — Motion Trail & Spear | purple, magenta, blue | `AMT-` | world | `b08_kiseki_c4` (motion-trail), `b08_kiseki_c6` (motion-trail), `b30_spear_c3` (spear), `b30_spear_c4` (spear), `b30_spear_c6` (spear) |
| `eff10069002` | Tri-Pegasus — Core Glow & Shockwave Ring | cyan, blue, green | `AMT-` | world | `_56_sin_25` (core-glow), `_70_ring_21` (shockwave-ring), `_71_ring_20` (shockwave-ring), `_76_hit_29` (impact-flash) |
| `eff10071001` | Ganimedepuroton — Boulder & Energy Disc | blue, cyan, purple | `AMT-` | world | `_00_revo_rock_24` (boulder), `_00_revo_rock_25` (boulder), `ca_disc2` (energy-disc), `ca_disc4` (energy-disc), `cb_disc` (energy-disc) |
| `eff10074001` | JanpinguThunder — Smoke Puff & Jump Burst | cyan, blue, yellow | `AMT-` | world | `a_smoke` (smoke-puff), `b_jump` (jump-burst), `c_impact` (impact-burst), `c_impact1` (impact-burst), `b_disc` (energy-disc) |
| `eff10076001` | Eagle BaStar — Smoke Puff & Impact Flash | yellow, magenta, red | `AMT-` | world | `_10_kem_28` (smoke-puff), `_10_kem_29` (smoke-puff), `_15_kem_30` (smoke-puff), `_15_kem_31` (smoke-puff), `_40_hit_16` (impact-flash) |
| `eff10077001` | Batafuraidori-mu — Impact Flash & Energy Disc | yellow, magenta, red | `AMT-` | world | `c_Gsmash_hit` (impact-flash), `c_Gsmash_hit1` (impact-flash), `disc` (energy-disc), `disc3` (energy-disc), `disc5` (energy-disc) |
| `eff10081001` | Twin Boost F — Kick Burst & Impact Burst | yellow, red, purple | `AMTP` | world | `a02_kick_h1` (kick-burst), `a03_impact_16` (impact-burst), `a_frame01_1` (flame), `b_frame02_1` (flame), `c_frame03_1` (flame) |
| `eff10082002` | Double Tornado — Halo Dome & Speed Line | red, blue, cyan | `AM--` | world | `_10_fkasa_16` (halo-dome), `_11_bkasa_17` (halo-dome), `_40_fline_18` (speed-line), `_53_bline_21` (speed-line), `_75_fsin_30` (core-glow) |
| `eff10084002` | SekyuritiShot — Energy Disc & Impact Flash | yellow, red, magenta | `AMT-` | world | `c_16_discA_1` (energy-disc), `c_16_discA_6` (energy-disc), `c_16_discA_7` (energy-disc), `c_16_discA_8` (energy-disc), `c_16_discB_1` (energy-disc) |
| `eff10087001` | Waiba-nCrash — Energy Disc & Impact Burst | cyan, blue, green | `AMT-` | world | `a_disc5` (energy-disc), `b_impact_01` (impact-burst), `b_impact_02` (impact-burst), `h_a_wy_light` (light-glow), `b_aura_01` (energy-aura) |
| `eff10088001` | Waiba-nBlizzard — Jump Burst & Fog Mist | cyan, blue, yellow | `AMT-` | world | `a_jump` (jump-burst), `b_kiri5` (fog-mist), `c_wy_light` (light-glow), `a_smoke0` (smoke-puff), `a_smoke8` (smoke-puff) |
| `eff10090001` | Dark Phoenix — Phoenix & Shockwave Ring | blue, purple, magenta | `AMT-` | world | `_10_phenix_24` (phoenix), `_15_phenix_25` (phoenix), `_30_ring_16` (shockwave-ring), `_50_phenix_2930` (phoenix), `d_phenix_u_29` (phoenix) |
| `eff10092001` | Neo Galaxy — Energy Disc & Impact Burst | cyan, yellow, blue | `AMT-` | world | `c_disc_a` (energy-disc), `c_disc_b` (energy-disc), `c_disc_c` (energy-disc), `c_disc_d` (energy-disc), `d_disc_a1` (energy-disc) |
| `eff10092002` | Neo Galaxy — Energy Disc & Slash Arc | yellow, orange, red | `AMT-` | world | `f_disc_b1` (energy-disc), `f_disc_b2` (energy-disc), `g_disc` (energy-disc), `i_disc_c` (energy-disc), `a_disc` (energy-disc) |
| `eff10093002` | AsarutoShoot — Smoke Puff & Core Glow | yellow, red, orange | `AMT-` | world | `_52_smo_16te` (smoke-puff), `_53_b_sin_25` (core-glow), `_53_c_kasa_26` (halo-dome), `_54_smo_24` (smoke-puff), `_62_smo_19te` (smoke-puff) |
| `eff10094001` | God Break — Shockwave Ring & Electric Spark | magenta, green | `AMT-` | world | `a03_ring7` (shockwave-ring), `a05_ring3` (shockwave-ring), `a05_ring6` (shockwave-ring), `b00_ring1` (shockwave-ring), `a01_spark10` (electric-spark) |
| `eff10099001` | Crossfire — Energy Pillar & Energy Disc | blue, red, cyan | `AMT-` | world | `b_cylinder` (energy-pillar), `c_disc_a3` (energy-disc), `c_disc_a4` (energy-disc), `d_disc_a1` (energy-disc), `d_disc_a2` (energy-disc) |
| `eff10104001` | Dash Akuseru — Energy Disc | green, cyan, yellow | `AMT-` | world | `disc_16` (energy-disc), `_60_disc_23` (energy-disc), `_61_disc_24` (energy-disc) |
| `eff10105001` | Jigokuguruma — Smoke Puff & Energy Sphere | yellow, magenta, green | `AMT-` | world | `c_16_smoke1` (smoke-puff), `c_17_smoke2` (smoke-puff), `c_18_smoke2` (smoke-puff), `c_19_smoke3` (smoke-puff), `c_20_smoke3` (smoke-puff) |
| `eff10119001` | Heaven's Time — Ground Impact & Dark Energy | yellow, red, green | `AMT-` | world | `_70_ground_20` (ground-impact), `_81_dark_18` (dark-energy), `_82_dark_18` (dark-energy), `_90_ring_16` (shockwave-ring), `_90_ring_17` (shockwave-ring) |
| `eff10130001` | Dual Pasu — Speed Line & Shockwave Ring | yellow, magenta, red | `AM--` | world | `_10_st_line_16` (speed-line), `_11_st_line_17` (speed-line), `_12_st_line_18` (speed-line), `_13_st_line_19` (speed-line), `_20_ring_29` (shockwave-ring) |
| `eff10135001` | Triple Dash — Energy Disc & Energy Aura | cyan, green, blue | `AMT-` | world | `_20_disc_27` (energy-disc), `_46_aura12` (energy-aura), `_56_aura14` (energy-aura), `_57_aura14` (energy-aura), `_60_aura13` (energy-aura) |
| `eff10144001` | Oouchiwa — Energy Disc & Smoke Puff | orange, yellow, red | `AMT-` | world | `disc2` (energy-disc), `disc4` (energy-disc), `disc5` (energy-disc), `disc7` (energy-disc), `disc` (energy-disc) |
| `eff10146001` | Wo-ta-be-ru — Energy Disc & Energy Pillar | cyan, orange, red | `AMT-` | world | `b_disc` (energy-disc), `ia_cylinder1` (energy-pillar), `ib_cylinder1` (energy-pillar), `ic_cylinder1` (energy-pillar), `ja_cylinder2` (energy-pillar) |
| `eff10153001` | Wind God's Dance — Shockwave Ring & Wind Gust | cyan, blue | `AMT-` | world | `a1_ring1_1` (shockwave-ring), `a1_ring2_1` (shockwave-ring), `a3_wind1_1` (wind-gust), `a4_sphere_c_ba` (energy-sphere), `sphere_center1` (energy-sphere) |
| `eff10158001` | Raia-Shot — Kick Burst & Shockwave Ring | cyan, blue, orange | `AMT-` | world | `_00_kick_16` (kick-burst), `_00_ring_21` (shockwave-ring), `_10_disc_24` (energy-disc), `_15_sin_17` (core-glow), `_16_disc_25cut1` (slash-cut) |
| `eff10163001` | UrutoraMoon — Shockwave Ring & Vortex | yellow, green, red | `AM--` | world | `_10_ring` (shockwave-ring), `_11_torus_b22` (vortex), `_11_torus_f23` (vortex), `_14_torus_20` (vortex), `_15_torus_c25te` (vortex) |
| `eff10164001` | EnzeruBall — Light Glow & Shockwave Ring | yellow, magenta, orange | `AMT-` | world | `a_light3` (light-glow), `b_light4` (light-glow), `c_ring` (shockwave-ring), `c_circle` (magic-circle), `c_ring1` (shockwave-ring) |
| `eff10165001` | Devil Ball — Energy Disc & Impact Flash | blue, yellow, orange | `AMT-` | world | `disc1` (energy-disc), `disc_2` (energy-disc), `hit_01` (impact-flash), `hit_02` (impact-flash), `kiseki_0` (motion-trail) |
| `eff10203001` | Earth Kueiku — Rock Debris & Shockwave | yellow, orange, red | `AMT-` | world | `_g_isi1` (rock-debris), `_g_isi2` (rock-debris), `_g_isi3` (rock-debris), `a_shock3` (shockwave), `b_shock1` (shockwave) |
| `eff10207001` | FeikuBall — Energy Disc | yellow, magenta, orange | `AMT-` | world | `disc14` (energy-disc), `disc19` (energy-disc), `disc20` (energy-disc), `disc21` (energy-disc), `disc22` (energy-disc) |
| `eff10209001` | Shikofumi — Vortex & Ground Impact | yellow, orange, red | `AMT-` | world | `torus1_30` (vortex), `torus2_31` (vortex), `torus3_29` (vortex), `_70_ground_17` (ground-impact), `_80_shock_16` (shockwave) |
| `eff10218001` | SabakinoIron Hammer — Shadow Aura & Shockwave | yellow, red, magenta | `AMT-` | world | `a_Foot_Shadow` (shadow-aura), `shock1` (shockwave), `shock2` (shockwave), `shock3_pos` (shockwave), `shock3` (shockwave) |
| `eff10218002` | SabakinoIron Hammer — Shockwave & Energy Aura | red, yellow, magenta | `AMT-` | world | `shock3_pos1` (shockwave), `shock5` (shockwave), `shock7` (shockwave), `shock8` (shockwave), `shock9` (shockwave) |
| `eff10219001` | Mega Kueiku — Ground Crack & Smoke Puff | yellow, red, orange | `AMT-` | world | `_10_hibi_19` (ground-crack), `_10_hibi_20` (ground-crack), `_11_hibi_18` (ground-crack), `_11_hibi_19` (ground-crack), `_15_hibi_22` (ground-crack) |
| `eff10220001` | Blade Ataku — Lightning Bolt & Spark | yellow, magenta, orange | `AMT-` | world | `_00_inazuma` (lightning-bolt), `_10_ina_21` (lightning-bolt), `_11_ina_22` (lightning-bolt), `_12_ina_23` (lightning-bolt), `_13_ina_24` (lightning-bolt) |
| `eff10226001` | Hebi-beibi- — Ground Crack & Shockwave | blue, yellow, orange | `AMT-` | world | `b_hb_hibi_circle` (ground-crack), `b_shock` (shockwave), `disc` (energy-disc), `disc1` (energy-disc), `disc2` (energy-disc) |
| `eff10227002` | The Tower — Shockwave Ring & Smoke Puff | cyan, blue, green | `AMT-` | world | `c_16_ring1` (shockwave-ring), `c_17_ring2` (shockwave-ring), `c_18_ring5` (shockwave-ring), `c_19_ring4` (shockwave-ring), `c_20_smoke2` (smoke-puff) |
| `eff10229001` | Gurabiteishon — Energy Disc & Energy Aura | blue, cyan, yellow | `AMT-` | world | `b_disc2` (energy-disc), `disc` (energy-disc), `disc1` (energy-disc), `c_disc2` (energy-disc), `d_grav_aura_1a` (energy-aura) |
| `eff10235001` | Super Shikofumi — Shadow Aura & Shockwave | yellow, red, magenta | `AMT-` | world | `a_Foot_Shadow` (shadow-aura), `c_30_shock` (shockwave), `c_30_suna_set` (solar-orb), `c_31_torus` (vortex), `c_32_torus` (vortex) |
| `eff10235002` | Super Shikofumi — Smoke Puff & Shockwave | red, yellow, magenta | `AMT-` | world | `c_48_smoke1` (smoke-puff), `c_49_smoke1` (smoke-puff), `c_50_shock_smoke` (shockwave), `c_60_shock` (shockwave), `y_20_shock_22` (shockwave) |
| `eff10236001` | PuraNet Shield — Spark & Shockwave | magenta, blue, purple | `AMT-` | world | `a_space` (spark), `b_ashock6` (shockwave), `b_c_sphere5` (energy-sphere), `b_sphere4` (energy-sphere), `b_sphere7` (energy-sphere) |
| `eff10239001` | No-esukeipu — Shockwave & Smoke Puff | yellow, orange, red | `AM--` | world | `d_n_e_shockB_1` (shockwave), `d_n_e_shockB_2` (shockwave), `e_n_e_shockC_1` (shockwave), `e_n_e_shockC_2` (shockwave), `n_e_smoB_G1` (smoke-puff) |
| `eff10241001` | Asuteroidoberuto — Light Glow & Star Particle | blue, red, purple | `AMT-` | world | `c_16_hikari1` (light-glow), `c_17_star_null` (star-particle), `c_17_star1` (star-particle), `c_17_star2` (star-particle), `c_18_p_light` (light-glow) |
| `eff10242001` | BodiShield — Energy Disc & Energy Aura | yellow, orange, red | `AMT-` | world | `a_disc` (energy-disc), `a_aura_01` (energy-aura), `a_aura_02` (energy-aura), `x_sphere` (energy-sphere), `a_aura_4` (energy-aura) |
| `eff10245002` | Ro-doro-ratakuru — Energy Disc & Energy Aura | cyan, yellow, magenta | `AMT-` | world | `b_disc` (energy-disc), `c_aura_2` (energy-aura), `d_disc1` (energy-disc) |
| `eff10246001` | Gudosumeru — Energy Disc & Smoke Puff | magenta, cyan, red | `AMT-` | world | `disc` (energy-disc), `sm_a_smoke` (smoke-puff), `sm_b_smoke` (smoke-puff), `sm_d_smoke` (smoke-puff), `sm_f_smoke` (smoke-puff) |
| `eff10247001` | Igunaitosuti-ru — Jump Burst & Energy Disc | red, yellow, orange | `AMT-` | world | `a_jump` (jump-burst), `y_disc` (energy-disc), `f_bodyframe2` (flame), `f_bodyframe8` (flame) |
| `eff10251001` | Furo-zunsuti-ru — Jump Burst & Ice Crystal | cyan, yellow, orange | `AMT-` | world | `a_jump` (jump-burst), `h_ice_block1` (ice-crystal), `h_ice_block2` (ice-crystal), `h_ice_block3` (ice-crystal), `h_ice_block4` (ice-crystal) |
| `eff10259001` | GureibuStone — Shockwave & Smoke Puff | yellow, red, green | `AMTP` | world | `G_shock_01a` (shockwave), `G_shock_01b` (shockwave), `G_shock_01c` (shockwave), `G_shock_02a` (shockwave), `G_shock_02a1` (shockwave) |
| `eff10259002` | GureibuStone — Ground Crack & Boulder | red, yellow, orange | `AMT-` | world | `G_hibi_b` (ground-crack), `G_hibi_c` (ground-crack), `G_hibi_d` (ground-crack), `G_hibi_e` (ground-crack), `G_hibi_e1` (ground-crack) |
| `eff10310001` | TafunesuBlock — Energy Aura & Energy Disc | yellow, cyan, red | `AMT-` | world | `c_19_ball_aura2` (energy-aura), `c_19_ball_aura3` (energy-aura), `c_20_ball_aura1` (energy-aura), `c_20_ball_aura2` (energy-aura), `disc` (energy-disc) |
| `eff10312001` | Makiwarichopu — Speed Line & Kick Burst | yellow, cyan, green | `AMT-` | world | `_00_line_16` (speed-line), `_00_line_17` (speed-line), `_10_kick_18` (kick-burst), `_11_kick_19` (kick-burst), `_15_hit_28` (impact-flash) |
| `eff10320001` | Explosive Punch — Impact Flash & Flash Burst | yellow, orange, magenta | `AMT-` | world | `_20_hit_16` (impact-flash), `_26_flashs_1` (flash-burst), `_26_flashs_2` (flash-burst), `_28_flashs_2` (flash-burst), `_28_flashs_3` (flash-burst) |
| `eff10323003` | Mugen The Hand — Magic Circle & Light Glow | yellow, red, magenta | `AMT-` | world | `b2_circle1` (magic-circle), `c2_circle1` (magic-circle), `c2_light1_2` (light-glow), `c3_line1_2` (speed-line), `c4_light1_2` (light-glow) |
| `eff10326001` | O-roraka-ten — Light Glow & Energy Disc | cyan, green, yellow | `AMT-` | world | `hikari_white` (light-glow), `b_disc1` (energy-disc), `c_disc` (energy-disc), `d_hikari_white2` (light-glow), `f_hikari_white` (light-glow) |
| `eff10327001` | Chabudaigaeshi — Smoke Puff & Impact Burst | yellow, red, orange | `AMT-` | world | `b_smoke1` (smoke-puff), `c_smoke1` (smoke-puff), `ca_smoke3` (smoke-puff), `d_smoke1` (smoke-puff), `e_smoke1` (smoke-puff) |
| `eff10331001` | BunshinBlock — Motion Trail & Halo Dome | yellow, orange, red | `AMT-` | world | `_01_kiseki_5_16` (motion-trail), `_01_kiseki_6_17` (motion-trail), `_02_kiseki_5_18` (motion-trail), `_02_kiseki_6_19` (motion-trail), `_03_kiseki_7_21` (motion-trail) |
| `eff10331002` | BunshinBlock — Smoke Puff & Energy Aura | yellow, red, cyan | `AMT-` | world | `_10_smo_167301` (smoke-puff), `_30_smo_1_16` (smoke-puff), `_30_smo_2_17` (smoke-puff), `_30_smo_3_30` (smoke-puff), `_30_smo_4_31` (smoke-puff) |
| `eff10340001` | Se-futipurotekuto — Energy Disc & Energy Shield | cyan, yellow, blue | `AMT-` | world | `a_disc` (energy-disc), `b_shield_all_nul` (energy-shield), `a_shield_null7` (energy-shield), `g_shield7` (energy-shield), `b_shield_null6` (energy-shield) |
| `eff10341001` | Wormhole — Star Particle & Light Glow | green, orange, red | `AMT-` | world | `_05_star_null` (star-particle), `_10_star_16` (star-particle), `_20_star_17` (star-particle), `_30_light_20` (light-glow), `_30_light_21` (light-glow) |
| `eff10342001` | Wall of Spacetime — Spark & Smoke Puff | blue, cyan, yellow | `AMT-` | world | `c_16_space` (spark), `c_16_space_cylin` (spark), `c_17_smoke` (smoke-puff), `c_18_star_4` (star-particle), `c_18_star_5` (star-particle) |
| `eff10352002` | Tamashii The Hand — Vortex & Electric Spark | red, magenta, cyan | `AMT-` | world | `d_storm1_2` (vortex), `d_storm2_2` (vortex), `d_storm3_2` (vortex), `d_storm4_2` (vortex), `d_storm5_2` (vortex) |
| `eff10354002` | Maou the Hand — Impact Flash & Shockwave Ring | yellow, orange, cyan | `AMT-` | world | `x2_hit1` (impact-flash), `x3_hit2` (impact-flash), `y2_ring1` (shockwave-ring), `z2_flash` (flash-burst) |
| `eff10355002` | God Catch — Electric Spark & Shockwave Ring | yellow, magenta, red | `AMT-` | world | `a1_hspark1` (electric-spark), `a1_hspark2` (electric-spark), `a1_hspark3` (electric-spark), `b1_spark1` (electric-spark), `b1_spark2` (electric-spark) |
| `eff10361001` | Garati-n — Energy Aura & Flash Burst | red, orange, yellow | `AMT-` | world | `a_baura` (energy-aura), `a_flash` (flash-burst), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `a_smoke01` (smoke-puff) |
| `eff10365001` | Sutinga- — Smoke Puff & Energy Aura | green, yellow, cyan | `AMT-` | world | `a1_smoke1` (smoke-puff), `b_ball_aura1_01` (energy-aura), `c_ball_aura1_02` (energy-aura), `d_ring1` (shockwave-ring), `d_ring2` (shockwave-ring) |
| `eff10369002` | Omega the Hand — Lightning Bolt & Shockwave Ring | yellow, magenta, orange | `AMT-` | world | `c_28_ina1` (lightning-bolt), `c_28_ina2` (lightning-bolt), `c_44_ring1` (shockwave-ring), `c_45_ina_a2` (lightning-bolt), `z_47_white` (impact-flash) |
| `eff10371001` | Ho-ri-Zone — Energy Disc & Smoke Puff | magenta, red, yellow | `AMT-` | world | `a_disc` (energy-disc), `c_disc` (energy-disc), `c_disc1` (energy-disc), `d_disc` (energy-disc), `d_smoke` (smoke-puff) |
| `eff10373002` | Ni-doruHammer — Shockwave Ring & Impact Flash | cyan, blue, yellow | `AMT-` | world | `d_d_ring1` (shockwave-ring), `d_ring2` (shockwave-ring), `d_ring3` (shockwave-ring), `u_hit_null1` (impact-flash), `u_hit_1` (impact-flash) |
| `eff10405002` | Thunder Beast — Shockwave Ring & Electric Spark | cyan, blue, green | `AMT-` | world | `h_ring_ba1` (shockwave-ring), `z_ring1` (shockwave-ring), `j_sparkr_1` (electric-spark), `j_sparkr_2` (electric-spark), `j_sparkr_5` (electric-spark) |
| `eff10410002` | Guranfenriru — Smoke Puff & Wind Gust | yellow, magenta, purple | `AMT-` | world | `h_smoke_01` (smoke-puff), `h_smoke_02` (smoke-puff), `a_wind1` (wind-gust), `a_wind2` (wind-gust), `c_disc` (energy-disc) |
| `eff10418001` | Paladin Strike — Flash Burst & Shockwave Ring | magenta, red, green | `AM--` | world | `flash_dummy` (flash-burst), `flash_null` (flash-burst), `b_flashball1` (flash-burst), `c_ring3` (shockwave-ring), `c_ring4` (shockwave-ring) |
| `eff10419001` | Banana Shoot — Impact Flash & Energy Disc | yellow, magenta, orange | `AMT-` | world | `c_31_hit1` (impact-flash), `disc` (energy-disc), `disc1` (energy-disc), `g_tornado` (tornado) |
| `eff10426002` | Jet Stream — Energy Disc & Thunderbolt | cyan, yellow, blue | `AMT-` | world | `a_disc1` (energy-disc), `a_thunder1` (thunderbolt), `a_thunder2` (thunderbolt), `b_disc1` (energy-disc), `e_disc2` (energy-disc) |
| `eff10429003` | Chaos Break — Flash Burst & Scrolling Tube | yellow, red, magenta | `AMT-` | world | `flash03` (flash-burst), `flash04` (flash-burst), `g_scroll1` (scrolling-tube), `g_scroll2` (scrolling-tube), `e01_circle1_c` (magic-circle) |
| `eff10430001` | Astro Gate — Spark & Star Particle | blue, purple, orange | `AMT-` | world | `_00_space_17` (spark), `_02_star_b18` (star-particle), `_10_hit_31` (impact-flash), `_90_isi_a16` (rock-debris), `_94_isi_a16` (rock-debris) |
| `eff10437001` | X Blast — Energy Pillar & Wind Gust | red, yellow, magenta | `AMT-` | world | `a_cylinder3` (energy-pillar), `b_wind_null_1` (wind-gust), `a_krkr_wind2` (wind-gust), `b_krkr_wind4` (wind-gust), `c_krkr_wind5` (wind-gust) |
| `eff10440002` | Shadow Rei — Energy Disc & Flash Burst | magenta, green | `AMT-` | world | `c_disc` (energy-disc), `c_disc1` (energy-disc), `flash03` (flash-burst), `flash04` (flash-burst), `y_light` (light-glow) |
| `eff10445001` | Death Break — Energy Pillar & Energy Disc | red, yellow, magenta | `AMT-` | world | `a_cylinder_1` (energy-pillar), `a_cylinder_3` (energy-pillar), `a_cylinder_4` (energy-pillar), `a_cylinder_6` (energy-pillar), `b_disc` (energy-disc) |
| `eff10998001` | The Crest (Mod) — Light Ray & Shockwave Ring | red, yellow, magenta | `AM--` | world | `rays_a` (light-ray), `rays_b` (light-ray), `ring0` (shockwave-ring), `ring1` (shockwave-ring), `ring2` (shockwave-ring) |
| `eff10998002` | The Crest (Mod) — Energy Shield & Energy Aura | red, yellow, orange | `AM--` | world | `shield` (energy-shield), `aura` (energy-aura) |
| `eff40000301` | Absolute Knights — Flash Burst & Shockwave | cyan, green | `AM--` | screen-2D | `a_flash1` (flash-burst), `a_flash2` (flash-burst), `b1_shock1` (shockwave), `h_flash3` (flash-burst) |
| `eff40000601` | Andes Antlion — Energy Disc | red, magenta, yellow | `AMT-` | player-attached | `a_disc` (energy-disc), `a_disc1` (energy-disc), `b_disc3` (energy-disc), `b_disc4` (energy-disc), `e_disc1` (energy-disc) |
| `eff40001301` | Circle Play Drive — Vortex Swirl & Magic Circle | yellow, green | `AM--` | player-attached | `b_uzu1_1` (vortex-swirl), `c_uzu1_2` (vortex-swirl), `d_uzu2_1` (vortex-swirl), `d_uzu2_2` (vortex-swirl), `f_uzu4_1` (vortex-swirl) |
| `eff40001601` | Slow Time — Magic Circle & Flash Burst | cyan, purple, blue | `AM--` | screen-2D | `b_circle1` (magic-circle), `b_circle2` (magic-circle), `b_circle4` (magic-circle), `b_circle5` (magic-circle), `b_circle6` (magic-circle) |
| `eff40001701` | Quick Time — Magic Circle & Shockwave Ring | yellow, orange, red | `AM--` | screen-2D | `b1_circle2` (magic-circle), `b3_ring2` (shockwave-ring), `b8_circle8` (magic-circle), `b9_circle9` (magic-circle), `c_flashs_1` (flash-burst) |
| `eff40001801` | Dancing Ball Escape — Shockwave Ring & Flash Burst | magenta, yellow | `AM--` | screen-2D | `c_ring1_1` (shockwave-ring), `c_ring1_2` (shockwave-ring), `c_ring2_1` (shockwave-ring), `c_ring2_2` (shockwave-ring), `v_flash` (flash-burst) |

## Motion Trails, Ribbons & Speed Lines (101)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff00000400` | Fullscreen Anime Speed Lines (Black/White) | white | `AM--` | hidden,screen-2D | 3 nodes |
| `eff10000010` | Inazuma Drop — Speed Line & Rain Streaks | white | `A---` | world | `line_brack1` (speed-line), `line_brack2` (speed-line), `line_white` (speed-line), `rain1` (rain-streaks), `rain2` (rain-streaks) |
| `eff10000011` | Inazuma Drop — Scrolling Tube | red, orange, yellow | `A-T-` | world | 2 nodes |
| `eff10003010` | HyakuretsuShot — Scrolling Tube | red, orange, yellow | `A-T-` | world | 2 nodes |
| `eff10005010` | Dragon Crash — Creature Head & Beast Jaw | blue, red, cyan | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff10014010` | Rolling Kick — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10015001` | BunshinShoot — Speed Line & Kick Burst | yellow, magenta, red | `AMT-` | world | `_40_line_16` (speed-line), `_41_line_17` (speed-line), `_42_line_18` (speed-line), `_43_line_19` (speed-line), `_44_line_20` (speed-line) |
| `eff10017010` | PatoriotoShoot — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10018001` | Spiral Shot — Impact Flash & Speed Line | yellow, magenta, red | `AMT-` | world | `_00_hit_eff` (impact-flash), `hit_16` (impact-flash), `_40_rasen_oya` (speed-line), `_50_rasen_oya1` (speed-line), `_50_rasen_oya2` (speed-line) |
| `eff10020001` | Cross Drive — Energy Aura & Motion Trail | yellow, orange, red | `AMT-` | world | `f_bal_aura_cns` (energy-aura), `g1_kiseki` (motion-trail), `ball_aura1` (energy-aura), `h_bal_aura_cns` (energy-aura) |
| `eff10023010` | Condor Daibu — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10025010` | ToraianguruZ — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10026001` | Dokonjoubato — Energy Aura & Speed Line | yellow, orange, red | `AMT-` | world | `ball_aura_cns1` (energy-aura), `c_25_line1` (speed-line) |
| `eff10027001` | RifurekutobaStar — Impact Flash & Smoke Puff | red, orange, yellow | `AMT-` | world | `_10_hit_16` (impact-flash), `_10_hit_17` (impact-flash), `_10_hit_18` (impact-flash), `_40_smoke_21` (smoke-puff), `_41_smoke_22` (smoke-puff) |
| `eff10028010` | Kunfu-hedo — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10031010` | BakuTornado — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10034012` | Dragon Tornado — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10037010` | Inazuma Break — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10038002` | The Galaxy — Impact Flash & Energy Aura | red, yellow, orange | `AMT-` | world | `_01_hit_f22` (impact-flash), `_10_aura_b25` (energy-aura), `_11_aura_f24` (energy-aura), `_20_aura_b27` (energy-aura), `_21_aura_f26` (energy-aura) |
| `eff10039001` | 皇帝Penguin 2 No. — Ice Crystal & Motion Trail | yellow, orange, magenta | `AMT-` | world | `_11_ice2_16` (ice-crystal), `_11_ice2_17` (ice-crystal), `_11_ice2_18` (ice-crystal), `_20_kiseki_16` (motion-trail), `_21_kiseki_17` (motion-trail) |
| `eff10039002` | 皇帝Penguin 2 No. — Motion Trail & Core Glow | yellow, orange, red | `AMT-` | world | `_61_kiseki_16` (motion-trail), `_61_kiseki_21` (motion-trail), `_62_kiseki_17` (motion-trail), `_63_kiseki_18` (motion-trail), `_64_kiseki_19` (motion-trail) |
| `eff10040001` | The Phoenix — Energy Aura & Motion Trail | red, orange, yellow | `AMT-` | world | `_00_aura_30` (energy-aura), `_00_aura_31` (energy-aura), `_10_kiseki_17` (motion-trail), `_10_kiseki_18` (motion-trail), `_11_kiseki_16` (motion-trail) |
| `eff10040011` | The Phoenix — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10041011` | KorodoraShoot — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10044002` | Bakunetsu Storm — Speed Line & Flame | red, yellow, orange | `AMT-` | world | `a_senpu20a` (speed-line), `b_senpu11a` (speed-line), `b_senpu12a` (speed-line), `b_senpu13a` (speed-line), `k_punchframe1` (flame) |
| `eff10047003` | Ji Earth — Speed Line & Energy Orb | cyan, green | `AMT-` | world | `c_32_line1` (speed-line), `c_33_line2` (speed-line), `c_33_line5` (speed-line), `c_34_line6` (speed-line), `c_34_line9` (speed-line) |
| `eff10055010` | Double Gurene-do — Scrolling Tube | red, orange, yellow | `A-T-` | world | 2 nodes |
| `eff10058010` | Abisegeri — Dragon & Scrolling Tube | blue, red, green | `A-T-` | world | `a_abise_ryuhai` (dragon) |
| `eff10059011` | Dragon Cannon — Speed Line | red, orange | `A-T-` | world | `a_w00_sen` (speed-line) |
| `eff10060001` | Dual Strike — Impact Flash & Speed Line | yellow, red, magenta | `AMT-` | world | `_05_hit_16` (impact-flash), `_05_hit_17` (impact-flash), `_10_st_line_16` (speed-line), `_11_st_line_17` (speed-line), `_12_st_line_18` (speed-line) |
| `eff10063001` | Ro-zuSplash — Energy Cone & Sonic Wave | red, magenta, green | `AMT-` | world | `a_cone` (energy-cone), `e__smash_sonic4` (sonic-wave), `e_smash_sonic1` (sonic-wave), `e_smash_sonic2` (sonic-wave), `e_smash_sonic5` (sonic-wave) |
| `eff10064001` | Dokonjoukurabu — Energy Aura & Speed Line | cyan, blue, red | `AMT-` | world | `ball_aura_cns1` (energy-aura), `e_25_line2` (speed-line), `e_25_line3` (speed-line) |
| `eff10065010` | NihyakuretsuShot — Scrolling Tube | red, orange, yellow | `A-T-` | world | 2 nodes |
| `eff10066002` | Gunguniru — Motion Trail & Spear | purple, magenta, blue | `AMT-` | world | `b08_kiseki_c4` (motion-trail), `b08_kiseki_c6` (motion-trail), `b30_spear_c3` (spear), `b30_spear_c4` (spear), `b30_spear_c6` (spear) |
| `eff10069001` | Tri-Pegasus — Speed Line & Smoke Puff | cyan, blue, green | `AMT-` | world | `_07_line_c1_16` (speed-line), `_07_line_c1_17` (speed-line), `_07_line_c1_18` (speed-line), `_21_smo_c1_28` (smoke-puff), `_25_aura_21` (energy-aura) |
| `eff10069012` | Tri-Pegasus — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10070010` | Inazuma No. 1 Drop — Speed Line & Scrolling Tube | red, orange, yellow | `AMT-` | world | `line_brack1` (speed-line), `line_brack2` (speed-line), `line_white` (speed-line) |
| `eff10074010` | JanpinguThunder — Slash Cut & Scrolling Tube | yellow, red, green | `AMT-` | world | `CutIN_line` (slash-cut) |
| `eff10082002` | Double Tornado — Halo Dome & Speed Line | red, blue, cyan | `AM--` | world | `_10_fkasa_16` (halo-dome), `_11_bkasa_17` (halo-dome), `_40_fline_18` (speed-line), `_53_bline_21` (speed-line), `_75_fsin_30` (core-glow) |
| `eff10082010` | Double Tornado — Speed Line | red, orange | `A-T-` | world | `sen` (speed-line) |
| `eff10084001` | SekyuritiShot — Energy Ribbon & Energy Orb | yellow, magenta, red | `AMT-` | world | `c_16_obi4` (energy-ribbon), `c_17_obi3` (energy-ribbon), `c_19_obi2` (energy-ribbon), `c_21_obi1` (energy-ribbon), `c_21_tama5` (energy-orb) |
| `eff10086001` | Space Penguin — Spark & Kick Burst | blue, cyan, purple | `AMT-` | world | `_00_space_ball_3` (spark), `_01_kick_1617` (kick-burst), `_02_kick_1617` (kick-burst), `_11_ice1_f18` (ice-crystal), `_11_ice1_f31` (ice-crystal) |
| `eff10086002` | Space Penguin — Motion Trail & Core Glow | blue, cyan, yellow | `AMT-` | world | `_61_kiseki_b16` (motion-trail), `_61_kiseki_f21` (motion-trail), `_62_kiseki_b17` (motion-trail), `_63_kiseki_f18ne` (motion-trail), `_66_kiseki_b20` (motion-trail) |
| `eff10090011` | Dark Phoenix — Speed Line | red, magenta | `AMT-` | world | `a_w00_sen_01` (speed-line), `a_w00_sen_02` (speed-line) |
| `eff10091010` | Triple Bu-suto — Scrolling Tube | red, orange, yellow | `AMT-` | world | `a_scroll` (scrolling-tube) |
| `eff10095011` | Mega Tonhedo — Scrolling Tube | red, orange, yellow | `A-T-` | world | `scroll` (scrolling-tube) |
| `eff10096010` | TsuutenkakuShoot — Dragon & Scrolling Tube | red, orange, yellow | `AMT-` | world | `a_ryuhai` (dragon) |
| `eff10099010` | Crossfire — Scrolling Tube | blue, red, green | `A-T-` | world | 3 nodes |
| `eff10104010` | Dash Akuseru — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10114001` | Boost Glider — Energy Aura & Energy Pillar | yellow, red, magenta | `AMT-` | world | `bodyaura` (energy-aura), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `bodyaura1` (energy-aura), `cylinder5` (energy-pillar) |
| `eff10118010` | Monki-Turn — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10127001` | NininSun Kyaku — Impact Flash & Speed Line | yellow, orange, red | `AMT-` | world | `_00_hit_18` (impact-flash), `_02_hit_17` (impact-flash), `_90_hit_28` (impact-flash), `_90_hit_29` (impact-flash), `_90_hit_34` (impact-flash) |
| `eff10129001` | Hitoriwantsu- — Motion Trail & Energy Sphere | yellow, red, orange | `AMT-` | world | `b_kiseki_set` (motion-trail), `b_kiseki_4` (motion-trail), `b_kiseki_5` (motion-trail), `b_kiseki_6` (motion-trail), `b_sphere` (energy-sphere) |
| `eff10130001` | Dual Pasu — Speed Line & Shockwave Ring | yellow, magenta, red | `AM--` | world | `_10_st_line_16` (speed-line), `_11_st_line_17` (speed-line), `_12_st_line_18` (speed-line), `_13_st_line_19` (speed-line), `_20_ring_29` (shockwave-ring) |
| `eff10131001` | Fu-sengamu — Explosion & Smoke Puff | magenta, red, orange | `AM--` | world | `bubble_bom_01` (explosion), `smoke_20` (smoke-puff), `smoke_21` (smoke-puff), `smoke_22` (smoke-puff), `smoke_23` (smoke-puff) |
| `eff10136001` | Lightning Accel — Speed Line & Energy Aura | cyan, blue | `AMT-` | world | `_10_sen_22` (speed-line), `_10_sen_23` (speed-line), `_15_sen_24` (speed-line), `_20_aura` (energy-aura), `_30_aura_17a` (energy-aura) |
| `eff10140001` | Wa-puDrive — Lightning Bolt & Speed Line | cyan, blue, purple | `AMT-` | world | `c_20_ina2` (lightning-bolt), `c_21_ina3` (lightning-bolt), `c_22_ina1` (lightning-bolt), `c_31_line5` (speed-line), `c_31_line6` (speed-line) |
| `eff10141010` | Meteor Shawa- — Dragon & Meteor | blue, red, orange | `AMT-` | world | `a_ryuhai_all` (dragon) |
| `eff10147001` | Killer Fields — Kick Burst & Impact Flash | purple, blue, yellow | `AMT-` | world | `_10_kickB_17` (kick-burst), `_11_kickF_18` (kick-burst), `_15_hit_19` (impact-flash), `_20_uzu_null` (vortex-swirl), `_21_uzu_22` (vortex-swirl) |
| `eff10153002` | Wind God's Dance — Afterimage Slash & Slash Cut | cyan, blue, orange | `AMT-` | world | `d_zanzo1` (afterimage-slash), `d_zanzo2` (afterimage-slash), `d_zanzo3_cut` (slash-cut), `d_zanzo5` (afterimage-slash), `e1_obi` (energy-ribbon) |
| `eff10160001` | Judge Through 3 — Impact Burst & Impact Flash | red, orange, yellow | `AMT-` | world | `a_47_impact1` (impact-burst), `a_47_impact2` (impact-burst), `a_hit` (impact-flash), `cone` (energy-cone), `cone1` (energy-cone) |
| `eff10162001` | Ｕ Bo-to — Speed Line & Energy Pillar | yellow, orange, red | `AMT-` | world | `a_sen1` (speed-line), `b_sen2` (speed-line), `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `smoke1_1` (smoke-puff) |
| `eff10164001` | EnzeruBall — Light Glow & Shockwave Ring | yellow, magenta, orange | `AMT-` | world | `a_light3` (light-glow), `b_light4` (light-glow), `c_ring` (shockwave-ring), `c_circle` (magic-circle), `c_ring1` (shockwave-ring) |
| `eff10165001` | Devil Ball — Energy Disc & Impact Flash | blue, yellow, orange | `AMT-` | world | `disc1` (energy-disc), `disc_2` (energy-disc), `hit_01` (impact-flash), `hit_02` (impact-flash), `kiseki_0` (motion-trail) |
| `eff10203010` | Earth Kueiku — Speed Line & Dragon | blue, cyan, green | `A-T-` | world | `line_center` (speed-line), `line1` (speed-line), `line2` (speed-line), `ryuhai` (dragon) |
| `eff10204010` | Kuikudorou — Speed Line | white | `A---` | world | `sen1` (speed-line), `sen2` (speed-line) |
| `eff10208001` | Kagenui — Energy Ribbon & Giant Hand | white, black | `AM--` | world | `c_17_sha_nobi_17` (energy-ribbon), `c_19_sha_hand_19` (giant-hand) |
| `eff10210010` | Ho-ntorein — Scrolling Tube | blue, red, green | `A-T-` | world | 2 nodes |
| `eff10224001` | Bunshindifensu — Jump Burst & Speed Line | yellow, magenta, orange | `AM--` | world | `c_10_jump21` (jump-burst), `c_10_jump23` (jump-burst), `c_20_jump20` (jump-burst), `c_20_jump21` (jump-burst), `c_20_jump22` (jump-burst) |
| `eff10250010` | Madoekusupuresu — Fog Mist & Rain Streaks | red, yellow, blue | `A-T-` | world | `fumikiri00` (fog-mist), `fumikiri01` (fog-mist), `fumikiri02` (fog-mist), `fumikiri_down` (fog-mist), `fumikiri_down1` (fog-mist) |
| `eff10250011` | Madoekusupuresu — Scrolling Tube | red, orange, yellow | `A-T-` | world | `scroll` (scrolling-tube) |
| `eff10252010` | Pa-fekuto Tower — Scrolling Tube | red, orange, yellow | `A-TP` | world | `scroll` (scrolling-tube) |
| `eff10270001` | Go-tou Heaven — Light Glow & Impact Burst | magenta | `AMT-` | world | `_00_g_light_16` (light-glow), `_00_g_light_17` (light-glow), `_05_imp_30` (impact-burst), `_10_g_ray_19cut` (slash-cut), `_40_ray_b20cut` (slash-cut) |
| `eff10305001` | Kaunta-Strike — Energy Ribbon & Energy Aura | cyan, yellow, blue | `AMT-` | world | `a_24_obi4` (energy-ribbon), `c_16_ball_aura2` (energy-aura), `c_17_ball_aura1` (energy-aura), `c_24_obi3` (energy-ribbon) |
| `eff10307001` | Triple Defense — Energy Pillar & Energy Sphere | yellow, red, magenta | `AMT-` | world | `cylinder_fb_19` (energy-pillar), `sphere_fb_17te` (energy-sphere), `sphere_fb_18te` (energy-sphere), `ball_line_16` (speed-line) |
| `eff10318001` | Kira-Blade — Motion Trail & Energy Aura | cyan, blue, magenta | `AMT-` | world | `_01_kiseki_33` (motion-trail), `_10_aura_1920` (energy-aura), `_25_sonic_31` (sonic-wave), `_40_brade_1618` (blade), `_41_blade_16` (blade) |
| `eff10323002` | Mugen The Hand — Speed Line & Impact Flash | cyan, blue, yellow | `AMT-` | world | `a3_bg_whiteline` (speed-line), `a4_bg_white` (impact-flash), `b_bck_hands_kari` (giant-hand), `d_hand_null` (giant-hand), `hand24` (giant-hand) |
| `eff10323003` | Mugen The Hand — Magic Circle & Light Glow | yellow, red, magenta | `AMT-` | world | `b2_circle1` (magic-circle), `c2_circle1` (magic-circle), `c2_light1_2` (light-glow), `c3_line1_2` (speed-line), `c4_light1_2` (light-glow) |
| `eff10324001` | DokonjouCatch — Energy Cone & Impact Flash | red, yellow, orange | `AMT-` | world | `cone1` (energy-cone), `n_hit_2` (impact-flash), `cone` (energy-cone), `p_hit_03` (impact-flash), `q_hit_01` (impact-flash) |
| `eff10329011` | Beast Fang — Speed Line | red, orange | `A-T-` | world | `a_w00_sen` (speed-line) |
| `eff10331001` | BunshinBlock — Motion Trail & Halo Dome | yellow, orange, red | `AMT-` | world | `_01_kiseki_5_16` (motion-trail), `_01_kiseki_6_17` (motion-trail), `_02_kiseki_5_18` (motion-trail), `_02_kiseki_6_19` (motion-trail), `_03_kiseki_7_21` (motion-trail) |
| `eff10343002` | Procyon Net — Energy Aura & Speed Line | blue, green, cyan | `AMT-` | world | `ball_aura` (energy-aura), `e_line_set_01` (speed-line), `tri_line_01` (speed-line), `tri_line_04` (speed-line), `e_line_set_02` (speed-line) |
| `eff10344010` | Fist of Justice — Scrolling Tube | red, orange, yellow | `A-T-` | world | `scroll` (scrolling-tube) |
| `eff10345001` | Ba-nauto — Flame & Speed Line | yellow, red, orange | `AMT-` | world | `c_17_fire6` (flame), `c_18_fire5` (flame), `c_20_line1` (speed-line), `c_20_line2` (speed-line), `c_20_line5` (speed-line) |
| `eff10351010` | Hammer of Wrath — Scrolling Tube | red, orange, yellow | `A-T-` | world | `scroll` (scrolling-tube) |
| `eff10360010` | Bigusupaida- — Speed Line | blue, red, cyan | `AM--` | world | `e10_sen` (speed-line) |
| `eff10360011` | Bigusupaida- — Speed Line | blue, red, cyan | `AM--` | world | `e11_sen` (speed-line) |
| `eff10361002` | Garati-n — Energy Aura & Flash Burst | cyan, green, yellow | `AMT-` | world | `a_baura1` (energy-aura), `hflash1` (flash-burst), `hflash2` (flash-burst), `hflash3` (flash-burst), `hflash4` (flash-burst) |
| `eff10372001` | Ji Endo — Explosion & Particle Sparks | blue, yellow, magenta | `AMT-` | world | `_10_bomb` (explosion), `_10_tubu_24` (particle-sparks), `_11_tubu_24` (particle-sparks), `_12_tubu_24` (particle-sparks), `_13_tubu_24` (particle-sparks) |
| `eff10406001` | Tiger Storm — Energy Aura & Speed Line | yellow, red, orange | `AMT-` | world | `a_bodyaura1_1` (energy-aura), `b1_senpu11a` (speed-line), `b2_senpu13a` (speed-line), `b3_senpu12a` (speed-line), `b4_senpu11b` (speed-line) |
| `eff10418010` | Paladin Strike — Speed Line | blue, green | `AMT-` | world | 2 nodes |
| `eff10422001` | Bakunetsu Screw — Flame & Motion Trail | red, yellow, orange | `AMTP` | world | `g1_framebar1` (flame), `g2_kiseki2` (motion-trail), `g4_framebar2` (flame), `g5_framehit1_2` (flame) |
| `eff10431001` | Double Jo- — Beast Jaw & Impact Flash | red, magenta, cyan | `AMT-` | world | `_20_jawB1_47` (beast-jaw), `_21_jawA1_46` (beast-jaw), `_22_jawB2_45` (beast-jaw), `_23_jawA2_44` (beast-jaw), `_30_hit_28` (impact-flash) |
| `eff10434001` | Ka-dobaStar — Light Glow & Impact Flash | cyan, blue, yellow | `AMT-` | world | `_01_light_20` (light-glow), `_01_light_21` (light-glow), `_01_light_22` (light-glow), `_01_light_23` (light-glow), `_01_light_24` (light-glow) |
| `eff10999010` | 技tesuto1 — Creature Head & Beast Jaw | blue, red, cyan | `A---` | world | `head` (creature-head), `jaw` (beast-jaw), `jaw_1` (beast-jaw) |
| `eff13080001` | Match Event (130800) — Impact Flash & Motion Trail | yellow, orange | `AMT-` | world | `hit_30` (impact-flash), `hit_31` (impact-flash), `hit_32` (impact-flash), `kiseki_16_2` (motion-trail), `kiseki_18_2` (motion-trail) |
| `eff40000001` | Route of Sky — Speed Line | white | `AMT-` | screen-2D | `line2` (speed-line) |
| `eff40000101` | Box Lock Defense — Impact Flash & Scrolling Tube | cyan, blue | `AMT-` | screen-2D | `c_sidewhite1` (impact-flash), `c_sidewhite2` (impact-flash), `g_bluescroll` (scrolling-tube), `i_allwhite` (impact-flash), `x1_line1` (speed-line) |
| `eff40000501` | Invincible Lance — Energy Cone | cyan, green | `AMT-` | player-attached | `k1_cone7_2` (energy-cone), `k2_cone3` (energy-cone), `k2_cone4` (energy-cone), `k3_cone7_3` (energy-cone), `m_cone3_5` (energy-cone) |
| `eff40001002` | Emperor Road — Speed Line | white | `AMT-` | screen-2D | `g_lines1` (speed-line), `g_lines2` (speed-line) |
| `eff40001401` | Saint Flash — Scrolling Tube & Light Glow | yellow, red | `AMT-` | screen-2D | `e_scroll1_1` (scrolling-tube), `g_scroll2_1` (scrolling-tube), `i_highlight1_1` (light-glow), `i_highlight1_2` (light-glow), `k_highlight2_1` (light-glow) |

## Impacts, Hit Flashes & Explosions (186)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff00000100` | Keeper / Inazuma Hit Flash | yellow, cyan, magenta | `AM--` | world | 2 nodes |
| `eff00000200` | Common Hit Impact Spark | yellow, magenta | `AM--` | world | 2 nodes |
| `eff00000500` | Common Kick Impact Burst | red, yellow, orange | `AM--` | world | 9 nodes |
| `eff01200010` | Basic Action (12000) — Impact Flash & Core Glow | yellow, orange, red | `AM--` | world | `_40_hit_22` (impact-flash), `_50_sin_31` (core-glow) |
| `eff02000001` | Shoot — Impact Flash | orange, yellow, red | `AM--` | world | `c_31_hit1` (impact-flash) |
| `eff02100001` | Catch — Shockwave Ring & Impact Flash | cyan, green | `AM--` | world | `a1_ring1` (shockwave-ring), `e1_hit` (impact-flash), `g1_ring2` (shockwave-ring) |
| `eff02101001` | Punching — Shockwave Ring & Impact Flash | orange, yellow, red | `AM--` | world | `a2_ring3` (shockwave-ring), `c1_hit1` (impact-flash) |
| `eff03000001` | Basic Catch (30000) — Shockwave Ring & Impact Flash | orange, yellow, red | `AM--` | world | `a2_ring3` (shockwave-ring), `c1_hit1` (impact-flash), `e_kick` (kick-burst) |
| `eff07100001` | Basic Duel (71000) — Shockwave Ring & Impact Flash | yellow, orange, cyan | `AM--` | world | `a1_ring1` (shockwave-ring), `a2_ring3` (shockwave-ring), `c1_hit1` (impact-flash), `e1_hit` (impact-flash), `g1_ring2` (shockwave-ring) |
| `eff07101001` | Basic Duel (71010) — Impact Flash | cyan, green, yellow | `AMT-` | world | `b1_29_hit4` (impact-flash), `e1_hit31_5` (impact-flash), `e1_hit32_2` (impact-flash), `f1_28_hit6` (impact-flash), `f1_30_hit7` (impact-flash) |
| `eff10000101` | Act 100001 (100001) — Impact Flash & Shockwave Ring | cyan, blue, green | `AMT-` | world | `c_18_bul_hit4` (impact-flash), `c_19_bul_ring8` (shockwave-ring) |
| `eff10000102` | Act 100001 (100001) — Impact Flash & Shockwave Ring | magenta, blue, red | `AMT-` | world | `c_18_pur_hit3` (impact-flash), `c_19_pur_ring7` (shockwave-ring) |
| `eff10000103` | Act 100001 (100001) — Impact Flash & Shockwave Ring | yellow, red, orange | `AMT-` | world | `c_18_red_hit2` (impact-flash), `c_19_red_ring6` (shockwave-ring) |
| `eff10000104` | Act 100001 (100001) — Impact Flash & Shockwave Ring | green, lime, red | `AMT-` | world | `c_18_gre_hit5` (impact-flash), `c_19_gre_ring9` (shockwave-ring) |
| `eff10001001` | Twin Boost — Impact Flash & Kick Burst | yellow, orange, red | `AMTP` | world | `kick_eff_hit2` (impact-flash), `kick_h_2_1_18` (kick-burst), `kick_h_2_2_19` (kick-burst), `z_hit1_f21` (impact-flash), `z_hit_light_22` (light-glow) |
| `eff10002001` | Fire Tornado — Energy Aura & Fire Vortex | yellow, red, orange | `AM-P` | world | `a_aura1_null_cns` (energy-aura), `fuzu_1` (fire-vortex), `fuzu_1_1` (fire-vortex), `fuzu_1_2` (fire-vortex), `fuzu_3_1` (fire-vortex) |
| `eff10005001` | Dragon Crash — Energy Aura & Impact Flash | cyan, blue, green | `AMT-` | world | `_11_d_aura_19` (energy-aura), `_60_hit_20` (impact-flash), `_61_hit_20` (impact-flash), `_70_hit_21` (impact-flash), `_71_hit_21` (impact-flash) |
| `eff10006001` | Gurene-doShot — Impact Flash & Core Glow | cyan, blue, green | `AMT-` | world | `_80_hit_25` (impact-flash), `_81_hit_26` (impact-flash), `_30_sin_19` (core-glow), `_31_sin_20` (core-glow), `_30_sin_21` (core-glow) |
| `eff10007001` | Death Zone — Kick Burst & Energy Aura | blue, purple, yellow | `AMT-` | world | `_00_kick_h_18` (kick-burst), `_01_kick_h_19` (kick-burst), `_02_kick_h_20` (kick-burst), `_10_triaura_31` (energy-aura), `_16_aura_boll` (energy-aura) |
| `eff10008001` | Phantom Shoot — Impact Flash | blue, magenta, purple | `AMT-` | world | `_0080_hit_20` (impact-flash), `_0081_hit_19` (impact-flash), `_0090_hit_sin_18` (impact-flash), `_0091_hit_sin_17` (impact-flash), `_0092_hit_sin_16` (impact-flash) |
| `eff10010001` | Meteor Ataku — Core Glow & Halo Dome | yellow, red, orange | `AMT-` | world | `_50_sin_20` (core-glow), `_70_sin_21` (core-glow), `_87_kasa_f21` (halo-dome), `_88_kasa_b16` (halo-dome), `_90_star_dum2` (star-particle) |
| `eff10011001` | Snake Shot — Impact Flash & Serpent | cyan, green, red | `AMT-` | world | `_05_hit_16` (impact-flash) |
| `eff10013001` | SuiseiShoot — Impact Flash & Star Particle | cyan, yellow, green | `AMT-` | world | `hit1` (impact-flash), `hit2` (impact-flash), `z_star1_1` (star-particle), `z_star1_2` (star-particle), `z_star1_3` (star-particle) |
| `eff10014001` | Rolling Kick — Smoke Puff & Wind Gust | cyan, yellow, orange | `AMT-` | world | `_10_smo_16` (smoke-puff), `_11_smo_17` (smoke-puff), `_12_smo_18` (smoke-puff), `_13_smo_19` (smoke-puff), `_14_smo_20` (smoke-puff) |
| `eff10015001` | BunshinShoot — Speed Line & Kick Burst | yellow, magenta, red | `AMT-` | world | `_40_line_16` (speed-line), `_41_line_17` (speed-line), `_42_line_18` (speed-line), `_43_line_19` (speed-line), `_44_line_20` (speed-line) |
| `eff10016001` | DainamaitoShoot — Flame & Explosion | yellow, red, orange | `AMT-` | world | `a_ballfire2_1` (flame), `a_ballfire2_2` (flame), `b_firetele1` (flame), `c_ballfire1_1` (flame), `c_ballfire1_2` (flame) |
| `eff10018001` | Spiral Shot — Impact Flash & Speed Line | yellow, magenta, red | `AMT-` | world | `_00_hit_eff` (impact-flash), `hit_16` (impact-flash), `_40_rasen_oya` (speed-line), `_50_rasen_oya1` (speed-line), `_50_rasen_oya2` (speed-line) |
| `eff10023001` | Condor Daibu — Energy Aura & Impact Flash | yellow, cyan, green | `AMT-` | world | `aura` (energy-aura), `aura_16` (energy-aura), `aura_17` (energy-aura), `aura_18` (energy-aura), `b_hit1` (impact-flash) |
| `eff10027001` | RifurekutobaStar — Impact Flash & Smoke Puff | red, orange, yellow | `AMT-` | world | `_10_hit_16` (impact-flash), `_10_hit_17` (impact-flash), `_10_hit_18` (impact-flash), `_40_smoke_21` (smoke-puff), `_41_smoke_22` (smoke-puff) |
| `eff10028001` | Kunfu-hedo — Energy Aura & Smoke Puff | red, yellow, magenta | `AMT-` | world | `aura` (energy-aura), `aura1_1` (energy-aura), `aura2_1` (energy-aura), `aura2_2` (energy-aura), `aura2_3` (energy-aura) |
| `eff10032001` | Ta-zanKick — Impact Flash & Core Glow | cyan, yellow, orange | `AMT-` | world | `_15_hit_28` (impact-flash), `_15_hit_29` (impact-flash), `_40_hit_22` (impact-flash), `_50_sin_31` (core-glow), `_90_line_17` (speed-line) |
| `eff10034001` | Dragon Tornado — Energy Aura & Motion Trail | cyan, red, blue | `AMT-` | world | `_10_aura_29` (energy-aura), `_20_kiseki_28` (motion-trail), `_21_kiseki_30` (motion-trail), `_30_sin_27` (core-glow), `_35_disc_24` (energy-disc) |
| `eff10035010` | Tsuchidaruma — Shatter Burst | red, orange, yellow | `A---` | world | `t_break` (shatter-burst), `t_break1` (shatter-burst), `t_break10` (shatter-burst), `t_break2` (shatter-burst), `t_break4` (shatter-burst) |
| `eff10036001` | Flame Nokazamidori — Energy Sphere & Impact Flash | yellow, orange, cyan | `AMT-` | world | `sphere1_1` (energy-sphere), `sphere1_2` (energy-sphere), `sphere2_1` (energy-sphere), `sphere2_2` (energy-sphere), `l_hit1_1` (impact-flash) |
| `eff10037001` | Inazuma Break — Kick Burst & Thunderbolt | purple, yellow, blue | `AMT-` | world | `_00_kick_h_16` (kick-burst), `_01_kick_h_17` (kick-burst), `_02_kick_h_18` (kick-burst), `_11_thunder_23` (thunderbolt), `_12_thunder_24` (thunderbolt) |
| `eff10039001` | 皇帝Penguin 2 No. — Ice Crystal & Motion Trail | yellow, orange, magenta | `AMT-` | world | `_11_ice2_16` (ice-crystal), `_11_ice2_17` (ice-crystal), `_11_ice2_18` (ice-crystal), `_20_kiseki_16` (motion-trail), `_21_kiseki_17` (motion-trail) |
| `eff10041001` | KorodoraShoot — Lightning & Impact Flash | yellow, orange, magenta | `AMT-` | world | `_00_kami_25` (lightning), `_00_kami_26` (lightning), `_00_kami_27` (lightning), `_00_kami_28` (lightning), `_10_kami_25` (lightning) |
| `eff10042001` | Dark Tornado — Energy Aura & Fire Vortex | blue, yellow, orange | `AM-P` | world | `a_aura1_null_cns` (energy-aura), `fuzu_1` (fire-vortex), `fuzu_1_1` (fire-vortex), `fuzu_1_2` (fire-vortex), `fuzu_3_1` (fire-vortex) |
| `eff10050002` | Meteor Blade — Impact Flash | magenta, yellow, blue | `AMT-` | world | `z_47_white_01` (impact-flash) |
| `eff10052001` | Tokachiefubonba- — Energy Aura & Sand Cloud | yellow, orange, red | `AM--` | world | `aura_12` (energy-aura), `aura_13` (energy-aura), `aura_14` (energy-aura), `ball_aura_null2` (energy-aura), `n_ball_aura_1` (energy-aura) |
| `eff10055001` | Double Gurene-do — Creature Tail & Energy Aura | cyan, blue, green | `AMT-` | world | `_10_tail_24` (creature-tail), `_05_auralast_20` (energy-aura), `_06_aura_20` (energy-aura), `_10_aura_17` (energy-aura), `_30_2hit_23` (impact-flash) |
| `eff10057001` | Reboryu-shonV — Impact Flash & Boulder | yellow, red, orange | `AMT-` | world | `_60_hit_25` (impact-flash), `_70_g_rock_29` (boulder), `_72_g_smo_28` (smoke-puff), `_73_g_smo_24` (smoke-puff), `_74_smo_25` (smoke-puff) |
| `eff10058001` | Abisegeri — Impact Flash & Impact Burst | yellow, orange, cyan | `AMT-` | world | `b_abise_hit` (impact-flash), `c_abise_impact` (impact-burst), `d_abise_sonic` (sonic-wave), `e_abisse_aura` (energy-aura), `e_abisse_aura2` (energy-aura) |
| `eff10059001` | Dragon Cannon — Impact Flash & Energy Aura | yellow, red, orange | `AMT-` | world | `hit_pos1` (impact-flash), `hit1` (impact-flash), `x_aura_01` (energy-aura), `x_aura_02_01` (energy-aura), `z_aura_02` (energy-aura) |
| `eff10062001` | 皇帝Penguin 1 No. — Impact Flash & Core Glow | yellow, red, orange | `AMT-` | world | `_00_hit_con` (impact-flash), `_00_sin_25` (core-glow), `_05_hit_32` (impact-flash), `_00_hit_con1` (impact-flash), `_96_sin_25` (core-glow) |
| `eff10062002` | 皇帝Penguin 1 No. — Impact Flash & Smoke Puff | red, yellow, orange | `AMT-` | world | `_58_ahit_30` (impact-flash), `_60_smo_16` (smoke-puff), `_61_smo_17` (smoke-puff), `_62_smo_19` (smoke-puff), `_63_smo_18` (smoke-puff) |
| `eff10066001` | Gunguniru — Spark & Star Particle | blue, purple, magenta | `AMT-` | world | `b1_space` (spark), `c1_star` (star-particle), `c2_star` (star-particle), `c3_star` (star-particle), `c4_star` (star-particle) |
| `eff10068002` | Dragon Grand — Impact Burst & Scattered Debris | yellow, red, green | `AMT-` | world | `_00_impact_31` (impact-burst), `_15_chiri_20` (scattered-debris), `_16_chiri_20` (scattered-debris), `_40_smoke_2328` (smoke-puff), `_41_smo_5_27` (smoke-puff) |
| `eff10074001` | JanpinguThunder — Smoke Puff & Jump Burst | cyan, blue, yellow | `AMT-` | world | `a_smoke` (smoke-puff), `b_jump` (jump-burst), `c_impact` (impact-burst), `c_impact1` (impact-burst), `b_disc` (energy-disc) |
| `eff10077001` | Batafuraidori-mu — Impact Flash & Energy Disc | yellow, magenta, red | `AMT-` | world | `c_Gsmash_hit` (impact-flash), `c_Gsmash_hit1` (impact-flash), `disc` (energy-disc), `disc3` (energy-disc), `disc5` (energy-disc) |
| `eff10080001` | Mega NeCrash — Sparkle & Impact Burst | yellow, orange, red | `AMT-` | world | `_10_kira_16` (sparkle), `_20_impact_17` (impact-burst), `_20_impact_18` (impact-burst), `_20_impact_19` (impact-burst), `_60_aura_22` (energy-aura) |
| `eff10081001` | Twin Boost F — Kick Burst & Impact Burst | yellow, red, purple | `AMTP` | world | `a02_kick_h1` (kick-burst), `a03_impact_16` (impact-burst), `a_frame01_1` (flame), `b_frame02_1` (flame), `c_frame03_1` (flame) |
| `eff10082001` | Double Tornado — Impact Flash & Core Glow | blue, red, orange | `AMTP` | world | `_41_bhit_30` (impact-flash), `_42_fhit_31` (impact-flash), `_50_f_sin_28` (core-glow), `_11_fuzu_21` (fire-vortex), `_35_fuzu_16` (fire-vortex) |
| `eff10084001` | SekyuritiShot — Energy Ribbon & Energy Orb | yellow, magenta, red | `AMT-` | world | `c_16_obi4` (energy-ribbon), `c_17_obi3` (energy-ribbon), `c_19_obi2` (energy-ribbon), `c_21_obi1` (energy-ribbon), `c_21_tama5` (energy-orb) |
| `eff10084002` | SekyuritiShot — Energy Disc & Impact Flash | yellow, red, magenta | `AMT-` | world | `c_16_discA_1` (energy-disc), `c_16_discA_6` (energy-disc), `c_16_discA_7` (energy-disc), `c_16_discA_8` (energy-disc), `c_16_discB_1` (energy-disc) |
| `eff10086001` | Space Penguin — Spark & Kick Burst | blue, cyan, purple | `AMT-` | world | `_00_space_ball_3` (spark), `_01_kick_1617` (kick-burst), `_02_kick_1617` (kick-burst), `_11_ice1_f18` (ice-crystal), `_11_ice1_f31` (ice-crystal) |
| `eff10087001` | Waiba-nCrash — Energy Disc & Impact Burst | cyan, blue, green | `AMT-` | world | `a_disc5` (energy-disc), `b_impact_01` (impact-burst), `b_impact_02` (impact-burst), `h_a_wy_light` (light-glow), `b_aura_01` (energy-aura) |
| `eff10090001` | Dark Phoenix — Phoenix & Shockwave Ring | blue, purple, magenta | `AMT-` | world | `_10_phenix_24` (phoenix), `_15_phenix_25` (phoenix), `_30_ring_16` (shockwave-ring), `_50_phenix_2930` (phoenix), `d_phenix_u_29` (phoenix) |
| `eff10091001` | Triple Bu-suto — Impact Flash & Creature Tail | yellow, orange, red | `AMT-` | world | `_05_hit1_18` (impact-flash), `_06_hit2_20` (impact-flash), `_07_hit3_27` (impact-flash), `_07_hit3_28` (impact-flash), `_08_tail_26` (creature-tail) |
| `eff10092001` | Neo Galaxy — Energy Disc & Impact Burst | cyan, yellow, blue | `AMT-` | world | `c_disc_a` (energy-disc), `c_disc_b` (energy-disc), `c_disc_c` (energy-disc), `c_disc_d` (energy-disc), `d_disc_a1` (energy-disc) |
| `eff10093001` | AsarutoShoot — Ground Impact & Impact Flash | yellow, red, orange | `AMT-` | world | `_00_ground_16` (ground-impact), `_00_ground_31` (ground-impact), `_00_hit_32` (impact-flash), `_01_ahit_30` (impact-flash), `_01_smo_16` (smoke-puff) |
| `eff10098001` | Fire Blizzard — Impact Flash & Energy Pillar | yellow, red, cyan | `AMT-` | world | `_30_white` (impact-flash), `_30_white1` (impact-flash), `b_cylinder2` (energy-pillar), `b_cylinder3` (energy-pillar), `c_impact1` (impact-burst) |
| `eff10106001` | Heat Takuru — Flame & Impact Flash | red, yellow, orange | `AM--` | world | `_010_hit_fire` (flame), `_010_hit_f1` (impact-flash), `_010_hit_f2` (impact-flash), `_010_hit_fire_ro` (flame), `sphere` (energy-sphere) |
| `eff10107001` | JiguzaguSpark — Impact Flash & Spark | cyan, yellow, green | `AMT-` | world | `hit1` (impact-flash), `hit_teri1` (impact-flash), `roadsub_spa1` (spark), `roadsub_spa2` (spark), `roadsub_spa3` (spark) |
| `eff10110001` | Super Arumajiro — Impact Flash & Smoke Puff | yellow, orange, red | `AM--` | world | `_00_hit_18` (impact-flash), `_02_hit_16` (impact-flash), `_02_hit_17` (impact-flash), `_15_smo_27` (smoke-puff), `_20_smo_26` (smoke-puff) |
| `eff10114001` | Boost Glider — Energy Aura & Energy Pillar | yellow, red, magenta | `AMT-` | world | `bodyaura` (energy-aura), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `bodyaura1` (energy-aura), `cylinder5` (energy-pillar) |
| `eff10127001` | NininSun Kyaku — Impact Flash & Speed Line | yellow, orange, red | `AMT-` | world | `_00_hit_18` (impact-flash), `_02_hit_17` (impact-flash), `_90_hit_28` (impact-flash), `_90_hit_29` (impact-flash), `_90_hit_34` (impact-flash) |
| `eff10128001` | O-roradoriburu — Energy Pillar & Impact Flash | blue, cyan | `AMT-` | world | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `e_white_out` (impact-flash) |
| `eff10131001` | Fu-sengamu — Explosion & Smoke Puff | magenta, red, orange | `AM--` | world | `bubble_bom_01` (explosion), `smoke_20` (smoke-puff), `smoke_21` (smoke-puff), `smoke_22` (smoke-puff), `smoke_23` (smoke-puff) |
| `eff10133001` | Arumajirosa-kasu — Impact Flash & Core Glow | yellow, orange, red | `AM--` | world | `_90_hit_28` (impact-flash), `_95_hit_30` (impact-flash), `_99_sin_31` (core-glow), `smoke_1` (smoke-puff), `smoke_10` (smoke-puff) |
| `eff10134001` | Judge Through 2 — Smoke Puff & Impact Burst | yellow, orange, red | `AMT-` | world | `c_31_smoke4` (smoke-puff), `c_32_smoke3` (smoke-puff), `c_33_smoke` (smoke-puff), `c_34_smoke1` (smoke-puff), `c_35_smoke2` (smoke-puff) |
| `eff10137001` | Aikidou — Wave & Smoke Puff | magenta, yellow, red | `AMT-` | world | `c_16_wave3` (wave), `c_21_smoke6` (smoke-puff), `c_22_smoke5` (smoke-puff), `c_23_smoke4` (smoke-puff), `c_24_smoke2` (smoke-puff) |
| `eff10138001` | Mogurashafuru — Smoke Puff & Impact Burst | red, yellow, orange | `AM--` | world | `c_10_smoke3` (smoke-puff), `c_11_smoke2` (smoke-puff), `c_12_smoke1` (smoke-puff), `c_20_smoke1` (smoke-puff), `c_21_smoke1` (smoke-puff) |
| `eff10141001` | Meteor Shawa- — Star Particle & Explosion | red, yellow, orange | `AMT-` | world | `_01_star_16test1` (star-particle), `_05_bom_21` (explosion), `_06_bom_22` (explosion), `_07_bom_23` (explosion), `_12_bom_19` (explosion) |
| `eff10143001` | Ribonshawa- — Impact Flash & Sparkle | magenta, red, yellow | `AMT-` | world | `c_Gsmash_hit` (impact-flash), `c_Gsmash_hit1` (impact-flash), `n_a_kirakira` (sparkle), `y_Gsmash_sonic6` (sonic-wave), `y_Gsmash_sonic7` (sonic-wave) |
| `eff10148001` | Kangaru-Kick — Impact Burst & Kick Burst | yellow, red, magenta | `AMT-` | world | `_00_impact_21s` (impact-burst), `_01_kick_b_22` (kick-burst), `_02_kick_f_23` (kick-burst), `_20_smo_16` (smoke-puff), `_20_smo_17` (smoke-puff) |
| `eff10149001` | NarakuDrop — Jump Burst & Impact Flash | yellow, orange, red | `AMT-` | world | `_71_jump_26` (jump-burst), `a_hit` (impact-flash), `e_cylinder2` (energy-pillar), `f_cylinder4` (energy-pillar), `f_z_hit1_0` (impact-flash) |
| `eff10150001` | Shiza-su Bomb — Smoke Puff & Explosion | red, orange, yellow | `AMT-` | world | `a2_smokeshu1` (smoke-puff), `h1_bom_rotpos` (explosion), `h1_bomb00` (explosion), `h1_bomb01` (explosion), `h1_bomb02` (explosion) |
| `eff10151002` | Ji Ikarosu — Winged Spirit & Flash Burst | cyan, blue | `AMT-` | world | `icarus_A_l` (winged-spirit), `icarus_A_r` (winged-spirit), `c_flash3` (flash-burst), `y_sun_position` (solar-orb), `c_flash2` (flash-burst) |
| `eff10154001` | Biguka-do — Light Glow & Kick Burst | yellow, cyan, orange | `AMT-` | world | `_00_light_16` (light-glow), `_14_kick_b_21` (kick-burst), `_15_kick_f_20` (kick-burst), `_52_smoke_18` (smoke-puff), `_53_smoke_22` (smoke-puff) |
| `eff10157002` | Eko-Ball — Jump Burst & Energy Pillar | yellow, cyan, orange | `AMT-` | world | `x_jump1` (jump-burst), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder16` (energy-pillar) |
| `eff10158001` | Raia-Shot — Kick Burst & Shockwave Ring | cyan, blue, orange | `AMT-` | world | `_00_kick_16` (kick-burst), `_00_ring_21` (shockwave-ring), `_10_disc_24` (energy-disc), `_15_sin_17` (core-glow), `_16_disc_25cut1` (slash-cut) |
| `eff10160001` | Judge Through 3 — Impact Burst & Impact Flash | red, orange, yellow | `AMT-` | world | `a_47_impact1` (impact-burst), `a_47_impact2` (impact-burst), `a_hit` (impact-flash), `cone` (energy-cone), `cone1` (energy-cone) |
| `eff10161001` | Doguran — Kick Burst & Smoke Puff | yellow, orange, red | `AMT-` | world | `_00_kick_17` (kick-burst), `_00_kick_18` (kick-burst), `_04_smo_20` (smoke-puff), `_05_smo_19` (smoke-puff), `_06_smo_21` (smoke-puff) |
| `eff10165001` | Devil Ball — Energy Disc & Impact Flash | blue, yellow, orange | `AMT-` | world | `disc1` (energy-disc), `disc_2` (energy-disc), `hit_01` (impact-flash), `hit_02` (impact-flash), `kiseki_0` (motion-trail) |
| `eff10204001` | Kuikudorou — Kick Burst & Smoke Puff | yellow, red, cyan | `AM--` | world | `_10_kick_1617` (kick-burst), `kick_h1_16` (kick-burst), `kick_h1_17` (kick-burst), `kick_h1_18` (kick-burst), `_20_smoke` (smoke-puff) |
| `eff10210001` | Ho-ntorein — Smoke Puff & Sand Cloud | orange, yellow, red | `AMT-` | world | `_00_smo_25` (smoke-puff), `_00_smo_26` (smoke-puff), `_00_smo_27` (smoke-puff), `_00_smo_28` (smoke-puff), `_00_smo_29` (smoke-puff) |
| `eff10211001` | Hurricane Arrow — Vortex & Wind Gust | cyan, yellow, orange | `AMT-` | world | `_00_storm` (vortex), `_00_wind_31` (wind-gust), `_01_wind_25` (wind-gust), `_11_cut_air_16` (slash-cut), `_23_c_storm_22` (vortex) |
| `eff10212001` | Supiningukato — Core Glow & Energy Aura | cyan, green, yellow | `AMT-` | world | `_10_sin_21` (core-glow), `_20_sin_22` (core-glow), `_10_aura_16` (energy-aura), `_10_aura_17` (energy-aura), `_20_smo_16` (smoke-puff) |
| `eff10214001` | Onryou — Flash Burst & Giant Hand | blue, purple, magenta | `AMT-` | world | `b_flash` (flash-burst), `b_flash1` (flash-burst), `x_hand1` (giant-hand), `x_hand2` (giant-hand), `y_hand_null2` (giant-hand) |
| `eff10216001` | Kagomekagome — Impact Flash & Smoke Puff | yellow, orange, red | `AM--` | world | `_05_hit_26` (impact-flash), `_06_hit_25` (impact-flash), `_07_hit_24` (impact-flash), `_10_smo_30` (smoke-puff), `_20_smo_26` (smoke-puff) |
| `eff10221001` | Ushironoshoumen — Energy Pillar & Afterimage Slash | yellow, green, magenta | `AMT-` | world | `_10_cylinder_31` (energy-pillar), `_20_cylinder_16` (energy-pillar), `_30_cylinder_17` (energy-pillar), `_20_zanzou` (afterimage-slash), `_30_sen_31` (speed-line) |
| `eff10224001` | Bunshindifensu — Jump Burst & Speed Line | yellow, magenta, orange | `AM--` | world | `c_10_jump21` (jump-burst), `c_10_jump23` (jump-burst), `c_20_jump20` (jump-burst), `c_20_jump21` (jump-burst), `c_20_jump22` (jump-burst) |
| `eff10225001` | Block Sa-kasu — Creature Tail & Energy Disc | yellow, red, orange | `AMT-` | world | `a_bc_tailsmoke1` (creature-tail), `a_bc_tailsmoke2` (creature-tail), `a_disc` (energy-disc), `b_disc` (energy-disc), `last_smoke_null` (smoke-puff) |
| `eff10230001` | Dual Storm — Tornado & Vortex | red, orange, yellow | `AMT-` | world | `n_tornade3_2` (tornado), `o_tornade1_1` (tornado), `p_torcore1_1` (vortex), `q_tornade1_2` (tornado), `r_wind1` (wind-gust) |
| `eff10231001` | JaiantoSpin — Smoke Puff & Stone | yellow, red, magenta | `AMT-` | world | `_20_smo_test1` (smoke-puff), `_77_stone_31` (stone), `_78_stone_1` (stone), `_78_stone_2` (stone), `_78_stone_3` (stone) |
| `eff10232001` | Feikubonba- — Explosion & Flash Burst | yellow, red, orange | `AM--` | world | `_10_bom` (explosion), `_10_expls_23` (explosion), `_20_expls_24` (explosion), `_30_expls_25` (explosion), `_40_flash_26` (flash-burst) |
| `eff10232010` | Feikubonba- — Explosion & Flame | red, orange | `A---` | world | `bom` (explosion), `bomber` (explosion), `p_fire` (flame) |
| `eff10233002` | Borukeinokato — Core Glow & Boulder | yellow, red, orange | `AMT-` | world | `_39_gro_sin_b_17` (core-glow), `_61_rock_b_26` (boulder), `_62_rock_b_27` (boulder), `_63_rock_b_28` (boulder), `_64_rock_b_29` (boulder) |
| `eff10236001` | PuraNet Shield — Spark & Shockwave | magenta, blue, purple | `AMT-` | world | `a_space` (spark), `b_ashock6` (shockwave), `b_c_sphere5` (energy-sphere), `b_sphere4` (energy-sphere), `b_sphere7` (energy-sphere) |
| `eff10239002` | No-esukeipu — Sonic Wave & Impact Flash | yellow, green, orange | `AM--` | world | `a_Gsmash_sonic6` (sonic-wave), `c_90_hit_28` (impact-flash), `c_95_hit_30` (impact-flash), `smoke_10` (smoke-puff), `smoke_11` (smoke-puff) |
| `eff10241002` | Asuteroidoberuto — Impact Burst | yellow, red, orange | `AMT-` | world | `z_47_impact1` (impact-burst) |
| `eff10243001` | PurofairuZone — Ground Impact & Explosion | green, red, yellow | `AMT-` | world | `_00_ground_25tes` (ground-impact), `_30_ground_29` (ground-impact), `_70_bom_204` (explosion), `expls_21` (explosion), `expls_22` (explosion) |
| `eff10245001` | Ro-doro-ratakuru — Smoke Puff & Energy Aura | blue, red, magenta | `AMT-` | world | `smoke_1` (smoke-puff), `smoke_11` (smoke-puff), `smoke_12` (smoke-puff), `smoke_13` (smoke-puff), `smoke_14` (smoke-puff) |
| `eff10247001` | Igunaitosuti-ru — Jump Burst & Energy Disc | red, yellow, orange | `AMT-` | world | `a_jump` (jump-burst), `y_disc` (energy-disc), `f_bodyframe2` (flame), `f_bodyframe8` (flame) |
| `eff10251001` | Furo-zunsuti-ru — Jump Burst & Ice Crystal | cyan, yellow, orange | `AMT-` | world | `a_jump` (jump-burst), `h_ice_block1` (ice-crystal), `h_ice_block2` (ice-crystal), `h_ice_block3` (ice-crystal), `h_ice_block4` (ice-crystal) |
| `eff10252001` | Pa-fekuto Tower — Smoke Puff & Energy Orb | cyan, blue, green | `AMT-` | world | `c_21_smoke5` (smoke-puff), `d_22_tama1` (energy-orb), `d_23_tama2` (energy-orb), `e_impact2` (impact-burst), `e_impact3` (impact-burst) |
| `eff10254002` | Snow Angel — Wind Gust & Kick Burst | yellow, orange | `AMT-` | world | `a_wind12_1` (wind-gust), `u_kick1` (kick-burst), `u_kick2` (kick-burst), `v_wind01_1` (wind-gust), `v_wind02_1` (wind-gust) |
| `eff10263001` | Vacuum Demon (Shinkuuma) — Impact Flash | blue, cyan, yellow | `AMT-` | world | `z_47_white1` (impact-flash) |
| `eff10265001` | Rolling Suraido — Smoke Puff & Kick Burst | yellow, red, orange | `AMT-` | world | `_30_smo_sc_25` (smoke-puff), `_40_smo_16` (smoke-puff), `_41_smo_17` (smoke-puff), `_42_smo_18` (smoke-puff), `_43_smo_19` (smoke-puff) |
| `eff10300001` | God Hand — Giant Hand & Energy Aura | yellow, orange, magenta | `AMT-` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand), `aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10300002` | God Hand — Giant Hand & Energy Aura | cyan, green, blue | `AMT-` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand), `aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10301001` | Pawa-Shield — Impact Flash & Kick Burst | yellow, magenta, orange | `AMT-` | world | `kick_eff_hit1` (impact-flash), `kick_h_1_27` (kick-burst), `kick_h_2_28` (kick-burst), `x_hit2_22` (impact-flash), `x_hit3_23` (impact-flash) |
| `eff10306001` | Go-ruzurashi — Sonic Wave & Impact Flash | cyan, yellow, red | `AMT-` | world | `_03_sonic_31` (sonic-wave), `_05_sonic_30` (sonic-wave), `_10_hit_16` (impact-flash), `_10_hit_17` (impact-flash), `_11_hit_19` (impact-flash) |
| `eff10308001` | Puresha-Punch — Smoke Puff & Kick Burst | yellow, cyan, red | `AMT-` | world | `kem_1_pose` (smoke-puff), `kem_1_01_31` (smoke-puff), `kem_1_02_30` (smoke-puff), `kem_1_03_31` (smoke-puff), `kem_1_04_31` (smoke-puff) |
| `eff10312001` | Makiwarichopu — Speed Line & Kick Burst | yellow, cyan, green | `AMT-` | world | `_00_line_16` (speed-line), `_00_line_17` (speed-line), `_10_kick_18` (kick-burst), `_11_kick_19` (kick-burst), `_15_hit_28` (impact-flash) |
| `eff10314001` | Rocket Kobushi — Impact Flash & Energy Aura | yellow, orange, cyan | `AMT-` | world | `_00_hit1` (impact-flash), `_10_aura1` (energy-aura), `_10_aura_25` (energy-aura), `_11_aura_24` (energy-aura), `_20_aura_27` (energy-aura) |
| `eff10318001` | Kira-Blade — Motion Trail & Energy Aura | cyan, blue, magenta | `AMT-` | world | `_01_kiseki_33` (motion-trail), `_10_aura_1920` (energy-aura), `_25_sonic_31` (sonic-wave), `_40_brade_1618` (blade), `_41_blade_16` (blade) |
| `eff10319001` | TsunamiWall — Core Glow & Impact Flash | cyan, yellow, green | `AMT-` | world | `_60_sin_18` (core-glow), `_70_hit_23` (impact-flash), `_71_hit_24` (impact-flash), `_70_sin_16` (core-glow), `_80_kiseki_30` (motion-trail) |
| `eff10320001` | Explosive Punch — Impact Flash & Flash Burst | yellow, orange, magenta | `AMT-` | world | `_20_hit_16` (impact-flash), `_26_flashs_1` (flash-burst), `_26_flashs_2` (flash-burst), `_28_flashs_2` (flash-burst), `_28_flashs_3` (flash-burst) |
| `eff10321001` | Majin The Hand — Energy Aura & Lightning | yellow, cyan, orange | `AMT-` | world | `_01_aura_17` (energy-aura), `_05_aura_18` (energy-aura), `_10_aura_16` (energy-aura), `_20_kami_24` (lightning), `_21_kami_25` (lightning) |
| `eff10321002` | Majin The Hand — Energy Aura & Lightning | cyan, blue, yellow | `AMT-` | world | `_01_aura_17` (energy-aura), `_05_aura_18` (energy-aura), `_10_aura_16` (energy-aura), `_20_kami_24` (lightning), `_21_kami_25` (lightning) |
| `eff10323001` | Mugen The Hand — Energy Pillar & Giant Hand | yellow, orange, red | `AMT-` | world | `cylinder10` (energy-pillar), `cylinder11` (energy-pillar), `cylinder12` (energy-pillar), `cylinder7` (energy-pillar), `cylinder8` (energy-pillar) |
| `eff10323002` | Mugen The Hand — Speed Line & Impact Flash | cyan, blue, yellow | `AMT-` | world | `a3_bg_whiteline` (speed-line), `a4_bg_white` (impact-flash), `b_bck_hands_kari` (giant-hand), `d_hand_null` (giant-hand), `hand24` (giant-hand) |
| `eff10324001` | DokonjouCatch — Energy Cone & Impact Flash | red, yellow, orange | `AMT-` | world | `cone1` (energy-cone), `n_hit_2` (impact-flash), `cone` (energy-cone), `p_hit_03` (impact-flash), `q_hit_01` (impact-flash) |
| `eff10327001` | Chabudaigaeshi — Smoke Puff & Impact Burst | yellow, red, orange | `AMT-` | world | `b_smoke1` (smoke-puff), `c_smoke1` (smoke-puff), `ca_smoke3` (smoke-puff), `d_smoke1` (smoke-puff), `e_smoke1` (smoke-puff) |
| `eff10328001` | Kaenhousha — Smoke Puff & Flame | red, yellow, orange | `AMT-` | world | `e_smoke1` (smoke-puff), `f_ballframe2` (flame), `f_ballframe3` (flame), `f_ballframe4` (flame), `i_hit1` (impact-flash) |
| `eff10329001` | Beast Fang — Wind Gust & Claw Slash | yellow, green, orange | `AMT-` | world | `v_wind_01` (wind-gust), `v_wind_01_ab` (wind-gust), `v_wind_01_a` (wind-gust), `v_wind_01_b` (wind-gust), `v_wind_02` (wind-gust) |
| `eff10330001` | Drill Sumasha- — Energy Aura & Giant Hand | cyan, yellow, red | `AMT-` | world | `_10_aura_18` (energy-aura), `_10_aura_con1920` (energy-aura), `_30_hand_con16` (giant-hand), `_10_aura_16` (energy-aura), `_17_aura_31` (energy-aura) |
| `eff10333001` | Surashuneiru — Impact Flash & Impact Burst | yellow, purple, cyan | `AMT-` | world | `c_52_hit2` (impact-flash), `c_52_hit4` (impact-flash), `c_54_impact2` (impact-burst), `c_70_isi` (rock-debris), `c_71_isi1` (rock-debris) |
| `eff10334001` | Dual Smash — Dragon & Electric Spark | yellow, cyan, red | `AMT-` | world | `a_Gsmash_ryuhai1` (dragon), `b_a_spark_03` (electric-spark), `b_s_spark_01` (electric-spark), `b_s_spark_02` (electric-spark), `b_s_spark_03` (electric-spark) |
| `eff10335001` | Double Rocket — Impact Burst & Energy Aura | yellow, orange, red | `AMT-` | world | `_15_imp_17` (impact-burst), `_15_imp_18` (impact-burst), `_20_aura_25` (energy-aura), `_21_aura_24` (energy-aura), `_23_aura_26` (energy-aura) |
| `eff10337001` | Suwandaibu — Earth Clod & Impact Flash | yellow, red, orange | `AMT-` | world | `_01_soil_31` (earth-clod), `_10_hit_18` (impact-flash), `_20_aura_20` (energy-aura), `_20_aura_21` (energy-aura), `_24_imp_23` (impact-burst) |
| `eff10338002` | God Hand Triple — Smoke Puff & Impact Flash | magenta, cyan, red | `AMT-` | world | `_70_smoke2` (smoke-puff), `w_hit1` (impact-flash), `x_hit5` (impact-flash), `x_hit6` (impact-flash) |
| `eff10343002` | Procyon Net — Energy Aura & Speed Line | blue, green, cyan | `AMT-` | world | `ball_aura` (energy-aura), `e_line_set_01` (speed-line), `tri_line_01` (speed-line), `tri_line_04` (speed-line), `e_line_set_02` (speed-line) |
| `eff10344003` | Fist of Justice — Giant Hand & Spark | yellow, orange, magenta | `AMT-` | world | `d_hand_cns1` (giant-hand), `g_spak1` (spark), `g_spak2` (spark), `g_spak3` (spark), `g_spak4` (spark) |
| `eff10346001` | Ice Block — Energy Disc & Impact Burst | cyan, yellow, green | `AMT-` | world | `a_disc` (energy-disc), `a_disc1` (energy-disc), `b_impact3` (impact-burst), `ice_wind1` (wind-gust), `ice_wind2` (wind-gust) |
| `eff10349002` | Act 103490 (103490) — Impact Flash | yellow, magenta, orange | `AMT-` | world | `x_hit5` (impact-flash) |
| `eff10351001` | Hammer of Wrath — Giant Hand & Electric Spark | yellow, orange, red | `AMT-` | world | `f1_hand1_1` (giant-hand), `g1_spark1` (electric-spark), `g2_spark2` (electric-spark), `g3_spark3` (electric-spark), `g4_spark4` (electric-spark) |
| `eff10354002` | Maou the Hand — Impact Flash & Shockwave Ring | yellow, orange, cyan | `AMT-` | world | `x2_hit1` (impact-flash), `x3_hit2` (impact-flash), `y2_ring1` (shockwave-ring), `z2_flash` (flash-burst) |
| `eff10361002` | Garati-n — Energy Aura & Flash Burst | cyan, green, yellow | `AMT-` | world | `a_baura1` (energy-aura), `hflash1` (flash-burst), `hflash2` (flash-burst), `hflash3` (flash-burst), `hflash4` (flash-burst) |
| `eff10365001` | Sutinga- — Smoke Puff & Energy Aura | green, yellow, cyan | `AMT-` | world | `a1_smoke1` (smoke-puff), `b_ball_aura1_01` (energy-aura), `c_ball_aura1_02` (energy-aura), `d_ring1` (shockwave-ring), `d_ring2` (shockwave-ring) |
| `eff10368002` | Haiborute-ji — Impact Flash & Lightning Bolt | blue, cyan, yellow | `AMT-` | world | `_10_hit_18` (impact-flash), `_40_inaR1_26` (lightning-bolt), `_41_inaR2_27` (lightning-bolt), `_42_inaL1_26` (lightning-bolt), `_43_inaL2_27` (lightning-bolt) |
| `eff10370002` | Electric Trap — Lightning Bolt & Smoke Puff | blue, cyan, orange | `AMT-` | world | `_10_ina_17` (lightning-bolt), `_11_ina_18` (lightning-bolt), `_12_ina_19` (lightning-bolt), `_15_smo_20` (smoke-puff), `_16_smo_21` (smoke-puff) |
| `eff10373001` | Ni-doruHammer — Impact Flash & Smoke Puff | cyan, blue, yellow | `AMT-` | world | `a_hit1` (impact-flash), `a1_smoke1` (smoke-puff), `b_ball_aura1_01` (energy-aura), `c_ball_aura1_02` (energy-aura), `c_hit_null` (impact-flash) |
| `eff10373002` | Ni-doruHammer — Shockwave Ring & Impact Flash | cyan, blue, yellow | `AMT-` | world | `d_d_ring1` (shockwave-ring), `d_ring2` (shockwave-ring), `d_ring3` (shockwave-ring), `u_hit_null1` (impact-flash), `u_hit_1` (impact-flash) |
| `eff10401001` | Excalibur — Jump Burst & Kick Burst | yellow, red, orange | `AMT-` | world | `g_jumpsmoke2` (jump-burst), `g_jumpsmoke3` (jump-burst), `h_kick1` (kick-burst) |
| `eff10401002` | Excalibur — Mist Aura & Shockwave Ring | orange, yellow, green | `AMT-` | world | `c_moya1` (mist-aura), `g_ring` (shockwave-ring), `a1_smoke2` (smoke-puff), `b_flash1` (flash-burst), `c_tails1` (creature-tail) |
| `eff10402001` | HeruFire — Impact Burst & Solar Orb | red, yellow, orange | `AMT-` | world | `_00_impact_21s1` (impact-burst), `q_28_sun0_2` (solar-orb), `s_29_sun2_3` (solar-orb), `a_28_sun0_1` (solar-orb), `c_29_sun1_1` (solar-orb) |
| `eff10404001` | TatsumakiDrop — Impact Flash & Vortex Swirl | yellow, cyan, orange | `AMT-` | world | `b_17_hit5` (impact-flash), `b_17_hit6` (impact-flash), `c_27_uzu3` (vortex-swirl), `d_40_uzu1` (vortex-swirl) |
| `eff10407002` | Dragon Slayer — Dragon & Impact Burst | blue, cyan, red | `AMT-` | world | `c_drg_sl_smoke1` (dragon), `d_drg_sl_smoke1` (dragon), `d_drg_sl_smoke2` (dragon), `e_drg_sl_smoke` (dragon), `f_drg_sl_smoke` (dragon) |
| `eff10409001` | 皇帝Penguin 3 No. — Smoke Puff & Impact Flash | yellow, orange | `AMT-` | world | `_11_smo_f17` (smoke-puff), `_12_smo_f17` (smoke-puff), `_13_smo_b17` (smoke-puff), `_14_smo_17` (smoke-puff), `_16_smo_f20` (smoke-puff) |
| `eff10413001` | Strike Samba — Impact Flash | lime, green, yellow | `AMT-` | world | `c_19_white7` (impact-flash) |
| `eff10418001` | Paladin Strike — Flash Burst & Shockwave Ring | magenta, red, green | `AM--` | world | `flash_dummy` (flash-burst), `flash_null` (flash-burst), `b_flashball1` (flash-burst), `c_ring3` (shockwave-ring), `c_ring4` (shockwave-ring) |
| `eff10419001` | Banana Shoot — Impact Flash & Energy Disc | yellow, magenta, orange | `AMT-` | world | `c_31_hit1` (impact-flash), `disc` (energy-disc), `disc1` (energy-disc), `g_tornado` (tornado) |
| `eff10423001` | Mirage Shoot — Impact Flash & Solar Orb | yellow, orange, red | `AMT-` | world | `c_17_hit3` (impact-flash), `c_18_sun_m5` (solar-orb), `c_39_suna5` (solar-orb) |
| `eff10428001` | Brave Shot — Impact Flash | cyan, blue, yellow | `AMT-` | world | `c_18_white6` (impact-flash) |
| `eff10432011` | EferuDrive — Flash Burst | red, orange, yellow | `AMT-` | world | `neon_flash5` (flash-burst) |
| `eff10433001` | SuRing Shot — Kick Burst & Impact Flash | yellow, red, orange | `AMT-` | world | `_02_kick_23_tx09` (kick-burst), `_11_hit_17_tx01` (impact-flash), `_25_sin_16_tx02` (core-glow), `_25_sin_17_tx02` (core-glow), `_30_imp_19_tx03` (impact-burst) |
| `eff10434001` | Ka-dobaStar — Light Glow & Impact Flash | cyan, blue, yellow | `AMT-` | world | `_01_light_20` (light-glow), `_01_light_21` (light-glow), `_01_light_22` (light-glow), `_01_light_23` (light-glow), `_01_light_24` (light-glow) |
| `eff10435001` | 皇帝Penguin X — Impact Flash & Core Glow | red, orange, yellow | `AMT-` | world | `_00_hit_con` (impact-flash), `_00_sin_25` (core-glow), `_05_hit_32` (impact-flash), `_00_hit_con1` (impact-flash), `_96_sin_25` (core-glow) |
| `eff10435002` | 皇帝Penguin X — Impact Flash & Smoke Puff | red | `AMT-` | world | `_58_ahit_30` (impact-flash), `_60_smo_16` (smoke-puff), `_61_smo_17` (smoke-puff), `_62_smo_19` (smoke-puff), `_63_smo_18` (smoke-puff) |
| `eff10440002` | Shadow Rei — Energy Disc & Flash Burst | magenta, green | `AMT-` | world | `c_disc` (energy-disc), `c_disc1` (energy-disc), `flash03` (flash-burst), `flash04` (flash-burst), `y_light` (light-glow) |
| `eff10441001` | MakishimamuFire — Ground Crater & Fire Vortex | red, orange, yellow | `AMT-` | world | `a1_egure_` (ground-crater), `a_fuzu` (fire-vortex), `b_fuzu` (fire-vortex), `c_fuzu` (fire-vortex), `d_fuzu` (fire-vortex) |
| `eff10443001` | Death Rain — Energy Disc & Explosion | red, orange, yellow | `AMT-` | world | `_00_disc5` (energy-disc), `_11_bom_s_17` (explosion), `_12_bom_t_18` (explosion), `_13_bom_t_19` (explosion), `_14_bom_s_23` (explosion) |
| `eff10443002` | Death Rain — Light Ray & Core Glow | red, orange, yellow | `AMT-` | world | `_51_ray2_r_20` (light-ray), `_51_ray_r_20new` (light-ray), `_52_sin_25` (core-glow), `_53_ray2_s_21` (light-ray), `_53_ray_s_21new` (light-ray) |
| `eff10444001` | Death Spear — Flame & Impact Flash | red, yellow, orange | `AMT-` | world | `a_fire1_1` (flame), `a_fire2_1` (flame), `p_hit2` (impact-flash) |
| `eff10445001` | Death Break — Energy Pillar & Energy Disc | red, yellow, magenta | `AMT-` | world | `a_cylinder_1` (energy-pillar), `a_cylinder_3` (energy-pillar), `a_cylinder_4` (energy-pillar), `a_cylinder_6` (energy-pillar), `b_disc` (energy-disc) |
| `eff10998003` | The Crest (Mod) — Impact Burst | red, yellow, orange | `AM--` | world | `imp0` (impact-burst), `imp1` (impact-burst), `imp2` (impact-burst) |
| `eff13024001` | Match Event (130240) — Impact Flash | yellow, orange, red | `AM--` | world | `hit_2` (impact-flash) |
| `eff13034001` | Match Event (130340) — Impact Flash | yellow, orange, red | `AM--` | world | `c_31_hit1` (impact-flash) |
| `eff13064001` | Match Event (130640) — Impact Flash & Particle Sparks | yellow, orange, red | `AM--` | world | `hit` (impact-flash), `hit_2` (impact-flash), `tubu1` (particle-sparks), `tubu10` (particle-sparks), `tubu11` (particle-sparks) |
| `eff13070001` | Match Event (130700) — Impact Flash & Smoke Puff | yellow, orange, red | `AM--` | world | `c_31_hit1` (impact-flash), `smoke_19` (smoke-puff), `smoke_7` (smoke-puff), `smoke_11` (smoke-puff), `smoke_18` (smoke-puff) |
| `eff13080001` | Match Event (130800) — Impact Flash & Motion Trail | yellow, orange | `AMT-` | world | `hit_30` (impact-flash), `hit_31` (impact-flash), `hit_32` (impact-flash), `kiseki_16_2` (motion-trail), `kiseki_18_2` (motion-trail) |
| `eff40000101` | Box Lock Defense — Impact Flash & Scrolling Tube | cyan, blue | `AMT-` | screen-2D | `c_sidewhite1` (impact-flash), `c_sidewhite2` (impact-flash), `g_bluescroll` (scrolling-tube), `i_allwhite` (impact-flash), `x1_line1` (speed-line) |
| `eff40000102` | Box Lock Defense — Impact Flash | yellow, red, orange | `AM--` | player-attached | `a_hit_s1` (impact-flash), `b_hit_s2` (impact-flash), `c_hit_s3` (impact-flash), `d_hit_l1` (impact-flash) |
| `eff40000301` | Absolute Knights — Flash Burst & Shockwave | cyan, green | `AM--` | screen-2D | `a_flash1` (flash-burst), `a_flash2` (flash-burst), `b1_shock1` (shockwave), `h_flash3` (flash-burst) |
| `eff40000403` | Perfect Zone Press — Impact Flash & Particle Sparks | yellow, red | `AM--` | screen-2D | `hit3_1` (impact-flash), `hit3_2` (impact-flash), `z_tubu3` (particle-sparks) |
| `eff40000404` | Perfect Zone Press — Impact Flash & Particle Sparks | yellow, red | `AM--` | screen-2D | `hit4_1` (impact-flash), `hit4_2` (impact-flash), `z_tubu4` (particle-sparks) |
| `eff40000602` | Andes Antlion — Impact Flash | yellow, red, orange | `AM--` | player-attached | `d_hit_l2` (impact-flash) |
| `eff40000701` | Ghost Lock — Wind Gust & Mist Aura | yellow, blue, red | `AMT-` | world | `a_wind12_1` (wind-gust), `a_wind13_1` (wind-gust), `c_wind12_2` (wind-gust), `c_wind13_2` (wind-gust), `f_bmoya3` (mist-aura) |
| `eff40001101` | Catenaccio Counter — Afterimage Slash & Impact Flash | yellow, red | `AMT-` | screen-2D | `a1_zanzo1` (afterimage-slash), `x1_whiteall` (impact-flash), `y1_whites1` (impact-flash), `y1_whites2` (impact-flash), `z1_whitebar1` (impact-flash) |
| `eff40001102` | Catenaccio Counter — Impact Flash | yellow, red, orange | `AMT-` | screen-2D | `d_hit_l2` (impact-flash) |
| `eff40001601` | Slow Time — Magic Circle & Flash Burst | cyan, purple, blue | `AM--` | screen-2D | `b_circle1` (magic-circle), `b_circle2` (magic-circle), `b_circle4` (magic-circle), `b_circle5` (magic-circle), `b_circle6` (magic-circle) |
| `eff40001701` | Quick Time — Magic Circle & Shockwave Ring | yellow, orange, red | `AM--` | screen-2D | `b1_circle2` (magic-circle), `b3_ring2` (shockwave-ring), `b8_circle8` (magic-circle), `b9_circle9` (magic-circle), `c_flashs_1` (flash-burst) |
| `eff40001801` | Dancing Ball Escape — Shockwave Ring & Flash Burst | magenta, yellow | `AM--` | screen-2D | `c_ring1_1` (shockwave-ring), `c_ring1_2` (shockwave-ring), `c_ring2_1` (shockwave-ring), `c_ring2_2` (shockwave-ring), `v_flash` (flash-burst) |

## Auras, Energy Spheres & Pillars (201)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff01000101` | Basic Action (10001) — Energy Pillar | yellow, orange, red | `AM--` | world | `z_cylinder6` (energy-pillar) |
| `eff01002101` | Basic Action (10021) — Energy Pillar | yellow, orange, red | `AM--` | world | `z_cylinder6` (energy-pillar) |
| `eff01100101` | Basic Action (11001) — Energy Pillar & Smoke Puff | orange, yellow, red | `AM--` | world | `a_cylinder6` (energy-pillar) |
| `eff01102101` | Basic Action (11021) — Energy Pillar & Smoke Puff | orange, yellow, red | `AM--` | world | `a_cylinder6` (energy-pillar) |
| `eff01200010` | Basic Action (12000) — Impact Flash & Core Glow | yellow, orange, red | `AM--` | world | `_40_hit_22` (impact-flash), `_50_sin_31` (core-glow) |
| `eff01200110` | Basic Action (12001) — 3D Effect | green, cyan | `AM--` | world | 5 nodes |
| `eff02001001` | Ru-puShoot — Energy Pillar | orange, yellow, red | `AM--` | world | `cylinder6` (energy-pillar) |
| `eff02002001` | Volley Shoot — Primary VFX | orange, yellow, red | `AM--` | world | 2 nodes |
| `eff02003001` | Hedingu — Primary VFX | orange, yellow, red | `AM--` | world | 2 nodes |
| `eff07000001` | Basic Duel (70000) — 3D Effect | yellow, orange, red | `AM--` | world | 5 nodes |
| `eff10000001` | Inazuma Drop — Electric Spark & Energy Ribbon | blue, cyan, yellow | `AMT-` | world | `_00_spark1` (electric-spark), `_00_spark2` (electric-spark), `_01_obi_2` (energy-ribbon), `_01_obi_3` (energy-ribbon), `_02_spark1` (electric-spark) |
| `eff10003001` | HyakuretsuShot — Energy Pillar | yellow, magenta, red | `AM--` | world | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar) |
| `eff10004001` | Inazuma No. 1 — Energy Pillar & Spark | yellow, orange, magenta | `AMT-` | world | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `za_spa1` (spark), `za_spa2` (spark) |
| `eff10005001` | Dragon Crash — Energy Aura & Impact Flash | cyan, blue, green | `AMT-` | world | `_11_d_aura_19` (energy-aura), `_60_hit_20` (impact-flash), `_61_hit_20` (impact-flash), `_70_hit_21` (impact-flash), `_71_hit_21` (impact-flash) |
| `eff10006001` | Gurene-doShot — Impact Flash & Core Glow | cyan, blue, green | `AMT-` | world | `_80_hit_25` (impact-flash), `_81_hit_26` (impact-flash), `_30_sin_19` (core-glow), `_31_sin_20` (core-glow), `_30_sin_21` (core-glow) |
| `eff10007001` | Death Zone — Kick Burst & Energy Aura | blue, purple, yellow | `AMT-` | world | `_00_kick_h_18` (kick-burst), `_01_kick_h_19` (kick-burst), `_02_kick_h_20` (kick-burst), `_10_triaura_31` (energy-aura), `_16_aura_boll` (energy-aura) |
| `eff10009001` | Hawk Shot — Shockwave Ring & Core Glow | yellow, magenta, red | `AMT-` | world | `_30_ring_28` (shockwave-ring), `_32_ring_29` (shockwave-ring), `_34_ring_30` (shockwave-ring), `_75_sin_20` (core-glow), `_90_sin_16` (core-glow) |
| `eff10010001` | Meteor Ataku — Core Glow & Halo Dome | yellow, red, orange | `AMT-` | world | `_50_sin_20` (core-glow), `_70_sin_21` (core-glow), `_87_kasa_f21` (halo-dome), `_88_kasa_b16` (halo-dome), `_90_star_dum2` (star-particle) |
| `eff10014001` | Rolling Kick — Smoke Puff & Wind Gust | cyan, yellow, orange | `AMT-` | world | `_10_smo_16` (smoke-puff), `_11_smo_17` (smoke-puff), `_12_smo_18` (smoke-puff), `_13_smo_19` (smoke-puff), `_14_smo_20` (smoke-puff) |
| `eff10015001` | BunshinShoot — Speed Line & Kick Burst | yellow, magenta, red | `AMT-` | world | `_40_line_16` (speed-line), `_41_line_17` (speed-line), `_42_line_18` (speed-line), `_43_line_19` (speed-line), `_44_line_20` (speed-line) |
| `eff10020001` | Cross Drive — Energy Aura & Motion Trail | yellow, orange, red | `AMT-` | world | `f_bal_aura_cns` (energy-aura), `g1_kiseki` (motion-trail), `ball_aura1` (energy-aura), `h_bal_aura_cns` (energy-aura) |
| `eff10021001` | Kamikakushi — Energy Aura & Smoke Puff | blue, purple, yellow | `AMT-` | world | `bodyaura1` (energy-aura), `bodyaura2` (energy-aura), `bodyaura3` (energy-aura), `e_smoke1` (smoke-puff), `e_smoke2` (smoke-puff) |
| `eff10022001` | SaikoShot — Energy Aura & Energy Pillar | yellow, orange, magenta | `AMT-` | world | `a_aura1` (energy-aura), `a_aura2` (energy-aura), `a_aura3` (energy-aura), `cylinder5` (energy-pillar), `cylinder6` (energy-pillar) |
| `eff10023001` | Condor Daibu — Energy Aura & Impact Flash | yellow, cyan, green | `AMT-` | world | `aura` (energy-aura), `aura_16` (energy-aura), `aura_17` (energy-aura), `aura_18` (energy-aura), `b_hit1` (impact-flash) |
| `eff10025001` | ToraianguruZ — Energy Orb | yellow, orange, red | `AMT-` | world | `c_25_tama1` (energy-orb) |
| `eff10026001` | Dokonjoubato — Energy Aura & Speed Line | yellow, orange, red | `AMT-` | world | `ball_aura_cns1` (energy-aura), `c_25_line1` (speed-line) |
| `eff10028001` | Kunfu-hedo — Energy Aura & Smoke Puff | red, yellow, magenta | `AMT-` | world | `aura` (energy-aura), `aura1_1` (energy-aura), `aura2_1` (energy-aura), `aura2_2` (energy-aura), `aura2_3` (energy-aura) |
| `eff10031001` | BakuTornado — Energy Aura & Flame | cyan, blue, yellow | `AMTP` | world | `_10_aura_cns` (energy-aura), `_10_af_aura_25` (energy-aura), `_11_af_aura_27` (energy-aura), `_12_af_aura_26` (energy-aura), `_15_fire_null1` (flame) |
| `eff10032001` | Ta-zanKick — Impact Flash & Core Glow | cyan, yellow, orange | `AMT-` | world | `_15_hit_28` (impact-flash), `_15_hit_29` (impact-flash), `_40_hit_22` (impact-flash), `_50_sin_31` (core-glow), `_90_line_17` (speed-line) |
| `eff10033001` | God Knows — Core Glow & Energy Aura | magenta, cyan | `AMT-` | world | `_30_sin_17` (core-glow), `_30_sin_18` (core-glow), `_31_aura_19` (energy-aura), `_90_hitray_24` (light-ray), `_94_ray_18` (light-ray) |
| `eff10034001` | Dragon Tornado — Energy Aura & Motion Trail | cyan, red, blue | `AMT-` | world | `_10_aura_29` (energy-aura), `_20_kiseki_28` (motion-trail), `_21_kiseki_30` (motion-trail), `_30_sin_27` (core-glow), `_35_disc_24` (energy-disc) |
| `eff10035001` | Tsuchidaruma — Light Glow & Smoke Puff | yellow, red, magenta | `AM--` | world | `_01_light` (light-glow), `_05_smo_1` (smoke-puff), `_05_smo_2` (smoke-puff), `_05_smo_3` (smoke-puff), `_05_smo_4` (smoke-puff) |
| `eff10036001` | Flame Nokazamidori — Energy Sphere & Impact Flash | yellow, orange, cyan | `AMT-` | world | `sphere1_1` (energy-sphere), `sphere1_2` (energy-sphere), `sphere2_1` (energy-sphere), `sphere2_2` (energy-sphere), `l_hit1_1` (impact-flash) |
| `eff10037001` | Inazuma Break — Kick Burst & Thunderbolt | purple, yellow, blue | `AMT-` | world | `_00_kick_h_16` (kick-burst), `_01_kick_h_17` (kick-burst), `_02_kick_h_18` (kick-burst), `_11_thunder_23` (thunderbolt), `_12_thunder_24` (thunderbolt) |
| `eff10038001` | The Galaxy — Giant Hand & Core Glow | green, yellow, cyan | `AMT-` | world | `_05_hand1620` (giant-hand), `_30_sin_16` (core-glow), `_35_sin_17` (core-glow), `_10_aura_b25` (energy-aura), `_11_aura_f24` (energy-aura) |
| `eff10038002` | The Galaxy — Impact Flash & Energy Aura | red, yellow, orange | `AMT-` | world | `_01_hit_f22` (impact-flash), `_10_aura_b25` (energy-aura), `_11_aura_f24` (energy-aura), `_20_aura_b27` (energy-aura), `_21_aura_f26` (energy-aura) |
| `eff10039002` | 皇帝Penguin 2 No. — Motion Trail & Core Glow | yellow, orange, red | `AMT-` | world | `_61_kiseki_16` (motion-trail), `_61_kiseki_21` (motion-trail), `_62_kiseki_17` (motion-trail), `_63_kiseki_18` (motion-trail), `_64_kiseki_19` (motion-trail) |
| `eff10040001` | The Phoenix — Energy Aura & Motion Trail | red, orange, yellow | `AMT-` | world | `_00_aura_30` (energy-aura), `_00_aura_31` (energy-aura), `_10_kiseki_17` (motion-trail), `_10_kiseki_18` (motion-trail), `_11_kiseki_16` (motion-trail) |
| `eff10043001` | Eternal Blizzard — Mist Aura & Smoke Puff | cyan | `AMT-` | world | `a_moya1` (mist-aura), `f_smoke_dum1` (smoke-puff), `f_smoke0` (smoke-puff), `f_smoke8` (smoke-puff), `f_smoke_dum3` (smoke-puff) |
| `eff10044001` | Bakunetsu Storm — Vortex Swirl & Flame | red, yellow, orange | `AMT-` | world | `b_uzu1_1` (vortex-swirl), `b_uzu2_1` (vortex-swirl), `d_bodyframe1` (flame), `f_bodyframe3` (flame), `h_uzu1_2` (vortex-swirl) |
| `eff10046002` | Death Zone 2 — Energy Aura & Wave | purple, blue, cyan | `AMT-` | world | `c_22_aura` (energy-aura), `c_24_aura` (energy-aura), `c_26_aura1` (energy-aura), `c_27_wave2` (wave), `c_28_ring5` (shockwave-ring) |
| `eff10047001` | Ji Earth — Energy Orb & Shockwave Ring | cyan, green, yellow | `AMT-` | world | `c_17_tama11` (energy-orb), `c_18_ring` (shockwave-ring), `c_20_aura4` (energy-aura), `c_21_line_a1` (speed-line), `c_22_tama` (energy-orb) |
| `eff10047002` | Ji Earth — Energy Orb & Shockwave Ring | orange, red, yellow | `AMT-` | world | `d_17-19_tama10` (energy-orb), `d_17_ring2` (shockwave-ring), `d_17_ring3` (shockwave-ring), `d_18_ring1` (shockwave-ring), `d_31_ring4` (shockwave-ring) |
| `eff10047003` | Ji Earth — Speed Line & Energy Orb | cyan, green | `AMT-` | world | `c_32_line1` (speed-line), `c_33_line2` (speed-line), `c_33_line5` (speed-line), `c_34_line6` (speed-line), `c_34_line9` (speed-line) |
| `eff10049001` | Astro Break — Impact Flash & Scattered Debris | blue, orange, purple | `AMT-` | world | `_00_hit_31` (impact-flash), `_10_chiri_c21` (scattered-debris), `_10_chiri_c22` (scattered-debris), `_15_chiri_c23` (scattered-debris), `_15_chiri_c24` (scattered-debris) |
| `eff10052001` | Tokachiefubonba- — Energy Aura & Sand Cloud | yellow, orange, red | `AM--` | world | `aura_12` (energy-aura), `aura_13` (energy-aura), `aura_14` (energy-aura), `ball_aura_null2` (energy-aura), `n_ball_aura_1` (energy-aura) |
| `eff10055001` | Double Gurene-do — Creature Tail & Energy Aura | cyan, blue, green | `AMT-` | world | `_10_tail_24` (creature-tail), `_05_auralast_20` (energy-aura), `_06_aura_20` (energy-aura), `_10_aura_17` (energy-aura), `_30_2hit_23` (impact-flash) |
| `eff10057001` | Reboryu-shonV — Impact Flash & Boulder | yellow, red, orange | `AMT-` | world | `_60_hit_25` (impact-flash), `_70_g_rock_29` (boulder), `_72_g_smo_28` (smoke-puff), `_73_g_smo_24` (smoke-puff), `_74_smo_25` (smoke-puff) |
| `eff10058001` | Abisegeri — Impact Flash & Impact Burst | yellow, orange, cyan | `AMT-` | world | `b_abise_hit` (impact-flash), `c_abise_impact` (impact-burst), `d_abise_sonic` (sonic-wave), `e_abisse_aura` (energy-aura), `e_abisse_aura2` (energy-aura) |
| `eff10059001` | Dragon Cannon — Impact Flash & Energy Aura | yellow, red, orange | `AMT-` | world | `hit_pos1` (impact-flash), `hit1` (impact-flash), `x_aura_01` (energy-aura), `x_aura_02_01` (energy-aura), `z_aura_02` (energy-aura) |
| `eff10060001` | Dual Strike — Impact Flash & Speed Line | yellow, red, magenta | `AMT-` | world | `_05_hit_16` (impact-flash), `_05_hit_17` (impact-flash), `_10_st_line_16` (speed-line), `_11_st_line_17` (speed-line), `_12_st_line_18` (speed-line) |
| `eff10061001` | Wolf Legend — Jump Burst & Wind Gust | yellow, red, orange | `AMT-` | world | `a_jump_01` (jump-burst), `c_wind_root` (wind-gust), `d_cylinder1` (energy-pillar), `d_cylinder2` (energy-pillar), `d_cylinder3` (energy-pillar) |
| `eff10061002` | Wolf Legend — Crescent Moon & Energy Aura | yellow, red, magenta | `AMT-` | world | `b_moon` (crescent-moon), `c_aura` (energy-aura), `f_impact1` (impact-burst) |
| `eff10062002` | 皇帝Penguin 1 No. — Impact Flash & Smoke Puff | red, yellow, orange | `AMT-` | world | `_58_ahit_30` (impact-flash), `_60_smo_16` (smoke-puff), `_61_smo_17` (smoke-puff), `_62_smo_19` (smoke-puff), `_63_smo_18` (smoke-puff) |
| `eff10064001` | Dokonjoukurabu — Energy Aura & Speed Line | cyan, blue, red | `AMT-` | world | `ball_aura_cns1` (energy-aura), `e_25_line2` (speed-line), `e_25_line3` (speed-line) |
| `eff10065001` | NihyakuretsuShot — Energy Pillar & Energy Disc | yellow, orange, magenta | `AMT-` | world | `_30_cylinder` (energy-pillar), `_50_cylinder2` (energy-pillar), `_70_disc` (energy-disc), `_20_cylinder1` (energy-pillar), `_20_cylinder2` (energy-pillar) |
| `eff10068002` | Dragon Grand — Impact Burst & Scattered Debris | yellow, red, green | `AMT-` | world | `_00_impact_31` (impact-burst), `_15_chiri_20` (scattered-debris), `_16_chiri_20` (scattered-debris), `_40_smoke_2328` (smoke-puff), `_41_smo_5_27` (smoke-puff) |
| `eff10069001` | Tri-Pegasus — Speed Line & Smoke Puff | cyan, blue, green | `AMT-` | world | `_07_line_c1_16` (speed-line), `_07_line_c1_17` (speed-line), `_07_line_c1_18` (speed-line), `_21_smo_c1_28` (smoke-puff), `_25_aura_21` (energy-aura) |
| `eff10069002` | Tri-Pegasus — Core Glow & Shockwave Ring | cyan, blue, green | `AMT-` | world | `_56_sin_25` (core-glow), `_70_ring_21` (shockwave-ring), `_71_ring_20` (shockwave-ring), `_76_hit_29` (impact-flash) |
| `eff10069003` | Tri-Pegasus — Energy Aura | cyan, blue | `AMT-` | world | `_00_aura_c3_31` (energy-aura), `_02_aura_c3_32` (energy-aura) |
| `eff10074001` | JanpinguThunder — Smoke Puff & Jump Burst | cyan, blue, yellow | `AMT-` | world | `a_smoke` (smoke-puff), `b_jump` (jump-burst), `c_impact` (impact-burst), `c_impact1` (impact-burst), `b_disc` (energy-disc) |
| `eff10077001` | Batafuraidori-mu — Impact Flash & Energy Disc | yellow, magenta, red | `AMT-` | world | `c_Gsmash_hit` (impact-flash), `c_Gsmash_hit1` (impact-flash), `disc` (energy-disc), `disc3` (energy-disc), `disc5` (energy-disc) |
| `eff10079001` | Gaia Break — Impact Flash & Speed Line | red, magenta, yellow | `AMT-` | world | `a_16_white1` (impact-flash), `c_16_line2` (speed-line), `c_16_smoke1` (smoke-puff), `c_17_smoke2` (smoke-puff), `c_18_light_a1` (light-glow) |
| `eff10080001` | Mega NeCrash — Sparkle & Impact Burst | yellow, orange, red | `AMT-` | world | `_10_kira_16` (sparkle), `_20_impact_17` (impact-burst), `_20_impact_18` (impact-burst), `_20_impact_19` (impact-burst), `_60_aura_22` (energy-aura) |
| `eff10082001` | Double Tornado — Impact Flash & Core Glow | blue, red, orange | `AMTP` | world | `_41_bhit_30` (impact-flash), `_42_fhit_31` (impact-flash), `_50_f_sin_28` (core-glow), `_11_fuzu_21` (fire-vortex), `_35_fuzu_16` (fire-vortex) |
| `eff10082002` | Double Tornado — Halo Dome & Speed Line | red, blue, cyan | `AM--` | world | `_10_fkasa_16` (halo-dome), `_11_bkasa_17` (halo-dome), `_40_fline_18` (speed-line), `_53_bline_21` (speed-line), `_75_fsin_30` (core-glow) |
| `eff10084001` | SekyuritiShot — Energy Ribbon & Energy Orb | yellow, magenta, red | `AMT-` | world | `c_16_obi4` (energy-ribbon), `c_17_obi3` (energy-ribbon), `c_19_obi2` (energy-ribbon), `c_21_obi1` (energy-ribbon), `c_21_tama5` (energy-orb) |
| `eff10086002` | Space Penguin — Motion Trail & Core Glow | blue, cyan, yellow | `AMT-` | world | `_61_kiseki_b16` (motion-trail), `_61_kiseki_f21` (motion-trail), `_62_kiseki_b17` (motion-trail), `_63_kiseki_f18ne` (motion-trail), `_66_kiseki_b20` (motion-trail) |
| `eff10087001` | Waiba-nCrash — Energy Disc & Impact Burst | cyan, blue, green | `AMT-` | world | `a_disc5` (energy-disc), `b_impact_01` (impact-burst), `b_impact_02` (impact-burst), `h_a_wy_light` (light-glow), `b_aura_01` (energy-aura) |
| `eff10088001` | Waiba-nBlizzard — Jump Burst & Fog Mist | cyan, blue, yellow | `AMT-` | world | `a_jump` (jump-burst), `b_kiri5` (fog-mist), `c_wy_light` (light-glow), `a_smoke0` (smoke-puff), `a_smoke8` (smoke-puff) |
| `eff10091001` | Triple Bu-suto — Impact Flash & Creature Tail | yellow, orange, red | `AMT-` | world | `_05_hit1_18` (impact-flash), `_06_hit2_20` (impact-flash), `_07_hit3_27` (impact-flash), `_07_hit3_28` (impact-flash), `_08_tail_26` (creature-tail) |
| `eff10092002` | Neo Galaxy — Energy Disc & Slash Arc | yellow, orange, red | `AMT-` | world | `f_disc_b1` (energy-disc), `f_disc_b2` (energy-disc), `g_disc` (energy-disc), `i_disc_c` (energy-disc), `a_disc` (energy-disc) |
| `eff10093002` | AsarutoShoot — Smoke Puff & Core Glow | yellow, red, orange | `AMT-` | world | `_52_smo_16te` (smoke-puff), `_53_b_sin_25` (core-glow), `_53_c_kasa_26` (halo-dome), `_54_smo_24` (smoke-puff), `_62_smo_19te` (smoke-puff) |
| `eff10095001` | Mega Tonhedo — Lightning Bolt & Light Glow | yellow, magenta, orange | `AMT-` | world | `_10_ina_18` (lightning-bolt), `_10_ina_19` (lightning-bolt), `_10_ina_20` (lightning-bolt), `_10_ina_21` (lightning-bolt), `_10_ina_22` (lightning-bolt) |
| `eff10096001` | TsuutenkakuShoot — Energy Aura | blue, cyan | `AMT-` | world | `x_16_ball_aura5` (energy-aura), `x_25_ball_aura4` (energy-aura), `x_26_ball_aura6` (energy-aura), `x_27_ball_aura3` (energy-aura), `x_47_ball_aura4` (energy-aura) |
| `eff10097001` | Northern Impact — Energy Pillar & Fog Mist | cyan, blue, green | `AMT-` | world | `e_cylinder` (energy-pillar), `f_cylinder` (energy-pillar), `c_kiri100` (fog-mist), `c_kiri101` (fog-mist), `d_kiri101` (fog-mist) |
| `eff10098001` | Fire Blizzard — Impact Flash & Energy Pillar | yellow, red, cyan | `AMT-` | world | `_30_white` (impact-flash), `_30_white1` (impact-flash), `b_cylinder2` (energy-pillar), `b_cylinder3` (energy-pillar), `c_impact1` (impact-burst) |
| `eff10099001` | Crossfire — Energy Pillar & Energy Disc | blue, red, cyan | `AMT-` | world | `b_cylinder` (energy-pillar), `c_disc_a3` (energy-disc), `c_disc_a4` (energy-disc), `d_disc_a1` (energy-disc), `d_disc_a2` (energy-disc) |
| `eff10103001` | Illusion Ball — Energy Aura | white, gray | `AM--` | world | `aura_01_1` (energy-aura), `aura_01_2` (energy-aura), `aura_02_1` (energy-aura), `aura_02_2` (energy-aura), `aura_03_1` (energy-aura) |
| `eff10105001` | Jigokuguruma — Smoke Puff & Energy Sphere | yellow, magenta, green | `AMT-` | world | `c_16_smoke1` (smoke-puff), `c_17_smoke2` (smoke-puff), `c_18_smoke2` (smoke-puff), `c_19_smoke3` (smoke-puff), `c_20_smoke3` (smoke-puff) |
| `eff10106001` | Heat Takuru — Flame & Impact Flash | red, yellow, orange | `AM--` | world | `_010_hit_fire` (flame), `_010_hit_f1` (impact-flash), `_010_hit_f2` (impact-flash), `_010_hit_fire_ro` (flame), `sphere` (energy-sphere) |
| `eff10108001` | Tamanoripiero — Smoke Puff & Energy Orb | red, yellow, orange | `AM--` | world | `smoke_16` (smoke-puff), `smoke_18` (smoke-puff), `smoke_19` (smoke-puff), `smoke_17` (smoke-puff), `smoke_22` (smoke-puff) |
| `eff10109001` | Noroi — Smoke Puff & Energy Aura | blue, red, purple | `AMT-` | world | `_010_smoke` (smoke-puff), `_020_smoke1` (smoke-puff), `_020_smoke2` (smoke-puff), `_020_smoke3` (smoke-puff), `_020_smoke4` (smoke-puff) |
| `eff10110001` | Super Arumajiro — Impact Flash & Smoke Puff | yellow, orange, red | `AM--` | world | `_00_hit_18` (impact-flash), `_02_hit_16` (impact-flash), `_02_hit_17` (impact-flash), `_15_smo_27` (smoke-puff), `_20_smo_26` (smoke-puff) |
| `eff10114001` | Boost Glider — Energy Aura & Energy Pillar | yellow, red, magenta | `AMT-` | world | `bodyaura` (energy-aura), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `bodyaura1` (energy-aura), `cylinder5` (energy-pillar) |
| `eff10117001` | Kamaitachi — Wind Gust & Energy Pillar | green, cyan, blue | `AMT-` | world | `a_windtube1` (wind-gust), `a_windtube2` (wind-gust), `a_windtube3` (wind-gust), `c_round_wind0` (wind-gust), `c_round_wind2` (wind-gust) |
| `eff10124001` | Maboroshidoriburu — Light Glow & Mist Aura | cyan, blue | `AMT-` | world | `_05_light_23` (light-glow), `_30_moya_25` (mist-aura), `_30_moya_26` (mist-aura), `_30_moya_27` (mist-aura), `_30_moya_28` (mist-aura) |
| `eff10128001` | O-roradoriburu — Energy Pillar & Impact Flash | blue, cyan | `AMT-` | world | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `e_white_out` (impact-flash) |
| `eff10129001` | Hitoriwantsu- — Motion Trail & Energy Sphere | yellow, red, orange | `AMT-` | world | `b_kiseki_set` (motion-trail), `b_kiseki_4` (motion-trail), `b_kiseki_5` (motion-trail), `b_kiseki_6` (motion-trail), `b_sphere` (energy-sphere) |
| `eff10130001` | Dual Pasu — Speed Line & Shockwave Ring | yellow, magenta, red | `AM--` | world | `_10_st_line_16` (speed-line), `_11_st_line_17` (speed-line), `_12_st_line_18` (speed-line), `_13_st_line_19` (speed-line), `_20_ring_29` (shockwave-ring) |
| `eff10133001` | Arumajirosa-kasu — Impact Flash & Core Glow | yellow, orange, red | `AM--` | world | `_90_hit_28` (impact-flash), `_95_hit_30` (impact-flash), `_99_sin_31` (core-glow), `smoke_1` (smoke-puff), `smoke_10` (smoke-puff) |
| `eff10135001` | Triple Dash — Energy Disc & Energy Aura | cyan, green, blue | `AMT-` | world | `_20_disc_27` (energy-disc), `_46_aura12` (energy-aura), `_56_aura14` (energy-aura), `_57_aura14` (energy-aura), `_60_aura13` (energy-aura) |
| `eff10136001` | Lightning Accel — Speed Line & Energy Aura | cyan, blue | `AMT-` | world | `_10_sen_22` (speed-line), `_10_sen_23` (speed-line), `_15_sen_24` (speed-line), `_20_aura` (energy-aura), `_30_aura_17a` (energy-aura) |
| `eff10141002` | Meteor Shawa- — Meteor & Energy Aura | red, yellow, orange | `AMT-` | world | `_2_meteor_5` (meteor), `_08_e_aura_25` (energy-aura), `_18_e_aura_29` (energy-aura), `_28_i_aura_30` (energy-aura), `_38_g_sin_31` (core-glow) |
| `eff10142001` | SazanCross Kato — Spark & Star Particle | blue, red, magenta | `AMT-` | world | `a_space_01` (spark), `b_star_02` (star-particle), `b_star_04` (star-particle), `b_star_05` (star-particle), `b_star_07` (star-particle) |
| `eff10145001` | Flame Be-ru — Energy Disc & Flame | red, orange, yellow | `AMT-` | world | `b_disc` (energy-disc), `c_bodyframe8` (flame), `ia_cylinder1` (energy-pillar), `ib_cylinder1` (energy-pillar), `ic_cylinder1` (energy-pillar) |
| `eff10146001` | Wo-ta-be-ru — Energy Disc & Energy Pillar | cyan, orange, red | `AMT-` | world | `b_disc` (energy-disc), `ia_cylinder1` (energy-pillar), `ib_cylinder1` (energy-pillar), `ic_cylinder1` (energy-pillar), `ja_cylinder2` (energy-pillar) |
| `eff10149001` | NarakuDrop — Jump Burst & Impact Flash | yellow, orange, red | `AMT-` | world | `_71_jump_26` (jump-burst), `a_hit` (impact-flash), `e_cylinder2` (energy-pillar), `f_cylinder4` (energy-pillar), `f_z_hit1_0` (impact-flash) |
| `eff10157001` | Eko-Ball — Energy Pillar | blue, cyan | `AMT-` | world | `cylinder4` (energy-pillar), `cylinder5` (energy-pillar), `cylinder6` (energy-pillar), `cylinder7` (energy-pillar), `cylinder8` (energy-pillar) |
| `eff10157002` | Eko-Ball — Jump Burst & Energy Pillar | yellow, cyan, orange | `AMT-` | world | `x_jump1` (jump-burst), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder16` (energy-pillar) |
| `eff10158001` | Raia-Shot — Kick Burst & Shockwave Ring | cyan, blue, orange | `AMT-` | world | `_00_kick_16` (kick-burst), `_00_ring_21` (shockwave-ring), `_10_disc_24` (energy-disc), `_15_sin_17` (core-glow), `_16_disc_25cut1` (slash-cut) |
| `eff10160001` | Judge Through 3 — Impact Burst & Impact Flash | red, orange, yellow | `AMT-` | world | `a_47_impact1` (impact-burst), `a_47_impact2` (impact-burst), `a_hit` (impact-flash), `cone` (energy-cone), `cone1` (energy-cone) |
| `eff10162001` | Ｕ Bo-to — Speed Line & Energy Pillar | yellow, orange, red | `AMT-` | world | `a_sen1` (speed-line), `b_sen2` (speed-line), `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `smoke1_1` (smoke-puff) |
| `eff10202001` | KoiruTurn — Energy Pillar | cyan | `AMT-` | world | `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder4` (energy-pillar), `cylinder5` (energy-pillar), `cylinder6` (energy-pillar) |
| `eff10212001` | Supiningukato — Core Glow & Energy Aura | cyan, green, yellow | `AMT-` | world | `_10_sin_21` (core-glow), `_20_sin_22` (core-glow), `_10_aura_16` (energy-aura), `_10_aura_17` (energy-aura), `_20_smo_16` (smoke-puff) |
| `eff10215001` | Doperugenga- — Smoke Puff & Mist Aura | blue | `AMT-` | world | `z_1_smo_1` (smoke-puff), `z_1_smo_2` (smoke-puff), `z_1_smo_3` (smoke-puff), `z_1_smo_4` (smoke-puff), `z_2_1_moy_s01` (mist-aura) |
| `eff10217001` | Ha-vesuto — Smoke Puff & Vortex | yellow, red, cyan | `AMT-` | world | `_10_smoke_con` (smoke-puff), `smoke_16` (smoke-puff), `smoke_17` (smoke-puff), `smoke_18` (smoke-puff), `smoke_19` (smoke-puff) |
| `eff10218002` | SabakinoIron Hammer — Shockwave & Energy Aura | red, yellow, magenta | `AMT-` | world | `shock3_pos1` (shockwave), `shock5` (shockwave), `shock7` (shockwave), `shock8` (shockwave), `shock9` (shockwave) |
| `eff10221001` | Ushironoshoumen — Energy Pillar & Afterimage Slash | yellow, green, magenta | `AMT-` | world | `_10_cylinder_31` (energy-pillar), `_20_cylinder_16` (energy-pillar), `_30_cylinder_17` (energy-pillar), `_20_zanzou` (afterimage-slash), `_30_sen_31` (speed-line) |
| `eff10222001` | Shu-tinguStar — Energy Pillar & Dragon | yellow, orange, red | `AMT-` | world | `a_cylinder` (energy-pillar), `f_ryusei_aura2_3` (dragon), `b_ryusei_tail` (dragon), `d_ryusei_aura1` (dragon), `e_ryusei_aura2_1` (dragon) |
| `eff10227001` | The Tower — Smoke Puff & Energy Orb | cyan, orange, blue | `AMT-` | world | `c_17_crater_smok` (smoke-puff), `c_18_crater_smok` (smoke-puff), `c_20_tama` (energy-orb), `c_21_tama1` (energy-orb), `c_22_tama1` (energy-orb) |
| `eff10229001` | Gurabiteishon — Energy Disc & Energy Aura | blue, cyan, yellow | `AMT-` | world | `b_disc2` (energy-disc), `disc` (energy-disc), `disc1` (energy-disc), `c_disc2` (energy-disc), `d_grav_aura_1a` (energy-aura) |
| `eff10233001` | Borukeinokato — Core Glow & Ground Impact | red, orange, yellow | `AMT-` | world | `_10_sin_21` (core-glow), `_20_sin_22` (core-glow), `_00_ground_24` (ground-impact), `_10_aura_16` (energy-aura), `_10_aura_17` (energy-aura) |
| `eff10235002` | Super Shikofumi — Smoke Puff & Shockwave | red, yellow, magenta | `AMT-` | world | `c_48_smoke1` (smoke-puff), `c_49_smoke1` (smoke-puff), `c_50_shock_smoke` (shockwave), `c_60_shock` (shockwave), `y_20_shock_22` (shockwave) |
| `eff10236001` | PuraNet Shield — Spark & Shockwave | magenta, blue, purple | `AMT-` | world | `a_space` (spark), `b_ashock6` (shockwave), `b_c_sphere5` (energy-sphere), `b_sphere4` (energy-sphere), `b_sphere7` (energy-sphere) |
| `eff10236010` | PuraNet Shield — Energy Sphere | red, orange, magenta | `AM--` | world | `sphere3` (energy-sphere) |
| `eff10241003` | Asuteroidoberuto — Energy Aura | cyan, green | `AMT-` | world | `z_41_ballaura3` (energy-aura), `z_42_ballaura2` (energy-aura), `z_43_ballaura1` (energy-aura), `z_44_ballaura2` (energy-aura) |
| `eff10242001` | BodiShield — Energy Disc & Energy Aura | yellow, orange, red | `AMT-` | world | `a_disc` (energy-disc), `a_aura_01` (energy-aura), `a_aura_02` (energy-aura), `x_sphere` (energy-sphere), `a_aura_4` (energy-aura) |
| `eff10245001` | Ro-doro-ratakuru — Smoke Puff & Energy Aura | blue, red, magenta | `AMT-` | world | `smoke_1` (smoke-puff), `smoke_11` (smoke-puff), `smoke_12` (smoke-puff), `smoke_13` (smoke-puff), `smoke_14` (smoke-puff) |
| `eff10245002` | Ro-doro-ratakuru — Energy Disc & Energy Aura | cyan, yellow, magenta | `AMT-` | world | `b_disc` (energy-disc), `c_aura_2` (energy-aura), `d_disc1` (energy-disc) |
| `eff10249001` | Senpuujin — Energy Pillar & Wind Gust | red, cyan, yellow | `AMT-` | world | `c_30_cylinder` (energy-pillar), `c_31_cylinder1` (energy-pillar), `c_31_cylinder2` (energy-pillar), `c_60_cylinder_se` (energy-pillar), `c_60_cylinder14` (energy-pillar) |
| `eff10250001` | Madoekusupuresu — Energy Sphere & Light Glow | blue, yellow, magenta | `AM--` | world | `a_black_sphere` (energy-sphere), `c_20_light7` (light-glow), `c_20_light8` (light-glow), `c_20_light9` (light-glow), `c_40_light_set` (light-glow) |
| `eff10250010` | Madoekusupuresu — Fog Mist & Rain Streaks | red, yellow, blue | `A-T-` | world | `fumikiri00` (fog-mist), `fumikiri01` (fog-mist), `fumikiri02` (fog-mist), `fumikiri_down` (fog-mist), `fumikiri_down1` (fog-mist) |
| `eff10252001` | Pa-fekuto Tower — Smoke Puff & Energy Orb | cyan, blue, green | `AMT-` | world | `c_21_smoke5` (smoke-puff), `d_22_tama1` (energy-orb), `d_23_tama2` (energy-orb), `e_impact2` (impact-burst), `e_impact3` (impact-burst) |
| `eff10255001` | Ba-Barrier Nnotate — Energy Aura & Lightning Bolt | purple, blue, yellow | `AMT-` | world | `_20_Raura_17` (energy-aura), `_21_Laura_18` (energy-aura), `_30_Rina_null` (lightning-bolt), `_31_ina_19` (lightning-bolt), `_32_ina_20` (lightning-bolt) |
| `eff10260001` | Ground Fire (Jibashiri Kaen) — Flame & Energy Aura | yellow, orange, red | `AMT-` | world | `a1_bfire2` (flame), `a2_aura2` (energy-aura), `a3_frame` (flame), `a3_frame_c7` (flame), `a3_kickaura1_nul` (energy-aura) |
| `eff10262001` | Pawa-cha-ji — Ground Impact & Smoke Puff | yellow, red, magenta | `AMT-` | world | `b_ground_01` (ground-impact), `_81_smo_30` (smoke-puff), `f_aura` (energy-aura), `g_aura` (energy-aura), `h_aura` (energy-aura) |
| `eff10300001` | God Hand — Giant Hand & Energy Aura | yellow, orange, magenta | `AMT-` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand), `aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10300002` | God Hand — Giant Hand & Energy Aura | cyan, green, blue | `AMT-` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand), `aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10303001` | Shoot Poketo — Energy Aura & Core Glow | orange, green, yellow | `AMT-` | world | `_10_aura_19` (energy-aura), `_11_aura_19` (energy-aura), `_20_sin_18` (core-glow), `_10_aura_17` (energy-aura), `_11_aura_17` (energy-aura) |
| `eff10304001` | Yugamukuukan — Mist Aura & Vortex Swirl | blue, purple | `AMT-` | world | `_05_moya_31` (mist-aura), `_31_moya_28` (mist-aura), `_34_moya_31` (mist-aura), `_80_uzu` (vortex-swirl), `_10_uzu_17` (vortex-swirl) |
| `eff10305001` | Kaunta-Strike — Energy Ribbon & Energy Aura | cyan, yellow, blue | `AMT-` | world | `a_24_obi4` (energy-ribbon), `c_16_ball_aura2` (energy-aura), `c_17_ball_aura1` (energy-aura), `c_24_obi3` (energy-ribbon) |
| `eff10307001` | Triple Defense — Energy Pillar & Energy Sphere | yellow, red, magenta | `AMT-` | world | `cylinder_fb_19` (energy-pillar), `sphere_fb_17te` (energy-sphere), `sphere_fb_18te` (energy-sphere), `ball_line_16` (speed-line) |
| `eff10310001` | TafunesuBlock — Energy Aura & Energy Disc | yellow, cyan, red | `AMT-` | world | `c_19_ball_aura2` (energy-aura), `c_19_ball_aura3` (energy-aura), `c_20_ball_aura1` (energy-aura), `c_20_ball_aura2` (energy-aura), `disc` (energy-disc) |
| `eff10311001` | Furupawa-Shield — Giant Hand & Impact Burst | yellow, cyan, orange | `AMT-` | world | `l_hand` (giant-hand), `e_impact3` (impact-burst), `f_aura_5` (energy-aura), `f_aura_6` (energy-aura), `r_hand` (giant-hand) |
| `eff10314001` | Rocket Kobushi — Impact Flash & Energy Aura | yellow, orange, cyan | `AMT-` | world | `_00_hit1` (impact-flash), `_10_aura1` (energy-aura), `_10_aura_25` (energy-aura), `_11_aura_24` (energy-aura), `_20_aura_27` (energy-aura) |
| `eff10315001` | WairudoClaw — Smoke Puff & Energy Aura | yellow, red, magenta | `AMT-` | world | `_20_smo_20` (smoke-puff), `_21_smo_21` (smoke-puff), `_22_smo_22` (smoke-puff), `_23_smo_23` (smoke-puff), `_24_smo_24` (smoke-puff) |
| `eff10319001` | TsunamiWall — Core Glow & Impact Flash | cyan, yellow, green | `AMT-` | world | `_60_sin_18` (core-glow), `_70_hit_23` (impact-flash), `_71_hit_24` (impact-flash), `_70_sin_16` (core-glow), `_80_kiseki_30` (motion-trail) |
| `eff10323001` | Mugen The Hand — Energy Pillar & Giant Hand | yellow, orange, red | `AMT-` | world | `cylinder10` (energy-pillar), `cylinder11` (energy-pillar), `cylinder12` (energy-pillar), `cylinder7` (energy-pillar), `cylinder8` (energy-pillar) |
| `eff10325001` | Hot-Blooded Hedo — Flame & Energy Aura | red, orange, yellow | `AMT-` | world | `_20_fira_23` (flame), `_20_fira_24` (flame), `_60_fira_25` (flame), `_62_fira_27` (flame), `_63_fira_28` (flame) |
| `eff10326001` | O-roraka-ten — Light Glow & Energy Disc | cyan, green, yellow | `AMT-` | world | `hikari_white` (light-glow), `b_disc1` (energy-disc), `c_disc` (energy-disc), `d_hikari_white2` (light-glow), `f_hikari_white` (light-glow) |
| `eff10328001` | Kaenhousha — Smoke Puff & Flame | red, yellow, orange | `AMT-` | world | `e_smoke1` (smoke-puff), `f_ballframe2` (flame), `f_ballframe3` (flame), `f_ballframe4` (flame), `i_hit1` (impact-flash) |
| `eff10330001` | Drill Sumasha- — Energy Aura & Giant Hand | cyan, yellow, red | `AMT-` | world | `_10_aura_18` (energy-aura), `_10_aura_con1920` (energy-aura), `_30_hand_con16` (giant-hand), `_10_aura_16` (energy-aura), `_17_aura_31` (energy-aura) |
| `eff10331001` | BunshinBlock — Motion Trail & Halo Dome | yellow, orange, red | `AMT-` | world | `_01_kiseki_5_16` (motion-trail), `_01_kiseki_6_17` (motion-trail), `_02_kiseki_5_18` (motion-trail), `_02_kiseki_6_19` (motion-trail), `_03_kiseki_7_21` (motion-trail) |
| `eff10331002` | BunshinBlock — Smoke Puff & Energy Aura | yellow, red, cyan | `AMT-` | world | `_10_smo_167301` (smoke-puff), `_30_smo_1_16` (smoke-puff), `_30_smo_2_17` (smoke-puff), `_30_smo_3_30` (smoke-puff), `_30_smo_4_31` (smoke-puff) |
| `eff10333001` | Surashuneiru — Impact Flash & Impact Burst | yellow, purple, cyan | `AMT-` | world | `c_52_hit2` (impact-flash), `c_52_hit4` (impact-flash), `c_54_impact2` (impact-burst), `c_70_isi` (rock-debris), `c_71_isi1` (rock-debris) |
| `eff10335001` | Double Rocket — Impact Burst & Energy Aura | yellow, orange, red | `AMT-` | world | `_15_imp_17` (impact-burst), `_15_imp_18` (impact-burst), `_20_aura_25` (energy-aura), `_21_aura_24` (energy-aura), `_23_aura_26` (energy-aura) |
| `eff10335002` | Double Rocket — Energy Aura & Giant Hand | cyan, yellow, orange | `AMT-` | world | `_08_aura_31` (energy-aura), `_09_aura_16` (energy-aura), `_10_hand_16a` (giant-hand), `_10_hand_16b` (giant-hand), `_10_imp_17` (impact-burst) |
| `eff10337001` | Suwandaibu — Earth Clod & Impact Flash | yellow, red, orange | `AMT-` | world | `_01_soil_31` (earth-clod), `_10_hit_18` (impact-flash), `_20_aura_20` (energy-aura), `_20_aura_21` (energy-aura), `_24_imp_23` (impact-burst) |
| `eff10342010` | Wall of Spacetime — Core Glow | orange, red, magenta | `AM--` | world | `h_clock_tyousin` (core-glow), `i_clock_byousin` (core-glow), `j_clock_tansin` (core-glow) |
| `eff10344003` | Fist of Justice — Giant Hand & Spark | yellow, orange, magenta | `AMT-` | world | `d_hand_cns1` (giant-hand), `g_spak1` (spark), `g_spak2` (spark), `g_spak3` (spark), `g_spak4` (spark) |
| `eff10349001` | Act 103490 (103490) — Giant Hand & Energy Aura | yellow, orange, magenta | `AMT-` | world | `c_hand1` (giant-hand), `z_hand` (giant-hand), `e_aura` (energy-aura), `a_spa1` (spark), `a_spa2` (spark) |
| `eff10350001` | Ijigen The Hand — Giant Hand & Electric Spark | yellow, orange, red | `AMT-` | world | `a_hand_cns` (giant-hand), `_3_spark1` (electric-spark), `_3_spark2` (electric-spark), `_3_spark3` (electric-spark), `_3_spark4` (electric-spark) |
| `eff10350002` | Ijigen The Hand — Energy Sphere & Shockwave Ring | yellow, red, magenta | `AMT-` | world | `c_sphere1_3` (energy-sphere), `e3_ring` (shockwave-ring), `s_sphere3_1` (energy-sphere), `t_slash_c4` (slash-arc), `v_slash_ring_pos` (slash-arc) |
| `eff10355001` | God Catch — Smoke Puff & Electric Spark | yellow, orange, magenta | `AMT-` | world | `c_21_smoke5` (smoke-puff), `c_21_smoke6` (smoke-puff), `c_22_smoke5` (smoke-puff), `c_22_smoke6` (smoke-puff), `c_23_smoke1` (smoke-puff) |
| `eff10355002` | God Catch — Electric Spark & Shockwave Ring | yellow, magenta, red | `AMT-` | world | `a1_hspark1` (electric-spark), `a1_hspark2` (electric-spark), `a1_hspark3` (electric-spark), `b1_spark1` (electric-spark), `b1_spark2` (electric-spark) |
| `eff10357001` | Flash Apa- — Smoke Puff & Energy Pillar | yellow, orange, cyan | `AMT-` | world | `kemukemu_1` (smoke-puff), `kemukemu_2` (smoke-puff), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `d_wall_01` (earth-wall) |
| `eff10361001` | Garati-n — Energy Aura & Flash Burst | red, orange, yellow | `AMT-` | world | `a_baura` (energy-aura), `a_flash` (flash-burst), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `a_smoke01` (smoke-puff) |
| `eff10361002` | Garati-n — Energy Aura & Flash Burst | cyan, green, yellow | `AMT-` | world | `a_baura1` (energy-aura), `hflash1` (flash-burst), `hflash2` (flash-burst), `hflash3` (flash-burst), `hflash4` (flash-burst) |
| `eff10364001` | Kapoeirasunachi — Energy Sphere & Wind Gust | yellow, orange, green | `AMT-` | world | `b_sphere` (energy-sphere), `d_wind_set` (wind-gust), `a_wind` (wind-gust), `b_wind` (wind-gust), `o_ball_aura_1` (energy-aura) |
| `eff10365001` | Sutinga- — Smoke Puff & Energy Aura | green, yellow, cyan | `AMT-` | world | `a1_smoke1` (smoke-puff), `b_ball_aura1_01` (energy-aura), `c_ball_aura1_02` (energy-aura), `d_ring1` (shockwave-ring), `d_ring2` (shockwave-ring) |
| `eff10367001` | Ka-dopurotekuto — Light Glow & Core Glow | yellow, cyan, green | `AMT-` | world | `_10_light_17` (light-glow), `_11_light_17` (light-glow), `_20_light_18` (light-glow), `_62_sin_21` (core-glow), `_70_shield_25oya` (energy-shield) |
| `eff10371001` | Ho-ri-Zone — Energy Disc & Smoke Puff | magenta, red, yellow | `AMT-` | world | `a_disc` (energy-disc), `c_disc` (energy-disc), `c_disc1` (energy-disc), `d_disc` (energy-disc), `d_smoke` (smoke-puff) |
| `eff10372001` | Ji Endo — Explosion & Particle Sparks | blue, yellow, magenta | `AMT-` | world | `_10_bomb` (explosion), `_10_tubu_24` (particle-sparks), `_11_tubu_24` (particle-sparks), `_12_tubu_24` (particle-sparks), `_13_tubu_24` (particle-sparks) |
| `eff10373001` | Ni-doruHammer — Impact Flash & Smoke Puff | cyan, blue, yellow | `AMT-` | world | `a_hit1` (impact-flash), `a1_smoke1` (smoke-puff), `b_ball_aura1_01` (energy-aura), `c_ball_aura1_02` (energy-aura), `c_hit_null` (impact-flash) |
| `eff10401010` | Excalibur — Energy Aura & Sword | cyan, lime, green | `AM--` | world | `Sw_aura_01` (energy-aura), `Sw_aura_02` (energy-aura) |
| `eff10405001` | Thunder Beast — Energy Pillar & Electric Spark | cyan, yellow, blue | `AMT-` | world | `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder4` (energy-pillar), `j_sparkr_10` (electric-spark) |
| `eff10406002` | Tiger Storm — Energy Aura & Flame | yellow, red, magenta | `AMT-` | world | `a1_aura1` (energy-aura), `a1_aura2` (energy-aura), `a2_kickfire1` (flame), `d1_ballaura_y2_1` (energy-aura), `e4_ballaura_y1_2` (energy-aura) |
| `eff10407002` | Dragon Slayer — Dragon & Impact Burst | blue, cyan, red | `AMT-` | world | `c_drg_sl_smoke1` (dragon), `d_drg_sl_smoke1` (dragon), `d_drg_sl_smoke2` (dragon), `e_drg_sl_smoke` (dragon), `f_drg_sl_smoke` (dragon) |
| `eff10409002` | 皇帝Penguin 3 No. — Core Glow & Slash Cut | purple, blue, magenta | `AMT-` | world | `_26_last_sin_16` (core-glow), `_29_last_sin_18` (core-glow), `_30_last_sin_17` (core-glow), `_31_ring_f22cut1` (slash-cut), `_45_imp_22cut2` (slash-cut) |
| `eff10410002` | Guranfenriru — Smoke Puff & Wind Gust | yellow, magenta, purple | `AMT-` | world | `h_smoke_01` (smoke-puff), `h_smoke_02` (smoke-puff), `a_wind1` (wind-gust), `a_wind2` (wind-gust), `c_disc` (energy-disc) |
| `eff10421001` | GanShot — Magic Circle & Light Glow | yellow, cyan, orange | `AMT-` | world | `c_circle` (magic-circle), `e_hikari3` (light-glow), `a_fire1_1` (flame), `a_fire2_1` (flame), `p_hit1` (impact-flash) |
| `eff10424001` | Pegasus Shot — Pegasus & Core Glow | cyan, yellow, blue | `AMT-` | world | `_1516_pegasus` (pegasus), `_55_sin_27` (core-glow), `_56_sin_25` (core-glow), `_70_ring_20` (shockwave-ring), `_70_ring_22` (shockwave-ring) |
| `eff10424002` | Pegasus Shot — Energy Aura | cyan, blue | `AMT-` | world | `_00_aura_32` (energy-aura), `_02_aura_33` (energy-aura) |
| `eff10426001` | Jet Stream — Dragon & Energy Pillar | yellow, magenta, red | `AMT-` | world | `a_ryuhai_01` (dragon), `a_ryuhai_02` (dragon), `a_ryuhai_03` (dragon), `a_ryuhai_04` (dragon), `a_cylinder1` (energy-pillar) |
| `eff10429002` | Chaos Break — Energy Pillar & Fog Mist | red, yellow, orange | `AMT-` | world | `a_cylinder` (energy-pillar), `b_cylinder` (energy-pillar), `c_cylinder` (energy-pillar), `d_cylinder` (energy-pillar), `n_kiri11` (fog-mist) |
| `eff10429003` | Chaos Break — Flash Burst & Scrolling Tube | yellow, red, magenta | `AMT-` | world | `flash03` (flash-burst), `flash04` (flash-burst), `g_scroll1` (scrolling-tube), `g_scroll2` (scrolling-tube), `e01_circle1_c` (magic-circle) |
| `eff10430001` | Astro Gate — Spark & Star Particle | blue, purple, orange | `AMT-` | world | `_00_space_17` (spark), `_02_star_b18` (star-particle), `_10_hit_31` (impact-flash), `_90_isi_a16` (rock-debris), `_94_isi_a16` (rock-debris) |
| `eff10432002` | EferuDrive — Energy Aura | yellow, magenta, red | `AMT-` | world | `x_16_ball_aura5` (energy-aura), `x_25_ball_aura5` (energy-aura), `x_26_ball_aura6` (energy-aura), `x_27_ball_aura3` (energy-aura), `x_47_ball_aura4` (energy-aura) |
| `eff10433001` | SuRing Shot — Kick Burst & Impact Flash | yellow, red, orange | `AMT-` | world | `_02_kick_23_tx09` (kick-burst), `_11_hit_17_tx01` (impact-flash), `_25_sin_16_tx02` (core-glow), `_25_sin_17_tx02` (core-glow), `_30_imp_19_tx03` (impact-burst) |
| `eff10435002` | 皇帝Penguin X — Impact Flash & Smoke Puff | red | `AMT-` | world | `_58_ahit_30` (impact-flash), `_60_smo_16` (smoke-puff), `_61_smo_17` (smoke-puff), `_62_smo_19` (smoke-puff), `_63_smo_18` (smoke-puff) |
| `eff10437001` | X Blast — Energy Pillar & Wind Gust | red, yellow, magenta | `AMT-` | world | `a_cylinder3` (energy-pillar), `b_wind_null_1` (wind-gust), `a_krkr_wind2` (wind-gust), `b_krkr_wind4` (wind-gust), `c_krkr_wind5` (wind-gust) |
| `eff10439001` | Dark Matter — Impact Flash & Kick Burst | orange, yellow, red | `AMT-` | world | `_09_hit_25` (impact-flash), `_10_kick_24` (kick-burst), `_16_bool_sin_24` (core-glow), `_20_wind` (wind-gust), `_20_aura_b16t` (energy-aura) |
| `eff10440001` | Shadow Rei — Energy Pillar & Light Ray | magenta | `AMT-` | world | `_a_cylinder2` (energy-pillar) |
| `eff10443002` | Death Rain — Light Ray & Core Glow | red, orange, yellow | `AMT-` | world | `_51_ray2_r_20` (light-ray), `_51_ray_r_20new` (light-ray), `_52_sin_25` (core-glow), `_53_ray2_s_21` (light-ray), `_53_ray_s_21new` (light-ray) |
| `eff10445001` | Death Break — Energy Pillar & Energy Disc | red, yellow, magenta | `AMT-` | world | `a_cylinder_1` (energy-pillar), `a_cylinder_3` (energy-pillar), `a_cylinder_4` (energy-pillar), `a_cylinder_6` (energy-pillar), `b_disc` (energy-disc) |
| `eff10998002` | The Crest (Mod) — Energy Shield & Energy Aura | red, yellow, orange | `AM--` | world | `shield` (energy-shield), `aura` (energy-aura) |
| `eff13004001` | Match Event (130040) — 3D Effect | cyan | `AM--` | world | 18 nodes |
| `eff13004010` | Match Event (130040) — 3D Effect | orange, red, magenta | `A---` | world | 9 nodes |
| `eff13014010` | Match Event (130140) — 3D Effect | red, orange, magenta | `AM--` | world | 3 nodes |
| `eff13034010` | Match Event (130340) — 3D Effect | dark-gray, black | `A---` | world | 15 nodes |
| `eff13044001` | Match Event (130440) — 3D Effect | orange, yellow, red | `AM--` | world | 11 nodes |
| `eff13044010` | Match Event (130440) — 3D Effect | orange, red, green | `A---` | world | 9 nodes |
| `eff13054010` | Match Event (130540) — 3D Effect | red, orange | `A---` | world | 6 nodes |
| `eff13070010` | Match Event (130700) — 3D Effect | dark-gray, black | `A---` | world | 12 nodes |
| `eff40000002` | Route of Sky — Energy Pillar | cyan, blue | `AMT-` | player-attached,screen-2D | `cylinder` (energy-pillar), `cylinder2` (energy-pillar) |
| `eff40000201` | Dual Typhoon — Energy Pillar | white, gray | `AMT-` | player-attached | `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar) |
| `eff40000401` | Perfect Zone Press — Primary VFX | red, yellow, orange | `AMT-` | screen-2D | 4 nodes |
| `eff40000701` | Ghost Lock — Wind Gust & Mist Aura | yellow, blue, red | `AMT-` | world | `a_wind12_1` (wind-gust), `a_wind13_1` (wind-gust), `c_wind12_2` (wind-gust), `c_wind13_2` (wind-gust), `f_bmoya3` (mist-aura) |
| `eff40001001` | Emperor Road — Primary VFX | white | `AM--` | screen-2D | 2 nodes |
| `eff40001802` | Dancing Ball Escape — Energy Pillar | magenta | `AM--` | player-attached,screen-2D | `cylinder2` (energy-pillar) |

## Slashes, Claws, Blades & Weapons (47)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff01200010` | Basic Action (12000) — Impact Flash & Core Glow | yellow, orange, red | `AM--` | world | `_40_hit_22` (impact-flash), `_50_sin_31` (core-glow) |
| `eff10032001` | Ta-zanKick — Impact Flash & Core Glow | cyan, yellow, orange | `AMT-` | world | `_15_hit_28` (impact-flash), `_15_hit_29` (impact-flash), `_40_hit_22` (impact-flash), `_50_sin_31` (core-glow), `_90_line_17` (speed-line) |
| `eff10050001` | Meteor Blade — Spark & Star Particle | blue, yellow, magenta | `AMT-` | world | `a_16_space_01` (spark), `b_star_a01` (star-particle) |
| `eff10050002` | Meteor Blade — Impact Flash | magenta, yellow, blue | `AMT-` | world | `z_47_white_01` (impact-flash) |
| `eff10050010` | Meteor Blade — Dragon | red, magenta | `A-T-` | world | `ryuhai` (dragon) |
| `eff10066002` | Gunguniru — Motion Trail & Spear | purple, magenta, blue | `AMT-` | world | `b08_kiseki_c4` (motion-trail), `b08_kiseki_c6` (motion-trail), `b30_spear_c3` (spear), `b30_spear_c4` (spear), `b30_spear_c6` (spear) |
| `eff10074010` | JanpinguThunder — Slash Cut & Scrolling Tube | yellow, red, green | `AMT-` | world | `CutIN_line` (slash-cut) |
| `eff10092001` | Neo Galaxy — Energy Disc & Impact Burst | cyan, yellow, blue | `AMT-` | world | `c_disc_a` (energy-disc), `c_disc_b` (energy-disc), `c_disc_c` (energy-disc), `c_disc_d` (energy-disc), `d_disc_a1` (energy-disc) |
| `eff10092002` | Neo Galaxy — Energy Disc & Slash Arc | yellow, orange, red | `AMT-` | world | `f_disc_b1` (energy-disc), `f_disc_b2` (energy-disc), `g_disc` (energy-disc), `i_disc_c` (energy-disc), `a_disc` (energy-disc) |
| `eff10132001` | Purimadonna — Slash Cut & Dragon | magenta, red, cyan | `AMT-` | world | `null_a_cut1_2` (slash-cut), `g_cut01_02_1` (slash-cut), `null_b_cut1_2` (slash-cut), `g_cut01_02_2` (slash-cut), `g_cut01_02_3` (slash-cut) |
| `eff10132002` | Purimadonna — Slash Cut | magenta, red, yellow | `AMT-` | world | `g_cut05_1` (slash-cut), `g_cut05_3` (slash-cut) |
| `eff10153002` | Wind God's Dance — Afterimage Slash & Slash Cut | cyan, blue, orange | `AMT-` | world | `d_zanzo1` (afterimage-slash), `d_zanzo2` (afterimage-slash), `d_zanzo3_cut` (slash-cut), `d_zanzo5` (afterimage-slash), `e1_obi` (energy-ribbon) |
| `eff10211001` | Hurricane Arrow — Vortex & Wind Gust | cyan, yellow, orange | `AMT-` | world | `_00_storm` (vortex), `_00_wind_31` (wind-gust), `_01_wind_25` (wind-gust), `_11_cut_air_16` (slash-cut), `_23_c_storm_22` (vortex) |
| `eff10220001` | Blade Ataku — Lightning Bolt & Spark | yellow, magenta, orange | `AMT-` | world | `_00_inazuma` (lightning-bolt), `_10_ina_21` (lightning-bolt), `_11_ina_22` (lightning-bolt), `_12_ina_23` (lightning-bolt), `_13_ina_24` (lightning-bolt) |
| `eff10221001` | Ushironoshoumen — Energy Pillar & Afterimage Slash | yellow, green, magenta | `AMT-` | world | `_10_cylinder_31` (energy-pillar), `_20_cylinder_16` (energy-pillar), `_30_cylinder_17` (energy-pillar), `_20_zanzou` (afterimage-slash), `_30_sen_31` (speed-line) |
| `eff10223002` | Ice Ground — Ice Crystal & Blade | cyan, blue | `AMT-` | world | `_a_ice_floer1` (ice-crystal), `a_ice_floer` (ice-crystal), `_ice_block_man` (ice-crystal), `b_ice_block` (ice-crystal), `b_ice_block_1` (ice-crystal) |
| `eff10268001` | The Mountain — Ground Crack & Stone | red, orange, green | `AMT-` | world | `_03_hibi_30` (ground-crack), `_04_hibi_29` (ground-crack), `_05_stone_30` (stone), `_05_stone_31` (stone), `_05_stone_32` (stone) |
| `eff10270001` | Go-tou Heaven — Light Glow & Impact Burst | magenta | `AMT-` | world | `_00_g_light_16` (light-glow), `_00_g_light_17` (light-glow), `_05_imp_30` (impact-burst), `_10_g_ray_19cut` (slash-cut), `_40_ray_b20cut` (slash-cut) |
| `eff10271001` | Go-tou Heru — Motion Trail & Smoke Puff | orange, red, blue | `AMT-` | world | `_05_kiseki_17` (motion-trail), `_06_kiseki_16` (motion-trail), `_20_smo_19` (smoke-puff), `_20_smo_20` (smoke-puff), `_20_smo_21` (smoke-puff) |
| `eff10315001` | WairudoClaw — Smoke Puff & Energy Aura | yellow, red, magenta | `AMT-` | world | `_20_smo_20` (smoke-puff), `_21_smo_21` (smoke-puff), `_22_smo_22` (smoke-puff), `_23_smo_23` (smoke-puff), `_24_smo_24` (smoke-puff) |
| `eff10315010` | WairudoClaw — Claw Slash | yellow, red, orange | `AM--` | world | `claw_c` (claw-slash) |
| `eff10315011` | WairudoClaw — Dragon | magenta, blue, purple | `A-T-` | world | `ryuuhai_a` (dragon) |
| `eff10318001` | Kira-Blade — Motion Trail & Energy Aura | cyan, blue, magenta | `AMT-` | world | `_01_kiseki_33` (motion-trail), `_10_aura_1920` (energy-aura), `_25_sonic_31` (sonic-wave), `_40_brade_1618` (blade), `_41_blade_16` (blade) |
| `eff10329001` | Beast Fang — Wind Gust & Claw Slash | yellow, green, orange | `AMT-` | world | `v_wind_01` (wind-gust), `v_wind_01_ab` (wind-gust), `v_wind_01_a` (wind-gust), `v_wind_01_b` (wind-gust), `v_wind_02` (wind-gust) |
| `eff10329010` | Beast Fang — Beast Jaw | red, magenta | `AM--` | world | `jaw` (beast-jaw) |
| `eff10329011` | Beast Fang — Speed Line | red, orange | `A-T-` | world | `a_w00_sen` (speed-line) |
| `eff10333010` | Surashuneiru — Claw Slash & Slash Arc | blue, cyan, purple | `AMT-` | world | `a_claw_ore_null4` (claw-slash), `a_claw_ore9` (claw-slash), `a_claw_ore_null5` (claw-slash), `a_claw_ore10` (claw-slash), `a_claw_ore_null6` (claw-slash) |
| `eff10350002` | Ijigen The Hand — Energy Sphere & Shockwave Ring | yellow, red, magenta | `AMT-` | world | `c_sphere1_3` (energy-sphere), `e3_ring` (shockwave-ring), `s_sphere3_1` (energy-sphere), `t_slash_c4` (slash-arc), `v_slash_ring_pos` (slash-arc) |
| `eff10353002` | God Hand X — Energy Pillar & Electric Spark | red, magenta, cyan | `AMT-` | world | `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `cylinder4` (energy-pillar), `b_spark21` (electric-spark) |
| `eff10361001` | Garati-n — Energy Aura & Flash Burst | red, orange, yellow | `AMT-` | world | `a_baura` (energy-aura), `a_flash` (flash-burst), `cylinder2` (energy-pillar), `cylinder3` (energy-pillar), `a_smoke01` (smoke-puff) |
| `eff10362001` | Colosseo Guard — Smoke Puff & Slash Cut | blue, cyan, yellow | `AMT-` | world | `_05_smo_sc_23` (smoke-puff), `_10_smo_sc_21cut` (slash-cut), `_15_smo_sc_21` (smoke-puff), `_16_smo_sc_22` (smoke-puff), `_20_smo_sc_21te` (smoke-puff) |
| `eff10401001` | Excalibur — Jump Burst & Kick Burst | yellow, red, orange | `AMT-` | world | `g_jumpsmoke2` (jump-burst), `g_jumpsmoke3` (jump-burst), `h_kick1` (kick-burst) |
| `eff10401002` | Excalibur — Mist Aura & Shockwave Ring | orange, yellow, green | `AMT-` | world | `c_moya1` (mist-aura), `g_ring` (shockwave-ring), `a1_smoke2` (smoke-puff), `b_flash1` (flash-burst), `c_tails1` (creature-tail) |
| `eff10401010` | Excalibur — Energy Aura & Sword | cyan, lime, green | `AM--` | world | `Sw_aura_01` (energy-aura), `Sw_aura_02` (energy-aura) |
| `eff10401011` | Excalibur — Secondary VFX (#11) | yellow, magenta, red | `AM--` | world | 6 nodes |
| `eff10404010` | TatsumakiDrop — Slash Cut & Dragon | green, orange, red | `AMT-` | world | `cutin` (slash-cut), `ryuhaiA` (dragon), `ryuhaiB` (dragon) |
| `eff10409002` | 皇帝Penguin 3 No. — Core Glow & Slash Cut | purple, blue, magenta | `AMT-` | world | `_26_last_sin_16` (core-glow), `_29_last_sin_18` (core-glow), `_30_last_sin_17` (core-glow), `_31_ring_f22cut1` (slash-cut), `_45_imp_22cut2` (slash-cut) |
| `eff10409010` | 皇帝Penguin 3 No. — Slash Cut | purple, blue, red | `AM--` | world | `peng_cut3` (slash-cut) |
| `eff10411001` | Odin Sword — Primary VFX | yellow, magenta, blue | `AMT-` | world | 32 nodes |
| `eff10411010` | Odin Sword — Sword | blue, red | `AMT-` | world | `odin_sword_A` (sword) |
| `eff10426010` | Jet Stream — Dragon & Slash Cut | red, magenta | `A-T-` | world | `a_ryuhai_01A` (dragon), `a_ryuhai_01B` (dragon), `a_ryuhai_01C` (dragon), `cutin` (slash-cut), `cutin1` (slash-cut) |
| `eff10438001` | God Cannon — Impact Flash & Slash Cut | yellow, orange, magenta | `AMT-` | world | `_01_hit_31test` (impact-flash), `_10_sonic_29cut` (slash-cut), `_11_sonic_28cut` (slash-cut), `_20_bool_light_2` (light-glow), `_25_bool_light_2` (light-glow) |
| `eff10439001` | Dark Matter — Impact Flash & Kick Burst | orange, yellow, red | `AMT-` | world | `_09_hit_25` (impact-flash), `_10_kick_24` (kick-burst), `_16_bool_sin_24` (core-glow), `_20_wind` (wind-gust), `_20_aura_b16t` (energy-aura) |
| `eff10440010` | Shadow Rei — Slash Cut & Dragon | green, orange, red | `AMT-` | world | `cutin` (slash-cut), `ryuhaiA` (dragon), `ryuhaiB` (dragon) |
| `eff10441001` | MakishimamuFire — Ground Crater & Fire Vortex | red, orange, yellow | `AMT-` | world | `a1_egure_` (ground-crater), `a_fuzu` (fire-vortex), `b_fuzu` (fire-vortex), `c_fuzu` (fire-vortex), `d_fuzu` (fire-vortex) |
| `eff10444001` | Death Spear — Flame & Impact Flash | red, yellow, orange | `AMT-` | world | `a_fire1_1` (flame), `a_fire2_1` (flame), `p_hit2` (impact-flash) |
| `eff40001101` | Catenaccio Counter — Afterimage Slash & Impact Flash | yellow, red | `AMT-` | screen-2D | `a1_zanzo1` (afterimage-slash), `x1_whiteall` (impact-flash), `y1_whites1` (impact-flash), `y1_whites2` (impact-flash), `z1_whitebar1` (impact-flash) |

## Shields, Walls & Barriers (34)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff10200010` | The Wall — Earth Wall | orange, yellow, red | `AM--` | world | `wall` (earth-wall) |
| `eff10219010` | Mega Kueiku — Earth Wall | orange, yellow, red | `A---` | world | `wall9` (earth-wall) |
| `eff10227010` | The Tower — Secondary VFX (#10) | red, orange | `A---` | world | 2 nodes |
| `eff10230001` | Dual Storm — Tornado & Vortex | red, orange, yellow | `AMT-` | world | `n_tornade3_2` (tornado), `o_tornade1_1` (tornado), `p_torcore1_1` (vortex), `q_tornade1_2` (tornado), `r_wind1` (wind-gust) |
| `eff10234001` | Rock Wall Damu — Barrier Block & Smoke Puff | red, orange, yellow | `AMT-` | world | `_05_1_gripblock` (barrier-block), `_20_1_smoke1` (smoke-puff) |
| `eff10234003` | Rock Wall Damu — Stone & Smoke Puff | orange, red, yellow | `AMT-` | world | `_33_1_stone2` (stone), `z20_1_smoke2` (smoke-puff) |
| `eff10234010` | Rock Wall Damu — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `z_hand` (giant-hand) |
| `eff10234011` | Rock Wall Damu — Giant Hand | yellow, magenta, orange | `AM--` | world | `_1_hand1` (giant-hand), `z_hand1` (giant-hand) |
| `eff10236010` | PuraNet Shield — Energy Sphere | red, orange, magenta | `AM--` | world | `sphere3` (energy-sphere) |
| `eff10242001` | BodiShield — Energy Disc & Energy Aura | yellow, orange, red | `AMT-` | world | `a_disc` (energy-disc), `a_aura_01` (energy-aura), `a_aura_02` (energy-aura), `x_sphere` (energy-sphere), `a_aura_4` (energy-aura) |
| `eff10244001` | Mega Wall — Impact Burst & Ground Crack | yellow, orange, red | `AM--` | world | `_10_imp_16` (impact-burst), `_10_imp_17` (impact-burst), `_27_hibi_28` (ground-crack), `_28_hibi_29` (ground-crack), `_29_hibi_30` (ground-crack) |
| `eff10244002` | Mega Wall — Earth Wall | cyan, green | `AMT-` | world | 7 nodes |
| `eff10248001` | Whale Guard — Spark & Wave Ripple | cyan, blue, yellow | `AMT-` | world | `a_space` (spark), `b_45_nami7` (wave-ripple), `c_16_nami10` (wave-ripple), `c_17_hit2` (impact-flash), `c_17_nami11` (wave-ripple) |
| `eff10248010` | Whale Guard — Whale | red, blue, yellow | `A---` | world | 7 nodes |
| `eff10248011` | Whale Guard — Secondary VFX (#11) | red, orange | `A---` | world | 2 nodes |
| `eff10252001` | Pa-fekuto Tower — Smoke Puff & Energy Orb | cyan, blue, green | `AMT-` | world | `c_21_smoke5` (smoke-puff), `d_22_tama1` (energy-orb), `d_23_tama2` (energy-orb), `e_impact2` (impact-burst), `e_impact3` (impact-burst) |
| `eff10252010` | Pa-fekuto Tower — Scrolling Tube | red, orange, yellow | `A-TP` | world | `scroll` (scrolling-tube) |
| `eff10252011` | Pa-fekuto Tower — Secondary VFX (#11) | red, orange | `A---` | world | 2 nodes |
| `eff10255010` | Ba-Barrier Nnotate — Secondary VFX (#10) | red, purple, magenta | `AM--` | world | 9 nodes |
| `eff10261010` | Heavy/Iron Wall — Earth Wall & Sand Cloud | blue | `AM--` | world | `wall` (earth-wall), `p_sand` (sand-cloud) |
| `eff10301001` | Pawa-Shield — Impact Flash & Kick Burst | yellow, magenta, orange | `AMT-` | world | `kick_eff_hit1` (impact-flash), `kick_h_1_27` (kick-burst), `kick_h_2_28` (kick-burst), `x_hit2_22` (impact-flash), `x_hit3_23` (impact-flash) |
| `eff10311001` | Furupawa-Shield — Giant Hand & Impact Burst | yellow, cyan, orange | `AMT-` | world | `l_hand` (giant-hand), `e_impact3` (impact-burst), `f_aura_5` (energy-aura), `f_aura_6` (energy-aura), `r_hand` (giant-hand) |
| `eff10316001` | Giga NtoWall — Primary VFX | yellow, red, magenta | `AMT-` | world | 18 nodes |
| `eff10322001` | Infinite NoWall — Smoke Puff & Impact Flash | cyan, green, yellow | `AMT-` | world | `smoke_01` (smoke-puff), `smoke_02` (smoke-puff), `smoke_03` (smoke-puff), `x_hit_01` (impact-flash) |
| `eff10322010` | Infinite NoWall — Earth Wall | green, lime | `AM--` | world | `wall1` (earth-wall), `wall2` (earth-wall), `wall3` (earth-wall), `wall4` (earth-wall), `wall5` (earth-wall) |
| `eff10340001` | Se-futipurotekuto — Energy Disc & Energy Shield | cyan, yellow, blue | `AMT-` | world | `a_disc` (energy-disc), `b_shield_all_nul` (energy-shield), `a_shield_null7` (energy-shield), `g_shield7` (energy-shield), `b_shield_null6` (energy-shield) |
| `eff10343001` | Procyon Net — Star Particle & Lion | blue | `AMT-` | world | `b_star_root` (star-particle), `star_01` (star-particle), `star_03` (star-particle), `star_04` (star-particle), `star_05` (star-particle) |
| `eff10357001` | Flash Apa- — Smoke Puff & Energy Pillar | yellow, orange, cyan | `AMT-` | world | `kemukemu_1` (smoke-puff), `kemukemu_2` (smoke-puff), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `d_wall_01` (earth-wall) |
| `eff10359001` | Great Barrier Ri-fu — Primary VFX | cyan, yellow, blue | `AMT-` | world | 9 nodes |
| `eff10359002` | Great Barrier Ri-fu — Light Glow | blue, cyan, lime | `AMT-` | world | `c_24_light8` (light-glow), `c_25_light8` (light-glow) |
| `eff10362010` | Colosseo Guard — Secondary VFX (#10) | red, orange | `AM--` | world | 5 nodes |
| `eff10367001` | Ka-dopurotekuto — Light Glow & Core Glow | yellow, cyan, green | `AMT-` | world | `_10_light_17` (light-glow), `_11_light_17` (light-glow), `_20_light_18` (light-glow), `_62_sin_21` (core-glow), `_70_shield_25oya` (energy-shield) |
| `eff10422001` | Bakunetsu Screw — Flame & Motion Trail | red, yellow, orange | `AMTP` | world | `g1_framebar1` (flame), `g2_kiseki2` (motion-trail), `g4_framebar2` (flame), `g5_framehit1_2` (flame) |
| `eff10998002` | The Crest (Mod) — Energy Shield & Energy Aura | red, yellow, orange | `AM--` | world | `shield` (energy-shield), `aura` (energy-aura) |

## Smoke, Dust & Particle Debris (139)

| Effect Pac | Meaningful Name | Colors | Anims | Space | Key Parts (Nodes) |
|---|---|---|---|---|---|
| `eff00000300` | Sliding Tackle Dust & Sparks | red, orange, yellow | `AM--` | world | 13 nodes |
| `eff01100101` | Basic Action (11001) — Energy Pillar & Smoke Puff | orange, yellow, red | `AM--` | world | `a_cylinder6` (energy-pillar) |
| `eff01102101` | Basic Action (11021) — Energy Pillar & Smoke Puff | orange, yellow, red | `AM--` | world | `a_cylinder6` (energy-pillar) |
| `eff10014001` | Rolling Kick — Smoke Puff & Wind Gust | cyan, yellow, orange | `AMT-` | world | `_10_smo_16` (smoke-puff), `_11_smo_17` (smoke-puff), `_12_smo_18` (smoke-puff), `_13_smo_19` (smoke-puff), `_14_smo_20` (smoke-puff) |
| `eff10017001` | PatoriotoShoot — Flame & Light Glow | red, orange, yellow | `AMT-` | world | `_85_fira_20` (flame), `_85_fira_21` (flame), `_95_light_18` (light-glow), `_99_light_17` (light-glow), `_10_smo_20` (smoke-puff) |
| `eff10019001` | Freeze Shot — Smoke Puff & Wave | cyan, green, yellow | `AMT-` | world | `c_20_smoke1` (smoke-puff), `c_20_smoke2` (smoke-puff), `c_20_smoke3` (smoke-puff), `c_20_wave1` (wave), `c_21_smoke1` (smoke-puff) |
| `eff10021001` | Kamikakushi — Energy Aura & Smoke Puff | blue, purple, yellow | `AMT-` | world | `bodyaura1` (energy-aura), `bodyaura2` (energy-aura), `bodyaura3` (energy-aura), `e_smoke1` (smoke-puff), `e_smoke2` (smoke-puff) |
| `eff10024001` | Ran Ball Ran — Smoke Puff | red, cyan, yellow | `AMT-` | world | `_20_smoke` (smoke-puff), `_20_smo_29` (smoke-puff), `_21_smo_30` (smoke-puff), `_22_smo_31` (smoke-puff), `_23_smo_28` (smoke-puff) |
| `eff10027001` | RifurekutobaStar — Impact Flash & Smoke Puff | red, orange, yellow | `AMT-` | world | `_10_hit_16` (impact-flash), `_10_hit_17` (impact-flash), `_10_hit_18` (impact-flash), `_40_smoke_21` (smoke-puff), `_41_smoke_22` (smoke-puff) |
| `eff10028001` | Kunfu-hedo — Energy Aura & Smoke Puff | red, yellow, magenta | `AMT-` | world | `aura` (energy-aura), `aura1_1` (energy-aura), `aura2_1` (energy-aura), `aura2_2` (energy-aura), `aura2_3` (energy-aura) |
| `eff10030001` | DibainArrow — Wind Gust & Vortex | cyan, blue, green | `AMT-` | world | `_00_wind_00` (wind-gust), `torus` (vortex), `wind_19` (wind-gust), `_00_wind_01` (wind-gust), `wind_17` (wind-gust) |
| `eff10035001` | Tsuchidaruma — Light Glow & Smoke Puff | yellow, red, magenta | `AM--` | world | `_01_light` (light-glow), `_05_smo_1` (smoke-puff), `_05_smo_2` (smoke-puff), `_05_smo_3` (smoke-puff), `_05_smo_4` (smoke-puff) |
| `eff10038001` | The Galaxy — Giant Hand & Core Glow | green, yellow, cyan | `AMT-` | world | `_05_hand1620` (giant-hand), `_30_sin_16` (core-glow), `_35_sin_17` (core-glow), `_10_aura_b25` (energy-aura), `_11_aura_f24` (energy-aura) |
| `eff10039002` | 皇帝Penguin 2 No. — Motion Trail & Core Glow | yellow, orange, red | `AMT-` | world | `_61_kiseki_16` (motion-trail), `_61_kiseki_21` (motion-trail), `_62_kiseki_17` (motion-trail), `_63_kiseki_18` (motion-trail), `_64_kiseki_19` (motion-trail) |
| `eff10043001` | Eternal Blizzard — Mist Aura & Smoke Puff | cyan | `AMT-` | world | `a_moya1` (mist-aura), `f_smoke_dum1` (smoke-puff), `f_smoke0` (smoke-puff), `f_smoke8` (smoke-puff), `f_smoke_dum3` (smoke-puff) |
| `eff10049001` | Astro Break — Impact Flash & Scattered Debris | blue, orange, purple | `AMT-` | world | `_00_hit_31` (impact-flash), `_10_chiri_c21` (scattered-debris), `_10_chiri_c22` (scattered-debris), `_15_chiri_c23` (scattered-debris), `_15_chiri_c24` (scattered-debris) |
| `eff10055001` | Double Gurene-do — Creature Tail & Energy Aura | cyan, blue, green | `AMT-` | world | `_10_tail_24` (creature-tail), `_05_auralast_20` (energy-aura), `_06_aura_20` (energy-aura), `_10_aura_17` (energy-aura), `_30_2hit_23` (impact-flash) |
| `eff10057001` | Reboryu-shonV — Impact Flash & Boulder | yellow, red, orange | `AMT-` | world | `_60_hit_25` (impact-flash), `_70_g_rock_29` (boulder), `_72_g_smo_28` (smoke-puff), `_73_g_smo_24` (smoke-puff), `_74_smo_25` (smoke-puff) |
| `eff10062001` | 皇帝Penguin 1 No. — Impact Flash & Core Glow | yellow, red, orange | `AMT-` | world | `_00_hit_con` (impact-flash), `_00_sin_25` (core-glow), `_05_hit_32` (impact-flash), `_00_hit_con1` (impact-flash), `_96_sin_25` (core-glow) |
| `eff10062002` | 皇帝Penguin 1 No. — Impact Flash & Smoke Puff | red, yellow, orange | `AMT-` | world | `_58_ahit_30` (impact-flash), `_60_smo_16` (smoke-puff), `_61_smo_17` (smoke-puff), `_62_smo_19` (smoke-puff), `_63_smo_18` (smoke-puff) |
| `eff10068001` | Dragon Grand — Ground Crack & Smoke Puff | red, orange, yellow | `AMT-` | world | `_01_hibi_172122` (ground-crack), `_1_hibi_1_17` (ground-crack), `_1_hibi_2_21` (ground-crack), `_1_hibi_3_22` (ground-crack), `_03_hibi_1819` (ground-crack) |
| `eff10068002` | Dragon Grand — Impact Burst & Scattered Debris | yellow, red, green | `AMT-` | world | `_00_impact_31` (impact-burst), `_15_chiri_20` (scattered-debris), `_16_chiri_20` (scattered-debris), `_40_smoke_2328` (smoke-puff), `_41_smo_5_27` (smoke-puff) |
| `eff10069001` | Tri-Pegasus — Speed Line & Smoke Puff | cyan, blue, green | `AMT-` | world | `_07_line_c1_16` (speed-line), `_07_line_c1_17` (speed-line), `_07_line_c1_18` (speed-line), `_21_smo_c1_28` (smoke-puff), `_25_aura_21` (energy-aura) |
| `eff10071001` | Ganimedepuroton — Boulder & Energy Disc | blue, cyan, purple | `AMT-` | world | `_00_revo_rock_24` (boulder), `_00_revo_rock_25` (boulder), `ca_disc2` (energy-disc), `ca_disc4` (energy-disc), `cb_disc` (energy-disc) |
| `eff10076001` | Eagle BaStar — Smoke Puff & Impact Flash | yellow, magenta, red | `AMT-` | world | `_10_kem_28` (smoke-puff), `_10_kem_29` (smoke-puff), `_15_kem_30` (smoke-puff), `_15_kem_31` (smoke-puff), `_40_hit_16` (impact-flash) |
| `eff10079001` | Gaia Break — Impact Flash & Speed Line | red, magenta, yellow | `AMT-` | world | `a_16_white1` (impact-flash), `c_16_line2` (speed-line), `c_16_smoke1` (smoke-puff), `c_17_smoke2` (smoke-puff), `c_18_light_a1` (light-glow) |
| `eff10086002` | Space Penguin — Motion Trail & Core Glow | blue, cyan, yellow | `AMT-` | world | `_61_kiseki_b16` (motion-trail), `_61_kiseki_f21` (motion-trail), `_62_kiseki_b17` (motion-trail), `_63_kiseki_f18ne` (motion-trail), `_66_kiseki_b20` (motion-trail) |
| `eff10093001` | AsarutoShoot — Ground Impact & Impact Flash | yellow, red, orange | `AMT-` | world | `_00_ground_16` (ground-impact), `_00_ground_31` (ground-impact), `_00_hit_32` (impact-flash), `_01_ahit_30` (impact-flash), `_01_smo_16` (smoke-puff) |
| `eff10093002` | AsarutoShoot — Smoke Puff & Core Glow | yellow, red, orange | `AMT-` | world | `_52_smo_16te` (smoke-puff), `_53_b_sin_25` (core-glow), `_53_c_kasa_26` (halo-dome), `_54_smo_24` (smoke-puff), `_62_smo_19te` (smoke-puff) |
| `eff10102001` | Tatsumakisenpuu — Smoke Puff | red, yellow | `AMT-` | world | `kem1` (smoke-puff), `kem2` (smoke-puff), `kem3` (smoke-puff), `kem4` (smoke-puff), `kem5` (smoke-puff) |
| `eff10102010` | Tatsumakisenpuu — Smoke Cloud & Solar Orb | red, orange, yellow | `AM--` | world | `kemuri` (smoke-cloud), `kemuri_center` (smoke-cloud), `kemuri_1` (smoke-cloud), `kemuri_2` (smoke-cloud), `kemuri_3` (smoke-cloud) |
| `eff10105001` | Jigokuguruma — Smoke Puff & Energy Sphere | yellow, magenta, green | `AMT-` | world | `c_16_smoke1` (smoke-puff), `c_17_smoke2` (smoke-puff), `c_18_smoke2` (smoke-puff), `c_19_smoke3` (smoke-puff), `c_20_smoke3` (smoke-puff) |
| `eff10108001` | Tamanoripiero — Smoke Puff & Energy Orb | red, yellow, orange | `AM--` | world | `smoke_16` (smoke-puff), `smoke_18` (smoke-puff), `smoke_19` (smoke-puff), `smoke_17` (smoke-puff), `smoke_22` (smoke-puff) |
| `eff10109001` | Noroi — Smoke Puff & Energy Aura | blue, red, purple | `AMT-` | world | `_010_smoke` (smoke-puff), `_020_smoke1` (smoke-puff), `_020_smoke2` (smoke-puff), `_020_smoke3` (smoke-puff), `_020_smoke4` (smoke-puff) |
| `eff10110001` | Super Arumajiro — Impact Flash & Smoke Puff | yellow, orange, red | `AM--` | world | `_00_hit_18` (impact-flash), `_02_hit_16` (impact-flash), `_02_hit_17` (impact-flash), `_15_smo_27` (smoke-puff), `_20_smo_26` (smoke-puff) |
| `eff10111001` | Dokugirinojutsu — Smoke Puff | blue, purple | `AMT-` | world | `_00_smoke` (smoke-puff), `_30_smoke_22` (smoke-puff), `_30_smoke_23` (smoke-puff), `_30_smoke_24` (smoke-puff), `_30_smoke_25` (smoke-puff) |
| `eff10113001` | Gorimuchuu — Smoke Puff | red, yellow, orange | `AMT-` | world | `_10_smoke_sc` (smoke-puff), `_20_smoke` (smoke-puff), `_0_kem_25` (smoke-puff), `_1_kem_26` (smoke-puff), `_2_kem_27` (smoke-puff) |
| `eff10116001` | Mogurafeinto — Particle Sparks | red, yellow, orange | `AM--` | world | `c_30_tubu1` (particle-sparks), `c_30_tubu2` (particle-sparks), `c_30_tubu3` (particle-sparks), `c_30_tubu4` (particle-sparks) |
| `eff10117001` | Kamaitachi — Wind Gust & Energy Pillar | green, cyan, blue | `AMT-` | world | `a_windtube1` (wind-gust), `a_windtube2` (wind-gust), `a_windtube3` (wind-gust), `c_round_wind0` (wind-gust), `c_round_wind2` (wind-gust) |
| `eff10127001` | NininSun Kyaku — Impact Flash & Speed Line | yellow, orange, red | `AMT-` | world | `_00_hit_18` (impact-flash), `_02_hit_17` (impact-flash), `_90_hit_28` (impact-flash), `_90_hit_29` (impact-flash), `_90_hit_34` (impact-flash) |
| `eff10129001` | Hitoriwantsu- — Motion Trail & Energy Sphere | yellow, red, orange | `AMT-` | world | `b_kiseki_set` (motion-trail), `b_kiseki_4` (motion-trail), `b_kiseki_5` (motion-trail), `b_kiseki_6` (motion-trail), `b_sphere` (energy-sphere) |
| `eff10131001` | Fu-sengamu — Explosion & Smoke Puff | magenta, red, orange | `AM--` | world | `bubble_bom_01` (explosion), `smoke_20` (smoke-puff), `smoke_21` (smoke-puff), `smoke_22` (smoke-puff), `smoke_23` (smoke-puff) |
| `eff10133001` | Arumajirosa-kasu — Impact Flash & Core Glow | yellow, orange, red | `AM--` | world | `_90_hit_28` (impact-flash), `_95_hit_30` (impact-flash), `_99_sin_31` (core-glow), `smoke_1` (smoke-puff), `smoke_10` (smoke-puff) |
| `eff10134001` | Judge Through 2 — Smoke Puff & Impact Burst | yellow, orange, red | `AMT-` | world | `c_31_smoke4` (smoke-puff), `c_32_smoke3` (smoke-puff), `c_33_smoke` (smoke-puff), `c_34_smoke1` (smoke-puff), `c_35_smoke2` (smoke-puff) |
| `eff10137001` | Aikidou — Wave & Smoke Puff | magenta, yellow, red | `AMT-` | world | `c_16_wave3` (wave), `c_21_smoke6` (smoke-puff), `c_22_smoke5` (smoke-puff), `c_23_smoke4` (smoke-puff), `c_24_smoke2` (smoke-puff) |
| `eff10138001` | Mogurashafuru — Smoke Puff & Impact Burst | red, yellow, orange | `AM--` | world | `c_10_smoke3` (smoke-puff), `c_11_smoke2` (smoke-puff), `c_12_smoke1` (smoke-puff), `c_20_smoke1` (smoke-puff), `c_21_smoke1` (smoke-puff) |
| `eff10139001` | Tatsumakidokugiri — Wind Gust & Light Glow | blue, purple, cyan | `AMT-` | world | `c_20_wind` (wind-gust), `c_21_wind` (wind-gust), `c_22_light` (light-glow), `c_23_light3` (light-glow), `c_23_wind` (wind-gust) |
| `eff10141001` | Meteor Shawa- — Star Particle & Explosion | red, yellow, orange | `AMT-` | world | `_01_star_16test1` (star-particle), `_05_bom_21` (explosion), `_06_bom_22` (explosion), `_07_bom_23` (explosion), `_12_bom_19` (explosion) |
| `eff10144001` | Oouchiwa — Energy Disc & Smoke Puff | orange, yellow, red | `AMT-` | world | `disc2` (energy-disc), `disc4` (energy-disc), `disc5` (energy-disc), `disc7` (energy-disc), `disc` (energy-disc) |
| `eff10148001` | Kangaru-Kick — Impact Burst & Kick Burst | yellow, red, magenta | `AMT-` | world | `_00_impact_21s` (impact-burst), `_01_kick_b_22` (kick-burst), `_02_kick_f_23` (kick-burst), `_20_smo_16` (smoke-puff), `_20_smo_17` (smoke-puff) |
| `eff10149001` | NarakuDrop — Jump Burst & Impact Flash | yellow, orange, red | `AMT-` | world | `_71_jump_26` (jump-burst), `a_hit` (impact-flash), `e_cylinder2` (energy-pillar), `f_cylinder4` (energy-pillar), `f_z_hit1_0` (impact-flash) |
| `eff10150001` | Shiza-su Bomb — Smoke Puff & Explosion | red, orange, yellow | `AMT-` | world | `a2_smokeshu1` (smoke-puff), `h1_bom_rotpos` (explosion), `h1_bomb00` (explosion), `h1_bomb01` (explosion), `h1_bomb02` (explosion) |
| `eff10151001` | Ji Ikarosu — Smoke Puff & Impact Flash | orange, yellow, red | `AMT-` | world | `_10_kem_28` (smoke-puff), `_10_kem_29` (smoke-puff), `_15_kem_30` (smoke-puff), `_15_kem_31` (smoke-puff), `hit` (impact-flash) |
| `eff10154001` | Biguka-do — Light Glow & Kick Burst | yellow, cyan, orange | `AMT-` | world | `_00_light_16` (light-glow), `_14_kick_b_21` (kick-burst), `_15_kick_f_20` (kick-burst), `_52_smoke_18` (smoke-puff), `_53_smoke_22` (smoke-puff) |
| `eff10155001` | Matador Feint — Flame & Smoke Puff | red, orange, yellow | `AMT-` | world | `_21_fire_30` (flame), `_30_smoke` (smoke-puff), `_01_smoke_22` (smoke-puff), `_02_smoke_23` (smoke-puff), `_03_smoke_24` (smoke-puff) |
| `eff10159001` | Air Raido — Kick Burst & Smoke Puff | yellow, red, orange | `AMT-` | world | `_00_kick_16` (kick-burst), `_34_smo_26` (smoke-puff), `_35_smo_28` (smoke-puff), `_36_smo_27` (smoke-puff), `_37_smo_29` (smoke-puff) |
| `eff10160002` | Judge Through 3 — Smoke Puff | red, orange, yellow | `AMT-` | world | `smoke_21` (smoke-puff), `smoke_22` (smoke-puff), `smoke_23` (smoke-puff), `smoke_26` (smoke-puff) |
| `eff10161001` | Doguran — Kick Burst & Smoke Puff | yellow, orange, red | `AMT-` | world | `_00_kick_17` (kick-burst), `_00_kick_18` (kick-burst), `_04_smo_20` (smoke-puff), `_05_smo_19` (smoke-puff), `_06_smo_21` (smoke-puff) |
| `eff10162001` | Ｕ Bo-to — Speed Line & Energy Pillar | yellow, orange, red | `AMT-` | world | `a_sen1` (speed-line), `b_sen2` (speed-line), `cylinder` (energy-pillar), `cylinder1` (energy-pillar), `smoke1_1` (smoke-puff) |
| `eff10163001` | UrutoraMoon — Shockwave Ring & Vortex | yellow, green, red | `AM--` | world | `_10_ring` (shockwave-ring), `_11_torus_b22` (vortex), `_11_torus_f23` (vortex), `_14_torus_20` (vortex), `_15_torus_c25te` (vortex) |
| `eff10200001` | The Wall — Smoke Cloud & Solar Orb | cyan, green, red | `AMT-` | world | `kemuri_1` (smoke-cloud), `kemuri_2` (smoke-cloud), `kemuri_3` (smoke-cloud), `kemuri_4` (smoke-cloud), `kemuri_5` (smoke-cloud) |
| `eff10201001` | Kira-suraido — Smoke Puff | red, orange, yellow | `AM--` | world | 31 nodes |
| `eff10204001` | Kuikudorou — Kick Burst & Smoke Puff | yellow, red, cyan | `AM--` | world | `_10_kick_1617` (kick-burst), `kick_h1_16` (kick-burst), `kick_h1_17` (kick-burst), `kick_h1_18` (kick-burst), `_20_smoke` (smoke-puff) |
| `eff10210001` | Ho-ntorein — Smoke Puff & Sand Cloud | orange, yellow, red | `AMT-` | world | `_00_smo_25` (smoke-puff), `_00_smo_26` (smoke-puff), `_00_smo_27` (smoke-puff), `_00_smo_28` (smoke-puff), `_00_smo_29` (smoke-puff) |
| `eff10212001` | Supiningukato — Core Glow & Energy Aura | cyan, green, yellow | `AMT-` | world | `_10_sin_21` (core-glow), `_20_sin_22` (core-glow), `_10_aura_16` (energy-aura), `_10_aura_17` (energy-aura), `_20_smo_16` (smoke-puff) |
| `eff10215001` | Doperugenga- — Smoke Puff & Mist Aura | blue | `AMT-` | world | `z_1_smo_1` (smoke-puff), `z_1_smo_2` (smoke-puff), `z_1_smo_3` (smoke-puff), `z_1_smo_4` (smoke-puff), `z_2_1_moy_s01` (mist-aura) |
| `eff10216001` | Kagomekagome — Impact Flash & Smoke Puff | yellow, orange, red | `AM--` | world | `_05_hit_26` (impact-flash), `_06_hit_25` (impact-flash), `_07_hit_24` (impact-flash), `_10_smo_30` (smoke-puff), `_20_smo_26` (smoke-puff) |
| `eff10217001` | Ha-vesuto — Smoke Puff & Vortex | yellow, red, cyan | `AMT-` | world | `_10_smoke_con` (smoke-puff), `smoke_16` (smoke-puff), `smoke_17` (smoke-puff), `smoke_18` (smoke-puff), `smoke_19` (smoke-puff) |
| `eff10219001` | Mega Kueiku — Ground Crack & Smoke Puff | yellow, red, orange | `AMT-` | world | `_10_hibi_19` (ground-crack), `_10_hibi_20` (ground-crack), `_11_hibi_18` (ground-crack), `_11_hibi_19` (ground-crack), `_15_hibi_22` (ground-crack) |
| `eff10225001` | Block Sa-kasu — Creature Tail & Energy Disc | yellow, red, orange | `AMT-` | world | `a_bc_tailsmoke1` (creature-tail), `a_bc_tailsmoke2` (creature-tail), `a_disc` (energy-disc), `b_disc` (energy-disc), `last_smoke_null` (smoke-puff) |
| `eff10227002` | The Tower — Shockwave Ring & Smoke Puff | cyan, blue, green | `AMT-` | world | `c_16_ring1` (shockwave-ring), `c_17_ring2` (shockwave-ring), `c_18_ring5` (shockwave-ring), `c_19_ring4` (shockwave-ring), `c_20_smoke2` (smoke-puff) |
| `eff10231001` | JaiantoSpin — Smoke Puff & Stone | yellow, red, magenta | `AMT-` | world | `_20_smo_test1` (smoke-puff), `_77_stone_31` (stone), `_78_stone_1` (stone), `_78_stone_2` (stone), `_78_stone_3` (stone) |
| `eff10232001` | Feikubonba- — Explosion & Flash Burst | yellow, red, orange | `AM--` | world | `_10_bom` (explosion), `_10_expls_23` (explosion), `_20_expls_24` (explosion), `_30_expls_25` (explosion), `_40_flash_26` (flash-burst) |
| `eff10233001` | Borukeinokato — Core Glow & Ground Impact | red, orange, yellow | `AMT-` | world | `_10_sin_21` (core-glow), `_20_sin_22` (core-glow), `_00_ground_24` (ground-impact), `_10_aura_16` (energy-aura), `_10_aura_17` (energy-aura) |
| `eff10233002` | Borukeinokato — Core Glow & Boulder | yellow, red, orange | `AMT-` | world | `_39_gro_sin_b_17` (core-glow), `_61_rock_b_26` (boulder), `_62_rock_b_27` (boulder), `_63_rock_b_28` (boulder), `_64_rock_b_29` (boulder) |
| `eff10234001` | Rock Wall Damu — Barrier Block & Smoke Puff | red, orange, yellow | `AMT-` | world | `_05_1_gripblock` (barrier-block), `_20_1_smoke1` (smoke-puff) |
| `eff10234002` | Rock Wall Damu — Smoke Puff & Electric Spark | orange, yellow, green | `AMT-` | world | `_20_1_smoke2` (smoke-puff), `_30_1_smoke2` (smoke-puff), `_40_3_smoke3` (smoke-puff), `_52_spark1_0` (electric-spark), `_52_spark2_0` (electric-spark) |
| `eff10234003` | Rock Wall Damu — Stone & Smoke Puff | orange, red, yellow | `AMT-` | world | `_33_1_stone2` (stone), `z20_1_smoke2` (smoke-puff) |
| `eff10235001` | Super Shikofumi — Shadow Aura & Shockwave | yellow, red, magenta | `AMT-` | world | `a_Foot_Shadow` (shadow-aura), `c_30_shock` (shockwave), `c_30_suna_set` (solar-orb), `c_31_torus` (vortex), `c_32_torus` (vortex) |
| `eff10235002` | Super Shikofumi — Smoke Puff & Shockwave | red, yellow, magenta | `AMT-` | world | `c_48_smoke1` (smoke-puff), `c_49_smoke1` (smoke-puff), `c_50_shock_smoke` (shockwave), `c_60_shock` (shockwave), `y_20_shock_22` (shockwave) |
| `eff10239001` | No-esukeipu — Shockwave & Smoke Puff | yellow, orange, red | `AM--` | world | `d_n_e_shockB_1` (shockwave), `d_n_e_shockB_2` (shockwave), `e_n_e_shockC_1` (shockwave), `e_n_e_shockC_2` (shockwave), `n_e_smoB_G1` (smoke-puff) |
| `eff10239002` | No-esukeipu — Sonic Wave & Impact Flash | yellow, green, orange | `AM--` | world | `a_Gsmash_sonic6` (sonic-wave), `c_90_hit_28` (impact-flash), `c_95_hit_30` (impact-flash), `smoke_10` (smoke-puff), `smoke_11` (smoke-puff) |
| `eff10244001` | Mega Wall — Impact Burst & Ground Crack | yellow, orange, red | `AM--` | world | `_10_imp_16` (impact-burst), `_10_imp_17` (impact-burst), `_27_hibi_28` (ground-crack), `_28_hibi_29` (ground-crack), `_29_hibi_30` (ground-crack) |
| `eff10245001` | Ro-doro-ratakuru — Smoke Puff & Energy Aura | blue, red, magenta | `AMT-` | world | `smoke_1` (smoke-puff), `smoke_11` (smoke-puff), `smoke_12` (smoke-puff), `smoke_13` (smoke-puff), `smoke_14` (smoke-puff) |
| `eff10246001` | Gudosumeru — Energy Disc & Smoke Puff | magenta, cyan, red | `AMT-` | world | `disc` (energy-disc), `sm_a_smoke` (smoke-puff), `sm_b_smoke` (smoke-puff), `sm_d_smoke` (smoke-puff), `sm_f_smoke` (smoke-puff) |
| `eff10249001` | Senpuujin — Energy Pillar & Wind Gust | red, cyan, yellow | `AMT-` | world | `c_30_cylinder` (energy-pillar), `c_31_cylinder1` (energy-pillar), `c_31_cylinder2` (energy-pillar), `c_60_cylinder_se` (energy-pillar), `c_60_cylinder14` (energy-pillar) |
| `eff10250001` | Madoekusupuresu — Energy Sphere & Light Glow | blue, yellow, magenta | `AM--` | world | `a_black_sphere` (energy-sphere), `c_20_light7` (light-glow), `c_20_light8` (light-glow), `c_20_light9` (light-glow), `c_40_light_set` (light-glow) |
| `eff10254001` | Snow Angel — Ground Impact & Ice Crystal | cyan, blue | `AMT-` | world | `a_ground` (ground-impact), `d_ice1` (ice-crystal), `e_ice2` (ice-crystal), `e_ice3` (ice-crystal), `e_smoke2` (smoke-puff) |
| `eff10257001` | Deza-toStorm — Kick Burst & Ground Impact | red, yellow, magenta | `AMT-` | world | `_00_kick_16` (kick-burst), `_10_ground_17` (ground-impact), `_15_a_smoke_29` (smoke-puff), `_20_a_smoke_18` (smoke-puff), `_21_b_smoke_19` (smoke-puff) |
| `eff10258001` | Suni-kingureido — Smoke Puff | green, orange, yellow | `AM--` | world | `_84_smo_20` (smoke-puff), `_85_smo_21` (smoke-puff), `_86_smo_19` (smoke-puff), `_87_smo_18` (smoke-puff), `_88_smo_16` (smoke-puff) |
| `eff10259001` | GureibuStone — Shockwave & Smoke Puff | yellow, red, green | `AMTP` | world | `G_shock_01a` (shockwave), `G_shock_01b` (shockwave), `G_shock_01c` (shockwave), `G_shock_02a` (shockwave), `G_shock_02a1` (shockwave) |
| `eff10261001` | Heavy/Iron Wall — Smoke Puff & Sand Cloud | red, yellow, orange | `AMT-` | world | `_03_smo_18` (smoke-puff), `_04_smo_19` (smoke-puff), `_05_smo_20` (smoke-puff), `_10_smo2223` (smoke-puff), `_10_smock_22` (smoke-puff) |
| `eff10262001` | Pawa-cha-ji — Ground Impact & Smoke Puff | yellow, red, magenta | `AMT-` | world | `b_ground_01` (ground-impact), `_81_smo_30` (smoke-puff), `f_aura` (energy-aura), `g_aura` (energy-aura), `h_aura` (energy-aura) |
| `eff10264001` | Werukamubaku — Smoke Puff & Kick Burst | yellow, magenta, cyan | `AMT-` | world | `_05_smo_sc` (smoke-puff), `_05_smosc_17` (smoke-puff), `_05_smosc_18` (smoke-puff), `_05_smosc_19` (smoke-puff), `_15_kick_f_20` (kick-burst) |
| `eff10265001` | Rolling Suraido — Smoke Puff & Kick Burst | yellow, red, orange | `AMT-` | world | `_30_smo_sc_25` (smoke-puff), `_40_smo_16` (smoke-puff), `_41_smo_17` (smoke-puff), `_42_smo_18` (smoke-puff), `_43_smo_19` (smoke-puff) |
| `eff10267001` | Stone Purizun — Smoke Puff | yellow, orange, red | `AM--` | world | `_20_smo_16` (smoke-puff), `_20_smo_18` (smoke-puff), `_20_smo_20` (smoke-puff), `_20_smo_21` (smoke-puff), `z10_smo_16` (smoke-puff) |
| `eff10268001` | The Mountain — Ground Crack & Stone | red, orange, green | `AMT-` | world | `_03_hibi_30` (ground-crack), `_04_hibi_29` (ground-crack), `_05_stone_30` (stone), `_05_stone_31` (stone), `_05_stone_32` (stone) |
| `eff10271001` | Go-tou Heru — Motion Trail & Smoke Puff | orange, red, blue | `AMT-` | world | `_05_kiseki_17` (motion-trail), `_06_kiseki_16` (motion-trail), `_20_smo_19` (smoke-puff), `_20_smo_20` (smoke-puff), `_20_smo_21` (smoke-puff) |
| `eff10306001` | Go-ruzurashi — Sonic Wave & Impact Flash | cyan, yellow, red | `AMT-` | world | `_03_sonic_31` (sonic-wave), `_05_sonic_30` (sonic-wave), `_10_hit_16` (impact-flash), `_10_hit_17` (impact-flash), `_11_hit_19` (impact-flash) |
| `eff10308001` | Puresha-Punch — Smoke Puff & Kick Burst | yellow, cyan, red | `AMT-` | world | `kem_1_pose` (smoke-puff), `kem_1_01_31` (smoke-puff), `kem_1_02_30` (smoke-puff), `kem_1_03_31` (smoke-puff), `kem_1_04_31` (smoke-puff) |
| `eff10309001` | Tornado Catch — Smoke Cloud & Sand Cloud | yellow, cyan, magenta | `AMT-` | world | `_11_kemuri_26` (smoke-cloud), `_13_kemuri_24` (smoke-cloud), `_14_kemuri_23` (smoke-cloud), `_20_sand_31` (sand-cloud), `_21_sand_30` (sand-cloud) |
| `eff10315001` | WairudoClaw — Smoke Puff & Energy Aura | yellow, red, magenta | `AMT-` | world | `_20_smo_20` (smoke-puff), `_21_smo_21` (smoke-puff), `_22_smo_22` (smoke-puff), `_23_smo_23` (smoke-puff), `_24_smo_24` (smoke-puff) |
| `eff10322001` | Infinite NoWall — Smoke Puff & Impact Flash | cyan, green, yellow | `AMT-` | world | `smoke_01` (smoke-puff), `smoke_02` (smoke-puff), `smoke_03` (smoke-puff), `x_hit_01` (impact-flash) |
| `eff10324001` | DokonjouCatch — Energy Cone & Impact Flash | red, yellow, orange | `AMT-` | world | `cone1` (energy-cone), `n_hit_2` (impact-flash), `cone` (energy-cone), `p_hit_03` (impact-flash), `q_hit_01` (impact-flash) |
| `eff10327001` | Chabudaigaeshi — Smoke Puff & Impact Burst | yellow, red, orange | `AMT-` | world | `b_smoke1` (smoke-puff), `c_smoke1` (smoke-puff), `ca_smoke3` (smoke-puff), `d_smoke1` (smoke-puff), `e_smoke1` (smoke-puff) |
| `eff10330001` | Drill Sumasha- — Energy Aura & Giant Hand | cyan, yellow, red | `AMT-` | world | `_10_aura_18` (energy-aura), `_10_aura_con1920` (energy-aura), `_30_hand_con16` (giant-hand), `_10_aura_16` (energy-aura), `_17_aura_31` (energy-aura) |
| `eff10331002` | BunshinBlock — Smoke Puff & Energy Aura | yellow, red, cyan | `AMT-` | world | `_10_smo_167301` (smoke-puff), `_30_smo_1_16` (smoke-puff), `_30_smo_2_17` (smoke-puff), `_30_smo_3_30` (smoke-puff), `_30_smo_4_31` (smoke-puff) |
| `eff10333001` | Surashuneiru — Impact Flash & Impact Burst | yellow, purple, cyan | `AMT-` | world | `c_52_hit2` (impact-flash), `c_52_hit4` (impact-flash), `c_54_impact2` (impact-burst), `c_70_isi` (rock-debris), `c_71_isi1` (rock-debris) |
| `eff10337001` | Suwandaibu — Earth Clod & Impact Flash | yellow, red, orange | `AMT-` | world | `_01_soil_31` (earth-clod), `_10_hit_18` (impact-flash), `_20_aura_20` (energy-aura), `_20_aura_21` (energy-aura), `_24_imp_23` (impact-burst) |
| `eff10338002` | God Hand Triple — Smoke Puff & Impact Flash | magenta, cyan, red | `AMT-` | world | `_70_smoke2` (smoke-puff), `w_hit1` (impact-flash), `x_hit5` (impact-flash), `x_hit6` (impact-flash) |
| `eff10344002` | Fist of Justice — Giant Hand & Smoke Puff | yellow, red, orange | `AMT-` | world | `f_hand_cns1` (giant-hand), `a_hand_hikari1` (giant-hand), `b_hand_hikari2` (giant-hand), `f_hand_cns2` (giant-hand), `c_hand_smo1` (giant-hand) |
| `eff10345002` | Ba-nauto — Smoke Puff & Particle Sparks | red, yellow, orange | `AM--` | world | `c_37_smoke4` (smoke-puff), `c_37_smoke5` (smoke-puff), `c_38_smoke3` (smoke-puff), `c_38_smoke4` (smoke-puff), `c_39_smoke2` (smoke-puff) |
| `eff10352001` | Tamashii The Hand — Spark & Vortex | blue, magenta, red | `AMT-` | world | `a_spacebg` (spark), `c_storm1_1` (vortex), `c_storm2_1` (vortex), `c_storm3_1` (vortex), `c_storm4_1` (vortex) |
| `eff10353001` | God Hand X — Smoke Puff & Giant Hand | red, magenta, cyan | `AMT-` | world | `a1_smoke2` (smoke-puff), `f_hand_cns1` (giant-hand), `a_hand_hikr_1` (giant-hand), `b_sparkr_1` (electric-spark), `b_sparkr_2` (electric-spark) |
| `eff10354001` | Maou the Hand — Vortex & Smoke Puff | magenta, purple, blue | `AMT-` | world | `c_storm3_1` (vortex), `c_storm4_1` (vortex), `c_storm5_1` (vortex), `j2_smo_21` (smoke-puff), `j2_smo_23` (smoke-puff) |
| `eff10355001` | God Catch — Smoke Puff & Electric Spark | yellow, orange, magenta | `AMT-` | world | `c_21_smoke5` (smoke-puff), `c_21_smoke6` (smoke-puff), `c_22_smoke5` (smoke-puff), `c_22_smoke6` (smoke-puff), `c_23_smoke1` (smoke-puff) |
| `eff10357001` | Flash Apa- — Smoke Puff & Energy Pillar | yellow, orange, cyan | `AMT-` | world | `kemukemu_1` (smoke-puff), `kemukemu_2` (smoke-puff), `cylinder1` (energy-pillar), `cylinder2` (energy-pillar), `d_wall_01` (earth-wall) |
| `eff10360001` | Bigusupaida- — Lightning Bolt & Smoke Puff | red, blue, yellow | `AMT-` | world | `c_inazuma3` (lightning-bolt), `d_inazuma4` (lightning-bolt), `e_inazuma5` (lightning-bolt), `w_kem_b` (smoke-puff), `w_kem_c` (smoke-puff) |
| `eff10362001` | Colosseo Guard — Smoke Puff & Slash Cut | blue, cyan, yellow | `AMT-` | world | `_05_smo_sc_23` (smoke-puff), `_10_smo_sc_21cut` (slash-cut), `_15_smo_sc_21` (smoke-puff), `_16_smo_sc_22` (smoke-puff), `_20_smo_sc_21te` (smoke-puff) |
| `eff10368001` | Haiborute-ji — Smoke Puff & Lightning Bolt | blue, cyan, green | `AMT-` | world | `_20_smo_16` (smoke-puff), `_21_smo_17` (smoke-puff), `_22_smo_18` (smoke-puff), `_23_smo_19` (smoke-puff), `_24_smo_20` (smoke-puff) |
| `eff10369001` | Omega the Hand — Ground Impact & Vortex Swirl | red, orange, yellow | `AMT-` | world | `a_16_ground1` (ground-impact), `b_20_uzu1` (vortex-swirl), `c_21_smokw1` (smoke-puff), `c_22_smoke1` (smoke-puff), `c_23_smokw2` (smoke-puff) |
| `eff10370002` | Electric Trap — Lightning Bolt & Smoke Puff | blue, cyan, orange | `AMT-` | world | `_10_ina_17` (lightning-bolt), `_11_ina_18` (lightning-bolt), `_12_ina_19` (lightning-bolt), `_15_smo_20` (smoke-puff), `_16_smo_21` (smoke-puff) |
| `eff10371001` | Ho-ri-Zone — Energy Disc & Smoke Puff | magenta, red, yellow | `AMT-` | world | `a_disc` (energy-disc), `c_disc` (energy-disc), `c_disc1` (energy-disc), `d_disc` (energy-disc), `d_smoke` (smoke-puff) |
| `eff10372001` | Ji Endo — Explosion & Particle Sparks | blue, yellow, magenta | `AMT-` | world | `_10_bomb` (explosion), `_10_tubu_24` (particle-sparks), `_11_tubu_24` (particle-sparks), `_12_tubu_24` (particle-sparks), `_13_tubu_24` (particle-sparks) |
| `eff10400001` | Tiger Drive — Vortex Swirl & Smoke Puff | yellow, red, magenta | `AMT-` | world | `c_18_uzu2` (vortex-swirl), `c_21_smoke3` (smoke-puff), `c_21_smoke4` (smoke-puff), `c_22_smoke4` (smoke-puff), `c_22_smoke5` (smoke-puff) |
| `eff10401002` | Excalibur — Mist Aura & Shockwave Ring | orange, yellow, green | `AMT-` | world | `c_moya1` (mist-aura), `g_ring` (shockwave-ring), `a1_smoke2` (smoke-puff), `b_flash1` (flash-burst), `c_tails1` (creature-tail) |
| `eff10409001` | 皇帝Penguin 3 No. — Smoke Puff & Impact Flash | yellow, orange | `AMT-` | world | `_11_smo_f17` (smoke-puff), `_12_smo_f17` (smoke-puff), `_13_smo_b17` (smoke-puff), `_14_smo_17` (smoke-puff), `_16_smo_f20` (smoke-puff) |
| `eff10424001` | Pegasus Shot — Pegasus & Core Glow | cyan, yellow, blue | `AMT-` | world | `_1516_pegasus` (pegasus), `_55_sin_27` (core-glow), `_56_sin_25` (core-glow), `_70_ring_20` (shockwave-ring), `_70_ring_22` (shockwave-ring) |
| `eff10427001` | Grand Fire — Ground Crater & Ground Flame | yellow, orange, red | `AMT-` | world | `a1_egure_` (ground-crater), `a2_gframe1_4` (ground-flame), `b_risesmoke2` (smoke-puff), `b_risesmoke3` (smoke-puff), `c1_zan1` (afterimage-slash) |
| `eff10433001` | SuRing Shot — Kick Burst & Impact Flash | yellow, red, orange | `AMT-` | world | `_02_kick_23_tx09` (kick-burst), `_11_hit_17_tx01` (impact-flash), `_25_sin_16_tx02` (core-glow), `_25_sin_17_tx02` (core-glow), `_30_imp_19_tx03` (impact-burst) |
| `eff10435001` | 皇帝Penguin X — Impact Flash & Core Glow | red, orange, yellow | `AMT-` | world | `_00_hit_con` (impact-flash), `_00_sin_25` (core-glow), `_05_hit_32` (impact-flash), `_00_hit_con1` (impact-flash), `_96_sin_25` (core-glow) |
| `eff10435002` | 皇帝Penguin X — Impact Flash & Smoke Puff | red | `AMT-` | world | `_58_ahit_30` (impact-flash), `_60_smo_16` (smoke-puff), `_61_smo_17` (smoke-puff), `_62_smo_19` (smoke-puff), `_63_smo_18` (smoke-puff) |
| `eff10443001` | Death Rain — Energy Disc & Explosion | red, orange, yellow | `AMT-` | world | `_00_disc5` (energy-disc), `_11_bom_s_17` (explosion), `_12_bom_t_18` (explosion), `_13_bom_t_19` (explosion), `_14_bom_s_23` (explosion) |
| `eff13054001` | Match Event (130540) — Smoke Cloud | orange, yellow, red | `AM--` | world | `kemuri` (smoke-cloud), `kemuri7` (smoke-cloud) |
| `eff13064001` | Match Event (130640) — Impact Flash & Particle Sparks | yellow, orange, red | `AM--` | world | `hit` (impact-flash), `hit_2` (impact-flash), `tubu1` (particle-sparks), `tubu10` (particle-sparks), `tubu11` (particle-sparks) |
| `eff13070001` | Match Event (130700) — Impact Flash & Smoke Puff | yellow, orange, red | `AM--` | world | `c_31_hit1` (impact-flash), `smoke_19` (smoke-puff), `smoke_7` (smoke-puff), `smoke_11` (smoke-puff), `smoke_18` (smoke-puff) |
| `eff40000403` | Perfect Zone Press — Impact Flash & Particle Sparks | yellow, red | `AM--` | screen-2D | `hit3_1` (impact-flash), `hit3_2` (impact-flash), `z_tubu3` (particle-sparks) |
| `eff40000404` | Perfect Zone Press — Impact Flash & Particle Sparks | yellow, red | `AM--` | screen-2D | `hit4_1` (impact-flash), `hit4_2` (impact-flash), `z_tubu4` (particle-sparks) |
| `eff40000801` | Crescent Moon Formation — Smoke Puff | yellow | `AMT-` | player-attached | `a1_smoke2` (smoke-puff), `a1_smoke3` (smoke-puff), `a2_smoke1` (smoke-puff), `k1_0_backsmoke4` (smoke-puff), `k2_2_backsmoke1` (smoke-puff) |
