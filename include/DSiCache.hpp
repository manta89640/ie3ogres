#pragma once

#include <nitro.h>

namespace DSiCache
{
void Init();
BOOL Read(FSFile *file, void *dest, s32 size);
}
