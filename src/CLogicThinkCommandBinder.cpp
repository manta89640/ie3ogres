// clang-format off
#include "CLogicThink.hpp"
#include "GameData.hpp"
// clang-format on

static const unsigned CommandCount = sizeof(gGameData.saveGameData.cmd_binder) * 8;

void CLogicThink::markCommandSeen(int cmdId)
{
    if ((unsigned)cmdId < CommandCount) {
        gGameData.saveGameData.cmd_binder[cmdId / 8] |= 1 << (cmdId % 8);
    }
}

BOOL IsCommandSeen(int cmdId)
{
    if ((unsigned)cmdId >= CommandCount) {
        return FALSE;
    }
    return (gGameData.saveGameData.cmd_binder[cmdId / 8] >> (cmdId % 8)) & 1;
}
