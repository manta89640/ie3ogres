// clang-format off
#include "audioplayer.hpp"

#include <string.h>
#include <nitro.h>
#include <DSE.h>

#include "CFileIO.hpp"
#include "CLogicThink.hpp"
#include "CAllocator.hpp"
#include "cnvdat.h"
#include "filesystem.hpp"
#include "graphics.hpp"
#include "movieplayer.hpp"

#include "init/arm9_init.hpp"
// clang-format on

static char *gBgmNameTable[] = {
    "",
    "SR_000.SMW",
    "J06.SMW",
    "SR_001.SMW",
    "SR_002.SMW",
    "P01.SMW",
    "TITLE.SAD",
    "J02.SAD",
    "J06.SAD",
    "PB01.SMW",
};

extern const u32 dummy[3] = {0, 0, 0};

static archandle_t sArcKey;
static int sCurrentEffectBank;

BOOL AudioPlayer::loadSoundFile(s32 fileIdx, void **data, BOOL withHandle, int param3, filekey_t *keyOut)
{
    if (!*data) {
        if ((param3 == 2) && (sCurrentEffectBank >= 1)) {
            gAllocator.setNextArena(258);
        } else {
            gAllocator.setNextArena(2);
        }
    }

    if (withHandle) {
        s32 size = FileSystem::ReadFileByIdxDeferred(data, sArcKey, fileIdx, keyOut);
        if (size < 0) {
            return FALSE;
        } else {
            return TRUE;
        }
    } else {
        s32 size = FileSystem::ReadFileByIdx(data, sArcKey, fileIdx);
        if (size < 0) {
            return FALSE;
        } else {
            return TRUE;
        }
    }
}

AudioPlayer::AudioPlayer()
{
}

AudioPlayer::~AudioPlayer()
{
    for (int i = 0; i < 2; i++) {
        this->FUN_0202d08c(i);
    }
    for (int i = 0; i < 2; i++) {
        this->unloadSeBank(i);
    }
    this->stopStream(0, 0);
    this->requestStreamStop(0);
}

void AudioPlayer::initDSE(CAllocator *allocator)
{
    DSESsdInitDataRec init;

    this->allocator = allocator;

    SND_Init();
    SND_LockChannel(0xFFFF, 0);

    void *heap = this->allocator->allocate(0x1000F, 4, 1);
    DSE_SsdInitSsdInitData(&init);
    DSE_SsdSetInitDataSoundHeap(&init, reinterpret_cast<void *>((reinterpret_cast<u32>(heap) + 15) & ~15), 0x10000);
    DSE_SsdSetInitDataMainThread(&init, 0, 4);
    DSE_SsdSetInitDataRomThread(&init, 5);
    DSE_SsdSetInitDataVoiceRange(&init, 0, 15);
    DSE_SsdInit(&init);
    DSE_SsdSetEffectPolyMax(4, 4);
    DSE_SsdInitStreamInitRec(&this->streamInit);
    DSE_SsdSetStreamInitDataThreadPriority(&this->streamInit, 6);
    DSE_SsdSetStreamInitReadThreadPriority(&this->streamInit, 20);
    DSE_SsdSetStreamInitMaxOpen(&this->streamInit, 1);
    DSE_SsdSetStreamInitVoiceRange(&this->streamInit, 8, 15);
    DSE_SsdSetStreamInitIOBufferSize(&this->streamInit, 0x1000);
    DSE_SsdSetStreamInitRomAccessSize(&this->streamInit, 0x1000);
    DSE_SsdInitStream(&this->streamInit);

    this->unk258 = 0x7F;
    this->bgmVolume = 0x7F;
    this->effectVolume = 0x7F;
    this->bgmGain = 1000;
    this->effetGain = 1000;

    MI_CpuClear8(&this->fileSlots, sizeof(this->fileSlots));

    for (int i = 0; i < 5; i++) {
        this->fileSlots[i].fileIdx = -1;
    }

    MI_CpuClear8(&this->effectSlots, sizeof(this->effectSlots));
    MI_CpuClear8(&this->bgmChannel, sizeof(this->bgmChannel));

    for (int i = 0; i < 2; i++) {
        this->bgmChannel[i].bgmIdx = -1;
    }

    MI_CpuClear8(&this->streamParam, sizeof(this->streamParam));
    MI_CpuClear8(&this->bgmPrev, sizeof(this->bgmPrev));
    MI_CpuClear8(&this->bgmCurrent, sizeof(this->bgmCurrent));
    MI_CpuClear8(&this->bgmNext, sizeof(this->bgmNext));
    MI_CpuClear8(&this->bgmSaved, sizeof(this->bgmSaved));
    MI_CpuClear8(&this->bgmPending, sizeof(this->bgmPending));
    MI_CpuClear8(&this->bgmFadeOut, sizeof(this->bgmFadeOut));

    for (int i = 0; i < 2; i++) {
        this->bgmPrev[i].idx = -1;
        this->bgmCurrent[i].idx = -1;
        this->bgmNext[i].idx = -1;
        this->bgmSaved[i].idx = -1;
        this->bgmPending[i].idx = -1;
        this->bgmFadeOut[i].idx = -1;
    }

    for (int i = 0; i < 2; i++) {
        this->bgmChannel[i].active = -1;
    }

    this->fileSlots[0].flags = 4;
    void *data = this->allocator->allocate(0x64010, 4, 1);
    this->fileSlots[0].data = data;
    this->fileSlots[1].data = data;
    this->fileSlots[1].flags = 5;

    FileSystem::SetNextArena(2);
    sArcKey = FileSystem::OpenArchiveDirect(NULL, "sound/sound");

    this->unk264 = 0;
}

void AudioPlayer::wakeUp(void)
{
    DSE_SsdResume(0);

    if (this->streamParam[0].playbackFlags & 0x4) {
        DSE_SsdStopStream(this->streamParam[0].streamID, 0);
        this->streamParam[0].playbackFlags &= 0xFFFB;
    }
}

void AudioPlayer::quit(void)
{
    DSE_SsdQuit(1);
}

void AudioPlayer::FUN_0202b768(void)
{
    this->FUN_0202c5e8();
    this->updateBgmChannels();
    this->FUN_0202d7ec();

    for (int i = 0; i < 2; i++) {
        if (this->effectSlots[i].active) {
            this->isFileSlotReady(this->effectSlots[i].slotIdx);
        }
    }
}

BOOL AudioPlayer::isBgmIdle(void)
{
    this->updateBgmChannels();

    for (int i = 0; i < 2; i++) {
        if (this->bgmChannel[i].flags & 0x11) {
            return FALSE;
        }
    }

    return TRUE;
}

BOOL AudioPlayer::areSeBanksReady(void)
{
    for (int i = 0; i < 2; i++) {
        if (this->effectSlots[i].active) {
            if (!this->isFileSlotReady(this->effectSlots[i].slotIdx)) {
                return FALSE;
            }
        }
    }

    return TRUE;
}

BOOL AudioPlayer::FUN_0202b838(int param1, int param2, int param3)
{
    int prev = this->unk264;

    if (this->unk264 != param1) {
        this->FUN_0202bad8();
    }

    this->unk264 = param1;

    switch (param1) {
    case 0:
        break;
    case 1:
        break;
    case 2:
        if (!this->loadSeBankSync(0, "SY_001")) {
            return FALSE;
        }
        break;
    case 3:
        BOOL v0;
        if (gLogicThink.isMiniBattle()) {
            v0 = this->loadSeBankSync(0, "SY_000");
        } else {
            v0 = this->loadSeBankSync(0, "SY_002");
        }
        if (!v0) {
            return FALSE;
        }
        break;
    case 4:
        if (!this->loadSeBankSync(2, "3D_900")) {
            return FALSE;
        }
        break;
    case 5:
        this->FUN_0202bea4(0, 6);
        if (!this->loadSeBankSync(2, "3D_901")) {
            return FALSE;
        }
        break;
    case 7:
        if (!this->loadSeBankSync(1, "2D_001")) {
            return FALSE;
        }
        break;
    case 6:
        this->loadSeBankSync(1, "2D_002");
        if (prev == 5) {
            for (int i = 0; i < 2; i++) {
                this->playPendingBgm(i, 0, 0);
                this->resetBgmSlot(&this->bgmPending[i]);
            }
        }
        break;
    case 8:
        char v1[32];
        if (param2) {
            sprintf(v1, "P%02d", param2);
            this->requestBgmByName(0, v1, 1);
        } else {
            this->FUN_0202bea4(0, 0);
        }

        if (param3) {
            sprintf(v1, "SR_%03d", param3);
            this->requestBgmByName(1, v1, 1);
        } else {
            this->FUN_0202bea4(1, 0);
        }
        break;
    case 9:
        BOOL v2;
        this->sleep(4);
        v2 = this->loadSeBankSync(1, "2D_000");
        this->sleep(4);
        if (!v2) {
            return FALSE;
        }
        break;
    case 10:
        break;
    case 11:
        break;
    }

    return TRUE;
}

void AudioPlayer::FUN_0202bad8(void)
{
    switch (this->unk264) {
    case 0:
        break;
    case 1:
        break;
    case 2:
        break;
    case 3:
        break;
    case 4:
        this->unloadSeBank(2);
        break;
    case 5:
        this->unloadSeBank(2);
        break;
    case 7:
        this->unloadSeBank(1);
        break;
    case 6:
        this->unloadSeBank(1);
        this->unloadSeBank(2);
        break;
    case 8:
        break;
    case 9:
        this->unloadSeBank(1);
        break;
    case 10:
        this->unloadSeBank(1);
        this->unloadSeBank(2);
        break;
    case 11:
        break;
    default:
        break;
    }

    this->unk264 = 0;
}

void AudioPlayer::setBgmVolume(u16 volume)
{
    this->bgmVolume = volume;
    this->updateBgmVolume(this->bgmGain);
}

void AudioPlayer::setBgmGain(u16 gain)
{
    this->bgmGain = gain;
    this->updateBgmVolume(this->bgmGain);
}

u16 AudioPlayer::getBgmVolume(void)
{
    return this->bgmVolume;
}

void AudioPlayer::setEffectVolume(u16 volume)
{
    this->effectVolume = volume;
}

u16 AudioPlayer::getEffectVolume(void)
{
    return this->effectVolume;
}

void AudioPlayer::updateBgmVolume(u16 gain)
{
    this->setPlayParamVolume(((this->bgmVolume * gain * this->unk258) >> 7) / 1000, 1000);

    for (int i = 0; i < 2; i++) {
        if (this->bgmChannel[i].stateFlags & 2) {
            DSE_SsdSetSequenceParam(this->fileSlots[this->bgmChannel[i].active].sequence, &this->playParam);
        }
    }
    if (this->streamParam[0].playbackFlags & 2) {
        DSE_SsdSetStreamParam(this->streamParam[0].streamID, &this->playParam);
    }
}

void AudioPlayer::setPlayParamVolume(s8 target, u32 ms)
{
    if (!target) {
        ms = 0;
    }

    *reinterpret_cast<u32 *>(&this->playParam.flags) = 4;
    *reinterpret_cast<u32 *>(&this->playParam.volumeTarget) = target + (u16)ms * 65536;
    *reinterpret_cast<u32 *>(&this->playParam.flags) = 4;
}

void AudioPlayer::FUN_0202bc6c(void)
{
    this->stopAllBgm(0);
    this->stopAllEffects(0);
}

void AudioPlayer::writeBgmRecord(SSoundRecordData *record, AudioPlayer_108 *param2)
{
    record->bgmidx = param2->idx + 1;
    record->resume = param2->resume;
    record->fade = param2->fade;
}

void AudioPlayer::getSoundRecordData(SSoundRecordData *record)
{
    for (int i = 0; i < 2; i++) {
        if (this->effectSlots[i].active) {
            record->effidx[i] = this->fileSlots[this->effectSlots[i].slotIdx].fileIdx + 1;
        } else {
            record->effidx[i] = 0;
        }
    }

    if (this->bgmFadeOut[0].trackType != 0) {
        this->writeBgmRecord(record, this->bgmFadeOut);
    } else if (this->bgmNext[0].trackType != 0) {
        this->writeBgmRecord(record, this->bgmNext);
    } else if (this->bgmCurrent[0].trackType != 0) {
        this->writeBgmRecord(record, this->bgmCurrent);
    } else {
        this->writeBgmRecord(record, this->bgmPending);
    }
}

void AudioPlayer::loadSoundRecordData(SSoundRecordData *record)
{
    for (int i = 0; i < 2; i++) {
        if ((record->effidx[i] > 0) && (FileSystem::GetFile(sArcKey, record->effidx[i] - 1))) {
            this->loadSeBankByIndexSync(i, record->effidx[i] - 1);
        }
    }

    STD_TSPrintf(this->bgmPending[0].name, "<%3d>", record->bgmidx);

    if (FileSystem::GetFile(sArcKey, record->bgmidx - 1)) {
        this->bgmPending[0].idx = record->bgmidx - 1;
    } else {
        this->bgmPending[0].idx = -1;
    }
    this->bgmPending[0].trackType = 1;
    this->bgmPending[0].resume = record->resume;
    this->bgmPending[0].fade = record->fade;
}

void AudioPlayer::resetBgmSlot(AudioPlayer_108 *param1)
{
    MI_CpuClear8(param1, sizeof(*param1));
    param1->idx = -1;
}

void AudioPlayer::setBgmSlotName(AudioPlayer_108 *param1, const char *name)
{
    char filename[128];

    STD_CopyString(param1->name, name);

    if (param1->trackType == 1) {
        STD_TSPrintf(filename, "%s.SMW", name);
        param1->idx = FileSystem::FindFileIdx(sArcKey, filename);
    }
}

void AudioPlayer::FUN_0202bea4(int param1, int param2)
{
    this->requestBgmByName(param1, gBgmNameTable[param2], 0);
}

void AudioPlayer::requestBgmByName(int param1, char *param2, s32 param3)
{
    int v0 = 1;
    char *extension = strrchr(param2, '.');
    if ((extension) && ((STD_CompareString(extension, ".SAD") == 0) || (STD_CompareString(extension, ".sad") == 0))) {
        v0 = 2;
    }

    this->bgmPrev[param1].trackType = v0;

    this->setBgmSlotName(&this->bgmPrev[param1], param2);
    if (v0 == 1) {
        if (this->bgmCurrent[param1].trackType != 1) {
            this->setBgmSlotIdx(param1, this->bgmPrev[param1].idx);
        } else if ((this->bgmChannel[param1].bgmIdx != this->bgmPrev[param1].idx) && (param3 != 0)) {
            this->stopBgm(param1, param3);
            this->setBgmSlotIdx(param1, this->bgmPrev[param1].idx);
        }
    }
}

void AudioPlayer::setPendingBgm(int channel, char *name, s32 fade)
{
    int trackType = 1;
    char *extension = strrchr(name, '.');
    if ((extension) && ((STD_CompareString(extension, ".SAD") == 0) || (STD_CompareString(extension, ".sad") == 0))) {
        trackType = 2;
    }

    this->bgmPending[channel].trackType = trackType;

    this->setBgmSlotName(&this->bgmPending[channel], name);
    if (trackType == 1) {
        if (this->bgmCurrent[channel].trackType != 1) {
            this->setBgmSlotIdx(channel, this->bgmPending[channel].idx);
        } else if ((this->bgmChannel[channel].bgmIdx != this->bgmPending[channel].idx) && (fade != 0)) {
            this->stopBgm(channel, fade);
            this->setBgmSlotIdx(channel, this->bgmPending[channel].idx);
        }
    }
}

void AudioPlayer::requestBgmIdx(int param1, int param2, s32 param3, s32 param4)
{
    if (param3 < 0) {
        if (this->bgmNext[param1].trackType != 0) {
            this->bgmFadeOut[param1].trackType = 1;
            this->bgmFadeOut[param1].fade = param4;
            this->bgmFadeOut[param1].idx = param2;
            STD_TSPrintf(this->bgmFadeOut[param1].name, "s<%d>", param2);
            return;
        }
    }

    if (param2 == this->bgmCurrent[param1].idx) {
        this->updateBgmVolume(this->bgmGain);
        return;
    }

    if (param3 < 0) {
        param3 = 0;
        if (this->bgmCurrent[param1].fade > 0) {
            param3 = this->bgmCurrent[param1].fade;
        }
    }

    this->bgmCurrent[param1].fade = param3;
    this->bgmNext[param1].trackType = 1;
    this->bgmNext[param1].fade = param4;
    this->bgmNext[param1].idx = param2;

    STD_TSPrintf(this->bgmNext[param1].name, "n<%d>", param2);
}

void AudioPlayer::FUN_0202c184(int param1, int param2, s32 param3, s32 param4)
{
    this->requestBgmName(param1, gBgmNameTable[param2], param3, param4);
}

void AudioPlayer::requestBgmName(int param1, char *param2, s32 param3, s32 param4)
{
    if (*param2 == '\0') {
        return;
    }

    int v0 = 1;
    char *extension = strrchr(param2, '.');
    if ((extension) && ((STD_CompareString(extension, ".SAD") == 0) || (STD_CompareString(extension, ".sad") == 0))) {
        v0 = 2;
    }

    if (v0 == 1) {
        this->requestBgmIdx(param1, FileSystem::FindFileIdx(sArcKey, param2), param3, param4);
        return;
    }

    if (param3 < 0) {
        if (this->bgmNext[param1].trackType != 0) {
            this->bgmFadeOut[param1].trackType = v0;
            this->bgmFadeOut[param1].fade = param4;
            this->setBgmSlotName(&this->bgmFadeOut[param1], param2);
            return;
        }
    }

    if (STD_CompareString(this->bgmCurrent[param1].name, param2) == 0) {
        this->updateBgmVolume(this->bgmGain);
        return;
    }

    if (param3 < 0) {
        param3 = 0;
        if (this->bgmCurrent[param1].fade > 0) {
            param3 = this->bgmCurrent[param1].fade;
        }
    }

    this->bgmCurrent[param1].fade = param3;
    this->bgmNext[param1].trackType = v0;
    this->bgmNext[param1].fade = param4;

    this->setBgmSlotName(&this->bgmNext[param1], param2);
}

void AudioPlayer::playPrevBgm(int channel, s32 fade, s32 nextFade)
{
    if (this->bgmPrev[channel].trackType == 1) {
        this->requestBgmIdx(channel, this->bgmPrev[channel].idx, fade, nextFade);
    } else {
        this->requestBgmName(channel, this->bgmPrev[channel].name, fade, nextFade);
    }
}

void AudioPlayer::playPendingBgm(int channel, s32 fade, s32 nextFade)
{
    if (this->bgmPending[channel].trackType == 1) {
        this->requestBgmIdx(channel, this->bgmPending[channel].idx, fade, nextFade);
    } else {
        this->requestBgmName(channel, this->bgmPending[channel].name, fade, nextFade);
    }
}

void AudioPlayer::FUN_0202c3b4(int param1, s32 param2)
{
    this->playPrevBgm(param1, 0, param2);
}

void AudioPlayer::FUN_0202c3c8(int param1, int param2, s32 param3)
{
    this->playBgmByName(param1, gBgmNameTable[param2], param3);
}

void AudioPlayer::playBgmByName(int param1, char *param2, s32 param3)
{
    char filename[64];

    if (!strrchr(param2, '.')) {
        STD_TSPrintf(filename, "%s.SMW", param2);
    } else {
        STD_CopyString(filename, param2);
    }

    this->requestBgmName(param1, filename, 0, param3);
}

void AudioPlayer::stopBgm(int channel, s32 fade)
{
    this->bgmCurrent[channel].fade = fade;
    this->bgmNext[channel].trackType = -1;
    this->bgmNext[channel].fade = 0;
}

void AudioPlayer::stopAllBgm(s32 param1)
{
    for (int i = 0; i < 2; i++) {
        this->stopBgm(i, param1);
    }
}

void AudioPlayer::stopBackgroundMusic(s32 fadeFrames)
{
    this->stopAllBgm(fadeFrames);
}

void AudioPlayer::resumeSavedBgm(int channel, s32 fade)
{
#ifndef VSCODE_INTELLISENSE
    this->bgmNext[channel].name = this->bgmSaved[channel].name;
#endif
    this->bgmNext[channel].idx = this->bgmSaved[channel].idx;
    this->bgmNext[channel].trackType = this->bgmSaved[channel].trackType;
    this->bgmNext[channel].resume = this->bgmSaved[channel].resume;
    this->bgmNext[channel].fade = this->bgmSaved[channel].fade;
    this->bgmNext[channel].resume = 1;
    this->bgmNext[channel].fade = fade;

    this->resetBgmSlot(&this->bgmSaved[channel]);
}

void AudioPlayer::resumeSavedTracks(s32 fadeTime)
{
    for (int i = 0; i < 2; i++) {
        this->resumeSavedBgm(i, fadeTime);
    }
}

BOOL AudioPlayer::isCurrentTrackPlaying(int channel)
{
    switch (this->bgmCurrent[channel].trackType) {
    case 1:
        return this->isSequencePlaying(channel);
    case 2:
        return this->isStreamPlaying(0);
    default:
        return FALSE;
    }
}

BOOL AudioPlayer::isPrevBgmCurrent(int channel)
{
    if (STD_CompareString(this->bgmCurrent[channel].name, this->bgmPrev[channel].name) == 0) {
        return this->isCurrentTrackPlaying(channel);
    }

    return FALSE;
}

void AudioPlayer::FUN_0202c5e8(void)
{
    for (int i = 0; i < 2; i++) {
        if (this->bgmNext[i].trackType == 0) {
            continue;
        }

        if (this->bgmCurrent[i].idx >= 0) {
            if (this->fileSlots[this->bgmChannel[i].active].loadState == 1) {
                OS_Sleep(1);
                continue;
            }

#ifndef VSCODE_INTELLISENSE
            this->bgmSaved[i].name = this->bgmCurrent[i].name;
#endif
            this->bgmSaved[i].idx = this->bgmCurrent[i].idx;
            this->bgmSaved[i].trackType = this->bgmCurrent[i].trackType;
            this->bgmSaved[i].resume = this->bgmCurrent[i].resume;
            this->bgmSaved[i].fade = this->bgmCurrent[i].fade;
            this->bgmCurrent[i].idx = -1;
            this->bgmCurrent[i].name[0] = '\0';
        }

        if (this->bgmCurrent[i].trackType == 1) {
            if ((this->bgmChannel[i].stateFlags & 2)) {
                if (this->bgmCurrent[i].fade >= 0) {
                    this->fadeOutBgm(i, this->bgmCurrent[i].fade);
                }
                continue;
            }
            if (this->bgmChannel[i].stateFlags & 4) {
                continue;
            }
        } else if (this->bgmCurrent[i].trackType == 2) {
            if (this->streamParam[0].playbackFlags & 2) {
                if (this->bgmCurrent[i].fade >= 0) {
                    this->stopStream(0, this->bgmCurrent[i].fade);
                }
                continue;
            }
            if (this->streamParam[0].playbackFlags & 4) {
                continue;
            }
        }

        switch (this->bgmNext[i].trackType) {
        case 1:
            this->setBgmSlotIdx(i, this->bgmNext[i].idx);
            if (this->bgmNext[i].resume) {
                this->resumeBgmSeq(i, this->bgmNext[i].fade);
            } else {
                this->startBgmSeq(i, this->bgmNext[i].fade);
            }
            break;
        case 2:
            if (this->bgmNext[i].resume) {
                this->FUN_0202d5d4(0, 0);
            } else {
                this->playStream(0, this->bgmNext[i].name);
            }
            break;
        case -1:
            this->bgmNext[i].trackType = this->bgmCurrent[i].trackType;
            break;
        default:
            this->resetBgmSlot(&this->bgmNext[i]);
            break;
        }

#ifndef VSCODE_INTELLISENSE
        this->bgmCurrent[i].name = this->bgmNext[i].name;
#endif
        this->bgmCurrent[i].idx = this->bgmNext[i].idx;
        this->bgmCurrent[i].trackType = this->bgmNext[i].trackType;
        this->bgmCurrent[i].resume = this->bgmNext[i].resume;
        this->bgmCurrent[i].fade = this->bgmNext[i].fade;

        this->resetBgmSlot(&this->bgmNext[i]);

        if (this->bgmFadeOut[i].trackType == 0) {
            continue;
        }

        this->bgmCurrent[i].fade = -1;

#ifndef VSCODE_INTELLISENSE
        this->bgmNext[i].name = this->bgmFadeOut[i].name;
#endif
        this->bgmNext[i].idx = this->bgmFadeOut[i].idx;
        this->bgmNext[i].trackType = this->bgmFadeOut[i].trackType;
        this->bgmNext[i].resume = this->bgmFadeOut[i].resume;
        this->bgmNext[i].fade = this->bgmFadeOut[i].fade;

        this->resetBgmSlot(&this->bgmFadeOut[i]);
    }
}

s8 AudioPlayer::FUN_0202c8e4(int param1)
{
    for (int i = 0; i < 5; i++) {
        if ((param1 != 4) && (param1 != 5)) {
            if ((this->fileSlots[i].flags != 4) && (this->fileSlots[i].flags != 5)) {
                if (this->fileSlots[i].loadState == 0) return i;
            }
        } else {
            if (param1 == this->fileSlots[i].flags) {
                return i;
            }
        }
    }

    return -1;
}

int AudioPlayer::loadBgmFileSync(int param1, int param2)
{
    int v0 = this->FUN_0202c8e4(param1);
    if (v0 < 0) {
        return v0;
    }

    switch (this->fileSlots[v0].loadState) {
    case 1:
    case 2:
        if (param2 != this->fileSlots[v0].fileIdx) {
            /* fallthrough */
        case 0:
            this->fileSlots[v0].fileIdx = param2;
            int ret = this->loadSoundFile(param2, &this->fileSlots[v0].data, FALSE, param1, NULL);
            if (ret <= 0) {
                return -1;
            }
            this->fileSlots[v0].loadState = 2;
        }
        break;
    }

    this->fileSlots[v0].flags = param1;
    this->isFileSlotReady(v0);

    return v0;
}

void AudioPlayer::unloadFileSlot(int param1)
{
    if (!this->fileSlots[param1].loadState) {
        return;
    }

    if (this->fileSlots[param1].loadState == 3) {
        switch (this->fileSlots[param1].flags) {
        case 1:
        case 4:
            DSE_SsdRemoveWaveData(this->fileSlots[param1].sequence);
            break;
        case 2:
            DSE_SsdStopEffectByDataID(this->fileSlots[param1].sequence);
            DSE_SsdRemoveWaveData(this->fileSlots[param1].bank);
            DSE_SsdRemoveEffectData(this->fileSlots[param1].sequence);
            break;
        case 3:
        case 5:
            DSE_SsdRemoveWaveData(this->fileSlots[param1].bank);
            DSE_SsdRemoveSequenceData(this->fileSlots[param1].sequence);
            break;
        }
    }

    if ((this->fileSlots[param1].flags != 4) && (this->fileSlots[param1].flags != 5)) {
        if (this->fileSlots[param1].loadState == 1) {
            void *data = this->fileSlots[param1].data;
            if (this->allocator->fileIO) {
                this->allocator->fileIO->close(data, FALSE);
            }
        }

        this->allocator->deallocate(this->fileSlots[param1].data);
        MI_CpuClear8(&this->fileSlots[param1], sizeof(this->fileSlots[param1]));
        this->fileSlots[param1].fileIdx = -1;
    } else {
        this->fileSlots[param1].loadState = 2;
        if (this->fileSlots[param1].flags == 4) {
            this->fileSlots[1].data = NULL;
        }
    }
}

int AudioPlayer::loadBgmFile(int param1, int param2)
{
    int v0 = this->FUN_0202c8e4(param1);
    if (v0 < 0) {
        return v0;
    }

    switch (this->fileSlots[v0].loadState) {
    case 1:
    case 2:
        void *data;

        if (param2 != this->fileSlots[v0].fileIdx) {
            data = this->fileSlots[v0].data;
            if (this->allocator->fileIO) {
                this->allocator->fileIO->close(data, FALSE);
            }
            /* fallthrough */
        case 0:
            this->fileSlots[v0].fileIdx = param2;
            int ret = this->loadSoundFile(param2, &this->fileSlots[v0].data, TRUE, param1, &this->fileSlots[v0].fileKey);
            if (ret <= 0) {
                return -1;
            }
            this->fileSlots[v0].loadState = 1;
        }
        break;
    }

    this->fileSlots[v0].flags = param1;

    return v0;
}

BOOL AudioPlayer::isFileSlotReady(int param1)
{
    switch (this->fileSlots[param1].loadState) {
    case 1:
        if (FileSystem::IsFileBusy(this->fileSlots[param1].fileKey)) {
            return FALSE;
        }
        this->fileSlots[param1].loadState = 2;
        break;
    case 2:
        break;
    case 3:
        return TRUE;
    default:
        return FALSE;
    }

    u8 *data;
    u32 *offsets;
    switch (this->fileSlots[param1].flags) {
    case 1:
    case 4:
        this->fileSlots[param1].sequence = DSE_SsdAddWaveData(this->fileSlots[param1].data, 0, NULL);
        break;
    case 2:
        offsets = reinterpret_cast<u32 *>(this->fileSlots[param1].data);
        data = reinterpret_cast<u8 *>(this->fileSlots[param1].data) + offsets[0];
        this->fileSlots[param1].sequence = DSE_SsdAddEffectData(data);
        data = reinterpret_cast<u8 *>(this->fileSlots[param1].data) + offsets[2];
        this->fileSlots[param1].bank = DSE_SsdAddWaveData(data, 0, NULL);
        break;
    case 3:
    case 5:
        offsets = reinterpret_cast<u32 *>(this->fileSlots[param1].data);
        data = reinterpret_cast<u8 *>(this->fileSlots[param1].data) + offsets[0];
        this->fileSlots[param1].sequence = DSE_SsdAddSequenceData(data);
        data = reinterpret_cast<u8 *>(this->fileSlots[param1].data) + offsets[2];
        this->fileSlots[param1].bank = DSE_SsdAddWaveData(data, 0, NULL);
        break;
    }

    this->fileSlots[param1].loadState = 3;

    return TRUE;
}

BOOL AudioPlayer::loadSeBankByIndexSync(int bank, int fileIndex)
{
    if (bank >= 2) {
        bank = 1;
    }

    sCurrentEffectBank = bank;

    if (fileIndex != this->fileSlots[this->effectSlots[bank].slotIdx].fileIdx) {
        if (this->effectSlots[bank].active) {
            this->unloadFileSlot(this->effectSlots[bank].slotIdx);
        }

        this->effectSlots[bank].slotIdx = this->loadBgmFileSync(2, fileIndex);
        if (this->effectSlots[bank].slotIdx < 0) {
            return FALSE;
        }
    }

    this->effectSlots[bank].active = 1;

    return TRUE;
}

BOOL AudioPlayer::loadSeBankSync(int bank, const char *name)
{
    char filename[128];

    STD_TSPrintf(filename, "%s.SEW", name);

    return this->loadSeBankByIndexSync(bank, FileSystem::FindFileIdx(sArcKey, filename));
}

BOOL AudioPlayer::loadSeBankByIndex(int bank, int fileIndex)
{
    if (bank >= 2) {
        bank = 1;
    }

    sCurrentEffectBank = bank;

    if (fileIndex != this->fileSlots[this->effectSlots[bank].slotIdx].fileIdx) {
        if (this->effectSlots[bank].active) {
            this->unloadFileSlot(this->effectSlots[bank].slotIdx);
        }

        this->effectSlots[bank].slotIdx = this->loadBgmFile(2, fileIndex);
        if (this->effectSlots[bank].slotIdx < 0) {
            return FALSE;
        }
    }

    this->effectSlots[bank].active = 1;

    return TRUE;
}

BOOL AudioPlayer::loadSeBank(int bank, const char *name)
{
    char filename[128];

    STD_TSPrintf(filename, "%s.SEW", name);

    return this->loadSeBankByIndex(bank, FileSystem::FindFileIdx(sArcKey, filename));
}

void AudioPlayer::unloadSeBank(int bank)
{
    if (bank >= 2) {
        bank = 1;
    }

    if (this->effectSlots[bank].active) {
        this->unloadFileSlot(this->effectSlots[bank].slotIdx);
        this->effectSlots[bank].active = 0;
    }
}

s32 AudioPlayer::FUN_0202cf40(int param1)
{
    int v0 = param1 >> 14;

    if (v0 >= 2) {
        v0 = 1;
    }

    return this->fileSlots[this->effectSlots[v0].slotIdx].sequence + ((u32)(param1 << 18) >> 2);
}

void AudioPlayer::playEffect(int param1)
{
    this->setPlayParamVolume((this->effectVolume * this->effetGain * this->unk258 >> 7) / 1000, 0);
    DSE_SsdPlayEffectParam(this->FUN_0202cf40(param1), 0, &this->playParam);
}

void AudioPlayer::stopEffect(int param1, u32 fadeTime)
{
    DSE_SsdStopEffect(this->FUN_0202cf40(param1), 0, fadeTime);
}

void AudioPlayer::stopAllEffects(u32 fadeTime)
{
    DSE_SsdStopEffectAll(fadeTime);
}

int AudioPlayer::isPlayingEffect(int param1)
{
    return DSE_SsdIsPlayEffect(this->FUN_0202cf40(param1), 0);
}

void AudioPlayer::setBgmSlotIdx(int param1, int param2)
{
    if (param2 != this->bgmChannel[param1].bgmIdx) {
        this->bgmChannel[param1].bgmIdx = param2;
        this->bgmChannel[param1].flags |= 0xC;
        if (param2 >= 0) {
            this->bgmChannel[param1].flags |= 0x10;
        }
    }
}

BOOL AudioPlayer::isBgmPlaying(int channel)
{
    if (this->bgmChannel[channel].flags & 0x10) {
        return FALSE;
    }

    if (this->bgmChannel[channel].stateFlags & 0x1) {
        return TRUE;
    }

    return FALSE;
}

void AudioPlayer::FUN_0202d08c(int param1)
{
    if (!this->bgmChannel[param1].stateFlags) {
        return;
    }

    s32 id = this->fileSlots[this->bgmChannel[param1].active].sequence;
    if (DSE_SsdIsPlaySequence(id) > 0) {
        DSE_SsdStopSequence(id, 0);
    }

    this->unloadFileSlot(this->bgmChannel[param1].active);
    this->bgmChannel[param1].active = -1;
    this->bgmChannel[param1].stateFlags &= 0xFFFC;
}

void AudioPlayer::startBgmSeq(int param1, s32 param2)
{
    this->bgmChannel[param1].flags &= 0xFFFB;
    this->bgmChannel[param1].flags |= 0x2;
    this->bgmChannel[param1].fadeTime = param2;
}

void AudioPlayer::resumeBgmSeq(int param1, s32 param2)
{
    this->bgmChannel[param1].flags &= 0xFFFB;
    this->bgmChannel[param1].flags |= 0x82;
    this->bgmChannel[param1].fadeTime = param2;
}

BOOL AudioPlayer::isSequencePlaying(int channel)
{
    if (this->bgmChannel[channel].stateFlags & 0x4) {
        return FALSE;
    }

    if ((this->bgmChannel[channel].stateFlags & 0x2) &&
        (DSE_SsdIsPlaySequence(this->fileSlots[this->bgmChannel[channel].active].sequence) > 0)) {
        return TRUE;
    }

    this->bgmChannel[channel].stateFlags &= 0xFFFD;

    return FALSE;
}

void AudioPlayer::fadeOutBgm(int param1, s32 param2)
{
    this->bgmChannel[param1].flags &= 0xFF7D;
    this->bgmChannel[param1].flags |= 0x4;
    this->bgmChannel[param1].fadeTime = param2;
}

void AudioPlayer::updateBgmChannels(void)
{
    s32 id;

    for (int i = 0; i < 2; i++) {
        id = this->fileSlots[this->bgmChannel[i].active].sequence;

        if (this->bgmChannel[i].flags & 0x4) {
            if (DSE_SsdIsPlaySequence(id) > 0) {
                DSE_SsdStopSequence(id, this->bgmChannel[i].fadeTime);
                this->bgmChannel[i].stateFlags |= 0x4;
                this->bgmChannel[i].stateFlags &= 0xFFFD;
            }
            this->bgmChannel[i].fadeTime = 0;
            this->bgmChannel[i].flags &= 0xFFFB;
        }
        if (this->bgmChannel[i].stateFlags & 0x4) {
            if (DSE_SsdIsPlaySequence(id) > 0) {
                break;
            }
            this->bgmChannel[i].stateFlags &= 0xFFFB;
        }
        if (this->bgmChannel[i].flags & 0x8) {
            if (this->bgmChannel[i].stateFlags & 0x1) {
                this->FUN_0202d08c(i);
            }
            this->bgmChannel[i].stateFlags &= 0xFFFE;
            this->bgmChannel[i].flags &= 0xFFF7;
        }
        if (this->bgmChannel[i].flags & 0x10) {
            this->bgmChannel[i].flags &= 0xFFEF;

            if (i == 0) {
                this->bgmChannel[i].active = this->loadBgmFile(5, this->bgmChannel[i].bgmIdx);
            } else {
                this->bgmChannel[i].active = this->loadBgmFile(3, this->bgmChannel[i].bgmIdx);
            }

            if (this->bgmChannel[i].active < 0) {
                continue;
            }

            this->bgmChannel[i].stateFlags |= 0x10;
            this->bgmChannel[i].flags |= 0x1;
        }
        if (this->bgmChannel[i].flags & 0x1) {
            if (!this->isFileSlotReady(this->bgmChannel[i].active)) {
                continue;
            }

            id = this->fileSlots[this->bgmChannel[i].active].sequence;

            this->bgmChannel[i].flags &= 0xFFFE;
            this->bgmChannel[i].stateFlags |= 0x1;
        }
        if (this->bgmChannel[i].flags & 0x2) {
            if (this->bgmChannel[i].stateFlags & 0x1) {
                if ((this->bgmChannel[i].stateFlags & 0x2) == FALSE) {
                    s8 v1 = 1;
                    if (this->bgmChannel[i].flags & 0x80) {
                        v1 = 0;
                    }
                    this->setPlayParamVolume(((this->bgmVolume * this->bgmGain * this->unk258) >> 7) / 1000,
                                             this->bgmChannel[i].fadeTime);
                    DSE_SsdPlaySequence(id, &this->playParam, v1);
                }
                this->bgmChannel[i].fadeTime = 0;
                this->bgmChannel[i].stateFlags |= 0x2;
            }
            this->bgmChannel[i].flags &= 0xFF7D;
        }
    }
}

BOOL AudioPlayer::openStream(int param1, const char *filename, s8 param3)
{
    FSFileID fileID;
    char path[32];

    STD_CopyString(path, "/data_iz/sound/");
    STD_ConcatenateString(path, filename);

    if (!FS_ConvertPathToFileID(&fileID, path)) {
        return FALSE;
    }

    if (STD_CompareString(this->streamParam[param1].name, filename) != 0) {
        this->requestStreamStop(param1);
    }

    STD_CopyString(this->streamParam[param1].name, filename);

    this->streamParam[param1].unk21 = param3;
    this->streamParam[param1].requestFlags |= 0x1;

    return TRUE;
}

void AudioPlayer::requestStreamStop(int channel)
{
    this->streamParam[channel].requestFlags |= 0xC;
}

void AudioPlayer::playStream(int param1, const char *filename)
{
    if ((!filename) || (this->openStream(param1, filename, 0))) {
        this->streamParam[param1].requestFlags |= 0x2;
    }
}

BOOL AudioPlayer::FUN_0202d5d4(int param1, int param2)
{
    u32 fps = gMoviePlayer.getVideoFps();

    if (param2 > 0) {
        if (DSE_SsdGetStreamSizeByTime(this->streamParam[param1].streamID, 1000) < 0x22140) {
            u32 time = ((u64)16777216000 * (gMoviePlayer.currentFrame + gMoviePlayer.unk198)) / fps;
            DSE_SsdSetStreamPlayPositionByTime(this->streamParam[param1].streamID, time);
        } else {
            u32 time = ((u64)16777216000 * (gMoviePlayer.currentFrame + gMoviePlayer.unk198)) / fps;
            time = (s32)time / 30;
            DSE_SsdSetStreamPlayPositionByTime(this->streamParam[param1].streamID, time);
        }
    } else {
        DSE_SsdSetStreamPlayPositionByTime(this->streamParam[param1].streamID, 0);
    }

    this->streamParam[param1].requestFlags |= 0x82;

    return TRUE;
}

BOOL AudioPlayer::isStreamPlaying(int stream)
{
    if (this->streamParam[stream].requestFlags & 0x4) {
        return FALSE;
    }

    if (this->streamParam[stream].playbackFlags & 0x2) {
        if (DSE_SsdIsPlayStream(this->streamParam[stream].streamID) > 0) {
            return TRUE;
        }
    }

    this->streamParam[stream].playbackFlags &= 0xFFFD;

    return FALSE;
}

BOOL AudioPlayer::FUN_0202d724(const char *name)
{
    for (int i = 0; i < 1; i++) {
        if (STD_CompareString(this->streamParam[i].name, name) == 0) {
            return this->isStreamPlaying(i);
        }
    }

    return FALSE;
}

void AudioPlayer::stopStream(int param1, s32 param2)
{
    this->streamParam[param1].unk2C = param2;
    this->streamParam[param1].requestFlags |= 0x4;
}

void AudioPlayer::FUN_0202d798(const char *name, s32 param2)
{
    for (int i = 0; i < 1; i++) {
        if (STD_CompareString(this->streamParam[i].name, name) == 0) {
            this->stopStream(i, param2);
            return;
        }
    }
}

void AudioPlayer::FUN_0202d7ec(void)
{
    s32 id;

    for (int i = 0; i < 1; i++) {
        id = this->streamParam[i].streamID;

        if (this->streamParam[i].playDelay) {
            this->streamParam[i].playDelay -= gDeltaTime;

            if (this->streamParam[i].playDelay < 0) {
                this->streamParam[i].playDelay = 0;
            }
        }

        if (this->streamParam[i].requestFlags & 0x4) {
            this->streamParam[i].requestFlags &= 0xFFFB;

            if (DSE_SsdIsPlayStream(id) > 0) {
                DSE_SsdStopStream(id, this->streamParam[i].unk2C);
            }

            this->streamParam[i].playbackFlags |= 0x4;
            this->streamParam[i].playbackFlags &= 0xFFFD;
            this->streamParam[i].unk2C = 0;
        }

        if (this->streamParam[i].playbackFlags & 0x4) {
            if (DSE_SsdIsPlayStream(id) > 0) {
                return;
            }

            this->streamParam[i].playbackFlags &= 0xFFFB;
            this->streamParam[i].playDelay = 0;
        }

        if ((this->streamParam[i].requestFlags & 0x8) && ((this->streamParam[i].playbackFlags & 0x4) == FALSE)) {
            if (this->streamParam[i].playbackFlags & 0x1) {
                DSE_SsdCloseStream(id);
                this->streamParam[i].playbackFlags |= 0x8;
            }

            this->streamParam[i].playbackFlags &= 0xFFDE;
            this->streamParam[i].requestFlags &= 0xFFF7;
        }

        if (this->streamParam[i].playbackFlags & 0x8) {
            if (DSE_SsdIsOpenStream(id) > 0) {
                return;
            }

            this->streamParam[i].playbackFlags &= 0xFFF7;
            this->streamParam[i].playDelay = 0;
        }

        if (this->streamParam[i].requestFlags & 0x1) {
            this->streamParam[i].requestFlags &= 0xFFFE;

            if ((this->streamParam[i].playbackFlags & 0x1) == FALSE) {
                char path[64];
                STD_CopyString(path, "/data_iz/sound/");
                STD_ConcatenateString(path, this->streamParam[i].name);

                DSE_SsdSetMonoToStereo(this->streamParam[i].unk21 != 0);

                this->streamParam[i].unk21 = 0;

                s32 newId = DSE_SsdOpenStreamByFile(path, 0x2000, 1);
                if (newId < 0) {
                    continue;
                }
                this->streamParam[i].streamID = newId;

                id = this->streamParam[i].streamID;
            }

            this->streamParam[i].playbackFlags |= 0x1;
        }

        if ((this->streamParam[i].requestFlags & 0x2) && (this->streamParam[i].playDelay == 0)) {
            if (this->streamParam[i].playbackFlags & 0x1) {
                if (DSE_SsdIsOpenStream(id) <= 0) {
                    return;
                }

                if ((this->streamParam[i].playbackFlags & 0x20) == FALSE) {
                    this->streamParam[i].playbackFlags |= 0x20;
                    return;
                }

                if (!this->isStreamPlaying(i)) {
                    int v0 = ((this->bgmVolume * this->bgmGain * this->unk258) >> 7) / 1000;
                    this->setPlayParamVolume(v0, this->streamParam[i].unk2C);
                    if ((this->streamParam[i].requestFlags & 0x80) == FALSE) {
                        DSE_SsdPlayStream(id, &this->playParam, TRUE);
                    } else {
                        DSE_SsdPlayStream(id, &this->playParam, FALSE);
                    }
                }
                this->streamParam[i].playbackFlags |= 2;
            }
            this->streamParam[i].requestFlags &= 0xFF7D;
        }

        if (this->streamParam[i].playbackFlags & 0x2) {
            if (DSE_SsdIsPlayStream(id) == 0) {
                this->requestStreamStop(i);
            }
        }
    }
}

void AudioPlayer::sleep(u32 msec)
{
    if ((this->streamParam[0].requestFlags | this->streamParam[0].playbackFlags) & 0x3) {
        if (DSE_SsdIsPlayStream(this->streamParam[0].streamID) != 0) {
            OS_Sleep(msec);
        }
    }
}

u32 AudioPlayer::getStreamStatus(int channel)
{
    u32 status = (this->streamParam[channel].playbackFlags | (this->streamParam[channel].requestFlags << 0x10));

    if (this->streamParam[channel].requestFlags & 0xC) {
        status = 0;
    }
    if (this->streamParam[channel].playbackFlags & 0xC) {
        status = 0;
    }

    return status;
}
