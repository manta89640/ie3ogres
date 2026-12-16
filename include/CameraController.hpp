#pragma once

// clang-format off
#include <nitro.h>

#include "CCameraCtrl.hpp"
// clang-format on

/* 0x02059d9c */ void CameraController_setDefaultPerspective(void);
/* 0x02059e58 */ void CameraController_setRpgPerspective(void);
/* 0x02059fac */ void CameraController_update(CCameraCtrl *cameraCtrl, int delta);
