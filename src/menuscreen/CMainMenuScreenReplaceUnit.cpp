// clang-format off
#include "CMainMenuScreenReplaceUnit.hpp"
#include "C2DAdventureLogic.hpp"
#include "C3DPlaneCtrl.hpp"
#include "CRpgWorld.hpp"
#include "CScreenManager.hpp"
#include "GameData.hpp"
#include "SceneParams.hpp"
#include "audioplayer.hpp"
// clang-format on

int CMainMenuScreenReplaceUnit::selectedUnit()
{
    if (useSavedEntry)
        return savedEntry.unit;
    return roster[choices[0].selection + page * 8].unit;
}

int CMainMenuScreenReplaceUnit::selectedStatus()
{
    if (useSavedEntry)
        return savedEntry.status;
    return roster[choices[0].selection + page * 8].status;
}

CMainMenuScreenReplaceUnit::RosterEntry *CMainMenuScreenReplaceUnit::selectedEntry()
{
    if (useSavedEntry)
        return &savedEntry;
    return &roster[choices[0].selection + page * 8];
}
#ifdef NONMATCHING
extern u8 gTaisenRouteIndex;
extern st_save_match_result gTaisenRouteProgress[];
extern u16 gPendingRecruitUnit;
extern u8 gSpecialRuleCtxB[];
void RegisterUnitRule(void *rules, int unit);

void CMainMenuScreenReplaceUnit::updateChoiceAnimation(int menu)
{
    int planes[5] = { rosterPlane, promptPlanes[0], promptPlanes[1], promptPlanes[2], promptPlanes[3] };
    int choice = choices[menu].selection;
    int parts[5] = { 7, 0, 0, 0, 0 };
    parts[1] = parts[2] = parts[3] = parts[4] = 4 - choice;
    int graphics[2][2] = { { 2, 3 }, { 0, 1 } };
    int frame = ++animations[menu].frame;
    g3DPlaneCtrl->setPos(planes[menu], parts[menu], choices[menu].x, choices[menu].y);
    BOOL finished = FALSE;
    if (frame == 1) {
        int unit = selectedUnit();
        BOOL replace = FALSE;
        if (prompt == 0 && !unit)
            replace = TRUE;
        else if (prompt == 1 && choices[1].selection)
            replace = TRUE;
        if (replace) {
            int recruit = 0, level = 0;
            gRpgWorld.getPendingJoinUnit(&recruit, &level);
            RegisterUnitRule(gSpecialRuleCtxB, recruit & 0xfff);
            int index = choices[0].selection + page * 8;
            outgoingUnit = roster[index].unit;
            MI_CpuCopy8(&roster[index], &savedEntry, sizeof(RosterEntry));
            hasOutgoingUnit = TRUE;
        }
    } else if (frame < 3) {
        if (!prompt)
            g3DPlaneCtrl->clearFlag(planes[menu], parts[menu], 2);
        else
            g3DPlaneCtrl->setGraphicIdx(planes[menu], parts[menu], graphics[choice][0], false);
    } else if (frame < 6) {
        if (!prompt)
            g3DPlaneCtrl->setFlag(planes[menu], parts[menu], 2, true);
        else
            g3DPlaneCtrl->setGraphicIdx(planes[menu], parts[menu], graphics[choice][1], false);
    } else if (frame < 9) {
        if (!prompt)
            g3DPlaneCtrl->clearFlag(planes[menu], parts[menu], 2);
        else
            g3DPlaneCtrl->setGraphicIdx(planes[menu], parts[menu], graphics[choice][0], false);
    } else if (frame == 9) {
        if (prompt == 0) {
            int unit = selectedUnit();
            if (!unit || unit == incomingUnit) {
                recruitUnit(incomingUnit, 0);
                if (gGameData.linkMenuFlags[0] || gGameData.linkMenuFlags[2]) {
                    setPrompt(3);
                    finished = TRUE;
                }
            } else {
                finished = TRUE;
                setPrompt(1);
            }
        } else if (prompt == 1) {
            if (!choices[1].selection) {
                setPrompt(0);
                finished = TRUE;
            } else {
                recruitUnit(incomingUnit, outgoingUnit);
                if (gGameData.linkMenuFlags[0] || gGameData.linkMenuFlags[2]) {
                    setPrompt(3);
                    finished = TRUE;
                }
            }
        } else if (prompt == 2) {
            if (!choices[2].selection) {
                setPrompt(0);
            } else {
                if (gGameData.linkMenuFlags[0] || gGameData.linkMenuFlags[2])
                    beginExit(SCENE_TITLE_OPTION, 10);
                else if (!gGameData.wirelessFlagA) {
                    if (manager->getLoadedSceneMain() == SCENE_PLAY_JOIN_FIELD)
                        beginExit(SCENE_PLAY_END_GAME, SCENE_NONE);
                    else
                        beginExit(SCENE_NONE, SCENE_NONE);
                } else {
                    beginExit(SCENE_PLAY_PREMIUM_UNIT, SCENE_PLAY_PREMIUM_UNIT);
                }
                gPendingRecruitUnit = 0;
            }
            finished = TRUE;
        } else if (prompt == 3) {
            if (!choices[3].selection)
                setPrompt(4);
            else {
                gSceneParams.menuOptions = 4;
                beginExit(SCENE_TITLE_SAVE, SCENE_NONE);
            }
            finished = TRUE;
        } else if (prompt == 4) {
            if (!choices[4].selection)
                setPrompt(3);
            else
                beginExit(SCENE_TITLE_OPTION, 10);
            finished = TRUE;
        }
    } else if (frame == 30) {
        if (!gGameData.wirelessFlagA) {
            if (manager->getLoadedSceneMain() == SCENE_PLAY_JOIN_FIELD) {
                beginExit(SCENE_PLAY_END_GAME, SCENE_NONE);
            } else {
                if (manager->getLoadedSceneMain() == SCENE_ADVENTURE_PRACTICE_GAME) {
                    st_save_match_result *progress = &gTaisenRouteProgress[gTaisenRouteIndex];
                    int node = g2DAdventureLogic->getRouteCursor();
                    u16 &state = progress->result_ary[node].battleData;
                    state &= ~0x1000;
                    state |= 0x1000;
                    state &= ~0x800;
                    state |= 0x800;
                    state &= 0x1fff;
                    state |= 0x6000;
                }
                beginExit(SCENE_NONE, SCENE_NONE);
            }
        } else {
            gAudioPlayer.playEffect(16);
            setPrompt(5);
        }
        finished = TRUE;
    }
    if (finished) {
        animations[menu].active = FALSE;
        animations[menu].frame = 0;
    }
}
#endif
