#pragma once

// clang-format off
#include <nitro.h>

#include "CSceneDirection.hpp"
#include "CSceneScriptManager.hpp"
#include "CScreenManager.hpp"
#include "filesystem.hpp"
#include "gamemodes.hpp"
// clang-format on

#define EVENT_TRIGGER_FIRST_SLOT_ONLY 0x10000

typedef enum {
    EVENT_FUNCTION_FALLBACK = 0x1002,
    EVENT_FUNCTION_SHOOT_HOME = 0x100C,
    EVENT_FUNCTION_SHOOT_AWAY = 0x100D,
    EVENT_FUNCTION_WORLD_NOTIFY = 0x1014,
    EVENT_FUNCTION_TRIGGER_2 = 0x1021,
    EVENT_FUNCTION_TRIGGER_1 = 0x1022,
    EVENT_FUNCTION_FOLLOW_UP = 0x1023,
    EVENT_FUNCTION_RAW_SCRIPT = 0x1FFF,
} EventFunction;

typedef enum {
    EVENT_STATE_IDLE,
    EVENT_STATE_START,
    EVENT_STATE_RUN,
    EVENT_STATE_FINISH,
    EVENT_STATE_LOAD_FOLLOW_UPS,
    EVENT_STATE_END,
    EVENT_STATE_SKIP,
    EVENT_STATE_SKIP_RUN,
    EVENT_STATE_DIRECTION_ONLY,
} EventState;

typedef struct {
    SScriptInstruction *start;
    s8 noSkip;
    s8 slot;
    s16 functionNo;
} SEventQueueEntry;

typedef struct {
    SScriptInstruction inst;
    u32 body[0x20];
} SRawScriptInstruction;

class CAdventureScreenManager : public CScreenManager
{
public:
    int getFieldMode(void);
};

class CPlayLoader : public CScreenManager
{
public:
    CPlayLoader() {}
    __declspec(weak) virtual ~CPlayLoader() {}
    virtual void init(void);
    virtual BOOL update(EngineSelect engine);
    virtual BOOL updateLate(EngineSelect engine);
    virtual void close(void);
    virtual BOOL updateKeys(u16 pressed, u16 held);
    virtual BOOL updateTP(TPData *tp);
    virtual void updateScene(void);

    void setPendingMode(GameMode mode);
    void resetScripts(void);
    void reloadDirectionSprites(void);
    void releaseDirectionResources(void);
    void reset(void);
    void setScreenManager(CScreenManager *manager);
    void bindDirection(CSceneDirection *direction, CScreenManager *manager);
    CSceneDirection *getDirection(void);
    void saveRecord(u8 *record);
    void loadRecord(u8 *record);
    void setEnabled(BOOL enabled);
    int getQueuedCount(void);
    void clearQueue(void);
    BOOL isLoading(void);
    void setPaused(BOOL paused);
    int getEventId(void);
    s32 getGlobalVariable(int idx);
    s32 *getGlobalVariablePtr(int idx);
    void setGlobalVariable(int idx, s32 value);
    s32 getFileCode(int idx);
    void loadScript(int slot, s32 type, s32 code, int step);
    void loadEventScript(s32 code);
    void unloadScript(int slot, BOOL immediate);
    void resetScriptsSoft(void);
    BOOL startLoad(int trigger, int unused1, int unused2, CScreenManager *manager);
    int queueScriptFunction(int slot, int functionNo);
    BOOL startQueued(CScreenManager *manager);
    void setNextScenes(SceneType mainScene, SceneType subScene);
    void applyNextScenes(CScreenManager *manager);
    void setEventParam(int param);
    SScriptInstruction *beginRawScript(int count, u32 extraSize, void **extra);
    void finishRawScript(SScriptInstruction *last);
    SScriptInstruction *appendInstruction(SScriptInstruction *prev, u16 id, u8 wait, int argc, ...);
    BOOL trySkipPlayEvent(void);
    BOOL trySkipAdventureEvent(void);

    int queueFromAllSlots(int functionNo, int firstOnly)
    {
        int count = 0;
        for (int slot = 15; slot >= 0; slot--) {
            if ((count += this->queueScriptFunction(slot, functionNo)) != 0 && firstOnly) {
                break;
            }
        }
        return count;
    }

    CSceneScriptManager scriptManager;
    CSceneDirection direction;
    SEventQueueEntry queue[8];
    s8 head;
    s8 tail;
    CScreenManager *screenManager;
    SceneType nextMainScene;
    SceneType nextSubScene;
    int eventParam;
    GameMode pendingMode;
    u32 loadedSlotMask;
    BOOL touchHeld;
    BOOL touchTapped;
    BOOL enabled;
    BOOL active;
    BOOL skipRequested;
    BOOL skipToEnd;
    BOOL paused;
    BOOL fadeInAfter;
    int state;
    u32 reserved;
    u32 treasureBoxHeader;
    u32 reserved2;
    u8 record[0x80];
};

extern CPlayLoader gPlayLoader;
extern archandle_t gSceneArchives[10];
extern u8 gAdventureEventSkipRequest;
