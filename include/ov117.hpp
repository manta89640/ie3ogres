#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

// One of the two players' slots (size 0x1C).
struct UnkStruct_ov117_Slot {
    /* 0x00 */ s16 unitIdx;
    /* 0x02 */ u8 pad2[0x19];
    /* 0x1B */ u8 unk1B;
};

// The sub screen object of overlay 117. Its vtable (ov117_02124F20) lives in asm/ov117_data.s.
struct UnkStruct_ov117_Screen {
    /* 0x00 */ void *vtable;
    /* 0x04 */ u8 pad4[0x15];
    /* 0x19 */ u8 unk19;
    /* 0x1A */ u8 unk1A;
    /* 0x1B */ u8 pad1B;
    /* 0x1C */ UnkStruct_ov117_Slot slots[2][3];
};

// Returned by FUN_ov126_0213777c / FUN_ov126_021377f8.
struct UnkStruct_ov126_0213777c {
    /* 0x00 */ u8 pad0[0x20];
    /* 0x20 */ s8 unk20;
    /* 0x21 */ u8 pad21[3];
    /* 0x24 */ s8 unk24;
    /* 0x25 */ u8 pad25[3];
    /* 0x28 */ s8 unk28;
    /* 0x29 */ u8 pad29[5];
    /* 0x2E */ u8 unk2E;
    /* 0x2F */ u8 unk2F;
};

#ifdef __cplusplus
extern "C" {
#endif

void FUN_ov117_02124d00(UnkStruct_ov117_Screen *screen);
void *FUN_ov117_02124e88(void *ptr);
void FUN_ov117_02124e9c(void);

#ifdef __cplusplus
} /* extern "C" */
#endif
