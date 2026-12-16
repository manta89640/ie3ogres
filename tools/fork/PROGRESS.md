# Decomp progress log (fork)

| date | TU (asm file) | result | commit / wip |
|------|---------------|--------|--------------|
| 2026-12-16 | commonscreen.s, commonsubscreen.s, commonmainscreen.s | wip: all methods match, CommonSubScreen D0/D1 placement unresolved | wip/CommonScreen |
| 2026-12-16 | cameracontroller.s (+ init/arm9_init_020874b0.s) | match (needs `#pragma opt_propagation off` on setRpgPerspective) | decompile CameraController.cpp |
| 2026-12-16 | overlay117/overlay117.s | match, first build (vtable + trailing pad kept in asm/ov117_data.s, like ov116) | decompile ov117.cpp |
| 2026-12-16 | src/ov116.cpp FUN_ov116_02124d00 (was NONMATCHING asm fallback) | match; screen struct shared in ov116.hpp with ov117 | match FUN_ov116_02124d00 |
| 2026-12-16 | overlay102/overlay102.s | match, first build (vtable + path string kept in asm/ov102_data.s) | decompile ov102.cpp |
| 2026-12-16 | overlay107/overlay107.s | match, first build (vtable + format strings kept in asm/ov107_data.s) | decompile ov107.cpp |
| 2026-12-16 | src/ov116.cpp, src/ov117.cpp rework | match: CSubPlayScreenShoot / CSubPlayScreenAntiShoot subclass CSubPlayScreenEncount (ov1); compiler emits vtables, D0/D1; asm/ov116_data.s, asm/ov117_data.s gone | rework ov116/ov117 as CSubPlayScreenEncount subclasses |
| 2026-12-16 | src/ov102.cpp, src/ov107.cpp rework | match: CSubTitleScreenPhone (SCENE_TITLE_PHONE) and CSubMenuScreenBackground (SCENE_MENU_BG) as CommonSubScreen classes; compiler emits vtables, D0/D1 and the path literals; asm/ov102_data.s, asm/ov107_data.s gone | rework ov102/ov107 as CommonSubScreen classes |
| 2026-12-16 | CameraController.cpp / CCameraCtrl.hpp names | match (renames only): CCameraCtrl::updateView, CameraController namespace, CameraShake / distance / orbitMode fields | name CCameraCtrl::updateView and camera fields |
| 2026-12-16 | src/ov101.cpp rework (+ overlay101/overlay101.s) | match: CSubTitleScreenPasswordIssue (SCENE_TITLE_PASSWORD_ISSUE -> overlay 101); compiler emits vtable, D0/D1, path literal; overlay101.s gone | rework ov101 as CSubTitleScreenPasswordIssue |
| 2026-12-16 | CMainMenuScreenEnterName.cpp shims | match (renames only): SCanvas + canvas helpers in include/Canvas.hpp, gKeysRepeated in include/gamemain.hpp | replace CMainMenuScreenEnterName shims with headers |
| 2026-12-16 | remaining extern "C" shims (archive, CFileIO, CNsbResourceMan, C3DPlaneCtrl, card/endroll/logo screen managers, CMainLogoScreenDCBmp) | match (renames only): StringUtil.hpp, ScreenProjection.hpp, GraphicsMode.hpp, Movie namespace, IsFemaleVariantWear | replace remaining extern "C" shims with headers |
| 2026-12-16 | CommonScreen vFUN_24..vFUN_38 names | match (renames only): wireless-sync hooks startWirelessSync, endWirelessSync, isWirelessSyncActive, receiveWirelessData, canSendWirelessData, writeWirelessData; vFUN_14 left (no evidence) | name CommonScreen wireless sync virtuals |
| 2026-12-16 | thinkmanager_mini.s (+ init/arm9_init_02087028.s) | match, first build: CThinkManagerMini subclassing CThinkManager; compiler emits vtable, C1/D1/D0, static fx32 init | decompile CThinkManagerMini.cpp |
| 2026-12-16 | thinkmanager.s (+ init/arm9_init_0208707c.s) | match (20/21 C++ matched, isThinkDisabled kept under NONMATCHING asm fallback); compiler emits vtable, C1/C2/D0/D1/D2, static fx32 init | decompile CThinkManager.cpp |
| 2026-12-16 | overlay16/ov16_020f2cf8.s | match: split into original two TUs UtilLoader.cpp (BuildPracticePath, LoadUtilLogic, LoadUtilGame) and Canvas.cpp (7 SCanvas functions + static fx32 init) | decompile UtilLoader.cpp and Canvas.cpp |
| 2026-12-16 | overlay75/overlay75.s | match: CMainPlayScreenInit subclassing CMainPlayScreenBase (ov1); update(), D0/D1, virtuals, vtable, strings, .init matched (initMatchTeams & init under NONMATCHING) | decompile CMainPlayScreenInit.cpp |
| 2026-12-16 | overlay76/overlay76.s | match: CMainPlayScreenBeginGame subclassing CMainPlayScreenBase (ov1); 8/10 methods + D0/D1/state()/virtuals/vtable/.init matched (setupTeamControl & init under NONMATCHING) | decompile CMainPlayScreenBeginGame.cpp |
| 2026-12-16 | overlay77/overlay77.s | match: CMainPlayScreenEvent3D subclassing CMainPlayScreenBase (ov1); 6/10 methods + D0/D1/virtuals/vtable/.init matched (4 methods under NONMATCHING) | decompile CMainPlayScreenEvent3D.cpp |
| 2026-12-16 | overlay79/overlay79.s | match: CMainPlayScreenWcErr subclassing CMainPlayScreenBase (ov1); 20/20 functions + .rodata/.data/vtable/.init 100% matched | decompile CMainPlayScreenWcErr.cpp |
| 2026-12-16 | overlay123/overlay123.s | match: CSubPlayScreenTactics subclassing CommonSubScreen; 14/16 functions + vtable/.data/.init matched (stepSetupGraphics & close under NONMATCHING) | decompile CSubPlayScreenTactics.cpp |
| 2026-12-16 | overlay119/overlay119.s | wip: CSubPlayScreenWc (14/16 funcs matched; .init fx32 offset order & sPackEntries len-13 string order differ) | wip/CSubPlayScreenWc/ |
| 2026-12-16 | (SCENE_PLAY_JOIN_FIELD) | wip: unfinished draft saved from interrupted session; overlay not yet identified | wip/CMainPlayScreenJoinField/ |
| 2026-12-16 | overlay30/overlay30.s (SCENE_PLAY_JOIN_FIELD) | wip: overlay identified via ov1 factory case 29; draft renamed (symbol rename script + headers); 12/17 funcs, .rodata match; init/update 0/1 register swap blocks init (string literal prevents asm fallback) | wip/CMainPlayScreenJoinField/ |
| 2026-12-16 | overlay119/overlay119.s retry | wip: file-scope sPackEntries does not change string or .init order; notes updated | wip/CSubPlayScreenWc/ |
| 2026-12-16 | overlay30/overlay30.s (SCENE_PLAY_JOIN_FIELD) | match: CMainPlayScreenJoinField (CommonMainScreen); 15/17 functions C (init/update/setupCamera via `opt_propagation off` locals), setupUnits & walkJoinUnit under NONMATCHING; tables, .init and fx32 data in asm/overlay30/ov30_data.s | decompile CMainPlayScreenJoinField.cpp |
