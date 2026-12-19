#pragma once

#include <nitro.h>

#include "CNsbResourceMan.hpp"
#include "CSceneScriptData.hpp"

struct SClipEntry {
    SScriptInstruction inst;
    const char *name;
    fx32 startFrame;
    fx32 endFrame;
    fx32 speed;
};

struct SAnimState {
    fx32 frame;
    int nextAnim;
    int curAnim;
    fx32 startFrame;
    fx32 endFrame;
    fx32 speed;
    fx32 baseSpeed;
    u8 finished;
    u8 endMode;
    u8 pad[0x2];

    void reset(void);
};

struct SSoundGroupSlot {
    int active;
    u8 data[0x40];
};

class CModelCfg
{
public:
    virtual ~CModelCfg()
    {
        this->destroy();
    }
    virtual void reset(void);
    virtual BOOL init(SNsbResource *res);
    virtual BOOL initFromModelCfg(CModelCfg *other);
    virtual BOOL loadFromPath(const char *path, BOOL async);
    virtual BOOL loadFromPathDefault(const char *path)
    {
        return this->loadFromPath(path, TRUE);
    }
    virtual BOOL loadFromMemory(void *data, size_t size);
    virtual void destroy(void);
    virtual fx32 update(int vblanks);

    BOOL setClipByIndex(int index);
    BOOL setClipByName(const char *clipName);
    BOOL applyClip(SClipEntry *clip, int index);
    void resetSpeed(void);
    void setFrame(fx32 frame);
    BOOL isFinished(void);
    void setEndMode(u8 endMode);
    u8 getEndMode(void);
    SClipEntry *getClipEntry(int index);
    int findClipIndex(const char *clipName);
    int isReady(void);
    void resetSoundGroups(void);

    inline BOOL ensureScriptLoaded(void)
    {
        if (this->res == NULL || this->res->data == NULL) {
            return FALSE;
        }
        if (this->scriptLoaded) {
            return TRUE;
        }
        if (gNsbResourceMan->tryFinalize(this->res) != 0) {
            return FALSE;
        }
        if (this->script.initFile(this->res->data, NULL)) {
            this->scriptLoaded = TRUE;
            return TRUE;
        }
        return FALSE;
    }

    SNsbResource *res;
    BOOL scriptLoaded;
    CSceneScriptData script;
    SAnimState animState;
    int soundGroupCount;
    SSoundGroupSlot soundGroups[3];
};
