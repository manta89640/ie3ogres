// clang-format off
#include "CameraController.hpp"

#include "CConfig.hpp"

#include "init/arm9_init.hpp" // IWYU pragma: keep
// clang-format on

void CameraController_setDefaultPerspective(void)
{
    fx32 far = FX32_CONST(gConfig.getParam("FARCLIP_LENGTH"));
    if (far == 0) {
        far = 0x01001000;
    }
    gCameraCtrl->setPerspective(0x536, 0xF21, 0x1555, FX32_ONE, far + FX32_ONE);
}

// `near` has to stay in a register (mov r4, #0x1000 before the first call):
// copy propagation must not fold it.
#pragma opt_propagation off
void CameraController_setRpgPerspective(void)
{
    fx32 near = FX32_ONE;
    fx32 far  = FX32_CONST(gConfig.getParam("RPG_FARCLIP_LENGTH"));
    if (far == 0) {
        far = 0x01001000;
    }

    fx32 fovySin, fovyCos;
    int fovy = gConfig.getParam("RPG_FOVY");
    if (fovy == 0) {
        fovySin = 0x800;
        fovyCos = 0xDDB;
    } else {
        u16 idx = FX_DEG_TO_IDX(FX32_CONST(fovy));
        fovySin = FX_SinIdx(idx);
        fovyCos = FX_CosIdx(idx);
    }
    gCameraCtrl->setPerspective(fovySin, fovyCos, 0x1555, near, far + near);
}
#pragma opt_propagation reset

void CameraController_update(CCameraCtrl *cameraCtrl, int delta)
{
    cameraCtrl->applyPerspective();
    cameraCtrl->FUN_ov16_020f74dc(delta);
}
