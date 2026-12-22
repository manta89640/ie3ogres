// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneScriptManager.hpp"
#include "CRpgWorld.hpp"
#include "CSceneDirection.hpp"
#include "C2DAdventureLogic.hpp"
#include "audioplayer.hpp"
// clang-format on

fx32 GetPlanarDistance(const VecFx32 *from, const VecFx32 *to);
extern const char gMapOpenSoundBank[];
extern const char gMapOpenClipFirst[];
extern const char gMapOpenClipSecond[];
extern const char gMapOpenClipThird[];
extern const char gMapOpenClipFourth[];

BOOL CSceneScriptThread::scriptAddMapIcon(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    SMapIcon *icons = gRpgWorld.getMapIcons();
    int kind = argv[0].i;
    if (kind <= 6) {
        for (int i = 0; i < 8; i++) {
            if (!icons[i].kind) {
                icons[i].kind = kind;
                icons[i].x = argv[1].i;
                icons[i].y = argv[2].i;
                break;
            }
        }
    }
    event->state++;
    event->complete = TRUE;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptBlinkSprite(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->variable[2].i = argv[3].i;
        event->variable[3].i = argv[4].i;
        event->variable[4].i = argv[5].i;
        event->variable[7].i = 0;
        event->state++;
        this->direction->loadSprite(event->variable[2].i, argv[2].c, 0, 0);
    case 1:
        if (!(this->direction->getSpriteFlags(event->variable[2].i) & 2)) {
            break;
        }
        event->state++;
    case 2:
        if (this->updateBlinkingSprite(event)) {
            this->direction->freeSprite(event->variable[2].i);
            event->state++;
            event->complete = TRUE;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::updateBlinkingSprite(SScriptEvent *event)
{
    BOOL finished = FALSE;
    event->variable[0].i -= this->deltaTime;
    if (event->variable[0].i < 0) {
        finished = TRUE;
    }
    int onTime = event->variable[3].i;
    int offTime = event->variable[4].i;
    int phase = event->variable[7].i % (onTime + offTime);
    int cell = finished == TRUE || phase < onTime ? 1 : 2;
    this->direction->selectSpriteCell(event->variable[1].i, event->variable[cell].i);
    event->variable[7].i++;
    return finished;
}

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptLoadAdventureActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        BOOL visible = TRUE;
        this->direction->loadAdventureActor(event->variable[0].i, event->variable[1].i, argv[2].i, 50, visible);
        event->state++;
        break;
    }
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x10)) {
            this->direction->startAdventureActor(event->variable[0].i, event->variable[1].i);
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
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptMoveActorFrames(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->moveAdventureActor(event->variable[0].i, event->variable[1].i, argv[6].i, argv[2].fx, argv[3].fx, argv[4].fx, argv[5].i, 0, FALSE);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x100)) {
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

BOOL CSceneScriptThread::scriptPlaceAdventureActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->moveAdventureActor(event->variable[0].i, event->variable[1].i, 0, argv[2].fx, argv[3].fx, argv[4].fx, 0, 0, argv[5].i != 0);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x100)) {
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

BOOL CSceneScriptThread::scriptRemoveAdventureActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->removeAdventureActor(event->variable[0].i, event->variable[1].i);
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

BOOL CSceneScriptThread::scriptRemoveActorRange(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->variable[0].i = argv[0].i;
    int end = argv[1].i;
    event->variable[1].i = 0;
    event->variable[3].i = end;
    event->complete = TRUE;
    event->state++;
    while (event->variable[0].i < event->variable[3].i) {
        this->direction->removeActorsByUnit(event->variable[0].i);
        if (event->variable[0].i == -1) {
            break;
        }
        event->variable[0].i++;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetActorVisibility(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->setAdventureActorVisibility(event->variable[0].i, event->variable[1].i, argv[2].i, argv[3].i);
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

BOOL CSceneScriptThread::scriptMoveActorSpeed(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->moveAdventureActor(event->variable[0].i, event->variable[1].i, argv[6].i, argv[2].fx, argv[3].fx, argv[4].fx, 0, argv[5].fx, FALSE);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x100)) {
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

BOOL CSceneScriptThread::scriptMoveActorToDestination(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->moveActorToPoint(event->variable[0].i, event->variable[1].i, argv[6].i,
                                          argv[2].fx, argv[3].fx, argv[4].fx, 0, argv[5].fx);
        SAdventureActorSlot *slot = this->direction->findAdventureActor(event->variable[0].i, event->variable[1].i);
        if (!slot) {
            event->state++;
            break;
        }
        CActor2D *actor = g2DAdventureLogic->getActorById(slot->actorId);
        if (!actor) {
            event->state++;
            break;
        }
        actor->movementOwner = 4;
        actor->movementOwner += (u8)this->manager->getCurFunctionSlot();
        if (!argv[5].fx) {
            actor->position = actor->destination;
        }
        actor->movementOrigin = actor->position;
        event->state++;
    }
    case 1: {
        if (this->direction->getUnitMovementFlags(event->variable[0].i) & 0x100) {
            break;
        }
        SAdventureActorSlot *slot = this->direction->findAdventureActor(event->variable[0].i, event->variable[1].i);
        if (!slot) {
            break;
        }
        CActor2D *actor = g2DAdventureLogic->getActorById(slot->actorId);
        if (!actor) {
            break;
        }
        VecFx32 origin = actor->movementOrigin;
        if (GetPlanarDistance(&actor->destination, &origin) - 17 <= 17) {
            event->complete = TRUE;
            event->state++;
        } else {
            int slotIndex = this->manager->getCurFunctionSlot();
            if (!(this->manager->getFunctionSlotMask() & (1 << slotIndex))) {
                actor->movementOwner = 4;
                actor->movementOwner += (u8)this->manager->getCurFunctionSlot();
            }
        }
        break;
    }
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptJumpAdventureActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->jumpAdventureActor(event->variable[0].i, event->variable[1].i, argv[2].fx, argv[3].i, argv[4].fx);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x400)) {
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

BOOL CSceneScriptThread::scriptRotateAdventureActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->rotateAdventureActor(event->variable[0].i, event->variable[1].i, argv[4].i, argv[2].fx, argv[3].i);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x200)) {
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

BOOL CSceneScriptThread::scriptFaceAdventurePoint(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->faceAdventurePoint(event->variable[0].i, event->variable[1].i, argv[2].fx, argv[3].fx, argv[4].i);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x200)) {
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

BOOL CSceneScriptThread::scriptFaceAdventureActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->faceAdventureActor(event->variable[0].i, event->variable[1].i, argv[2].i, argv[3].i, argv[4].i);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x200)) {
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

BOOL CSceneScriptThread::scriptSetActorBounds(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = TRUE;
    event->state++;
    this->direction->setActorBounds(argv[0].i, argv[1].i, 0, argv[2].fx, argv[3].fx, argv[4].fx, argv[5].fx);
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptStopAdventureActor(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->stopAdventureActor(event->variable[0].i, event->variable[1].i);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x100)) {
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

BOOL CSceneScriptThread::scriptChangeActorGraphic(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->changeActorGraphic(event->variable[0].i, event->variable[1].i, argv[2].i);
        event->state++;
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x10)) {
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

BOOL CSceneScriptThread::scriptPlayActorAnimation(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        this->direction->playActorAnimation(event->variable[0].i, event->variable[1].i, argv[2].i, argv[3].i);
        event->state++;
    case 1:
        if ((this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 4) || !(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 8)) {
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

BOOL CSceneScriptThread::scriptWaitActorAnimation(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->wait = TRUE;
        event->state++;
        break;
    case 1:
        if ((this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 4) || !(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 8)) {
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

#pragma opt_propagation off
BOOL CSceneScriptThread::scriptSpawnActorAt(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        BOOL visible = TRUE;
        event->variable[3].i = this->direction->loadAdventureActor(event->variable[0].i, event->variable[1].i, 0, 50, visible);
        event->variable[4].fx = argv[2].fx;
        event->variable[5].fx = argv[3].fx;
        event->variable[6].fx = argv[4].fx;
        event->state++;
        break;
    }
    case 1:
        if (!(this->direction->getAdventureActorFlags(event->variable[0].i, event->variable[1].i) & 0x10)) {
            this->direction->startAdventureActor(event->variable[0].i, event->variable[1].i);
            this->direction->moveAdventureActor(event->variable[0].i, event->variable[1].i, 0,
                event->variable[4].fx, event->variable[5].fx, event->variable[6].fx, 0, 0, FALSE);
            g2DAdventureLogic->setActorMode(event->variable[3].i, 3);
            g2DAdventureLogic->setActorFlags(event->variable[3].i, 0x18);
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
#pragma opt_propagation reset

BOOL CSceneScriptThread::scriptOpenMapObjects(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    int layer = 0;
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        gAudioPlayer.loadSeBank(1, gMapOpenSoundBank);
        event->state++;
        break;
    case 1:
        if (gAudioPlayer.areSeBanksReady()) {
            gAudioPlayer.playEffect(0x40a2);
            if (this->direction->playMapObjectClip(29, gMapOpenClipFirst, layer)) {
                this->direction->setMapObjectLayer(29, layer);
            }
            if (this->direction->playMapObjectClip(28, gMapOpenClipSecond, layer)) {
                this->direction->setMapObjectLayer(28, layer);
            }
            if (this->direction->playMapObjectClip(27, gMapOpenClipThird, layer)) {
                this->direction->setMapObjectLayer(27, layer);
            }
            if (this->direction->playMapObjectClip(26, gMapOpenClipFourth, layer)) {
                this->direction->setMapObjectLayer(26, layer);
            }
            event->state++;
        }
        break;
    case 2:
        if (!(this->direction->getMapObjectFlags(29) & 8) && !(this->direction->getMapObjectFlags(28) & 8) &&
            !(this->direction->getMapObjectFlags(27) & 8) && !(this->direction->getMapObjectFlags(26) & 8)) {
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
