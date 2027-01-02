# CPU match play

## What the engine decides

Single-player full matches at levels 1 through 99 use the same tactics. The ball, encounters, stamina, movement limits, offside and action legality remain engine decisions. Wireless play, multiplayer, mini-battles, event playback and cutscenes keep the original decision path.

The match loop in `CUtilGameMatchFlow.cpp` updates movement and the ball before it schedules a thinker. The ITCM `canUnitControlBall` routine dispatches one eligible unit, with periodic priority for the holder. An instruction can therefore outlive several decisions by teammates. The hook called `updateGoalkeeperThink` serves outfield players too. Keepers enter the team plan through `thinkActionTacticsMove` after queued actions, restarts and waypoints. The engine handles loose balls and shot trajectories.

Three distinctions matter when interpreting traces.

- Formation groups 2 and 4 mean defender and forward. The names of some legacy helpers imply the reverse. Check the slot depths in `fmt.pkb` and the runtime coordinates.
- Action 14 can be a live forward run. In Arsenal's opening all three forwards moved while the timer at offset 0x22 counted down from 50. The movement routine checks that timer for chasing. Using it to reject every receiver removed the whole front line. The planner accepts available off-ball teammates during this cooldown and leaves action locks, freeze time and ball collection to the engine.
- A pass target is an instruction. Errors, moving players, interceptions, touches and queued actions can change who gets the ball. A shot instruction can still enter a command menu or be blocked.

## Hissatsu selection

The CPU considers all six skill slots. For each legal move it asks the match engine for power with the midpoint roll (context 1). This includes partner contributions, mastery, effective stats, elements, support, stamina and fever. The comparison uses the strongest legal response available to the opponent. It never reads the command selected in the opposing menu. Scripted commands still take precedence.

Field encounters compare action priority first. At equal priority the selector estimates the chance of winning from the ratio of cubed powers, rounded to integer percentages before cubing. Shots and saves use the power margin as a confidence score. The estimate omits the final random roll and exceptional level-based outcomes. The selector spends more freely late in close games and keeps TP when cheaper moves have a comfortable margin. A same-team chain participant is evaluated as an attacker against the opposing keeper.

## Possession

The team uses pitch coordinates with positive y toward the goal. Movement estimates combine consecutive position samples, with resets on time gaps and discontinuities. The pass evaluator checks current and projected lanes, onside receivers, space to reach the lead, and one more pass after a short gain. It discounts unproductive returns to the previous holder. A central cutback from the wing can outrank a forward ball.

The support plan is shared across individual decisions. It reserves one chain lane when possible, picks an outlet in passing range, sends a separate player into depth, then separates other support runs. It refreshes on changes of possession or carrier and after 240 match-clock units. The offside limit is applied again when a player receives an instruction.

## Finishing

The planner and the engine now both use the player's passing range for eligible single-player opponents. Previously the engine checked normal shots and chains against 80% of that range even when the planner saw a clear route. The linked test checks a point at 90% of range, another beyond the limit, and the original restriction outside CPU match play.

Near goal, a change of carrier or support plan triggers a comparison of the best available shot with the keeper's strongest response. This estimate ignores any earlier shot record. A clear central opportunity or an exhausted keeper encourages an earlier attempt. A poor angle favors the cutback. A chain runner seeks an unblocked position on the shot line. The carrier can take a short step to give the runner time when under little pressure. The engine still decides whether a chain actually triggers.

Forwards stage their runs onside. A moving receiver near the line can get a lead pass beyond it. Carriers can challenge an isolated weaker defender, with safeguards for fatigue, defensive territory, a second marker and opposing fever.

## Defending a break

Near goal, the team chooses the player who closes down the carrier and the player who protects the shot lane together. The press targets a short projection of the dribbler. At the byline the spare defender moves inside to cover the cutback. The remaining markers rank receivers by their approach to goal, role, shot strength, recent touches and position relative to the ball. A player who repeatedly receives the ball attracts closer attention. That bias decays as play goes elsewhere.

An existing assignment wins a close comparison while the same opponent has possession. A change of carrier or a gap in observations discards this preference. An exhausted player can still press when close enough. A defender who cannot act leaves the assignment pool.

## Goalkeepers

In open play the keeper uses the angles to both posts and the carrier's recent movement. A central one-on-one invites a step out. Defensive cover or a runner waiting for a cutback reduces that step. The keeper stays deeper against a distant opponent with an available long shot. The engine handles close challenges, ongoing rushes and saves.

Before the kick the keeper estimates each legal shot using the same distance bands as `applyShootCommandBonus`. Long-shot techniques retain more power beyond normal range. Once a kick has been taken, the keeper-only prompt uses the recorded shot, including deflections and the strongest technique in a chain. The forecast and goal duel share the same power calculation. The forecast uses the midpoint roll and leaves the shot bonus and random streams untouched.

A comfortable margin lets the keeper save TP for another attempt. A close score late in the game, fever or a chain increases the margin sought. A catch gets extra weight when an attacker can collect a rebound. Forced commands still take priority.

While the keeper holds the ball, two teammates can offer separate outlets. The keeper checks range, offside, current and projected pressure, the next pass and the cost of losing possession in the middle. At very close range a marker blocks passes in their direction while leaving angled exits available. If no route qualifies, the engine chooses the clearance.

## Adjusting to the opponent

The CPU tracks what happens during the current period. Observing the same carrier on successive updates does not count as repeated receptions. A change of player in a formation slot clears the previous player's history.

- Two recent attacks down the same flank can bring an extra midfielder or wide defender across. Pressure, goal cover and marks are assigned first. A central defender keeps their position, and there is no extra assignment if a teammate already covers the target.
- Repeat receivers get closer goal-side marks. Three successive quick transfers bring another marker into play and move other markers farther into passing lanes outside the danger area. The game clears the last passer at reception, so the CPU infers transfers from consecutive holders, distance and timing. This can include some loose balls. Regaining possession or a long hold ends the sequence.
- Two recent successful dribbles can draw a stronger, goal-side presser who protects the route inside. Near goal or when chasing a late deficit the team closes down directly. Only completed encounter records with both commands count. Fouls are ignored and a lost duel reduces the tendency.

## Reproduction

Run the following from the repository root after building on custom-moves.

```sh
clang++ -std=c++11 -Wall -Wextra -Werror -Iinclude tools/mods/test_elite_tactics.cpp -o /tmp/elite_tactics
/tmp/elite_tactics
.venv/bin/python tools/mods/test_elite_commands.py
.venv/bin/python tools/mods/test_elite_match.py --team 677 --level 44 --frames 1200
.venv/bin/python tools/mods/test_elite_match.py --team 678 --level 99 --keeper --frames 1200
.venv/bin/python tools/mods/test_elite_match.py --team 35 --level 1 --turnover
.venv/bin/python tools/mods/test_elite_match.py --team 677 --level 44 --breakaway
```

The fixture loads a specified squad and level in the opening match. It does not play a route save. Use --defend when testing a defensive opening. Use --turnover to give a home midfielder possession once the CPU decides. The JSON records target lengths and signed gains in pitch units, the next different owner observed after a pass, shot origins and a count of teammates more than 18 units ahead within passing range across carry ticks. The last count ignores marking and offside. A replay can end before a new owner appears.

The breakaway test places the home midfielder wide and a second attacker near the penalty spot. It checks the live assignment table for three different outfield players pressing the ball, covering the goal and marking that runner. It also checks that the keeper shades the near post while remaining close to the line. The keeper replay checks a forward release and the next player to take possession. In the level 99 City opening the keeper aimed 116 pitch units away for a gain of 22. A defender took the pass and passed to midfield. The native marking test varies location, score pressure and the number of available defenders across 12,012 cases.

The command test copies a level 99 Arsenal match from melonDS into Unicorn. It calls the game's ARM code directly to check move choices, forced and locked slots, the player-control guard and both random number streams. It compares 78 distance forecasts against the engine and checks rebound pressure, TP choices and chain shots. It stages possession changes and completed encounter records in the copy to test defensive memory. It also checks the DS startup memory limit. The main arena must accommodate setup metadata, the SDK heap and the allocation in `InitAlloc`. Inlining the entire tactical search into overlay 132 can push that allocation beyond available DS RAM even when linking succeeds.

## Initial observations

The comparison used fixed opening inputs plus 1,200 refreshes for SP Fixers at 99, Eastleigh at 14, Portsmouth at 22, Liverpool at 37 and both Arsenal and Manchester City at route level and 99. The previous build was a45d65e7e. Across these eight openings the previous build targeted 13 of 25 passes forward, with 327 units of net forward gain. The revised build targeted 16 of 18 forward, with 800 units of net gain. At level 44 Arsenal's first pass changed from 54 units backward to 65 forward. The number of observed shot instructions fell from two to one. The recordings stop progressing at different encounters and menus, so these counts cannot establish a full-match scoring or win rate.

With the finishing changes the same opening inputs produced three shot instructions and 17 forward targets in 19 passes. Net forward gain fell to 671 units. The next observed owner was a teammate on 17 passes and two were unresolved. The runs reached different game states, including a change in the keeper's distribution at level 99 Manchester City.
