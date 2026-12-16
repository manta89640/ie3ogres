#pragma once

// clang-format off
#include <nitro.h>

#include "CommonScreen.hpp"
#include "archive.hpp"
// clang-format on

// The sub screen object of overlay 102. Its vtable (ov102_021250C0) lives in asm/ov102_data.s.
struct UnkStruct_ov102_Screen : public CommonSubScreen {
    /* 0x04 */ u32 unk4;
    /* 0x08 */ int state;
    /* 0x0C */ u8 unkC;
    /* 0x10 */ SFileData file;
};

#ifdef __cplusplus
extern "C" {
#endif

void FUN_ov102_02124d00(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02124d4c(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02124d50(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02124d60(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02124e14(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02124f28(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02124f58(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02124f9c(UnkStruct_ov102_Screen *screen);
void FUN_ov102_02125008(UnkStruct_ov102_Screen *screen);
void *FUN_ov102_02125028(void *ptr);
void FUN_ov102_0212503c(void);

#ifdef __cplusplus
} /* extern "C" */
#endif
