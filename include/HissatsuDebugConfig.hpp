#pragma once

#include <nitro.h>

// Comment out this single line for release builds (disables key combo and all debug hooks).
#define ENABLE_HISSATSU_DEBUG 1

// Key combo held on Title Screen / Main Menu to open the Hissatsu Debug Menu.
#define HISSATSU_DEBUG_COMBO (PAD_BUTTON_L | PAD_BUTTON_R | PAD_BUTTON_SELECT)

// Default test parameters (edit directly or poke gHissatsuDebugConfig in RAM).
#define HISSATSU_DEBUG_DEFAULT_CMD_ID    259 // Command ID (0..511), e.g. 259 = Grand Fire
#define HISSATSU_DEBUG_DEFAULT_ACT_CODE  0   // 0 = derive from cmdId + variant; non-zero = raw act code
#define HISSATSU_DEBUG_DEFAULT_VARIANT   0   // 0=Base, 1=Alt(actCodeAlt), 2..10=Base+1..+9
#define HISSATSU_DEBUG_DEFAULT_OUTCOME   0   // 0=Goal/AtkWin/None, 1=Punch/DefWin/SB, 2=Catch/SC
#define HISSATSU_DEBUG_DEFAULT_GRADE     0   // 0=Base, 1..4=Evolved grades (e.g. Shin/V3/G5)
#define HISSATSU_DEBUG_DEFAULT_SIDE      1   // 1=Home, 2=Away
#define HISSATSU_DEBUG_DEFAULT_CASTER    10  // L1 unitNo (10 = Gouenji, body M)
#define HISSATSU_DEBUG_DEFAULT_PARTNER1  30  // L2 unitNo (30 = Kidou, body M)
#define HISSATSU_DEBUG_DEFAULT_PARTNER2  1   // L3 unitNo (1 = Endou, body M)
#define HISSATSU_DEBUG_DEFAULT_DEFENDER  1   // DF/GK unitNo (1 = Endou, body M)
#define HISSATSU_DEBUG_DEFAULT_HOME_WEAR 481 // Home uniform wearNo (481 = Inazuma Japan)
#define HISSATSU_DEBUG_DEFAULT_AWAY_WEAR 5   // Away uniform wearNo (5 = Teikoku)
#define HISSATSU_DEBUG_DEFAULT_STADIUM   3   // Stadium fieldId (3..152)
#define HISSATSU_DEBUG_DEFAULT_AUTO_PLAY 0   // Set 1 to launch immediately on entering menu

// Magic "HDBG" for automated tools/agents locating gHissatsuDebugConfig in RAM.
#define HISSATSU_DEBUG_MAGIC 0x47424448

struct SHissatsuDebugConfig {
    u32 magic;       // HISSATSU_DEBUG_MAGIC ("HDBG")
    u32 version;     // 1
    s32 cmdId;       // 0..511
    s32 rawActCode;  // 0 = use cmdId+variant, >0 = play this exact act code
    s32 variant;     // 0=base, 1=alt(actCodeAlt), 2..10=suffix +1..+9
    s32 outcome;     // 0=Goal/AtkWin/None, 1=Punch/DefWin/SB, 2=Catch/SC
    s32 grade;       // 0=Base, 1..4=Evolved useCount tiers
    s32 side;        // 1=Home, 2=Away
    u16 casterNo;    // L1 unitNo (1..4095)
    u16 partner1No;  // L2 unitNo (1..4095)
    u16 partner2No;  // L3 unitNo (1..4095)
    u16 defenderNo;  // DF/GK unitNo (1..4095)
    u16 homeWearNo;  // Home team wearNo
    u16 awayWearNo;  // Away team wearNo
    u16 stadiumId;   // Stadium fieldId (3..152)
    u16 autoPlay;    // 1 = auto-launch once on entering menu (cleared after launch)
    s32 lastActCode; // Read-only status: last act code launched
    s32 statusCode;  // 0=Menu, 1=Loading, 2=Playing, -1=ActNotFound
};
