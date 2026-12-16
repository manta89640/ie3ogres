// clang-format off
#include "CommonScreen.hpp"

#include <nitro.h>

#include "graphics.hpp"
// clang-format on

BOOL CommonSubScreen::isBrightAdjusted(void)
{
    return Graphics::IsSubBrightAdjusted();
}

BOOL CommonSubScreen::isFading(void)
{
    return Graphics::IsSubFading();
}

void CommonSubScreen::fadeWhite(void)
{
    Graphics::FadeSubWhite(8);
}

void CommonSubScreen::fadeBlack(void)
{
    Graphics::FadeSubBlack(6);
}

void CommonSubScreen::fadeIn(void)
{
    Graphics::FadeInSub(6);
}

void CommonSubScreen::whiteOut(void)
{
    Graphics::WhiteOutSub();
}

void CommonSubScreen::blackOut(void)
{
    Graphics::BlackOutSub();
}

void CommonSubScreen::fadeUpdate(void)
{
    Graphics::UpdateScreenFade(ENGINE_SUB);
}

void CommonSubScreen::fadeReset(void)
{
    Graphics::ResetScreenFade(ENGINE_SUB);
}

void CommonSubScreen::updateTP(TPData *tp) {}

void CommonSubScreen::updateKeys(u16 pressed, u16 held) {}
