// clang-format off
#include "CSceneScriptThread.hpp"

#include <nitro.h>

#include "audioplayer.hpp"
// clang-format on

extern const char gMatchBgmPattern[];
extern const char gMatchStreamPattern[];

BOOL CSceneScriptThread::scriptLoadSeBank(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];

    switch (event->state) {
    case 0:
        event->next = this->evaluateArgumentsClear(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        gAudioPlayer.loadSeBank(argv[0].i, argv[1].c);
        event->state++;
        break;
    case 1:
        if (gAudioPlayer.areSeBanksReady()) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptPlaySe(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        event->variable[0].i = (argv[0].i << 14) | argv[1].i;
        event->variable[1].i = argv[2].i;
        event->variable[3].i = argv[3].i;
        event->variable[4].i = argv[4].i;
        event->inst->id = 0x3015;
        if (event->variable[3].i == 0) {
            event->variable[4].i = 1;
        }
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        gAudioPlayer.playEffect(event->variable[0].i);
        event->variable[1].i = event->variable[3].i;
        event->variable[4].i--;
        if (event->variable[4].i == 0) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptStopSe(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    SScriptEvent *cur;
    s32 sound;
    int count = 0;
    switch (event->state) {
    case 0: {
        event->next = this->evaluateArguments(event, argv);
        sound = (argv[0].i << 14) | argv[1].i;
        cur = event;
        while (cur != NULL) {
            cur = this->findPreviousEventByID(cur, 0x3015);
            if (sound == 0) {
                continue;
            }
            if (argv[1].i != 0) {
                if (cur->variable[0].i == sound) {
                    gAudioPlayer.stopEffect(cur->variable[0].i, 0);
                    cur->complete = TRUE;
                    break;
                }
            } else {
                if (argv[0].i == cur->variable[0].i >> 14) {
                    gAudioPlayer.stopEffect(cur->variable[0].i, 0);
                }
                if (++count == this->eventCount) {
                    break;
                }
            }
        }
        event->state++;
        break;
    }
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptUnloadSeBank(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        gAudioPlayer.unloadSeBank(argv[0].i);
        event->state++;
        break;
    case 1:
        event->complete = TRUE;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetBgm(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];

    switch (event->state) {
    case 0:
        this->evaluateArgumentsClear(event, argv);
        if (this->skip && !this->runWhileSkipping) {
            break;
        }
        event->variable[0].i = argv[0].i;
        gAudioPlayer.setPendingBgm(event->variable[0].i, argv[1].c, argv[2].i + 1);
        gAudioPlayer.sleep(8);
        if (argv[3].i == 1) {
            event->complete = TRUE;
        } else if (argv[1].c[0] == '\0') {
            event->complete = TRUE;
        }
        event->state++;
        break;
    case 1:
        if (gAudioPlayer.isBgmPlaying(event->variable[0].i)) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptPlayBgm(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];

    switch (event->state) {
    case 0:
        this->evaluateArgumentsClear(event, argv);
        if (this->skip) {
            break;
        }
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->variable[2].i = argv[2].i;
        event->variable[3].i = argv[3].i;
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        if (event->variable[3].i == 2 && !gAudioPlayer.isBgmPlaying(event->variable[0].i)) {
            break;
        }
        {
            int fade = 0;
            if (event->variable[3].i == 1) {
                fade--;
            }
            gAudioPlayer.playPendingBgm(event->variable[0].i, fade, event->variable[2].i);
        }
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptResumeBgm(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (this->skip) {
            break;
        }
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->variable[2].i = argv[2].i;
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        gAudioPlayer.resumeSavedBgm(event->variable[0].i, event->variable[2].i);
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptStopBgm(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->variable[2].i = argv[2].i;
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        gAudioPlayer.stopBgm(event->variable[0].i, event->variable[2].i);
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptPlayMatchBgm(SScriptEvent *event, s32 *result)
{
    char name[32];
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        if (argv[2].i != 0 && gAudioPlayer.isPrevBgmCurrent(0)) {
            event->variable[0].i = TRUE;
        }
        if (argv[0].i != 0) {
            sprintf(name, gMatchBgmPattern, argv[0].i);
            gAudioPlayer.requestBgmByName(0, name, 0);
        }
        if (argv[1].i != 0) {
            sprintf(name, gMatchStreamPattern, argv[1].i);
            gAudioPlayer.requestBgmByName(1, name, 0);
        }
        if (event->variable[0].i) {
            gAudioPlayer.playPendingBgm(argv[0].i, 0, 0);
            gAudioPlayer.playPendingBgm(argv[1].i, 0, 0);
        }
        event->state++;
        break;
    case 1:
        if (gAudioPlayer.isBgmIdle()) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptPlayPrevBgm(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        gAudioPlayer.playPrevBgm(event->variable[0].i, 0, 0);
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptPlayStream(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = 0;
        event->variable[1].i = argv[2].i;
        gAudioPlayer.openStream(0, argv[1].c, argv[3].i);
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        gAudioPlayer.playStream(event->variable[0].i, NULL);
        event->state++;
    case 2:
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptStopStream(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = argv[0].i;
        event->variable[1].i = argv[1].i;
        event->variable[2].i = argv[2].i;
        event->state++;
    case 1:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i > 0) {
            break;
        }
        gAudioPlayer.stopStream(event->variable[0].i, event->variable[2].i);
        event->complete = TRUE;
        event->state++;
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptWaitStream(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));

    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        event->variable[0].i = 0;
        event->variable[1].i = argv[1].i;
        event->variable[2].i = argv[2].i;
        event->state++;
    case 1:
        if (gAudioPlayer.isStreamPlaying(event->variable[0].i)) {
            break;
        }
        event->state++;
    case 2:
        event->variable[1].i -= this->deltaTime;
        if (event->variable[1].i <= 0) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }

    if (result) {
        *result = event->complete;
    }

    return event->complete != 0;
}
