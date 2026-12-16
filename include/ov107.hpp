#pragma once

// clang-format off
#include <nitro.h>

#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

// The sub screen object of overlay 107. Its vtable (ov107_02125140) lives in asm/ov107_data.s.
struct UnkStruct_ov107_Screen : public CommonSubScreen {
    /* 0x04 */ u32 unk4;
    /* 0x08 */ int state;
    /* 0x0C */ u8 unkC;
    /* 0x10 */ SFileData files[2];
};

#ifdef __cplusplus
extern "C" {
#endif

void FUN_ov107_02124d00(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02124d9c(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02124dcc(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02124df4(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02124ea8(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02124fbc(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02124fd0(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02125014(UnkStruct_ov107_Screen *screen);
void FUN_ov107_02125080(UnkStruct_ov107_Screen *screen);
void *FUN_ov107_021250a0(void *ptr);
void FUN_ov107_021250b4(void);

#ifdef __cplusplus
} /* extern "C" */
#endif
