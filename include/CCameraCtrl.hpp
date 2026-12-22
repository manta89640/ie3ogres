#pragma once

#include <nitro.h>

typedef struct {
    VecFx32 pos;
    VecFx32 target;
    s32 distance;
    VecFx32 rot;
} CameraTransform;

typedef struct {
    s32 mode;
    s32 cur;
    s32 max;
} CameraBlend;

typedef struct {
    s32 active;
    VecFx32 amplitude;
    s32 speed;
    s32 fadeLength;
    s32 cur;
    fx32 end;
} CameraShake;

typedef struct {
    fx32 fovySin;
    fx32 fovyCos;
    fx32 aspect;
    fx32 near;
    fx32 far;
    fx32 top;
    fx32 bottom;
    fx32 left;
    fx32 right;
    fx32 orthoNear;
    fx32 orthoFar;
    VecFx32 camUp;
    u16 orbitMode;
    u16 blendFlags; /* 1: pos, 2: target, 4: rotation, 8: distance */
    CameraTransform final;
    CameraTransform base;
    CameraTransform end;
    CameraTransform start;
    CameraBlend posBlend;
    CameraBlend targetBlend;
    CameraBlend rotBlend;
    CameraBlend distanceBlend;
    CameraShake shake;
} Camera;

class CCameraCtrl
{
public:
    /* ov16 0x020f7374 */ void init(void);
    /* ov16 0x020f74dc */ void updateView(int delta);
    /* ov16 0x020f77b0 */ void setPerspective(fx32 fovySin, fx32 fovyCos, fx32 aspect, fx32 near, fx32 far);
    /* ov16 0x020f77e4 */ void applyPerspective(void);
    Camera *getCurrentCamera(void);
    VecFx32 *getCurrentRotation(void);
    void setTarget(VecFx32 target, int mode, int arg3, fx32 speed);
    void setRotation(VecFx32 rot, int mode, int arg3, fx32 speed);
    void setDistance(fx32 distance, int mode, int arg3, fx32 speed);

    Camera cameras[5];
    int cameraIdx;
    int backupIdx;
};

extern CCameraCtrl *gCameraCtrl;
