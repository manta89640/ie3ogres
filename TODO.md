### Contribution

there are many ways to contribute to this project:
- create, complete and document the structures or the classes
- split the assembly files
- decompile them into c++ using [objdiff](https://github.com/encounter/objdiff) and/or [decomp.me](https://decomp.me)
- unpack the binary assets into readable common formats (example: `.pac -> .png`, `.dat -> .csv or .json`)
- write tools

### TODO

- implement a signed size_t an other changes that makes the code portable
- 

#### Non matchings
- `CMainAdventureScreenTaisenRule::getMenuGroup` maps mode zero to the base group and modes 1–4 to the dialog group. Unsupported modes leave the return register untouched in assembly. C++ returns -1 for that case. See `asm/overlay49/taisen_rule_menu_group.s`.
- `CMainAdventureScreenTaisenRule::buildSavedTeamMenu` differs in the register for the second texture lookup and the timing of one stack store. Tried separate plane locals, propagation settings and optimization level 2. See `asm/overlay49/taisen_rule_dialogs.s`.
- `CMainAdventureScreenTaisenRule::refreshTeamButtons` collapses the two graphic index paths to conditional arithmetic. A switch retained branches but changed the comparisons. See `asm/overlay49/taisen_rule_team_buttons.s`.
- `CMainAdventureScreenTaisenResult::getPageGroup` only sets the return value for page zero, the sole page selected here. The C++ returns -1 for unsupported pages. See `asm/overlay48/taisen_result_group.s`.
- `CMainAdventureScreenTaisenResult::buildResults` copies the progress record with different registers even after moving the counters and changing loop optimization. The original scans 16 save slots although only nine route files are loaded. The C++ limits the scan to the nine loaded routes. See `asm/overlay48/overlay48.s`.
- `CMainAdventureScreenTaisenResult::pressButton` keeps the button ID in r4 across lookup. The C++ needs no saved register even with propagation disabled or optimization level 2. See `asm/overlay48/taisen_result_press.s`.
- `CMainAdventureScreenTaisenRule::checkLineup` assigns the team and member count to different registers. Tried reordering declarations, changing the counter type and nesting the saved-team tests. The C++ defaults invalid choices to the current team. The original remains in `asm/overlay49/overlay49.s`.
- `CSubAdventureScreenTaisenRoute::update` differs in title and condition search loop scheduling and register allocation. Tried loop rotation, invariant motion, propagation, common subexpressions and optimization level 2. The fallback is in `asm/overlay104/taisen_route_update.s`.
- anything inside the [wip](./wip/) folder
- [CNsbResourceMan::getFromContainer](https://decomp.me/scratch/YsJPG)
- `CThinkManager::isThinkDisabled` (`src/CThinkManager.cpp`): `#pragma opt_common_subs off` matches size (`0x150`) and `ldrb r3` reloads, but register allocation puts `timeUp` in `r6` (`mov r6, #1; cmp r5, r0; movlo r6, #0`) instead of `r4` (`cmp r4, r0; movhs r4, #1; movlo r4, #0`) and doesn't hoist `mov r6, #0` to prologue. Tried inline helpers, `bool`, `opt_lifetimes`/`opt_propagation`/`optimization_level 2`.
- `CMainPlayScreenInit::initMatchTeams` & `CMainPlayScreenInit::init` (`src/playscreen/CMainPlayScreenInit.cpp`): `initMatchTeams` differs by 1 instruction (`mov r1, r4` before storing 0 to `home_team`/`teamControl[0]`); `init` matches size (`0x224`) but differs in store scheduling across 35 global resets and `sub r6, r0, #1` vs `mvn r6, #0`.
- `CSubPlayScreenWc::unpackFiles`, `setupScreens`, `drawMessage`, `updateSignalIcon`, `updateMenu` (`src/playscreen/CSubPlayScreenWc.cpp`): `unpackFiles` pools the `extern gWcPackEntries` literal into 1 instead of 2; `setupScreens`/`drawMessage` reload `canvas->screen` after `isCanvasValid`; `updateSignalIcon`/`updateMenu` schedule `ldr [pac, #0xc]` after stack arg stores.
- `CMainPlayScreenJoinField::setupUnits` & `walkJoinUnit` (`src/playscreen/CMainPlayScreenJoinField.cpp`): `walkJoinUnit` loads `fieldPresence->direction` after the stacked `false` argument (original loads it first); `setupUnits` differs in register allocation and load scheduling. Tried a `direction` local, a sprite pointer local, `false`/`FALSE`/`0`, `opt_propagation off`. The tables, static fx32 init and its data stay in `asm/overlay30/ov30_data.s` (mwcc orders same-size data objects differently).
- `CSubMenuScreenWazaBinder::setupScreens`, `drawDescText` (`src/menuscreen/CSubMenuScreenWazaBinder.cpp`): `setupScreens` loops enter with `b` to the bottom test (needs `#pragma optimization_level 2`), then `r4/r5/r11` constants and the `ldm {r1, r9}` entry load differ (tried locals, struct copy, level 1); `drawDescText` swaps `r0/r1` in the 192-tile fill loop (tried `u16`, index, hoisted declarations).
- `CSubPlayScreenPeriodNormal::setupGraphics` (`src/playscreen/CSubPlayScreenPeriodNormal.cpp`): original hoists `mov rN, #0` before `IsPlayCustomTeam(0)` and materializes `isCanvasValid` with `movne rN, #1` (no `moveq`) using 9 callee-saved regs (`r4..r11`), whereas our C++ uses 8 (`r4..r10`) and either folds the check or emits `movne/moveq`. Tried `BOOL`/`bool` inline helpers, nested `if`s, and combined `isCustomTeamCanvasValid`.
- `CSubPlayScreenPlayerIntro::stepSetupGraphics`, `addPlayerElements` (`src/playscreen/CSubPlayScreenPlayerIntro.cpp`): `stepSetupGraphics` differs by 16 bytes in loop induction/register allocation even with `-O2`; `addPlayerElements` differs in `SBgMenuElementInit` field store order and `u16` palette cast scheduling.
- `CSubPlayScreenClearMini::prepareScreens`, `uploadGraphics`, `drawDropItems`, `drawResults` (`src/playscreen/CSubPlayScreenClearMini.cpp`): `isCanvasValid` materialization and loop/constant scheduling differences (all 4 have exact natural C++ under `NONMATCHING`).
- `CSubPlayScreenActionMini::setupGraphics`, `drawTimer`, `drawScore`, `drawStaticHud`, `updateHudAnim` (`src/playscreen/CSubPlayScreenActionMini.cpp`): `addDynamic` `u8` `id` masking (`and #0xff` omitted in original), `isCanvasValid` materialization (`movne` without `moveq`), and CSE/register-allocation differences (`sTimerFmt` in `asm/overlay115/ov115_data.s`).
- `CSubPlayScreenAction::loadFiles`, `setupGraphics`, `updateHud` (`src/playscreen/CSubPlayScreenAction.cpp`): `loadFiles` & `setupGraphics` match size (`0x2a8`, `0x80c`) and differ only in `IsCanvasValid` materialization (`mov r1, #0 ... movne r1, #1` vs `movne/moveq`); `updateHud` differs by 4 bytes around `gGameData.getMatchPeriod()` reloads (8 post-vtable strings in `asm/overlay114/ov114_data.s`).
- `CSubPlayScreenPremiumItem::loadObjFromPac`, `updateOam`, `addPacElement`, `uploadGraphics` (`src/playscreen/CSubPlayScreenPremiumItem.cpp`): register allocation and scheduling still differ after testing copy propagation, local pointer declarations and optimization levels.
- `CSubPlayScreenPremiumUnit::renderUnitName`, `renderPendingTexts`, `addNameElement`, `addUnitStatElements`, `addBg2PacElement` (`src/playscreen/CSubPlayScreenPremiumUnit.cpp`): register allocation and scheduling still differ after testing copy propagation, local pointer declarations and optimization levels.
- `CUnitMan::addUnit`, `Unit::addSpCmdUseCount` (`src/CUnitMan.cpp`): 2 of 177 functions under `NONMATCHING` (copy propagation and category checks differ).
- `CUtilGame::getUnitHomePosition`, `collectActiveMatchUnits`, `collectTeamRosterUnits`, `sortUnitsByBallDistance`, `giveBallToUnitByNo`, `setUnitFieldPos`, `setUnitFieldPosPercent`, `getUnitFieldPosXPct`, `getUnitFieldPosYPct`, `separateEncounterUnits`, `consumeUnitStamina`, `consumeCommandStamina` (`src/match/CUtilGameMatchUtil.cpp`, `overlay126` TU 8): 12 of 59 functions under `NONMATCHING` (register-allocation / scheduling / `ldrsh` diffs).
- `CUtilGame::selectCpuShootCommand`, `applyShootCommands`, `selectCpuAntiShootCommand`, `resolveAntiShootCommands`, `selectCpuKeeperCommand`, `launchDeflectedShoot`, `ShootRecord::getShooterPower`, `getKeeperPower`, `setShooterPower`, `setKeeperPower` (`src/match/CUtilGameShoot.cpp`, `overlay126` TU 7): 10 of 27 functions under `NONMATCHING`.
- `CSubTitleScreenCollection::setupScreens` (`src/titlescreen/CSubTitleScreenCollection.cpp`): `setupScreens` needs `#pragma optimization_level 2` (loops entered with `b` to the test); with `opt_common_subs off` it matches size (`0x1cc`) and registers but builds the canvas-ready flag with `movne/moveq` instead of `mov #0; movne #1`.
- `CSubTitleScreenMovieLink::setupScreens`, `drawQuestionText` (`src/titlescreen/CSubTitleScreenMovieLink.cpp`): same as `CSubMenuScreenWazaBinder` (`setupScreens` keeps `0`/`1` in `r5`/`r11` and loads the layer with `ldm {r1, r9}`). `drawQuestionText` is close with `#pragma opt_propagation off` and `SSjisChar *` label pointers, but then the 287-tile loop gets an entry test and the label byte stores are scheduled differently. The static fx32 init sits in `asm/overlay99/ov99_init.s` (mwcc reorders the fx32 objects once the fallback statics exist); the question strings and label buffers sit in `asm/overlay99/ov99_data.s`.
- `CUtilGame::sortUnitsByBallDistance`, `getUnitFieldPosXPct`, `getUnitFieldPosYPct` (`src/match/CUtilGameMatchUtil.cpp`, `overlay126` TU 8): 3 of 59 functions under `NONMATCHING` (minor `r1/r2/r3` swap and return tail-merge diff).
- `CUtilGame::selectCpuShootCommand`, `selectCpuKeeperCommand`, `resolveAntiShootCommands` (`src/match/CUtilGameShoot.cpp`, `overlay126` TU 7): 3 of 27 functions under `NONMATCHING` (`cmp r1, r0` vs `cmp r0, r1` in forced-command loop and 4-byte diff in `resolveAntiShootCommands`).
- `CUtilGame::checkCpuSubCondition` (`src/match/CUtilGameMatchRules.cpp`, `overlay126`): 1 of 12 functions under `NONMATCHING`; matches exact size (`0x4c8`) with `#pragma optimization_level 2` + `opt_common_subs off` + `opt_propagation off`, differing only in 3 local register-coloring swaps (`r1/r3` on period index, `r4/r6/sl` on `mask`/`gpThresh`/`matched`, and `umull`/`ldr` order in `case 1/4`).
- `CUtilGame::calcUnitRepulsionOffset`, `adjustTeamSetPiecePositions` (`src/match/CUtilGameFormationSlots.cpp`, `overlay126`): 2 of 9 functions under `NONMATCHING`; `calcUnitRepulsionOffset` matches exact size (`0x278`) with register/stack-slot permutation, and `adjustTeamSetPiecePositions` differs by 4 bytes (`ldm` vs two `ldr`s).
- `CUtilGame::findNearestTeamOutfielder`, `pushOpponentsOutOfPenaltyArea`, `pushUnitsOutOfPenaltyArea`, `positionSetPieceDefenders`, `calcWallSlotPos` (`src/match/CUtilGameSetPiece.cpp`, `overlay126`): 5 of 7 functions under `NONMATCHING` (first 3 match exact size with register-coloring diffs).
- `CUtilGame::checkSetPieceUnitPlacement` (`src/match/CUtilGameSetPieceCheck.cpp`, `overlay126`): 1 of 5 functions under `NONMATCHING` (8-byte diff with `#pragma optimization_level 2` + `opt_common_subs off`).

- `CUtilGame::shiftTeamTowardBallY`, `CUtilGame::shiftTeamForThrowIn`, `CUtilGame::placeThrowInTaker`, `CUtilGame::calcFormationZonePos`, `CUtilGame::refreshTeamFormationSlots` (`src/match/CUtilGameFormationZone.cpp`, `overlay126`): 5 of 10 functions under `NONMATCHING` (register allocation / loop / constant pool scheduling diffs).

- `CUtilGame::setupKickoffOrPkPositions`, `CUtilGame::setupPkTeamPositions` (`src/match/CUtilGameKickoff.cpp`, `overlay126`): 2 of 2 functions under `NONMATCHING` (`setupKickoffOrPkPositions`: -4B constant hoist diff; `setupPkTeamPositions`: exact size, 8-instr `setUnitMotion` arg-scheduling diff).

- `CUtilGame::resolveEncountBattle` (`src/match/CUtilGameEncountResolve.cpp`, `overlay126`): 1 of 3 functions under `NONMATCHING` (1476B vs 1472B, -4B loop branch diff).

- `CUtilGame::calcEncountBattleOutcome`, `CUtilGame::executeEncountBattle` (`src/match/CUtilGameEncountCalc.cpp`, `overlay126`): 2 of 3 functions under `NONMATCHING` (`selectCpuEncountCommand` 376B matched 100% in pure C++).

- `CUtilGame::startEncountBattle` (`src/match/CUtilGameCommands.cpp`, `overlay126`): 1 of 8 functions under `NONMATCHING` (1124B vs 1100B; 7/8 functions matched 100% in pure C++).

- `CUtilGame::getBasicCommands`, `CUtilGame::canUnitUseCommand` (`src/match/CUtilGameCommandCheck.cpp`, `overlay126`): 2 of 2 functions under `NONMATCHING` (full natural C++ with `asm` fallback).

- `CUtilGame::findNearestUnitToBallPos`, `CUtilGame::updateDribblingBallPos` (`src/match/CUtilGameBallControl.cpp`, `overlay126`): 2 of 11 functions under `NONMATCHING` (9/11 matched 100% in pure C++).

- `CUtilGame::onUnitReceiveBall`, `CUtilGame::checkEncountTrigger`, `CUtilGame::calcBallNextStepPos`, `CUtilGame::handleBallWallCollision`, `CUtilGame::handleBallPostCollision` (`src/match/CUtilGameBallUpdate.cpp`, `overlay126`): 5 of 11 functions under `NONMATCHING` (6/11 matched 100% in pure C++ incl. 556B `handleBallGoalLineBounce`).

- `CUtilGame::updateFreeBallFlight`, `CUtilGame::updateSimpleBallFlight`, `CUtilGame::checkLooseBallPickup` (`src/match/CUtilGameBallStep.cpp`, `overlay126`): 3 of 5 functions under `NONMATCHING` (`updateBallMain` and `checkBallOrEncountInteraction` matched 100% in pure C++).

- `CUtilGame::calcPassInterceptPoint`, `CUtilGame::launchPassBall`, `CUtilGame::checkBallGoalCross`, `CUtilGame::launchClearBall`, `CUtilGame::launchThrowInBall`, `CUtilGame::launchShootBall`, `CUtilGame::launchCornerKickBall`, `CUtilGame::launchGoalKickBall`, `CUtilGame::launchBall`, `CUtilGame::setupShootRecordNow` (`src/match/CUtilGameBallLaunch.cpp`, `overlay126`): 10 of 13 functions under `NONMATCHING` (`calcPassLaunchSpeedAndElev`, `AngleToDiagonalDirection`, `handleBallGoalCross` matched 100% in pure C++). Completes 100% of `overlay126` `.text`.

- `CUtilGame::evalClearDirectionScore`, `CUtilGame::findBestClearDirectionPos`, `CUtilGame::isBallChaseAction`, `CUtilGame::lerpFieldPosPercent`, `CUtilGame::offsetPosByAngle`, `CUtilGame::canUnitShootToTarget`, `CUtilGame::isUnitInLongShootRange`, `CUtilGame::canUnitInterceptGoalShot`, `CUtilGame::offsetPosBehindAngle`, `CUtilGame::calcBallLaunchSpeed`, `CUtilGame::calcBallLandingPos`, `CUtilGame::calcBallFlightRange` (`src/match/CUtilGameBallArc.cpp`, `overlay132`): 12 of 20 functions under `NONMATCHING` (8/20 matched 100% in pure C++: `findFreeTeammatePos`, `findFreeOpponentPos`, `isInPenaltyArea`, `isInPenaltyAreaWithMargin`, `clampPosOutsidePenaltyArea`, `isPosInPenaltyArea`, `calcMaxBallRange`, `calcPassErrorRadius`).

- `CUtilGame::applyShootStunToUnits`, `CUtilGame::findNearestUnitsToPos`, `CUtilGame::getTeamOffsideLineY`, `CUtilGame::getUnitOffsideLineY`, `CUtilGame::clampStepTowardTarget`, `CUtilGame::getUnitDistanceRankToPos`, `CUtilGame::comparePassCandidateScore`, `CUtilGame::findThroughPassTargetPos`, `CUtilGame::evalPassTargetScore`, `CUtilGame::findBestPassTarget` (`src/match/CUtilGameOffsideTarget.cpp`, `overlay132`): 10 of 19 functions under `NONMATCHING` (9/19 matched 100% in pure C++: `resetAllUnitTargets`, `triggerActionFlagUnits`, `isSetPieceBallZone`, `getTeamOffsideLineYCached`, `getGoalNetDepthY`, `getGoalLineY`, `clampPosInsetFromField`, `getForwardPosFromBall`, `getRandomForwardPosFromBall`).

- `CUtilGame::calcBallInterceptPoint`, `CUtilGame::assignBallInterceptThink`, `CUtilGame::updateUnitSetPieceMotion`, `CUtilGame::stepUnitTowardCoord`, `CUtilGame::stepUnitAlongPath`, `CUtilGame::updateUnitWaypointArrival`, `CUtilGame::updateUnitThinkMovement`, `CUtilGame::updateUnitBallPossessionThink`, `CUtilGame::assignUnitLooseBallChase`, `CUtilGame::setUnitThinkTarget`, `CUtilGame::updateGoalkeeperThink`, `CUtilGame::updateFreeKickTakerThink`, `CUtilGame::updateCornerKickTakerThink`, `CUtilGame::updateGoalKickTakerThink` (`src/match/CUtilGameUnitPath.cpp`, `overlay132`): 14 of 22 functions under `NONMATCHING` (8/22 matched 100% in pure C++: `getAngleToBall`, `getDirToBall`, `faceUnitTowardBall`, `faceUnitTowardOpponentGoal`, `updatePkIdleUnitThink`, `updateThrowInUnitThink`, `updateKickoffIdleUnitThink`, `updateDirectFreeKickUnitThink`).

- `CUtilGame::getUnitKickAccuracy`, `CUtilGame::resetBallAndUnitsForSetPiece`, `CUtilGame::setBallHolderForSetPiece`, `CUtilGame::setupSetPieceBallPos`, `CUtilGame::assignPassInterceptors`, `CUtilGame::onSetPieceBallActivated`, `CUtilGame::checkUnitCollision`, `CUtilGame::getUnitMoveTargetPos`, `CUtilGame::setUnitActionState` (`src/match/CUtilGameCore.cpp`, `overlay132`): 9 of 25 functions under `NONMATCHING` (16/25 matched 100% in pure C++).

- `CUtilGame::calcEncountSupportBonus`, `CUtilGame::calcUnitCommandBasePower`, `CUtilGame::applyShootChainEffect`, `CUtilGame::calcCommandPowerFinal`, `CUtilGame::calcUnitKickStat`, `CUtilGame::calcUnitMaxMoveSpeed`, `CUtilGame::calcUnitSprintSpeedBonus`, `CUtilGame::calcUnitTurnStepAngle`, `CUtilGame::isReplayPacketSkipped`, `CUtilGame::findNextReplayFrameIdx`, `CUtilGame::startEventReplay`, `CUtilGame::updateFieldUnits`, `CUtilGame::recordReplayFrame` (`src/match/CUtilGamePowerAndEvents.cpp`, `overlay132`): 13 of 40 functions under `NONMATCHING` (27/40 matched 100% in pure C++).

- `src/match/CUtilGameMatchAccessors.cpp` (`overlay132`): 11 of 80 functions under `NONMATCHING` (69/80 matched 100% in pure C++).

- `src/match/CUtilGameShootAndClock.cpp` (`overlay132`): 26 of 80 functions under `NONMATCHING` (54/80 matched 100% in pure C++).
  `getFieldCoordinatePercent` computes the same span and offset, but MWCC delays the subtraction for the divisor even with propagation disabled.

- `src/match/CUtilGameMatchFlow.cpp` (`overlay132`): 52 of 80 functions under `NONMATCHING` (28/80 matched 100% in pure C++: field scroll bounds, segment cross, clock freeze, time scale/slow-mo timer, event queues, goal area, ball stop and shoot block helpers).

- `src/match/CUtilGameThinkActions.cpp` (`overlay132`): 71 of 80 functions under `NONMATCHING` (9/80 matched 100% in pure C++: loose ball runners, open play think, team strategy flag, command event state/sub-type/unit idx, tactics move dispatch & move path clamping).

- `src/match/CUtilGameTacticsAndHelper.cpp` (`overlay132`): 43 of 85 functions under `NONMATCHING` (42/85 matched 100% in pure C++).

- `src/match/CUtilGameScriptEvents.cpp` (`overlay132`): 79 of 79 match script event condition/command handlers under `NONMATCHING`. Completes 100% of `overlay132_tail.s` `.text`.

- `src/script/CSceneScriptThreadStage.cpp` (overlay 16), six assembly fallbacks tested with `-DNONMATCHING`.
  `scriptLoadBallMotion` and `scriptLoadMagicCamera` fold the act-code branch to a conditional load with either an inline if or switch (8 bytes short).
  `scriptSetEffectMode` is four bytes short with the state switch. `scriptLoadMapObject` saves an extra register and runs four bytes long.
  `scriptLoadItemMapObject` has the right length but different stack offsets and saved registers with local path buffers.
  `scriptSetStageDir` matches the length with FX_IDX_TO_DEG but schedules the multiply before the stack stores.

- `src/script/CSceneScriptGameEvents.cpp` still has two assembly fallbacks.
  `scriptSetUnitRosterPosition`: register allocation of the four saved field positions differs (`fp` vs stack slot) and 8 bytes shorter;
  `scriptGetEventUnitTeamNo`: ground flag load is scheduled before the unit save in the original (`r9` kept, `r3/r9` pushed).
- `CPlayLoader::update` & `startLoad` (`src/CPlayLoader.cpp`): `update` loops need `#pragma opt_rotateloops off` (entered with `b` to the test); then `this` sits in `r8` (ours `r4`), the 0x1021-0x1023 event compare stays a `cmpne` chain (ours folds to a range check), `delta` is loaded after `abs()` (ours before) and `arePKHsLoaded` gets `r1 = 0`. `startLoad` reloads `gGameData.matchPhase` in every `getMatchPeriod` test and enters both slot loops with `b` to the test. 41 of 43 functions match.

- `src/CFontManager_2.cpp` has three glyph rasterizer fallbacks. With the nested pixel loops and clipping branches
  compiled under `NONMATCHING`, `drawGlyphTile4bpp` is 4 bytes short, `drawGlyphTile8bpp` is 16 bytes long and
  `drawGlyphTex4bpp` is 4 bytes long. The 8-bit texture path matches.

- `src/CSprDialog.cpp` has three fallbacks. With loop rotation disabled, `applyButtonGraphic` moves the first argument
  before the valid flag masks. The C++ ruby and plain-text branches in `renderText` run 8 bytes short and
  `layout` runs 40 bytes long with the shared frame and button positioning code.
- `CSceneScriptThread` flow ops `scriptBlockEnd`, `scriptGuard`, `scriptElse`, `scriptWhile`, `scriptFor`, `scriptSwitch`, `scriptBreak`, `scriptContinue`, `scriptCase`, `scriptTimeline`, `scriptAtFrame`, plus `scriptCallExternal`, `scriptPlayMovie` (`src/script/CSceneScriptThreadCommands.cpp`): register allocation / loop shape (guard rotates r4/r5/r6, the loops come out one instruction short); `scriptDebugPrint` matches in C but its string literal must stay in the overlay16 data asm.
- `CSceneScriptThread::scriptShowMessage` in CSceneScriptMessageText.cpp has the correct 440-byte size. Changing declaration order and decimal parsing loops still assigns the bank cursor to a different register and changes 36 instructions.
- `CSceneScriptThread::scriptLoadPlayerMotion` in CSceneScriptThreadActors.cpp folds the optional act code into a conditional load, 272 bytes instead of 280. The inline resolver and disabling conditional assignments both produced the shorter form.
- `CSceneScriptWorldCommands.cpp` retains four assembly fallbacks. For `scriptGetCameraRotationX` and `scriptGetCameraRotationY`, copying the vector emits a block load and `VEC_Set` eliminates the three stack stores. For `scriptEventExists`, indexing the location table with common subexpressions disabled still changes register allocation and loop setup. For `scriptUnlockMovie`, the inline 64-bit flag update matches in size but changing the success variable and store order still leaves a different register allocation.
- `CSceneScriptThread::scriptStageGoal` in CSceneScriptMatchDisplay.cpp compiles to 892 bytes against 868. Using a VecFx32 initialized from the penalty spot leaves an extra stack word. The original passes two coordinates and schedules the four team and wireless branches differently.
- `CMainAdventureScreenTaisenRoute::restoreNodeSelection` matches 16 of 17 instructions. The chained assignment stores the truncated value for the second byte. Separate assignments and changes to propagation, common subexpressions and optimization level increased register differences.
- `CMainPlayScreenPeriodNormal::recordTaisenRouteResult` compiles to 976 bytes versus 1036. MWCC keeps both scores in registers instead of stack slots. Tried explicit copies, a score struct, copy loops, propagation, rotation and optimization levels 1 and 2. The original also compares a zero-extended route byte to -1.
- `CMainAdventureScreenTaisenRoute::createScrollButtons` matches the 396-byte size with a pointer to the copied button table. The compiler retains its address across calls in another register. Direct array indexing, local initialization, propagation, common subexpressions and level 2 changed the size or register choices.
- `CMainAdventureScreenTaisenRoute` constructor matches 300 bytes but swaps the base registers for the state fields. Tried reordering initializers and changing loop unrolling, propagation and common subexpressions.
- `CMainAdventureScreenTaisenRoute::init` resets the starting rank in C++. MWCC drops the original final halfword load and store when setting the rank to zero. Tried a local rank, constant masks, propagation and dead assignment settings.
- `CMainAdventureScreenTaisenRoute::getMenuGroup` maps modes 0 through 4 correctly. The switch in the original returns with r0 unchanged outside that range. An explicit -1 default adds an instruction.
- `CMainAdventureScreenTaisenRoute::findDirectionalNeighbor` uses a 460-byte original. A do-while loop with common subexpressions disabled matched the size but spilled different coordinates. Tried for loops, propagation and register lifetime settings.
- `CMainAdventureScreenTaisenRoute::updatePageTextures` emits 616 of 680 bytes. MWCC folds neighboring-page tests and hoists the page remainder. Tried separate visibility flags, signed loop counters and optimization level 2.
- `CMainAdventureScreenTaisenRoute::positionLinks` emits 576 of 580 bytes. MWCC combines both link flag checks with conditional loads. Tried nested conditions, endpoint locals and separate vector field assignments.
- `CMainAdventureScreenTaisenRoute::buildMap` emits 2552 of 2564 bytes. MWCC folds stores that clear the two reward flags and assigns different registers to sprite selection. Tried inline flag setters, result references and loop variable scopes.
- `CVsComOpponentMenu::buildRouteOpponents` and `CWirelessOpponentMenu::buildRouteOpponents` share the list builder in `RouteOpponentList.hpp`. The template emits 1200/1200 and 1244/1248 bytes respectively, with different stack slots for zero initialization and the temporary lists. Tried direct method bodies, array order, propagation and common subexpressions.
- `CMainMenuScreenReplaceUnit::updateChoiceAnimation` emits 1464 of 1468 bytes. The plane, button part and graphic arrays use a different stack frame. Tried separating the roster accessors and mirroring the original frame thresholds. The frame-30 practice scene branch updates both reward flags and the claimed state.
