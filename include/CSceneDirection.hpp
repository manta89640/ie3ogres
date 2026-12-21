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
};
