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
#include "CAllocator.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "CWirelessUtil.hpp"
#include "GameData.hpp"
#include "HissatsuDebug.hpp"
#include "ZealBeyond.hpp"
#include "graphics.hpp"
// clang-format on

void CMainPlayScreenEvent3D::startWirelessSync(void)
{
    gWirelessUtil.setSyncMode(0x0c);
}

#ifdef NONMATCHING
void CMainPlayScreenEvent3D::applyReceivedSyncData(void)
{
    SWirelessMatchPacket *pkt = GetWirelessRecvPacket(0, 0);
    gGameData.matchFlags = pkt->payload.matchFlags;
    gGameData.matchTime = pkt->payload.matchTime;
    gGameData.matchPhase = pkt->payload.getMatchPhase();
    pkt->payload.applySyncUnits();

    if (pkt->payload.getSyncType() != 13) {
        return;
    }
    if (pkt->payload.eventCount < 0) {
        return;
    }
    if (pkt->payload.eventFlags == 0) {
        return;
    }

    MatchEventSyncRecord *rec = gUtilGame->getActiveEventRecord();
    if (rec == NULL) {
        return;
    }
    if (rec->eventType != pkt->payload.eventType) {
        return;
    }
    if (gUtilGame->getEventRecordCount(rec->eventType) == pkt->payload.eventCount &&
        rec->eventParam == pkt->payload.eventParam) {
        if (rec->eventFlags != pkt->payload.eventFlags) {
            rec->eventFlags = pkt->payload.eventFlags;
            gUtilGame->markEventSynced(TRUE);
        }
    }
}
#else // NONMATCHING
// clang-format off
extern "C" void _Z21GetWirelessRecvPacketii(void);
extern "C" void _ZN21SWirelessMatchPayload13getMatchPhaseEv(void);
extern "C" void _ZN21SWirelessMatchPayload14applySyncUnitsEv(void);
extern "C" void _ZN21SWirelessMatchPayload11getSyncTypeEv(void);
extern "C" void _ZN9CUtilGame20getActiveEventRecordEv(void);
extern "C" void _ZN9CUtilGame19getEventRecordCountEh(void);
extern "C" void _ZN9CUtilGame15markEventSyncedEi(void);

asm void CMainPlayScreenEvent3D::applyReceivedSyncData(void)
{
    stmfd sp!, {r4, r5, r6, lr}
    mov r0, #0
    mov r1, r0
    bl _Z21GetWirelessRecvPacketii
    mov r5, r0
    ldr r1, [r5, #4]
    ldr r4, =gGameData
    add r0, r5, #4
    str r1, [r4]
    ldr r1, [r5, #8]
    str r1, [r4, #4]
    bl _ZN21SWirelessMatchPayload13getMatchPhaseEv
    strb r0, [r4, #0x8f]
    add r0, r5, #4
    bl _ZN21SWirelessMatchPayload14applySyncUnitsEv
    add r0, r5, #4
    bl _ZN21SWirelessMatchPayload11getSyncTypeEv
    cmp r0, #0xd
    ldmnefd sp!, {r4, r5, r6, pc}
    ldrsh r0, [r5, #0x30]
    cmp r0, #0
    ldmltfd sp!, {r4, r5, r6, pc}
    ldr r0, [r5, #0x28]
    cmp r0, #0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldr r6, =gUtilGame
    ldr r0, [r6]
    bl _ZN9CUtilGame20getActiveEventRecordEv
    movs r4, r0
    ldmeqfd sp!, {r4, r5, r6, pc}
    ldrb r1, [r4, #6]
    ldrb r0, [r5, #0x2e]
    cmp r1, r0
    ldmnefd sp!, {r4, r5, r6, pc}
    ldr r0, [r6]
    bl _ZN9CUtilGame19getEventRecordCountEh
    ldrsh r1, [r5, #0x30]
    cmp r0, r1
    ldreqsh r1, [r4, #4]
    ldreqsh r0, [r5, #0x2c]
    cmpeq r1, r0
    ldmnefd sp!, {r4, r5, r6, pc}
    ldr r1, [r4]
    ldr r0, [r5, #0x28]
    cmp r1, r0
    ldmeqfd sp!, {r4, r5, r6, pc}
    str r0, [r4]
    ldr r0, [r6]
    mov r1, #1
    bl _ZN9CUtilGame15markEventSyncedEi
    ldmfd sp!, {r4, r5, r6, pc}
}
// clang-format on
#endif // NONMATCHING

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

#ifdef NONMATCHING
BOOL CMainPlayScreenEvent3D::writeWirelessData(void)
{
    u8 isHost = gWirelessUtil.isHost;
    gWirelessSendPacket.sceneId = SCENE_PLAY_EVENT_3D;
    if (isHost != 0) {
        this->buildSendSyncData();
    }
    return TRUE;
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN22CMainPlayScreenEvent3D17buildSendSyncDataEv(void);

asm BOOL CMainPlayScreenEvent3D::writeWirelessData(void)
{
    stmfd sp!, {r3, lr}
    ldr r1, =gWirelessUtil
    ldr r2, =gWirelessSendPacket
    ldrb r1, [r1, #0x64]
    mov r3, #0x36
    strb r3, [r2, #2]
    cmp r1, #0
    beq _done
    bl _ZN22CMainPlayScreenEvent3D17buildSendSyncDataEv
_done:
    mov r0, #1
    ldmfd sp!, {r3, pc}
}
// clang-format on
#endif // NONMATCHING

BOOL CMainPlayScreenEvent3D::canSendWirelessData(void)
{
    return TRUE;
}

#ifdef NONMATCHING
BOOL CMainPlayScreenEvent3D::isWirelessSyncActive(void)
{
    if (g3DGameChar->isLoading() == TRUE) {
        return FALSE;
    }
    if (g3DGameMapObject->detachFile(-1) == TRUE) {
        return FALSE;
    } else {
        return TRUE;
    }
}
#else // NONMATCHING
// clang-format off
extern "C" void _ZN11C3DGameChar9isLoadingEv(void);
extern "C" void _ZN11C3DGameBase10detachFileEi(void);

asm BOOL CMainPlayScreenEvent3D::isWirelessSyncActive(void)
{
    stmfd sp!, {r3, lr}
    ldr r0, =g3DGameChar
    ldr r0, [r0]
    bl _ZN11C3DGameChar9isLoadingEv
    cmp r0, #1
    moveq r0, #0
    ldmeqfd sp!, {r3, pc}
    ldr r0, =g3DGameMapObject
    mvn r1, #0
    ldr r0, [r0]
    bl _ZN11C3DGameBase10detachFileEi
    cmp r0, #1
    moveq r0, #0
    movne r0, #1
    ldmfd sp!, {r3, pc}
}
// clang-format on
#endif // NONMATCHING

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

    this->rosterIndexed = FALSE;
    this->clockFifths = 0;
    g3DGameChar->openFiles();
    g3DGameMapObject->openFile(0, true);
    g3DGameMapObject->openFile(2, true);
    g3DGameMapObject->openFile(3, true);
    g3DGameMapObject->openFile(5, true);
}

static void indexRosterModels(SFileData &file)
{
    using namespace Archive;
    PackHeader *header = static_cast<PackHeader *>(file.data);
    if (!file.available || !header || !PackHeaderCheck(header) || header->type != PACK_TYPE_COS) return;

    int slots = gActiveUnitMan->getUnitCount();
    size_t size = sizeof(PackHeader) + slots * sizeof(PackEntry_COS);
    if (!slots || size >= file.size) return;
    int previousArena = gAllocator.setNextArena(0);
    PackHeader *roster = static_cast<PackHeader *>(gAllocator.allocate(size));
    gAllocator.setNextArena(previousArena);
    if (!roster) return;

    *roster = *header;
    roster->fileSize = size;
    roster->entryCount = 0;
    PackEntry_COS *entries = reinterpret_cast<PackEntry_COS *>(roster + 1);
    for (int slot = 0; slot < slots; ++slot) {
        Unit *unit = gActiveUnitMan->getUnit(slot);
        if (!unit) continue;
        u32 code = unit->base.faceNo * 100;
        int pos = 0;
        while (pos < roster->entryCount && entries[pos].code < code) ++pos;
        if (pos < roster->entryCount && entries[pos].code == code) continue;
        s32 offset;
        size_t length;
        if (!PackHeaderGetOffsetAndSize(header, code, &offset, &length)) continue;
        for (int i = roster->entryCount; i > pos; --i) entries[i] = entries[i - 1];
        entries[pos].code = code;
        entries[pos].offset = offset;
        entries[pos].size = length;
        ++roster->entryCount;
    }
    gAllocator.deallocate(header);
    file.data = roster;
    file.size = size;
}

BOOL CPlayLoader::isHissatsuPlaying() const
{
    for (int i = 0; i < sizeof(scripts.threads) / sizeof(scripts.threads[0]); ++i) {
        const CSceneScriptThread *thread = scripts.threads[i];
        if (!thread || !thread->running || !thread->fileContext || thread->fileContext->type != SCRIPT_TYPE_ACTION) continue;
        int code = thread->cutsceneAssetCode;
        if (code == 100001 || code == 100002) continue;
        if ((code >= 100000 && code < 110000) || (code >= 120010 && code < 120030)) return TRUE;
    }
    return FALSE;
}

void CMainPlayScreenEvent3D::update(BOOL param1)
{
    (void)param1;
    if (g3DGameChar->isLoading() == TRUE) {
        return;
    }
    if (g3DGameMapObject->detachFile(-1) == TRUE) {
        return;
    }

#ifdef ENABLE_HISSATSU_DEBUG
    if (HissatsuDebug::isActive()) {
        HissatsuDebug::onEvent3DUpdate(this->screenManager);
        this->rosterIndexed = TRUE;
    }
#endif

    if (!this->rosterIndexed && gActiveUnitMan) {
        // The first four archives hold hair and face models at both detail levels.
        for (int i = 0; i < 4; ++i) indexRosterModels(g3DGameChar->modelData[i]);
        this->rosterIndexed = TRUE;
    }

    gPlayLoader.stepLoad(1);
    if (!gPlayLoader.isFadeActive()) {
        g3DDevice->setClearColor(0, 0x1F, 0);
    }

    g3DGameMap->update(gDeltaTime);
    g3DGameEffect->update(gDeltaTime);
    g3DGameChar->update(gDeltaTime);
    ZealBeyond::updateAppearance();
    g3DGameMapObject->update(gDeltaTime);
    g3DMagicCamera->update(gDeltaTime);
    g3DMagicCamera->apply();

    if (gUtilGame->isEventPlaying()) {
        return;
    }
    u32 previousTime = gGameData.matchTime;
    gUtilGame->setEventCameraMode(gPlayLoader.getEventId() == 0x1011);
    if (gGameData.matchTime > previousTime && gPlayLoader.isHissatsuPlaying()) {
        u32 fifths = this->clockFifths + (gGameData.matchTime - previousTime);
        gGameData.matchFlags -= fifths / 5;
        gGameData.matchTime -= fifths / 5;
        this->clockFifths = fifths % 5;
    }
    gUtilGame->setEventUiMode(TRUE);
}

#ifdef NONMATCHING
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
#else // NONMATCHING
// clang-format off
extern "C" void _ZN9C3DDevice13setClearColorEthi(void);
extern "C" void _ZN13C3DSpriteCtrl7releaseEv(void);
extern "C" void _ZN12C3DPlaneCtrl7releaseEv(void);
extern "C" void _ZN11C3DGameChar10closeFilesEv(void);
extern "C" void _ZN11C3DGameBase9closeFileEi(void);

asm void CMainPlayScreenEvent3D::close(void)
{
    stmfd sp!, {r3, r4, r5, lr}
    ldr r1, =g3DDevice
    mov r4, #0
    mov r5, r0
    ldr r0, [r1]
    mov r1, r4
    mov r2, r4
    mov r3, r4
    bl _ZN9C3DDevice13setClearColorEthi
    mov r1, #0x4000000
    ldr r0, [r1]
    ldr r2, [r5, #0xc]
    bic r0, r0, #0x1f00
    orr r2, r0, r2, lsl #8
    ldr r0, =g3DSpriteCtrl
    str r2, [r1]
    ldr r0, [r0]
    bl _ZN13C3DSpriteCtrl7releaseEv
    ldr r0, =g3DPlaneCtrl
    ldr r0, [r0]
    bl _ZN12C3DPlaneCtrl7releaseEv
    ldr r0, =g3DGameChar
    ldr r0, [r0]
    bl _ZN11C3DGameChar10closeFilesEv
    ldr r5, =g3DGameMapObject
    mov r1, r4
    ldr r0, [r5]
    bl _ZN11C3DGameBase9closeFileEi
    ldr r0, [r5]
    mov r1, #2
    bl _ZN11C3DGameBase9closeFileEi
    ldr r0, [r5]
    mov r1, #3
    bl _ZN11C3DGameBase9closeFileEi
    ldr r0, [r5]
    mov r1, #5
    bl _ZN11C3DGameBase9closeFileEi
    ldmfd sp!, {r3, r4, r5, pc}
}
// clang-format on
#endif // NONMATCHING
