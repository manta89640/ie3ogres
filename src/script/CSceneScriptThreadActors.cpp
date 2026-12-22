// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptCreatePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        if (!this->direction->createPlayerModel(unit, sub, argv[2].i)) {
            event->complete = TRUE;
        }
        event->state++;
        break;
    case 1:
        if (this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishPlayerModelLoad(event->variable[0].i, event->variable[1].i);
        event->state++;
        break;
    case 2:
        if (this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 2) {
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

BOOL CSceneScriptThread::scriptFreePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->releasePlayerModel(unit, sub);
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetPlayerShadow(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerShadow(unit, sub, argv[2].i);
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetPlayerShadowOffset(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerShadowOffset(event->variable[0].i, event->variable[1].i, argv[2].i, argv[3].i);
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptMovePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerPos(event->variable[0].i, event->variable[1].i, argv[6].i,
                                      argv[2].fx, argv[3].fx, argv[4].fx, argv[5].i, 0);
        event->state++;
    case 1:
        if (!(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x100)) {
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

BOOL CSceneScriptThread::scriptRotatePlayer(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->setPlayerRotationY(event->variable[0].i, event->variable[1].i, argv[2].fx, argv[3].i);
        event->state++;
    case 1:
        if (!(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x200)) {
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

BOOL CSceneScriptThread::scriptLoadPlayerMotion(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        int unitId = argv[0].i;
        event->variable[0].i = unitId;
        int subId = argv[1].i;
        event->variable[1].i = subId;
        int modelId = argv[2].i;
        event->variable[2].i = modelId;
        if (argv[3].i != 0) {
            this->direction->loadPlayerMotion(event->variable[0].i, event->variable[1].i, argv[3].i, modelId);
        } else {
            this->direction->loadPlayerMotion(event->variable[0].i, event->variable[1].i, this->actCode, modelId);
        }
        event->state++;
        break;
    }
    case 1:
        if (this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishPlayerMotionLoad(event->variable[0].i, event->variable[1].i, event->variable[2].i);
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptPlayPlayerClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        this->direction->playPlayerClip(event->variable[0].i, event->variable[1].i, argv[2].c, argv[3].i);
        event->state++;
    case 1:
        if ((this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 4) ||
            !(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 8)) {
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

BOOL CSceneScriptThread::scriptWaitPlayerClip(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        int unit = argv[0].i;
        event->variable[0].i = unit;
        int sub = argv[1].i;
        event->variable[1].i = sub;
        event->wait = TRUE;
        event->state++;
    case 1:
        if ((this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 4) ||
            !(this->direction->getPlayerFlags(event->variable[0].i, event->variable[1].i) & 8)) {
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

BOOL CSceneScriptThread::scriptLoadBall(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        int slot = argv[0].i;
        event->variable[1].i = slot;
        this->direction->loadBallModel(slot, argv[1].i);
        event->state++;
        break;
    case 1:
        if (this->direction->getBallFlags(event->variable[1].i) & 0x10) {
            break;
        }
        this->direction->finishBallModelLoad(event->variable[1].i);
        event->state++;
        break;
    case 2:
        if (this->direction->getBallFlags(event->variable[1].i) & 2) {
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
