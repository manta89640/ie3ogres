#pragma once

// clang-format off
#include <nitro.h>

#include "ov116.hpp"
// clang-format on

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

void FUN_ov117_02124d00(UnkStruct_ov116_Screen *screen);
void *FUN_ov117_02124e88(void *ptr);
void FUN_ov117_02124e9c(void);

#ifdef __cplusplus
} /* extern "C" */
#endif
