// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
#include "CLogicThink.hpp"
#include "CUnitMan.hpp"
#include "C2DAdventureLogic.hpp"
#include "CRpgWorld.hpp"
#include "archive.hpp"
#include "gamemodes.hpp"
#include <stdio.h>
#include <string.h>
// clang-format on

extern "C" {
extern char speakerFacePathFormat[];
extern char speakerBodyPathFormat[];
extern char speakerPalettePathFormat[];
extern char emptySpeakerName[];
extern char emptyFacePath[];
extern char emptyPalettePath[];
extern char natsumiPortraitKey[];
extern char emptySpeakerAlias[];
extern char zeusPortraitKey[];
extern char emptySpeakerFallback[];
}

struct SSpeakerPortrait {
    char facePath[0x40];
    char bodyPath[0x40];
    char plttPath[0x40];
    int expression;
    int blink;
};

struct SMessageWindowParams {
    char *speakerName;
    int style;
    int pos;
    int namePlateStyle;
    int animType;
    int layout;
    int namePlateGraphic;
    int wrapWidth;
    int wrapLines;
    int textWait;
};

static void BuildSpeakerPortraitPaths(SSpeakerPortrait *out, int unitNo, int expression, int wearNo)
{
    Unit unit;
    Unit *active = FindActiveUnitByNo(unitNo, FALSE);
    if (active == NULL) {
        gLogicThink.getUnitBase((u16)unitNo, &unit.base);
    } else {
        unit = *active;
    }

    int wearType = 0;
    if (wearNo == 0) {
        if (GetCurrentMode() == GAME_MODE_ADVENTURE) {
            int interactUnit = gRpgWorld.getInteractionUnit();
            int instance = gRpgWorld.getInteractionInstance();
            if (interactUnit != unitNo) {
                instance = 0;
            }
            int actorId = g2DAdventureLogic->findUnitActor(unitNo, instance);
            if (actorId != 0) {
                CActor2D *actor = g2DAdventureLogic->getActorById(actorId);
                wearNo = actor->wearNo;
            } else {
                wearNo = unit.base.defaultWearNo;
            }
        } else if (active != NULL) {
            st_team_info *teamInfo = gLogicThink.getTeamInfo(GetUnitTeamIdx(active));
            wearNo = teamInfo->tir.wearNoNext_;
            if (wearNo == 0) {
                wearNo = teamInfo->tir.wearNo_;
            }
            if (HasUniformColorVariants(wearNo)) {
                wearType = gLogicThink.isUnitTeamHomeWear(active) ? 0 : 2;
                if (active->isGoalkeeper()) {
                    wearType++;
                }
            }
        } else {
            wearNo = unit.base.defaultWearNo;
        }
    }

    wearNo = GetUnitWearNo(&unit, wearNo);
    u32 faceCode = Archive::GetFaceCode(&unit, expression);
    if (faceCode == 0) {
        out->expression = -1;
    }
    sprintf(out->facePath, speakerFacePathFormat, faceCode);
    u32 bodyCode = Archive::GetBodyCode(&unit, wearNo, wearType);
    sprintf(out->bodyPath, speakerBodyPathFormat, bodyCode);
    u32 plttCode = Archive::GetBodyPlttCode(wearNo, wearType);
    sprintf(out->plttPath, speakerPalettePathFormat, plttCode);
}

BOOL CSceneScriptThread::scriptOpenUnitMessage(SScriptEvent *event, s32 *result)
{
    SSpeakerPortrait portrait;
    st_unit_base unitBase;
    UScriptVariable argv[32];
    SMessageWindowParams win;
    char nameBuf[33];
    char lastTwo[3];

    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        Unit *unit = FindActiveUnitByNo(argv[1].i, FALSE);
        if (unit != NULL) {
            unitBase = unit->base;
        } else if (!gLogicThink.getUnitBase((u16)argv[1].i, &unitBase)) {
            event->complete = TRUE;
            break;
        }
        MI_CpuFill8(&win, 0, sizeof(win));
        MI_CpuFill8(&portrait, 0, sizeof(portrait));
        win.speakerName = (char *)unitBase.nickname;
        strcpy(nameBuf, (char *)unitBase.nickname);
        size_t len = strlen(nameBuf);
        if (len != 0) {
            if (len == 1) {
                int c = nameBuf[0] - '0';
                if (c >= 0 && c <= 9) {
                    win.speakerName = emptySpeakerName;
                }
            } else {
                strcpy(lastTwo, nameBuf + (len - 2));
                if ((u8)lastTwo[0] == 0x82) {
                    int c = lastTwo[1] - 0x4F;
                    if (c >= 0 && c <= 9) {
                        win.speakerName = emptyFacePath;
                    }
                } else {
                    int c = lastTwo[1] - '0';
                    if (c >= 0 && c <= 9) {
                        win.speakerName = emptyPalettePath;
                    }
                }
                if (strcmp(nameBuf, natsumiPortraitKey) == 0) {
                    win.speakerName = emptySpeakerAlias;
                }
                if (strcmp(nameBuf, zeusPortraitKey) == 0) {
                    win.speakerName = emptySpeakerFallback;
                }
            }
        }
        if (gLogicThink.isFormationReady()) {
            if (argv[0].i == 1) {
                win.style = 1;
            } else {
                win.style = 2;
            }
        } else {
            win.style = 1;
        }
        win.pos = argv[0].i;
        win.namePlateGraphic = argv[0].i;
        win.wrapWidth = 240;
        win.wrapLines = 3;
        switch (argv[5].i) {
        case -1:
            win.textWait = -1;
            break;
        case 0:
            if (unitBase.gender != 2) {
                win.textWait = 12;
            } else {
                win.textWait = 11;
            }
            break;
        case 1:
            win.textWait = 12;
            break;
        case 2:
            win.textWait = 12;
            break;
        case 3:
            win.textWait = 13;
            break;
        case 4:
            win.textWait = 10;
            break;
        }
        portrait.expression = 1;
        portrait.blink = argv[3].i;
        BuildSpeakerPortraitPaths(&portrait, argv[1].i, argv[2].i, argv[4].i);
        if (argv[6].i == 0) {
            win.animType = 1;
            if (portrait.expression == 1) {
                win.namePlateStyle = 1;
            } else {
                win.namePlateStyle = 5;
            }
            win.layout = 1;
        }
        this->direction->openMessageWindow(
            win.speakerName, win.style, win.pos, win.namePlateStyle, win.animType, win.layout,
            win.namePlateGraphic, win.wrapWidth, win.wrapLines, win.textWait);
        this->direction->setSpeaker(
            win.pos, portrait.facePath, portrait.bodyPath, portrait.plttPath,
            portrait.expression, portrait.blink, unitBase.skinType);
        event->state++;
    case 1:
        if (!(this->direction->getMessageFlags() & 0x50)) {
            if (event->wait) {
                this->direction->setMessageOpen(TRUE);
            }
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptOpenPortraitMessage(SScriptEvent *event, s32 *result)
{
    SSpeakerPortrait portrait;
    UScriptVariable argv[32];
    SMessageWindowParams win;

    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        MI_CpuFill8(&win, 0, sizeof(win));
        MI_CpuFill8(&portrait, 0, sizeof(portrait));
        this->direction->openMessageWindow(
            win.speakerName, win.style, win.pos, win.namePlateStyle, win.animType, win.layout,
            win.namePlateGraphic, win.wrapWidth, win.wrapLines, 0);
        if (argv[1].i > 0) {
            portrait.expression = argv[3].i;
            portrait.blink = argv[4].i;
            BuildSpeakerPortraitPaths(&portrait, argv[1].i, argv[2].i, argv[5].i);
            this->direction->setSpeaker(
                argv[0].i, portrait.facePath, portrait.bodyPath, portrait.plttPath,
                portrait.expression, portrait.blink, 0);
        } else {
            portrait.expression = argv[3].i;
            portrait.blink = argv[4].i;
            this->direction->setSpeaker(
                argv[0].i, NULL, NULL, NULL, portrait.expression, portrait.blink, 0);
        }
        event->state++;
    case 1:
        if (!(this->direction->getMessageFlags() & 0x10)) {
            if (event->wait) {
                this->direction->setMessageOpen(TRUE);
            }
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}
