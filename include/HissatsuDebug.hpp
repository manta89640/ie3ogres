#pragma once

#include <nitro.h>

#include "HissatsuDebugConfig.hpp"

class CScreenManager;

#ifdef ENABLE_HISSATSU_DEBUG

extern SHissatsuDebugConfig gHissatsuDebugConfig;

namespace HissatsuDebug
{
BOOL isActive(void);
BOOL handleGlobalKeys(u16 pressed, u16 held);
void onMenuInit(CScreenManager *manager);
void onMenuUpdate(CScreenManager *manager);
void onEvent3DUpdate(CScreenManager *manager);
} // namespace HissatsuDebug

#endif
