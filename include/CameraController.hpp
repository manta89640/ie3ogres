#pragma once

// clang-format off
#include <nitro.h>

#include "CCameraCtrl.hpp"
// clang-format on

namespace CameraController
{

/* 0x02059d9c */ void SetDefaultPerspective(void);
/* 0x02059e58 */ void SetRpgPerspective(void);
/* 0x02059fac */ void Update(CCameraCtrl *cameraCtrl, int delta);

} /* namespace CameraController */
