#pragma once

#include <nitro.h>
#include <nitro/spi/ARM9/tp.h>

#include "CScreenManager.hpp"

struct SScenePlayerSlot;

class CSceneDirection
{
public:
    CSceneDirection();
    ~CSceneDirection();
    BOOL updateKeys(u16 pressed, u16 held);
    BOOL updateTP(TPData *tp);
    void init(void);
    void reloadSprites(void);
    void applyCommandCosts(int commandType);
    void releaseResources(void);
    void saveRecord(void *record);
    void loadRecord(void *record);
    void start(CScreenManager *screenManager, BOOL isSubScript);
    void stop(void);
    void update(void);
    void setStageNodeVisible(int slot, const char *node, BOOL visible);
    void showEncounterPower(int mode);
    void resetEncounterPower();
    void advanceEncounterPower();
    void loadGoalScoreboard();
    void showGoalScoreboard();
    void releaseGoalScoreboard();
    void updateGoalScoreboard();
    void loadTpGauge(int unitNo);
    void showTpGauge();
    int calcCameraSequenceFrames(int count, const char **clips);
    int calcMotionSequenceFrames(int charId, int arg, int count, s32 *motionIds);
    void openMessageWindow(char *speakerName, int style, int pos, int namePlateStyle, int animType, int layout,
                           int namePlateGraphic, int wrapWidth, int wrapLines, int textWait);
    void setSpeaker(int side, const char *name, const char *faceFile, const char *altFile, int expression, int blink,
                    u8 nameColor);
    void showYesNoChoice(void);
    void showPictureChoice(int slot, int count);
    s8 getChoiceCursor(void);
    void holdMessage(void);
    void setMessageText(const char *text, const void *rubyData, const void *controlData);
    void wrapText(char *dest, const char *src, int maxWidth, int maxLines);
    void setTextInputFlags(int flags);
    void clearTextInputFlags(int flags);
    void setTextWait(int frames);
    void setMessageOpen(BOOL open);
    void requestTextEnd(int mode);
    u32 getMessageFlags(void);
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

    SScenePlayerSlot *findPlayerSlot(int unit, int sub);
    BOOL createPlayerModel(int unit, int sub, int quality);
    void releasePlayerModel(int unit, int sub);
    void finishPlayerModelLoad(int unit, int sub);
    void setPlayerShadow(int unit, int sub, BOOL enable);
    void setPlayerShadowOffset(int unit, int sub, int x, int z);
    void setPlayerPos(int unit, int sub, int mode, fx32 x, fx32 y, fx32 z, int frames, int flags);
    void setPlayerRotationY(int unit, int sub, fx32 angle, int frames);
    void loadPlayerMotion(int unit, int sub, int code, int model);
    void finishPlayerMotionLoad(int unit, int sub, int model);
    void playPlayerClip(int unit, int sub, const char *clip, int mode);
    u32 getPlayerFlags(int unit, int sub);
    void loadBallModel(int slot, int model);
    void finishBallModelLoad(int slot);
    void createNameplate(int style, int unit, int command);
    void showNameplate(BOOL visible);
    void destroyNameplate(void);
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
    void placeMapObject(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void setMapObjectScale(int slot, fx32 x, fx32 y, fx32 z, int frames);
    void moveCameraPos(VecFx32 pos, int axes, int frames, int mode);
    void moveCameraTarget(VecFx32 target, int axes, int frames, int mode);
    void rotateCamera(VecFx32 rot, int axes, int frames, int mode);
    void setCameraDistance(fx32 distance, int axes, int frames, int mode);
    void moveCameraTargetTo(fx32 x, fx32 y, fx32 z, int axes, int frames, int mode);
    void restoreCamera(void);
    void loadMagicCamera(int code);
    BOOL isMagicCameraLoaded(void);
    void playMagicCameraClip(const char *clip);
    BOOL isMagicCameraClipDone(void);
    void loadStageMap(int idx, char *nodeName, int mode);
    void releaseStageMap(int idx);
    BOOL isStageMapLoaded(int idx);
    u32 getStageMapFlags(int idx);
    void loadEncountHud(void);
    void releaseEncountHud(void);
    void releaseTpGauge(void);
    void loadReplayHud(void);
    void releaseReplayHud(void);
    void setStageMapAt(int idx, VecFx32 *pos, int unit, fx32 scaleX, fx32 scaleZ, int dir);
    void moveStageMap(int idx, BOOL relative, fx32 x, fx32 y, fx32 z, int unused, fx32 speed);
    void rotateStageMap(int idx, fx32 x, fx32 y, fx32 z, int frames);

    void requestScreen(int screen, int param);
    BOOL isScreenRequestDone(void);
    void requestPlayScene(void);
    void switchScene(int which);
    BOOL isSceneSwitchDone(void);
    void fadeIn(int mode, int frames);
    void fadeOut(int mode, int frames);
    BOOL isFading(void);
    void loadSprite(int slot, const char *file, int cell, int vram);
    void freeSprite(int slot);
    void setSpriteAnchor(int slot, int x, int y);
    void moveSprite(int slot, int x, int y, int frames, int mode);
    void moveSpriteToUnit(int slot, int unit, int sub, int x, int y, int z, int frames);
    void setSpriteScale(int slot, int scaleX, int scaleY);
    void fadeSpriteAlpha(int slot, fx32 from, fx32 to, int frames);
    void setSpriteDepth(int slot, int depth);
    void showSprite(int slot, BOOL visible);
    void setSpriteFullscreen(int slot);
    u32 getSpriteFlags(int slot);

    CScreenManager *screenManager;
    SceneType savedScenes[3];
    u8 sceneState[0x424C];
    u16 heldKeys;

private:
    u8 inputState[0x26];
};
