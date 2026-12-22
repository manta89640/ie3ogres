// clang-format off
#include "CMainAdventureScreenTaisenRoute.hpp"
#include "C3DPlaneCtrl.hpp"
// clang-format on

#pragma opt_rotateloops off
BOOL CMainAdventureScreenTaisenRoute::spritesReady()
{
    for (unsigned i = 0; i < 38; ++i) {
        if (sprites[i] && g3DPlaneCtrl->file.tryFinalize(sprites[i]))
            return FALSE;
    }
    for (unsigned i = 0; i < 33; ++i) {
        if (nodeSprites[i] && g3DPlaneCtrl->file.tryFinalize(nodeSprites[i]))
            return FALSE;
    }
    return TRUE;
}

#pragma optimization_level 2
#pragma opt_propagation off
void CMainAdventureScreenTaisenRoute::uploadSprites()
{
    unsigned i;
    for (i = 0; i < 38; ++i) {
        if (sprites[i] && !g3DPlaneCtrl->file.isInVram(sprites[i])) {
            int key = sprites[i];
            g3DPlaneCtrl->file.loadToVram(key, 0, 0);
        }
    }
    for (i = 0; i < 33; ++i) {
        if (nodeSprites[i] && !g3DPlaneCtrl->file.tryFinalize(nodeSprites[i])) {
            int key = nodeSprites[i];
            if (g3DPlaneCtrl->file.isInVram(key))
                continue;
            g3DPlaneCtrl->convertTilesToTex(nodeSprites[i], 4, GX_TEXFMT_PLTT16);
            int texture = nodeSprites[i];
            g3DPlaneCtrl->file.loadToVram(texture, 0, 0);
        }
    }
}

#pragma opt_propagation reset
#pragma optimization_level reset
#pragma opt_rotateloops reset
