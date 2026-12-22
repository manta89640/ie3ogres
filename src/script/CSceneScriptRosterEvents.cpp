// clang-format off
#include "CSceneScriptThread.hpp"
#include "C2DAdventureLogic.hpp"
#include "C2DGChar.hpp"
#include "C3DFieldSprite.hpp"
#include "C3DGameChar.hpp"
#include "CAllocator.hpp"
#include "CDungeonManager.hpp"
#include "CFileIO.hpp"
#include "CLogicThink.hpp"
#include "CRpgWorld.hpp"
#include "CSceneDirection.hpp"
#include "CSceneScriptData.hpp"
#include "CTeamTacticsTable.hpp"
#include "CUnitMan.hpp"
#include "CUtilGame.hpp"
#include "GameData.hpp"
#include "audioplayer.hpp"
#include "playscreen/CMainPlayScreenBase.hpp"
#include "random.hpp"
// clang-format on

extern const char sScoutDataPath[];
extern const char sHeadhuntDataPath[];
extern const char sJinmyakuLevelPath[];
extern const char sRestPointPath[];

BOOL CSceneScriptThread::scriptSetMatchField(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    gGameData.fieldId = (u8)argv[0].i;
    gLogicThink.loadFieldInfo(gGameData.fieldId);
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptAddGuestUnit(SScriptEvent *event, s32 *result)
{
    int slot = 0;
    int teamIdx = 1;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    u16 unitNo;
    s32 uniformNo;
    u16 wearNo;
    u16 itemId;
    unitNo = argv[0].i | 0x8000;
    wearNo = argv[2].i;
    itemId = argv[3].i;
    uniformNo = argv[1].i;
    int freeSlot = -1;
    for (; slot < 8; slot++) {
        if (GetUnit(slot) == NULL) {
            freeSlot = slot;
            break;
        }
    }
    int pos;
    for (pos = 1; pos <= 16; pos++) {
        u16 memberNo = gLogicThink.getTeamRosterUnitNo(teamIdx, pos);
        if (memberNo == 0 || !gActiveUnitMan->hasUnit(memberNo, 0)) {
            break;
        }
    }
    if (freeSlot != -1 && pos <= 16) {
        Unit *unit = gLogicThink.spawnUnit(unitNo & 0xFFF, freeSlot, 1, 50, 0);
        if (unit != NULL) {
            UnitSaveSetWearNo(unit->getSaveData(), wearNo);
            unit->setUniformNo((u8)uniformNo, TRUE);
        }
        gLogicThink.equipUnitItemByNo(unitNo, itemId, 0, FALSE);
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptRemoveGuestUnit(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    u16 unitNo = argv[0].i | 0x8000;
    gLogicThink.removeUnitFromTeamList(1, unitNo);
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    if (unit != NULL) {
        gActiveUnitMan->removeCompanion(unit->companionIdx);
    }
    event->state++;
    event->complete = 1;
    if (result != NULL) {
        *result = TRUE;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetUnitTrainingCount(SScriptEvent *event, s32 *result)
{
    int count = 0;
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    Unit *unit = FindActiveUnitByNo(argv[0].i, FALSE);
    if (unit != NULL) {
        count = unit->getSaveData()->training_count;
    }
    if (result != NULL) {
        *result = count;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetScoutDataValue(SScriptEvent *event, s32 *result)
{
    BOOL loaded = FALSE;
    SScoutCandidate candidates[5];
    char path[0x40];
    UScriptVariable argv[32];
    u8 data[4];
    void *dest;
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    SScoutSearchEntry *entry = gLogicThink.scoutSearchData;
    if (entry == NULL) {
        gLogicThink.loadScoutSearchData();
        entry = gLogicThink.scoutSearchData;
        loaded = TRUE;
    }
    int entryCount = gUtilLogic->getScoutSearchCount();
    for (int i = 0; i < entryCount; i++) {
        if (entry->unitNo == argv[0].i) {
            break;
        }
        entry++;
    }
    u8 scoutType = entry->scoutType;
    int candidateCount;
    if (scoutType == 1) {
        candidateCount = gUtilLogic->getScoutCandidates(candidates);
    } else {
        candidateCount = gUtilLogic->getHeadhuntCandidates(candidates);
    }
    if (loaded) {
        gLogicThink.freeScoutSearchData();
    }
    int dataIdx = -1;
    for (int i = 0; i < candidateCount; i++) {
        if (argv[0].i == candidates[i].unitNo) {
            dataIdx = candidates[i].dataIdx;
            break;
        }
    }
    if (dataIdx == -1) {
        return FALSE;
    }
    if (scoutType == 1) {
        STD_CopyString(path, sScoutDataPath);
    } else {
        STD_CopyString(path, sHeadhuntDataPath);
    }
    dest = data;
    if (gAllocator.fileIO) {
        gAllocator.fileIO->readDirect(path, &dest, &gAllocator, (dataIdx - 1) * 4 + 2, 4, FALSE, 1);
    }
    int value = data[0];
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetJinmyakuLevel(SScriptEvent *event, s32 *result)
{
    // The event script must supply an ID present in JinmyakuLV.dat.
    int level;
    int i;
    UScriptVariable argv[32];
    u16 table[512];
    u16 *cursor;
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    cursor = table;
    const char *path = sJinmyakuLevelPath;
    if (gAllocator.fileIO) {
        gAllocator.fileIO->readDirect(path, (void **)&cursor, &gAllocator, 0, 0, FALSE, 1);
    }
    int count = this->readU16(&cursor);
    for (i = 0; i < count; i++) {
        int key = this->readU16(&cursor);
        int value = this->readU16(&cursor);
        if (key == argv[0].i) {
            level = value;
            break;
        }
    }
    if (result != NULL) {
        *result = level;
    }
    return TRUE;
}

BOOL CSceneScriptThread::scriptGetRestPointValue(SScriptEvent *event, s32 *result)
{
    int teamLevel;
    int i;
    int count;
    int value;
    UScriptVariable argv[32];
    u16 table[512];
    u16 *cursor;
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->state++;
    event->complete = 1;
    cursor = table;
    const char *path = sRestPointPath;
    if (gAllocator.fileIO) {
        gAllocator.fileIO->readDirect(path, (void **)&cursor, &gAllocator, 0, 0, FALSE, 1);
    }
    count = this->readU16(&cursor);
    teamLevel = gLogicThink.getTeamAverageLevel(0);
    value = 50;
    for (i = 0; i < count; i++) {
        u16 key = this->readU16(&cursor);
        value = this->readU16(&cursor);
        if (teamLevel == key) {
            break;
        }
    }
    if (result != NULL) {
        *result = value;
    }
    return TRUE;
}

u16 CSceneScriptThread::readU16(u16 **cursor)
{
    u16 *p = *cursor;
    u16 value = *p++;
    *cursor = p;
    return value;
}
