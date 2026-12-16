#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

class UnkStruct_ov116_02124EA0 {
public:
    fx32 unk0;
    fx32 unk1;
    fx32 unk2;
    fx32 unk3;
    fx32 unk4;
    fx32 unk5;
    fx32 unk6;
    fx32 unk7;

    UnkStruct_ov116_02124EA0(fx32 param0, fx32 param1, fx32 param2, fx32 param3, fx32 param4, fx32 param5)
    {
        this->unk5 = FX_Sqrt(param5);
        this->unk4 = FX_Sqrt(param4);
        this->unk3 = param3;
        this->unk2 = param2;
        this->unk1 = param1;
        this->unk0 = param0;
    }
};

// One of the two players' slots (size 0x1C).
struct UnkStruct_ov116_Slot {
    /* 0x00 */ s16 unitIdx;
    /* 0x02 */ u8 pad2[0x19];
    /* 0x1B */ u8 unk1B;
};

// The sub screen object of overlays 116 and 117. Their vtables (ov116_02124EC0,
// ov117_02124F20) live in asm/ov116_data.s and asm/ov117_data.s.
struct UnkStruct_ov116_Screen {
    /* 0x00 */ void *vtable;
    /* 0x04 */ u8 pad4[0x15];
    /* 0x19 */ u8 unk19;
    /* 0x1A */ u8 unk1A;
    /* 0x1B */ u8 pad1B;
    /* 0x1C */ UnkStruct_ov116_Slot slots[2][3];
};

// Returned by FUN_ov126_021375d4.
struct UnkStruct_ov126_021375d4 {
    /* 0x00 */ u8 pad0[0xC];
    /* 0x0C */ s8 unkC;
    /* 0x0D */ s8 unkD;
};

#ifdef __cplusplus
extern "C" {
#endif

void FUN_ov116_02124d00(UnkStruct_ov116_Screen *screen);
void *FUN_ov116_02124e24(void *);
void FUN_ov116_02124e38(void);

#ifdef __cplusplus
} /* extern "C" */
#endif
