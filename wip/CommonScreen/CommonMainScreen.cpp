// clang-format off
#include "CommonScreen.hpp"

#include <nitro.h>

#include "graphics.hpp"
// clang-format on

BOOL CommonMainScreen::isBrightAdjusted(void)
{
    return Graphics::IsMainBrightAdjusted();
}

BOOL CommonMainScreen::isFading(void)
{
    return Graphics::IsMainFading();
}

void CommonMainScreen::fadeWhite(void)
{
    Graphics::FadeMainWhite(8);
}

void CommonMainScreen::fadeBlack(void)
{
    Graphics::FadeMainBlack(6);
}

void CommonMainScreen::fadeIn(void)
{
    Graphics::FadeInMain(6);
}

void CommonMainScreen::whiteOut(void)
{
    Graphics::WhiteOutMain();
}

void CommonMainScreen::blackOut(void)
{
    Graphics::BlackOutMain();
}

void CommonMainScreen::fadeUpdate(void)
{
    Graphics::UpdateScreenFade(ENGINE_MAIN);
}

void CommonMainScreen::fadeReset(void)
{
    Graphics::ResetScreenFade(ENGINE_MAIN);
}
