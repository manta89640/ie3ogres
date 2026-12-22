#include <nitro.h>

#include "CScreenManager.hpp"

typedef struct {
    u32 unk0;
    u32 entryMode;
    int entryLen;
    char entry[17];
    u8 unk1D;
    u8 acceptPreset;
    u8 clearOnCancel;
    u8 unk20;
    u8 unk21;
    u8 unk22;
    u8 unk23;
    u32 menuOptions;
    u8 menuTeamIdx;
    u8 menuLocked;
    u8 menuStartPage;
    u8 menuStartCursor;
    u16 unk2C;
    u8 menuAllowEdit;
    u8 menuAllowSwap;
    u8 mini;
    u8 wireless;
    u8 menuLoadExtras;
    u8 menuLinkMode;
    u8 unk34;
    u8 unk35;
    u8 unk36;
    u8 unk37;
    u8 unk38;
    u8 scriptScreenActive;
    u8 unk3A;
    u8 unk3B;
    u16 unk3C;
    u16 unk3E;
    char subBgArchive[32];
    char subBgFile[32];
    u8 unk80;
    u8 unk81;
    u8 unk82;
    u8 unk83;
    SceneType unk84;
    u8 unk88;
    u8 unk89;
    u8 unk8A;
    u8 unk8B;
} SceneParams;

extern SceneParams gSceneParams;
