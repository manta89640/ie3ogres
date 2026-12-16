// clang-format off
#include "CommonScreen.hpp"

#include <nitro.h>
// clang-format on

int CommonScreen::state(void)
{
    return -1;
}

int CommonScreen::signal(int arg)
{
    return -1;
}

int CommonScreen::transfer(void *arg)
{
    return -1;
}

BOOL CommonScreen::writeWirelessData()
{
    return FALSE;
}

BOOL CommonScreen::canSendWirelessData()
{
    return FALSE;
}

BOOL CommonScreen::receiveWirelessData()
{
    return FALSE;
}

BOOL CommonScreen::isWirelessSyncActive()
{
    return TRUE;
}

void CommonScreen::endWirelessSync() {}

void CommonScreen::startWirelessSync() {}

BOOL CommonScreen::vFUN_14()
{
    return FALSE;
}
