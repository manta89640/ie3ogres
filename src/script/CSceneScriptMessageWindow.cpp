// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
#include "CSceneScriptFileContext.hpp"
#include "CFileIO.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptOpenMessageWindow(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->openMessageWindow(NULL, 0, 0, argv[0].i, argv[1].i, argv[2].i, argv[3].i, argv[4].i, argv[5].i, 0);
        event->state++;
    case 1:
        if (!(this->direction->getMessageFlags() & 0x40)) {
            if (event->wait) {
                this->direction->setMessageOpen(TRUE);
            }
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptSetTextInputFlags(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->setTextInputFlags((s8)argv[0].i);
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptClearTextInputFlags(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->clearTextInputFlags((s8)argv[0].i);
        event->state++;
    case 1:
        event->complete = TRUE;
        event->state++;
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}

BOOL CSceneScriptThread::scriptCloseMessage(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->requestTextEnd(0);
        event->state++;
    case 1:
        if (!this->direction->getMessageFlags() ||
            ((this->direction->getMessageFlags() & 0x80) && (this->direction->getMessageFlags() & 0x20))) {
            event->complete = TRUE;
            event->state++;
        }
        break;
    }
    if (result != NULL) {
        *result = event->complete;
    }
    return event->complete != 0;
}
