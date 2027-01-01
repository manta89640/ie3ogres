# Great Valley playthrough audit

Tested on 2026-12-23 on `custom-moves`. The playable build is `build/ie3ogre.jp.nds`. Its SHA-1 was `a1e044c6590bf5f50b8eacaa3007c834c0c56aee`. The release starts with Kanon on Future Street. Great Valley joins at the chapter 1 team selection.

## Findings and fixes

| Area | What went wrong | What changed |
| --- | --- | --- |
| Little Gigant final | The opening sequence tried to turn and move Gouenji while he was benched. The lower screen stayed black for over 5,000 frames despite input. | The scene keeps each named starter when available. Otherwise it uses the on-field keeper or forward. The movie, opposition goal and return to play ran in melonDS. |
| Selection matches | Both sides share a script with camera, movement and ball commands for players who can be absent. | Those commands can use the corresponding formation positions. Both choices reached open play. |
| Chapter 4 | Match 9 moved Kidou without checking he was on the pitch. | The same starter check now covers Kidou in the scripted sequence. |
| Movie gallery | Winning with a custom lineup could skip the only unlocks for movies 23, 26, 27 and 40. | The victory events also grant these unlocks, alongside the existing move rewards. |
| Save data | The binder holds 480 bits, indexed 0–479. Recruiting a player with Fire Pillar (480) changed the adjacent versus ground from 66 to 67. | Both menu readers and the writer use the saved array size. The same recruitment kept ground 66. Move slots still store IDs through 499. IDs 480 and above have no individual seen flag in this save format. |

## Verification and limits

- Built the mod and checked the shipped event, text, match and action archives against the ROM. Checked block pairs and expression references in 3,624 events, 83 match scripts and 666 actions.
- Booted the normal prologue to free movement. In a separate melonDS fixture, staged matches 3, 4, 6, 7, 9, 10, 11, 12, 15 and 17 with the Great Valley eleven. All reached live play. Rechecked 9 and 17 after the binder change.
- Ran the player, formation, recruitment, route, kit, stadium, movement, skill and shot checks. The match replay covered six block transitions and 468 staged move scripts. Two stock effect references (10259010 and 10415010) were already absent and are allowed by the existing test. No related progression failure was observed.
- Round-tripped a synthetic save with Great Valley, high move IDs and both route banks. Both copies validated. Run `.venv/bin/python tools/mods/test_mod_save.py --replay` for the save and recruitment checks. This uses the local melonDS wrapper and the pre-prologue-restoration event archive from `a658a47eb` in a temporary ROM.

## Chapter transitions and save recovery

On 2026-12-23, the normal prologue and ten staged chapter endings reached playable maps in melonDS. The last transition included the credits and the first postgame objective. The game saved through the field menu at each checkpoint.

| Destination | Story flag | Map |
| --- | ---: | --- |
| Chapter 1 | 10040 | mr88b41 |
| Chapter 2 | 20150 | mr19i03 |
| Chapter 3 | 30200 | mr07b03 |
| Chapter 4 | 40200 | mr07b03 |
| Chapter 5 | 50200 | mr21b01 |
| Chapter 6 | 60200 | mr21b03 |
| Chapter 7 | 70200 | mr21b01 |
| Chapter 8 | 80200 | mr21b01 |
| Chapter 9 | 90200 | mr32i01 |
| Chapter 10 | 100200 | mr21i04 |
| Postgame | 110200 | mr22b02 |

For each reload, the test transfers just the 64 KiB cartridge save into a cold boot of the playable ROM, selects Continue and overwrites the slot. Both copies then validate. The save counter and play time advance, and the story variables, objective, map, player records and team data survive the round trip. A further reload and overwrite with both copies already populated passed in chapters 1, 2, 7, 10 and the postgame.

Run `.venv/bin/python tools/mods/test_story_chapters.py` after `make`. To test selected destinations, append their numbers, for example `2 7 11`. The test needs the same local melonDS wrapper and Git history as the recruitment replay. It uses a temporary ROM with the Great Valley opening setup from `a658a47eb` and the current ending and destination scripts. Loading the starting map matters. Skipping it entirely in an early fixture closed the sound archive during map teardown, leaving the next scene waiting for audio.

Each ending starts independently with a prepared squad and event counter. These checks do not cover a continuous campaign, every intervening objective, all match outcomes, saves from older builds or physical hardware.

## Chapter 3 scouting

For 「カタールにくわしい人と　合宿所へ！」, use the 人脈システム at the lodge entrance or in the caravan. Move one node down from Yoroi (よろい) to Rakuda (ラクダ) and confirm the 65 Friendship Point request. Recruit him outside the sewing machine shop beside 虎ノ屋, then return to the lodge.

The original board started with Endou, who joins Great Valley only after the credits. Both board tables now use Yoroi at node zero. All 179 node indices stay the same.

## Story matches with a custom lineup

On 2027-01-01, seven matches stopped requiring Japan starters. The regular score, full-time and Game Over callbacks decide the result. The script no longer puts Japan players on the field, teaches their moves on victory or requires a specific player to take a shot. Postgame scouting still grants those players their story moves.

| Match | Scripted action | Team reward |
| --- | --- | --- |
| Big Waves | Box Lock Defense and a Megalodon goal. Their keeper uses Great Barrier Reef after halftime. | Dancing Ball Escape (899) |
| Desert Lion | Opening tackle and team fatigue in the heat | |
| Fire Dragon | Perfect Zone Press and a Chaos Break goal | Route of Sky (881) |
| Knights of Queen | Absolute Knights and Excalibur, then Invincible Lance and Paladin Strike after halftime | Dual Typhoon (883) |
| Team K | Emperor Penguin X goal | |
| The Empire | Opening steal and first opposing duel | |
| Team Garshield | Opening duel against the designated opponent | |

The three counters play and grant their items during the match. An older save that has already passed one of these games will not replay it automatically. The keeper receives the ball inside the pitch after England shoots. Giving the keeper possession on the goal line caused an own goal in melonDS.

The match selection and timing live in `tools/mods/gv_match_events.py`. Its source window numbers refer to the original scripts. The chapter dialogue tables index the shorter scenes after the conversion. To check a change to the selection, start from the original match and text pair, run `free_lineup` and apply the match spec from `gv_campaign.all_specs()` through `gv_script.rewrite_script`. The campaign installer also accepts previously converted scripts.

Staged melonDS runs with the Great Valley eleven verified the three inventory changes and the return to play. The replays advanced the game clock to reach halftime in Australia and England. They did not play a continuous tournament or cover every possible lineup.
