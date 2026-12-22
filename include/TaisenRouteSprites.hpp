#pragma once

#include "C3DPlaneCtrl.hpp"

#pragma opt_propagation off
static inline int LoadRouteSheet(C3DPlaneCtrl *planes, const char *path, BOOL async, s32 offset, size_t size)
{
    return planes->file.loadFromPath(5, path, async, false, true, NULL, offset, size);
}
#pragma opt_propagation reset
