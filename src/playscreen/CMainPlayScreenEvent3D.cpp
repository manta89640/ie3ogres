// clang-format off
#include "init/arm9_init.hpp"
#include "playscreen/CMainPlayScreenEvent3D.hpp"
#include "C3DDevice.hpp"
#include "C3DGameChar.hpp"
#include "C3DGameEffect.hpp"
#include "C3DGameMap.hpp"
#include "C3DGameMapObject.hpp"
#include "C3DMagicCamera.hpp"
#include "C3DPlaneCtrl.hpp"
#include "C3DSpriteCtrl.hpp"
#include "CCameraCtrl.hpp"
#include "CUtilGame.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "graphics.hpp"
// clang-format on

void CMainPlayScreenEvent3D::startWirelessSync(void)
{
    gWirelessUtil.setSyncMode(0x0c);
}

#pragma push
#pragma opt_common_subs off
void CMainPlayScreenEvent3D::applyReceivedSyncData(void)
{
    SWirelessMatchPacket *packet = GetWirelessRecvPacket(0, 0);
    gGameData.matchFlags = packet->payload.matchFlags;
    gGameData.matchTime = packet->payload.matchTime;
    gGameData.matchPhase = packet->payload.getMatchPhase();
    packet->payload.applySyncUnits();

    if (packet->payload.getSyncType() != 13) {
        return;
    }
    if (packet->payload.eventCount < 0) {
        return;
    }
    if (packet->payload.eventFlags == 0) {
        return;
    }

    MatchEventSyncRecord *event = gUtilGame->getActiveEventRecord();
    if (event == NULL) {
        return;
    }
    if (event->eventType != packet->payload.eventType) {
        return;
    }
    int eventCount = gUtilGame->getEventRecordCount(event->eventType);
    if (eventCount == packet->payload.eventCount &&
        event->eventParam == packet->payload.eventParam) {
        if (event->eventFlags != packet->payload.eventFlags) {
            event->eventFlags = packet->payload.eventFlags;
            gUtilGame->markEventSynced(TRUE);
        }
    }
}
#pragma pop

BOOL CMainPlayScreenEvent3D::receiveWirelessData(void)
{
    if (!gWirelessUtil.isHost) {
        this->applyReceivedSyncData();
    }
    return TRUE;
}

void CMainPlayScreenEvent3D::buildSendSyncData(void)
{
    SWirelessMatchPayload *payload = &gWirelessSendPacket.payload;
    payload->initHeader(13);
    payload->matchFlags = gGameData.matchFlags;
    payload->matchTime = gGameData.matchTime;
    payload->setMatchPhase(gGameData.matchPhase);
    payload->writeSyncUnits();

    MatchEventSyncRecord *rec = gUtilGame->getActiveEventRecord();
    if (rec == NULL) {
        payload->eventCount = -1;
        payload->eventFlags = 0;
        return;
    }
    payload->eventCount = gUtilGame->getEventRecordCount(rec->eventType);
    payload->eventFlags = rec->eventFlags;
    payload->eventParam = rec->eventParam;
    payload->eventType = rec->eventType;
}

#pragma push
#pragma opt_propagation off
BOOL CMainPlayScreenEvent3D::writeWirelessData(void)
{
    int sceneId = SCENE_PLAY_EVENT_3D;
    SWirelessMatchPacket *packet = &gWirelessSendPacket;
    u8 isHost = gWirelessUtil.isHost;
    packet->sceneId = sceneId;
    if (isHost != 0) {
        this->buildSendSyncData();
    }
    return TRUE;
}
#pragma pop

BOOL CMainPlayScreenEvent3D::canSendWirelessData(void)
{
    return TRUE;
}

#pragma push
#pragma opt_rebuildconditionals off
BOOL CMainPlayScreenEvent3D::isWirelessSyncActive(void)
{
    if (g3DGameChar->isLoading() == TRUE) {
        return FALSE;
    }
    if (g3DGameMapObject->isFileLoadPending(-1) == TRUE) {
        return FALSE;
    }
    return TRUE;
}
#pragma pop

void CMainPlayScreenEvent3D::init(void)
{
    this->savedVisiblePlane = GX_GetVisiblePlane();
    GX_SetVisiblePlane(GX_PLANEMASK_BG0);

    g3DDevice->setClearColor((u16)(gFieldEnvData.clearColor & ~0x8000), 0x1F, 0);
    g3DSpriteCtrl->acquire();
    g3DPlaneCtrl->acquire();

    CCameraCtrl *cam = gCameraCtrl;
    VecFx32 target;
    target.x = 0;
    target.y = 0;
    target.z = 0;
    cam->setTarget(target, 4, 0, FX32_ONE);
    VecFx32 rot;
    rot.x = FX32_CONST(15.5);
    rot.y = FX32_CONST(7.0);
    rot.z = 0;
    cam->setRotation(rot, 2, 0, FX32_ONE);
    cam->setDistance(FX32_CONST(60.0), 2, 0, FX32_ONE);

    g3DGameChar->openFiles();
    g3DGameMapObject->openFile(0, true);
    g3DGameMapObject->openFile(2, true);
    g3DGameMapObject->openFile(3, true);
    g3DGameMapObject->openFile(5, true);
}

void CMainPlayScreenEvent3D::update(BOOL param1)
{
    (void)param1;
    if (g3DGameChar->isLoading() == TRUE) {
        return;
    }
    if (g3DGameMapObject->isFileLoadPending(-1) == TRUE) {
        return;
    }

    gPlayLoader.setEnabled(TRUE);
    if (!gPlayLoader.getQueuedCount()) {
        g3DDevice->setClearColor(0, 0x1F, 0);
    }

    g3DGameMap->update(gDeltaTime);
    g3DGameEffect->update(gDeltaTime);
    g3DGameChar->update(gDeltaTime);
    g3DGameMapObject->update(gDeltaTime);
    g3DMagicCamera->update(gDeltaTime);
    g3DMagicCamera->apply();

    if (gUtilGame->isEventPlaying()) {
        return;
    }
    if (gPlayLoader.getEventId() == 0x1011) {
        gUtilGame->setEventCameraMode(TRUE);
        gUtilGame->setEventUiMode(TRUE);
    } else {
        gUtilGame->setEventCameraMode(FALSE);
        gUtilGame->setEventUiMode(TRUE);
    }
}

#pragma push
#pragma opt_propagation off
void CMainPlayScreenEvent3D::close(void)
{
    g3DDevice->setClearColor(0, 0, 0);
    GX_SetVisiblePlane(this->savedVisiblePlane);
    g3DSpriteCtrl->release();
    g3DPlaneCtrl->release();
    g3DGameChar->closeFiles();
    g3DGameMapObject->closeFile(0);
    g3DGameMapObject->closeFile(2);
    g3DGameMapObject->closeFile(3);
    g3DGameMapObject->closeFile(5);
}
#pragma pop
