#pragma once

// clang-format off
#include <nitro.h>
#include "CommonScreen.hpp"
#include "CScreenManager.hpp"
#include "CSceneScriptManager.hpp"
#include "archive.hpp"
// clang-format on

struct SPlayHudPos {
    u16 x;
    u16 y;
};

struct SPlaySfpEntry {
    const char *name;
    int index;
};

void LoadPlayPic2d(const char *name, SFileData *fileData);
void LoadPlayTeamPic2d(const char *name, SFileData *fileData);
void LoadPlayTeamPic2dEx(const char *name, SFileData *fileData, s32 offset, size_t size, bool compressed);
void LoadPlayFace2d(const char *name, SFileData *fileData);
void LoadPlayFace2dEx(const char *name, SFileData *fileData, s32 offset, size_t size, bool compressed);
void UnpackPlaySfp(void *archiveData, SFileData *files, const SPlaySfpEntry *entries);
int SetupPlayMainBg(void *pacData, int tileOffset, int paletteSlot, int bg, u32 *charOffset);
int SetupPlaySubBg(void *pacData, int tileOffset, int paletteSlot, int bg, u32 *charOffset);
int SetupPlaySubBg(void *pacData, int tileOffset, int paletteSlot);
void DrawWirelessSignalIcon(int x, int y, void *screen, u16 *dst);
void DrawPlayWirelessSignal(int x, int y, EngineSelect engine, int bg, void *pacData, int id, int paletteSlot);
BOOL IsPlayCustomTeam(int teamIdx);
int GetPlayTeamEmblemId(int teamIdx);
BOOL IsPlayMatchActive(void);
BOOL IsPlayMiniBattleReady(void);
BOOL IsPlayMatchLost(void);
BOOL IsPlayPeriodValid(void);
BOOL IsPlayPeriodPk(void);
void RenderPlayCustomTeamName(struct SCanvas *canvas, int teamIdx);
void RenderPlayGoalHistory(struct SCanvas *canvas, int teamIdx, const int *indices, int count);

class CPlayLoader
{
public:
    void reset(void);
    void stepLoad(int mode);
    BOOL isFadeActive(void);
    BOOL isLoading(void);
    int getEventId(void);
    s32 *getGlobalVariablePtr(int idx);
    BOOL startLoad(int mode, int arg2, int arg3, CScreenManager *screenManager);
    int queueScriptFunctions(int slot, int functionNo);
    BOOL startQueuedScripts(CScreenManager *manager);
    void setNextScenes(SceneType mainScene, SceneType subScene);
    BOOL isHissatsuPlaying() const;

    u8 loadState[0x90];
    CSceneScriptManager scripts;
};

class CMainPlayScreenBase : public CommonMainScreen
{
public:
    virtual ~CMainPlayScreenBase() {}
    virtual void clearPlayBgVram(void);
    virtual void updatePlayHudCycle(void);
    virtual void setPlayBgId(u8 bgId);
    virtual void setPlayModeId(u8 modeId);

    void resetScoreboardState(void);
    void resetTimerState(void);

protected:
    CScreenManager *screenManager;
};

extern CPlayLoader gPlayLoader;
extern u32 gPlayMatchSeed;
extern u8 gPlayHudVisible;
extern u8 gPlayHudAlertFlag;
extern u32 gPlayCameraMode;
extern s8 gPlayActiveCutinId;
extern u8 gPlayHudEnabled;
extern s32 gPlaySelectedUnitIdx;
extern u8 gPlayTeamBannerFlags[2];
extern u32 gPlayHudAlpha;
extern u32 gPlayMarkerTimer;
extern u32 gPlayActionTimer;
extern u32 gPlayEffectTimer;
extern u8 gPlayStatusFlags[4];
extern u32 gPlayEventState;
extern SPlayHudPos gPlayHudPos2;
extern SPlayHudPos gPlayHudPos1;
extern SPlayHudPos gPlayHudPos0;
extern u16 gPlayCounterValues[3];
extern s32 gPlayGoalTimers[4];
extern u32 gPlayFrameCount;
extern u32 gPlayEventCount;
extern u8 gPlaySubMenuActive;
extern u8 gPlayMiniHudInitialized;
extern u8 gPlayFeverActive[2];
