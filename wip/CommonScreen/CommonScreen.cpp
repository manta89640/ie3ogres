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

BOOL CommonScreen::vFUN_38()
{
    return FALSE;
}

BOOL CommonScreen::vFUN_34()
{
    return FALSE;
}

BOOL CommonScreen::vFUN_30()
{
    return FALSE;
}

BOOL CommonScreen::vFUN_2C()
{
    return TRUE;
}

void CommonScreen::vFUN_28() {}

void CommonScreen::vFUN_24() {}

BOOL CommonScreen::vFUN_14()
{
    return FALSE;
}
