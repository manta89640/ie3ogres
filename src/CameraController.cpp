// clang-format off
#include "CameraController.hpp"

#include "CConfig.hpp"

#include "init/arm9_init.hpp" // IWYU pragma: keep
// clang-format on

void CameraController::SetDefaultPerspective(void)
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
void CameraController::SetRpgPerspective(void)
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

void CameraController::Update(CCameraCtrl *cameraCtrl, int delta)
{
    cameraCtrl->applyPerspective();
    cameraCtrl->updateView(delta);
}

fx32 CCameraCtrl::spriteDistance(const VecFx32 &position) const
{
    const CameraTransform &view = cameras[cameraIdx].final;
    VecFx32 direction, offset, normal, correction;
    VEC_Subtract(&view.target, &view.pos, &direction);
    VEC_Subtract(&position, &view.pos, &offset);
    VEC_CrossProduct(&direction, &offset, &normal);
    VEC_CrossProduct(&direction, &normal, &correction);
    if (!correction.x && !correction.y && !correction.z) {
        return VEC_Distance(&view.pos, &view.target);
    }

    VEC_Normalize(&correction, &correction);
    VEC_Subtract(&view.pos, &position, &offset);
    fx32 distance = VEC_DotProduct(&correction, &offset);
    if (distance <= 0) return VEC_Distance(&view.pos, &view.target);

    correction.x = FX_Mul(correction.x, distance);
    correction.y = FX_Mul(correction.y, distance);
    correction.z = FX_Mul(correction.z, distance);
    VecFx32 projected;
    VEC_Add(&position, &correction, &projected);
    return VEC_Distance(&view.pos, &projected);
}
