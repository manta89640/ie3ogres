// clang-format off
#include "CommonScreen.hpp"
// clang-format on

int CommonScreen::state(void)
{
    return -1;
}

int CommonScreen::signal(int arg)
{
    (void)arg;
    return -1;
}

int CommonScreen::transfer(void *arg)
{
    (void)arg;
    return -1;
}

BOOL CommonScreen::writeWirelessData(void)
{
    return FALSE;
}

BOOL CommonScreen::canSendWirelessData(void)
{
    return FALSE;
}

BOOL CommonScreen::receiveWirelessData(void)
{
    return FALSE;
}

BOOL CommonScreen::isWirelessSyncActive(void)
{
    return TRUE;
}

void CommonScreen::endWirelessSync(void)
{
}

void CommonScreen::startWirelessSync(void)
{
}

BOOL CommonScreen::isPaused(void)
{
    return FALSE;
}
