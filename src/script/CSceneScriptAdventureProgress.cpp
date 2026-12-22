// clang-format off
#include <string.h>
#include "CSceneScriptThread.hpp"
#include "CSceneScriptManager.hpp"
#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "CRpgWorld.hpp"
#include "CTeamTacticsTable.hpp"
#include "GameData.hpp"
#include "C2DAdventureLogic.hpp"
#include "CSceneDirection.hpp"
#include "SceneParams.hpp"
#include "graphics.hpp"
#include "TaisenRoute.hpp"
// clang-format on

extern const char gGlobalMapName[10];
void SetActiveUnitManager(CUnitMan *manager);

struct SCapsuleSelection {
    u8 selectionData[0xd6];
    u16 unitNo;
};

struct SStorySceneProgress {
    u8 storyData[0xd0];
    u16 seen;
};

extern SCapsuleSelection gCapsuleSelection;
extern SStorySceneProgress gStorySceneProgress;

struct SMapMarker {
    VecFx32 position;
    u16 angle;
    u8 dirty;
    u8 visible;
    u8 style;
    u8 reserved[3];
};

struct SAdventureMapDisplay {
    s8 dirty;
    s8 visible;
    s8 mode;
    s8 active;
    char texture[32];
    char overlay[32];
    char title[32];
    int centerX;
    int centerY;
    fx32 scaleX;
    fx32 scaleY;
    u8 objectiveDirty;
    u8 objectiveVisible;
    char heading[16];
    char objective[64];
    u8 iconsDirty;
    u8 iconsVisible;
    u8 markerSettings[4];
    SMapMarker markers[8];
};

extern SAdventureMapDisplay gAdventureMapDisplay;
extern const char gDefaultMapTitle[];
extern st_unit_save gRecruitmentCandidates[];

struct SMapTransitionSettings {
    u8 transitionData[0xbd8];
    u8 enabled;
};

extern SMapTransitionSettings gMapTransitionSettings;
extern char gEnteredPassword[];

BOOL CSceneScriptThread::scriptSetSearchLevel(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gLogicThink.setSearchLevel(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetFieldUsable(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    if (argv[0].i) {
        CLogicThink::SetFieldUsable(&gTeamTacticsTable, argv[1].i, TRUE);
    } else {
        CLogicThink::SetFieldUsable(&gTeamTacticsTable, argv[1].i, FALSE);
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptSetChapterNumber(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    CLogicThink::SetChapterNo(&gTeamTacticsTable, argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetPlaceRange(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArgumentsClear(event, argv);
    if (argv[0].i != -1) {
        if (argv[2].i == 0 || argv[2].i >= 10000000) {
            gRpgWorld.setPlaceRange(argv[1].i, argv[1].i, argv[2].i);
        } else {
            gRpgWorld.setPlaceRange(argv[1].i, argv[2].i, argv[3].i);
        }
    } else if (argv[2].i == 0) {
        gRpgWorld.clearPlaceRange(argv[1].i, argv[1].i);
    } else {
        gRpgWorld.clearPlaceRange(argv[1].i, argv[2].i);
    }
    event->state++;
    event->complete = TRUE;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAdvanceRegionalPlaces(SScriptEvent *event, s32 *result)
{
    int count = 0;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int region;
    int index;
    if (argv[0].i != -1) {
        int place = argv[1].i;
        region = place / 21;
        index = place % 21;
    } else if (argv[2].i != 0) {
        int place = argv[2].i;
        region = place / 21;
        index = place % 21;
    } else {
        int place = argv[1].i;
        region = place / 21;
        index = place % 21;
    }
    if (region > 0 && index == 19) {
        count = 20;
    }
    if (index == 20) {
        count = 21;
    }
    if (count) {
        for (int i = 0; i < count; i++) {
            argv[1].i += 21;
            argv[2].i += 21;
        }
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetPlaceEvent(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setPlaceEvent(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetRegionalPlaceEvents(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    int count = argv[0].i % 21 == 20 ? 21 : 0;
    if (count) {
        for (int i = 0; i < count; i++) {
            gRpgWorld.setPlaceEvent(argv[0].i, argv[1].i);
            argv[0].i += 21;
        }
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptTerminateGame(SScriptEvent *event, s32 *result)
{
    OS_Terminate();
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetEnteredPlace(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int place = gRpgWorld.getEnteredPlace();
    if (result != NULL) {
        *result = place;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetDestinationMap(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    char globalMap[64];
    memcpy(globalMap, gGlobalMapName, sizeof(gGlobalMapName));
    if (STD_CompareString(gRpgWorld.getCurrentMapName(), globalMap) == 0) {
        gRpgWorld.setDestinationMap(argv[0].c, gRpgWorld.getEnteredPlace());
    } else {
        gRpgWorld.setDestinationMap(argv[0].c, -1);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMapNumber(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int number = gLogicThink.getMapNumber(argv[0].c);
    if (result != NULL) {
        *result = number;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAcceptMapCommand(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetMinimap(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    SAdventureMapDisplay *display = &gAdventureMapDisplay;
    if (!display->active && !display->visible && (s8)argv[0].i && Graphics::IsMainBrightAdjusted()) {
        display->dirty = TRUE;
        display->visible = FALSE;
        gGameData.eventCountdown = 1;
    } else {
        display->dirty = TRUE;
        display->visible = argv[0].i;
    }
    if (event->inst->argc >= 7) {
        STD_CopyLString(display->texture, argv[1].c, 32);
        STD_CopyLString(display->title, argv[2].c, 32);
        display->centerX = argv[3].i;
        display->centerY = argv[4].i;
        display->scaleX = argv[5].fx;
        display->scaleY = argv[6].fx;
        display->mode = argv[7].i;
        if (!argv[8].i) {
            display->overlay[0] = 0;
        }
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptSetMinimapTexture(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    SAdventureMapDisplay *display = &gAdventureMapDisplay;
    display->dirty = TRUE;
    if (event->inst->argc < 1) {
        display->visible = FALSE;
    } else {
        display->visible = TRUE;
        STD_CopyLString(display->texture, argv[0].c, 32);
        STD_CopyLString(display->title, gDefaultMapTitle, 32);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetMapIconsVisible(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    SAdventureMapDisplay *display = &gAdventureMapDisplay;
    display->iconsDirty = TRUE;
    display->iconsVisible = argv[0].i;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
#pragma opt_propagation reset

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetMapMarker(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    SAdventureMapDisplay *display = &gAdventureMapDisplay;
    display->markers[argv[0].i].dirty = TRUE;
    display->markers[argv[0].i].visible = argv[1].i;
    display->markers[argv[0].i].style = 1;
    if (event->inst->argc >= 5) {
        display->markers[argv[0].i].position.x = argv[2].fx;
        display->markers[argv[0].i].position.y = 0;
        display->markers[argv[0].i].position.z = argv[3].fx;
        display->markers[argv[0].i].angle = FX_DEG_TO_IDX(argv[4].fx);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
#pragma opt_propagation reset

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetStyledMapMarker(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    SAdventureMapDisplay *display = &gAdventureMapDisplay;
    display->markers[argv[0].i].dirty = TRUE;
    display->markers[argv[0].i].visible = argv[1].i;
    if (event->inst->argc > 2) {
        display->markers[argv[0].i].style = argv[2].i;
    }
    if (event->inst->argc > 5) {
        display->markers[argv[0].i].position.x = argv[3].fx;
        display->markers[argv[0].i].position.y = 0;
        display->markers[argv[0].i].position.z = argv[4].fx;
        display->markers[argv[0].i].angle = FX_DEG_TO_IDX(argv[5].fx);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
#pragma opt_propagation reset

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetObjectiveText(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    SAdventureMapDisplay *display = &gAdventureMapDisplay;
    display->objectiveDirty = TRUE;
    display->objectiveVisible = argv[0].i;
    if (argv[1].c) {
        STD_CopyLString(display->heading, argv[1].c, 16);
    }
    if (argv[2].c) {
        char text[512];
        this->formatMessage(&argv[2], text, NULL, NULL);
        STD_CopyLString(display->objective, text, 64);
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptSetAdventureMode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setAdventureMode(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapTransitionMode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapTransitionMode(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptPrepareMapWarp(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    gRpgWorld.prepareMapWarp(argv[0].c, argv[1].i, argv[2].fx, argv[3].fx, argv[4].fx, argv[5].fx);
    if (argv[6].i) {
        g2DAdventureLogic->setWarpOption(TRUE);
    } else {
        g2DAdventureLogic->setWarpOption(FALSE);
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptSetMapCameraAngle(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapCameraAngle(argv[0].fx);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapCameraDistance(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapCameraDistance(argv[0].fx);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetAdventureLeader(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    SAdventureActorSlot *actor = this->direction->findAdventureActor(argv[0].i, argv[1].i);
    gRpgWorld.setLeaderActor(actor->actorId);
    g2DAdventureLogic->setLeaderActor(actor->actorId, -1);
    g2DAdventureLogic->refreshLeaderActor(actor->actorId);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_scalarize off
BOOL CSceneScriptThread::scriptAttachCompanion(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    if (!argv[0].i) {
        if (result) {
            *result = TRUE;
        }
        return TRUE;
    }
    SCompanionRoster *roster = gLogicThink.getCompanionRoster(0);
    BOOL guest = !gActiveUnitMan->hasUnit(argv[0].i, FALSE);
    SAdventureActorSlot *actor = this->direction->findAdventureActor(argv[0].i, argv[1].i);
    if (!guest) {
        if (!argv[3].i) {
            argv[3].i = roster->findFreeSlot();
        }
        int previous = roster->getSlotUnit(argv[3].i);
        if (previous) {
            actor = this->direction->findAdventureActor(previous, 0);
            g2DAdventureLogic->detachActor(actor->actorId, TRUE);
        }
        roster->assignCompanion(argv[3].i, argv[0].i, FALSE);
        if (!actor) {
            gLogicThink.addCompanionUnit(argv[0].i, -1);
        } else {
            g2DAdventureLogic->setLeaderActor(actor->actorId, -1);
        }
    } else {
        g2DAdventureLogic->attachGuestActor(actor->actorId);
    }
    if (actor) {
        CActor2D *follower = g2DAdventureLogic->getActorById(actor->actorId);
        if (!follower->isVisible()) {
            follower->setVisible(TRUE);
            int index = g2DAdventureLogic->getPartyActorList()->registerActor(actor->actorId);
            SPartyTrail trail;
            trail = g2DAdventureLogic->getPartyTrail(index);
            g2DAdventureLogic->placeActor(actor->actorId, trail.x, 0, trail.z, 0, TRUE, TRUE);
            g2DAdventureLogic->setActorAngle(actor->actorId, trail.angle);
        }
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}
#pragma opt_scalarize reset

BOOL CSceneScriptThread::scriptDetachCompanion(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    SAdventureActorSlot *actor = this->direction->findAdventureActor(argv[0].i, argv[1].i);
    BOOL detached = FALSE;
    if (actor != NULL) {
        if (gLogicThink.hasCompanion(0, argv[0].i)) {
            gLogicThink.removeUnitFromParty(0, (u16)argv[0].i);
        }
        if (actor != NULL) {
            g2DAdventureLogic->detachActor(actor->actorId, TRUE);
        }
        detached = TRUE;
    }
    if (result != NULL) {
        *result = detached;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAcceptInteraction(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetInteractionUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int unit = gRpgWorld.getInteractionUnit();
    if (result != NULL) {
        *result = unit;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetInteractionInstance(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int instance = gRpgWorld.getInteractionInstance();
    if (result != NULL) {
        *result = instance;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetInteractionCode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int code = gRpgWorld.getInteractionCode();
    if (result != NULL) {
        *result = code;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapEncounterOption(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapEncounterOption(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRegisterEncounterUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int status = gRpgWorld.registerEncounterUnit(argv[0].i, argv[1].i, -1, 0);
    if (result != NULL) {
        *result = status;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetPendingJoinUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setPendingJoinUnit(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetPendingJoinUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int unit, level;
    gRpgWorld.getPendingJoinUnit(&unit, &level);
    int selected = unit;
    if (result != NULL) {
        *result = selected;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetPendingJoinLevel(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int unit, level;
    gRpgWorld.getPendingJoinUnit(&unit, &level);
    int selected = level;
    if (result != NULL) {
        *result = selected;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptEnableRandomEncounters(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.enableRandomEncounters(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetEncounterTableIndex(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setEncounterTableIndex(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptLoadEncounterTable(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.loadEncounterTable(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptChooseEncounterMatch(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int match = gRpgWorld.chooseEncounterMatch(argv[0].i);
    if (result != NULL) {
        *result = match;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetScoutBattleUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gLogicThink.setScoutBattleUnit(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAddMapNotice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    if (argv[0].i >= 7) {
        argv[0].i -= 7;
        argv[0].i += 11;
    }
    gRpgWorld.addMapNotice(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRemoveMapNotice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    if (argv[0].i >= 7) {
        argv[0].i -= 7;
        argv[0].i += 11;
    }
    gRpgWorld.removeMapNotice(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAddIndexedNotice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    argv[0].i += 10;
    gRpgWorld.addMapNotice(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRemoveIndexedNotice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    argv[0].i += 10;
    gRpgWorld.removeMapNotice(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAddUnitNotice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.addMapNotice(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetAdventureMenuSelection(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    gUtilLogic->setAdventureMenuSelection(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMoneyDisplay(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    if (argv[0].i) {
        this->direction->loadMoneyDisplay();
    } else {
        this->direction->releaseMoneyDisplay();
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapNoticeFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapNoticeFlag(argv[0].i, argv[1].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapTracking(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapTracking(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapCameraControl(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRpgWorld.setMapCameraControl(argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetEventMovementLock(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    if (argv[1].i) {
        g2DAdventureLogic->setEventMovementLock(TRUE);
    } else {
        g2DAdventureLogic->setEventMovementLock(FALSE);
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptWaitEventMovement(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    if (g2DAdventureLogic->isEventMovementComplete()) {
        event->state++;
        event->complete = TRUE;
        g2DAdventureLogic->finishEventMovement();
    } else {
        g2DAdventureLogic->updateEventMovement();
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptRequestEventMovementReset(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    g2DAdventureLogic->requestEventMovementReset(TRUE);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptUpdateUnitActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    g2DAdventureLogic->updateUnitActor(argv[0].i, argv[1].i, argv[2].i != 0);
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptApplyTeamDefaults(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    u16 teamNo = argv[0].i;
    int teamIndex = 0;
    if ((u32)argv[1].i > 1) {
        teamIndex = 1;
    }
    Unit *unit;
    st_team_info *team = gLogicThink.getTeamInfo(teamIndex);
    STeamData data;
    if (team && gLogicThink.loadTeamData(teamNo, &data)) {
        team->tir.teamNo = teamNo;
        team->tir.teamNameNoNext_ = data.info.tir.teamNameNoNext_;
        team->tir.wearNo_ = data.info.tir.wearNoNext_ ? data.info.tir.wearNoNext_ : data.info.tir.wearNo_;
        for (s16 i = 0; i < 100; i++) {
            unit = GetUnit(i);
            if (unit && teamIndex == unit->getTeamIdx()) {
                if (team->tir.defaultShoes == unit->getSaveData()->itemid[0]) {
                    UnitSaveSetItemId(unit->getSaveData(), 0, data.info.tir.defaultShoes);
                }
                if (team->tir.defaultShoes_GK == unit->getSaveData()->itemid[0]) {
                    UnitSaveSetItemId(unit->getSaveData(), 0, data.info.tir.defaultShoes_GK);
                }
            }
        }
        if (&gUnitMan != gActiveUnitMan) {
            for (s16 i = 0; i < 100; i++) {
                unit = gUnitMan.getUnit(i);
                if (unit && teamIndex == unit->getTeamIdx()) {
                    if (team->tir.defaultShoes == unit->getSaveData()->itemid[0]) {
                        UnitSaveSetItemId(unit->getSaveData(), 0, data.info.tir.defaultShoes);
                    }
                    if (team->tir.defaultShoes_GK == unit->getSaveData()->itemid[0]) {
                        UnitSaveSetItemId(unit->getSaveData(), 0, data.info.tir.defaultShoes_GK);
                    }
                }
            }
        }
        team->tir.defaultShoes = data.info.tir.defaultShoes;
        team->tir.defaultShoes_GK = data.info.tir.defaultShoes_GK;
        if (team->tir.defaultGlove == team->glove) {
            team->glove = data.info.tir.defaultGlove;
        }
        team->tir.defaultGlove = data.info.tir.defaultGlove;
        for (s16 i = 0; i < 100; i++) {
            unit = GetUnit(i);
            if (unit && teamIndex == unit->getTeamIdx()) {
                gLogicThink.refreshUnitStats(unit, TRUE, 0, 0, 0);
            }
        }
    }
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetRpgTitle(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    CLogicThink::SetRpgTitleIdx(&gTeamTacticsTable, argv[0].i);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptWaitForLeaderMovement(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = gLogicThink.getPartyUnitNo(0, 1);
        event->variable[1].i = 0;
        SMapLeaderTransitions *map = gRpgWorld.getLeaderTransitions();
        int index = g2DAdventureLogic->getLeaderTransitionIndex();
        g2DAdventureLogic->startLeaderTransition(&map->transitions[index]);
        g2DAdventureLogic->updateLeaderTransition();
        event->state++;
        break;
    }
    case 10:
        g2DAdventureLogic->updateLeaderTransition();
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x100)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    default:
        g2DAdventureLogic->updateLeaderTransition();
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetActorUpdateFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    BOOL success = TRUE;
    event->complete = success;
    event->state++;
    g2DAdventureLogic->setActorUpdateFlag(argv[0].i != 0);
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptAcceptPartyCommand(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetPracticeMatch(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gLogicThink.setRouteMatch(argv[1].i);
    gRouteMatchState.practice.matchNo = argv[1].i;
    gRouteSaveState.match.practice.placeNo = argv[2].i;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetEnteredPassword(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    const char *password = NULL;
    u8 isPassword = gSceneParams.entryMode == 4 ? TRUE : FALSE;
    if (isPassword) {
        password = gEnteredPassword;
    }
    if (result != NULL) {
        *result = (s32)password;
    }
    event->complete = TRUE;
    event->state++;
    return TRUE;
}

BOOL CSceneScriptThread::scriptBeginTemporaryRoster(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    this->unitMan.init(8);
    SetActiveUnitManager(&this->unitMan);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptEndTemporaryRoster(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    this->unitMan.finalize();
    SetActiveUnitManager(&gUnitMan);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptSetMapTransitionFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gMapTransitionSettings.enabled = argv[0].i != 0;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSelectRecruitSlot(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    if (argv[0].i >= 1 && argv[0].i <= 3) {
        gRouteTeamState.slot = argv[0].i - 1;
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptSetRecruitmentMode(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    gRouteTeamState.recruitmentMode = argv[0].i;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

#pragma optimization_level 2
#pragma opt_propagation off
BOOL CSceneScriptThread::scriptStoreRecruitCandidate(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    event->next = next;
    int slot = argv[0].i;
    Unit *unit = FindActiveUnitByNo(argv[1].i, FALSE);
    if (unit) {
        st_team_info *team = gLogicThink.getTeamInfo(0);
        st_unit_save *candidate = &gRecruitmentCandidates[slot];
        MI_CpuCopy8(unit->getSaveData(), candidate, sizeof(st_unit_save));
        for (int item = 1; item < 4; item++) {
            UnitSaveSetItemId(candidate, item, 0);
        }
        UnitSaveSetItemId(candidate, 0, team->tir.defaultShoes);
        UnitSaveSetUniformNo(candidate, 0);
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma optimization_level reset
#pragma opt_propagation reset

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSetRecruitChoice(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    if (argv[0].i >= 0 && argv[0].i <= 2) {
        gGameData.recruitChoice = argv[0].i;
    } else {
        gGameData.recruitChoice = -1;
    }
    BOOL success = TRUE;
    if (result != NULL) {
        *result = success;
    }
    return TRUE;
}
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptMarkSceneSeen(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    BOOL valid = FALSE;
    if (argv[0].i > 0 && argv[0].i < 12) {
        u16 scene = argv[0].i;
        gStorySceneProgress.seen = (gStorySceneProgress.seen & ~(1 << scene)) | (1 << scene);
        valid = TRUE;
    }
    if (result != NULL) {
        *result = valid;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptIsSceneSeen(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    BOOL seen = FALSE;
    if (argv[0].i > 0 && argv[0].i < 12) {
        u16 scene = argv[0].i;
        seen = (gStorySceneProgress.seen >> scene) & 1 ? TRUE : FALSE;
    }
    if (result != NULL) {
        *result = seen;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMiniGameWins(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int wins = gGameData.saveGameData.userData.miniGameWin;
    if (result != NULL) {
        *result = wins;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetMiniGameCount(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int games = gGameData.saveGameData.userData.miniGameTotal;
    if (result != NULL) {
        *result = games;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetCapsuleUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = TRUE;
    int unit = gCapsuleSelection.unitNo;
    if (result != NULL) {
        *result = unit;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitScoutEventFlag(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    SScriptEvent *next = this->evaluateArguments(event, argv);
    event->state++;
    event->next = next;
    event->complete = TRUE;
    int flag = gUtilLogic->getUnitScoutEventFlag(argv[0].i);
    if (result != NULL) {
        *result = flag;
    }
    return TRUE;
}
