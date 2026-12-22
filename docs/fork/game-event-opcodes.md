# Game event opcodes

Find a handler with `python3 tools/fork/script_lookup.py 30F5 4046`. The route handlers live in `TaisenRouteScript.cpp`, and the roster handlers live in `CSceneScriptRosterEvents.cpp`. `0x3xxx`/`0x4xxx` handlers come from the `event_3xxx`/`event_4xxx`
tables (`0x3001 + index`, `0x4001 + index`) or their fallbacks `event_3xxx_extra`/`event_4xxx_extra`; `0x70xx` are expression
operators of `event_7xxx`. Arguments are the evaluated `argv[]` of the instruction.

| opcode | handler |
|---|---|
| 0x3011 | `scriptSetBgm` |
| 0x3012 | `scriptPlayBgm` |
| 0x3013 | `scriptStopBgm` |
| 0x3014 | `scriptLoadSeBank` |
| 0x3015 | `scriptPlaySe` |
| 0x3016 | `scriptStopSe` |
| 0x3017 | `scriptPlayStream` |
| 0x3018 | `scriptStopStream` |
| 0x3019 | `scriptOpenMessageWithSpeakers` |
| 0x301A | `scriptOpenUnitMessage` |
| 0x301B | `scriptOpenPortraitMessage` |
| 0x301C | `scriptOpenMessageWindow` |
| 0x301D | `scriptShowMessage` |
| 0x301E | `scriptCloseMessage` |
| 0x301F | `scriptCreatePlayer` |
| 0x3020 | `scriptFreePlayer` |
| 0x3021 | `scriptMovePlayer` |
| 0x3022 | `scriptMovePlayer` |
| 0x3023 | `scriptRotatePlayer` |
| 0x3024 | `scriptRotatePlayer` |
| 0x3025 | `scriptLoadPlayerMotion` |
| 0x3026 | `scriptPlayPlayerClip` |
| 0x3028 | `scriptWaitPlayerClip` |
| 0x3029 | `scriptLoadBall` |
| 0x3055 | `scriptWaitStream` |
| 0x3057 | `scriptShowYesNoChoice` |
| 0x306B | `scriptSetTextSpeed` |
| 0x306C | `scriptSetTextInputFlags` |
| 0x306D | `scriptClearTextInputFlags` |
| 0x3075 | `scriptResumeBgm` |
| 0x3083 | `scriptSetPlayerShadow` |
| 0x3084 | `scriptSetPlayerShadowOffset` |
| 0x3089 | `scriptPlayMatchBgm` |
| 0x308A | `scriptPlayPrevBgm` |
| 0x308E | `scriptShowPictureChoice` |
| 0x308F | `scriptActivateUtilLogic` |
| 0x3090 | `scriptUnloadScriptSlot10` |
| 0x3091 | `scriptUnloadScriptSlot9` |
| 0x3092 | `scriptHoldMessage` |
| 0x309A | `scriptUnloadSeBank` |
| 0x309C | `scriptRefreshParty` |
| 0x30F0 | `scriptSetSetupActive` enables setup |
| 0x30F1 | `scriptSetSetupActive` disables setup |
| 0x30F2 | `scriptPlayMatchResultJingle` |
| 0x30F3 | `scriptWaitCharModelsReady` |
| 0x30F4 | `scriptIsUserTeamFullyRecovered` |
| 0x30F5 | `scriptSelectTaisenRoute` |
| 0x30F6 | `scriptOpenTaisenRoute` |
| 0x30F7 | `scriptCountTaisenRouteSRanks` |
| 0x30F8 | `scriptSetMatchField` |
| 0x30F9 | `scriptAddGuestUnit` |
| 0x30FA | `scriptRemoveGuestUnit` |
| 0x30FB | `scriptCreateNameplate` |
| 0x30FC | `scriptShowNameplate` |
| 0x30FD | `scriptDestroyNameplate` |
| 0x4002 | `scriptGetUnitNickname` |
| 0x4003 | `scriptGetUnitTeamSide` |
| 0x4004 | `scriptGetMotionSequenceFrames` |
| 0x4016 | `scriptQueueGameMode` in `CSceneScriptGameMode.cpp` |
| 0x401E | `scriptGetEventUnitTeamNo` |
| 0x401F | `scriptGetTeamUnitNoBySide` |
| 0x4020 | `scriptReadChoice` returns true for the first option |
| 0x4027 | `scriptGetWorldProgress` |
| 0x403C | `scriptGetUnitCommand` |
| 0x403D | `scriptOverrideMatchSettings` |
| 0x403E | `scriptRecruitUnit` |
| 0x403F | `scriptDismissUnit` |
| 0x4046 | `scriptApplyMatchRecord` in `CSceneScriptMatchSetup.cpp` |
| 0x4047 | `scriptLoadSlot` queues a match or event by code |
| 0x404B | `scriptAddItem` |
| 0x4059 | `scriptLearnSpCmd` |
| 0x4068 | `scriptSetBinderTeamOpen` |
| 0x4072 | `scriptGetUnitRosterPosition` |
| 0x4073 | `scriptSetUnitRosterPosition` |
| 0x407F | `scriptSetFieldUsableWc` |
| 0x408B | `scriptGetUnitSpCmdLevel` |
| 0x4097 | `scriptResetWirelessMatch` |
| 0x4099 | `scriptGetItemName` |
| 0x409A | `scriptCheckComboCommand` |
| 0x409C | `scriptReadChoice` returns the signed cursor index |
| 0x40A3 | `scriptGetTeamUnitNo` |
| 0x40A9 | `scriptGetUnitTrainingCount` |
| 0x40AA | `scriptGetScoutDataValue` |
| 0x40AB | `scriptGetJinmyakuLevel` |
| 0x40B0 | `scriptGetRestPointValue` |
| 0x40C0 | `scriptAdjustStaminaPercent` |
| 0x40C1 | `scriptAdjustTpPercent` |
| 0x40C2 | `scriptSetSpCmdActive` |
| 0x40C3 | `scriptStartShootBattlePk` |
| 0x40C8 | `scriptStartShootBattleEvent` |
| 0x40C9 | `scriptSetBinderSchoolOpen` |
| 0x40CB | `scriptSetUnitLockFlag40` |
| 0x40CC | `scriptSetUnitLockFlag80` |
| 0x40CD | `scriptSetUnitLockFlag100` |
| 0x40CE | `scriptSetUnitLockFlag200` |
| 0x40CF | `scriptSetUnitLockFlag400` |
| 0x40D0 | `scriptSetUnitLockFlag800` |
| 0x40D1 | `scriptSetUnitLockFlag1000` |
| 0x40D7 | `scriptSetUnitLockFlag20` |
| 0x40D8 | `scriptSetCaptionText` |
| 0x40DC | `scriptGetMatchEndRule` |
| 0x40DD | `scriptCountTeamFieldUnits` |
| 0x40E4 | `scriptCountShootBattleResult` |
| 0x40E8 | `scriptGetTeamMatchId` |
| 0x40E9 | `scriptGetUnitSpCmdGrade` |
| 0x40F4 | `scriptSetTeamCaptain` |
| 0x411C | `scriptSetUnitLockFlag1` |
| 0x4120 | `scriptRefreshFieldUnits` |
| 0x412B | `scriptApplyDungeonGame` |
| 0x412D | `scriptSetUnitLockFlag2` |
| 0x7001 | `scriptAssignVariable` |
| 0x7002 | `scriptLogicalNot` |
| 0x7003 | `scriptCompareEqual` |
| 0x7004 | `scriptCompareNotEqual` |
| 0x7005 | `scriptCompareLess` |
| 0x7006 | `scriptCompareLessEqual` |
| 0x7007 | `scriptCompareGreater` |
| 0x7008 | `scriptCompareGreaterEqual` |
| 0x7009 | `scriptAdd` |
| 0x700A | `scriptSubtract` |
| 0x700B | `scriptMultiply` |
| 0x700C | `scriptDivide` |
| 0x700D | `scriptModulo` |
| 0x700E | `scriptBitOr` |
| 0x700F | `scriptBitAnd` |
| 0x7010 | `scriptRandomRange` |
| 0x7011 | `scriptStringEqual` |
| 0x7012 | `scriptIntToFx32` |
| 0x7013 | `scriptFx32ToInt` |
