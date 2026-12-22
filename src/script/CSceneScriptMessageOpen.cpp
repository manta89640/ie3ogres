// clang-format off
#include "CSceneScriptThread.hpp"
#include "CSceneDirection.hpp"
#include "CSceneScriptFileContext.hpp"
#include "CFileIO.hpp"
// clang-format on

BOOL CSceneScriptThread::scriptOpenMessageWithSpeakers(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    switch (event->state) {
    case 0:
        event->next = this->evaluateArguments(event, argv);
        this->direction->openMessageWindow(argv[0].c, argv[1].i, argv[2].i, argv[3].i, argv[4].i, argv[5].i,
                                           argv[6].i, argv[7].i, argv[8].i, argv[15].i);
        this->direction->setSpeaker(1, argv[9].c, NULL, NULL, argv[10].i, argv[11].i, 0);
        this->direction->setSpeaker(2, argv[12].c, NULL, NULL, argv[13].i, argv[14].i, 0);
        event->state++;
    case 1:
        if (!(this->direction->getMessageFlags() & 0x50)) {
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
