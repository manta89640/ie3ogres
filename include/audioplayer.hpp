#pragma once

// clang-format off
#include <nitro.h>
#include <DSE.h>

#include "cnvdat.h"
#include "filesystem.hpp"
// clang-format on

class CAllocator;

class AudioPlayer
{
public:
    typedef enum {
        SE_SELECT = 1,
        SE_DENY = 4,
        SE_CURSOR = 8,
        SE_SELECT_FAIL = 9,
    } ESoundEffects;

    typedef struct {
        void *data;
        u32 unk4;
        u32 unk8;
    } AudioPlayer_58_Data;

    typedef struct {
        void *data;
        s16 fileIdx;
        u8 loadState;
        u8 flags;
        filekey_t fileKey;
        u8 pad9;
        u8 padA;
        u8 padB;
        s32 sequence;
        s32 bank;
    } AudioPlayer_58;

    typedef struct {
        s8 slotIdx;
        u8 active;
    } AudioPlayer_BC;

    typedef struct {
        s16 bgmIdx;
        u8 slotIdx;
        s8 active;
        u16 flags;
        u16 stateFlags;
        u32 fadeTime;
    } AudioPlayer_C0;

    typedef struct {
        char name[32];
        s8 playDelay;
        s8 unk21;
        u8 unk22;
        u8 unk23;
        u16 requestFlags;
        u16 playbackFlags;
        s32 streamID;
        s32 unk2C;
    } StreamParam;

    typedef struct {
        char name[16];
        s16 idx;
        s16 trackType;
        s16 resume;
        u8 pad16;
        u8 pad17;
        s32 fade;
    } AudioPlayer_108;

    static BOOL loadSoundFile(s32 fileIdx, void **data, BOOL withHandle, int param3, filekey_t *keyOut);

    /* 0x0202b3dc */ AudioPlayer();
    /* 0x0202b3e0 */ ~AudioPlayer();

    /* 0x0202b448 */ void initDSE(CAllocator *allocator);
    /* 0x0202b714 */ void wakeUp(void);
    /* 0x0202b758 */ void quit(void);
    /* 0x0202b768 */ void FUN_0202b768(void);
    BOOL isBgmIdle(void);
    BOOL areSeBanksReady(void);
    BOOL FUN_0202b838(int param1, int param2, int param3);
    void FUN_0202bad8(void);
    /* 0x0202bb58 */ void setBgmVolume(u16 volume);
    /* 0x0202bb70 */ void setBgmGain(u16 gain);
    /* 0x0202bb88 */ u16 getBgmVolume(void);
    /* 0x0202bb94 */ void setEffectVolume(u16 volume);
    /* 0x0202bba0 */ u16 getEffectVolume(void);
    /* 0x0202bbac */ void updateBgmVolume(u16 gain);
    /* 0x0202bc48 */ void setPlayParamVolume(s8 target, u32 ms);
    void FUN_0202bc6c(void);
    void writeBgmRecord(SSoundRecordData *record, AudioPlayer_108 *param2);
    /* 0x0202bcb0 */ void getSoundRecordData(SSoundRecordData *record);
    /* 0x0202bd54 */ void loadSoundRecordData(SSoundRecordData *record);
    void resetBgmSlot(AudioPlayer_108 *param1);
    void setBgmSlotName(AudioPlayer_108 *param1, const char *name);
    void FUN_0202bea4(int param1, int param2);
    void requestBgmByName(int param1, char *param2, s32 param3);
    void setPendingBgm(int channel, char *name, s32 fade);
    void requestBgmIdx(int param1, int param2, s32 param3, s32 param4);
    void FUN_0202c184(int param1, int param2, s32 param3, s32 param4);
    void requestBgmName(int param1, char *param2, s32 param3, s32 param4);
    void playPrevBgm(int channel, s32 fade, s32 nextFade);
    void playPendingBgm(int channel, s32 fade, s32 nextFade);
    void FUN_0202c3b4(int param1, s32 param2);
    void FUN_0202c3c8(int param1, int param2, s32 param3);
    void playBgmByName(int param1, char *param2, s32 param3);
    void stopBgm(int channel, s32 fade);
    void stopAllBgm(s32 fadeTime);
    void stopBackgroundMusic(s32 fadeFrames);
    void resumeSavedBgm(int channel, s32 fade);
    void resumeSavedTracks(s32 fadeTime);
    BOOL isCurrentTrackPlaying(int channel);
    BOOL isPrevBgmCurrent(int channel);
    void FUN_0202c5e8(void);
    s8 FUN_0202c8e4(int param1);
    int loadBgmFileSync(int param1, int param2);
    void unloadFileSlot(int param1);
    int loadBgmFile(int param1, int param2);
    BOOL isFileSlotReady(int param1);
    BOOL loadSeBankByIndexSync(int bank, int fileIndex);
    BOOL loadSeBankSync(int bank, const char *name);
    BOOL loadSeBankByIndex(int bank, int fileIndex);
    BOOL loadSeBank(int bank, const char *name);
    void unloadSeBank(int bank);
    s32 FUN_0202cf40(int param1);
    /* 0x0202cf6c */ void playEffect(int param1);
    /* 0x0202cfd8 */ void stopEffect(int param1, u32 fadeTime);
    /* 0x0202cff8 */ void stopAllEffects(u32 fadeTime);
    /* 0x0202d00c */ int isPlayingEffect(int param1);
    void setBgmSlotIdx(int param1, int param2);
    BOOL isBgmPlaying(int channel);
    void FUN_0202d08c(int param1);
    void startBgmSeq(int param1, s32 param2);
    void resumeBgmSeq(int param1, s32 param2);
    BOOL isSequencePlaying(int channel);
    void fadeOutBgm(int param1, s32 param2);
    void updateBgmChannels(void);
    BOOL openStream(int param1, const char *filename, s8 param3);
    void requestStreamStop(int channel);
    void playStream(int param1, const char *filename);
    BOOL FUN_0202d5d4(int param1, int param2);
    BOOL isStreamPlaying(int stream);
    BOOL FUN_0202d724(const char *name);
    void stopStream(int slot, s32 fadeTime);
    void FUN_0202d798(const char *name, s32 param2);
    void FUN_0202d7ec(void);
    /* 0x0202db98 */ void sleep(u32 msec);
    u32 getStreamStatus(int channel);

    CAllocator *allocator;
    DSESsdStreamInitDataRec streamInit;
    u8 unk28[0x1C];
    DSESsdPlayNormalParamRecord playParam;
    AudioPlayer_58 fileSlots[5];
    AudioPlayer_BC effectSlots[2];
    AudioPlayer_C0 bgmChannel[2];
    StreamParam streamParam[1];
    AudioPlayer_108 bgmPrev[2];
    AudioPlayer_108 bgmCurrent[2];
    AudioPlayer_108 bgmNext[2];
    AudioPlayer_108 bgmSaved[2];
    AudioPlayer_108 bgmPending[2];
    AudioPlayer_108 bgmFadeOut[2];
    u16 unk258;
    u16 bgmVolume;
    u16 effectVolume;
    u16 bgmGain;
    u16 effetGain;
    u8 pad262;
    u8 pad263;
    int unk264;
};

extern AudioPlayer gAudioPlayer;
