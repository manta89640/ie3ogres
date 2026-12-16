// clang-format off
#include "ov117.hpp"

#include <nitro.h>

#include "CLogicThink.hpp"
#include "CUtilGame.hpp"
#include "ov116.hpp"  // for UnkStruct_ov116_02124EA0: every screen overlay carries the same table
// clang-format on

const UnkStruct_ov116_02124EA0 ov117_02124F00 = UnkStruct_ov116_02124EA0(0x840800, 0x4e2000, 0x0000EA3C, 0x800, 0x00009CCD, 0x2000);

#ifdef __cplusplus
extern "C" {
#endif

// These are member functions of classes whose asm still uses the unmangled names,
// so they are declared as free functions taking the object first.
extern void *FUN_0204f02c(CLogicThink *logicThink, void *unit, int param2, int param3);
extern void *FUN_ov16_020efa80(int unitIdx);
extern BOOL FUN_ov16_020f07f4(int idx);
extern UnkStruct_ov126_0213777c *FUN_ov126_0213777c(CUtilGame *utilGame);
extern UnkStruct_ov126_0213777c *FUN_ov126_021377f8(CUtilGame *utilGame, int param1);
extern int FUN_ov132_02141568(CUtilGame *utilGame, void *unitA, void *unitB);

void FUN_ov117_02124d00(UnkStruct_ov117_Screen *screen)
{
    screen->unk19 = 1;
    screen->unk1A = 1;
    MI_CpuFill8(screen->slots, 0, sizeof(screen->slots));
    for (int i = 0; i < 3; i++) {
        screen->slots[0][i].unitIdx = -1;
        screen->slots[1][i].unitIdx = -1;
    }

    UnkStruct_ov126_0213777c *info;
    if (FUN_ov126_0213777c(gUtilGame)->unk20 == -1) {
        info = FUN_ov126_021377f8(gUtilGame, 1);
    } else {
        info = FUN_ov126_0213777c(gUtilGame);
    }

    if (info != NULL) {
        if (info->unk2E == 1) {
            if (FUN_ov16_020f07f4(info->unk24) == 0) {
                screen->slots[0][0].unitIdx = info->unk24;
                screen->slots[1][0].unitIdx = info->unk20;
            } else {
                screen->slots[0][0].unitIdx = info->unk20;
                screen->slots[1][0].unitIdx = info->unk24;
            }
        }
        if (info->unk2F == 1) {
            if (FUN_ov16_020f07f4(info->unk24) == 0) {
                screen->slots[0][0].unitIdx = info->unk20;
                screen->slots[1][0].unitIdx = info->unk28;
            } else {
                screen->slots[0][0].unitIdx = info->unk28;
                screen->slots[1][0].unitIdx = info->unk20;
            }
        }
    }

    void *unitA = (void *)-1;
    void *unitB = (void *)-1;
    void *unit;

    unit = FUN_ov16_020efa80(screen->slots[0][0].unitIdx);
    if (unit != NULL) {
        unitA = FUN_0204f02c(&gLogicThink, unit, 15, 0);
    }
    unit = FUN_ov16_020efa80(screen->slots[1][0].unitIdx);
    if (unit != NULL) {
        unitB = FUN_0204f02c(&gLogicThink, unit, 15, 0);
    }

    if (FUN_ov132_02141568(gUtilGame, unitA, unitB) == 1) {
        screen->slots[1][0].unk1B = 1;
    }
    if (FUN_ov132_02141568(gUtilGame, unitB, unitA) == 1) {
        screen->slots[0][0].unk1B = 1;
    }
}

extern void _ZdlPv(void *ptr);

void *FUN_ov117_02124e88(void *ptr)
{
    _ZdlPv(ptr);
    return ptr;
}

void FUN_ov117_02124e9c(void) {}

#ifdef __cplusplus
} /* extern "C" */
#endif
