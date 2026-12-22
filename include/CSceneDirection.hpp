#pragma once

#include <nitro.h>

class CSceneDirection
{
public:
    BOOL isCameraCtrlBusy(void);
    void cameraZoomA(int arg1, int arg2);
    void cameraZoomB(u8 arg1, int arg2);
    void cameraShake(int arg1, int arg2, int arg3, int arg4);
    void cameraReset(int arg1, int arg2);
    void cameraTargetA(int arg1);
    void cameraTargetB(int arg1, int arg2);
    BOOL cameraTargetC(void);
    void cameraTargetD(int arg1, int arg2);
    void cameraTargetE(int arg1, int arg2, int arg3);
    void cameraPanA(int arg1, int arg2, int arg3, int arg4, int arg5, int arg6, int arg7);
    int cameraPanB(int arg1, int arg2, int arg3, int arg4, int arg5);
    void cameraPanC(int arg1, int arg2, int arg3, int arg4);
    void cameraPanD(int arg1, int arg2, int arg3);
    BOOL cameraEffectA(int arg1);
    int cameraEffectB(int arg1, int arg2, int arg3, BOOL arg4);
    BOOL cameraEffectC(int arg1);
    int cameraEffectD(int arg1, int arg2, int arg3);
    int cameraEffectE(int arg1, int arg2, int arg3, int arg4);
    BOOL cameraEffectF(int arg1);
    void triggerEffect(int arg1, int arg2);

    void releaseBall(int slot);
    void setBallShadow(int slot, BOOL enable);
    void setBallShadowOffset(int slot, int x, int z);
    void setBallPos(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void loadBallMotion(int slot, int code, int model);
    void finishBallMotionLoad(int slot, int model);
    void playBallClip(int slot, const char *clip, int mode);
    u32 getBallFlags(int slot);
    void loadEffect(int slot, int code);
    void startEffect(int slot);
    void releaseEffect(int slot);
    void setEffectPos(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void setEffectRot(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void setEffectScale(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void playEffectClip(int slot, const char *clip, int mode);
    void setEffectMode(int slot, int mode, int unit, int part, bool ownRotation, bool flip);
    u32 getEffectFlags(int slot);
    void loadSprite3D(int slot, const char *name, int palette);
    void startSprite3D(int slot);
    void releaseSprite3D(int slot);
    void setSprite3DPos(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void moveSprite3D(int slot, fx32 x, fx32 z, int frames, int mode);
    void rotateSprite3D(int slot, u16 angle, int frames, int mode);
    u32 getSprite3DFlags(int slot);
    void loadMapObjectModel(int slot, const char *name, int type, int code, int node, int unused, int start);
    void loadMapObject(int slot, const char *name, int code, int node, int unused, int start);
    void startMapObject(int slot);
    void releaseMapObject(int slot);
    void setMapObjectLayer(int slot, int layer);
    void setMapObjectShadow(int slot, BOOL enable);
    void setMapObjectShadowOffset(int slot, int x, int z);
    void setMapObjectPos(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void setMapObjectRot(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void loadMapObjectDefaultMotion(int slot, const char *name);
    int getMapObjectKey(int slot);
    void loadMapObjectMotion(int slot, const char *name, int code, int model);
    void finishMapObjectMotionLoad(int slot, int model);
    void playMapObjectClip(int slot, const char *clip, int mode);
    u32 getMapObjectFlags(int slot);
};
