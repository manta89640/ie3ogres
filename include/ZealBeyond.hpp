#pragma once

#include "CNsbResourceMan.hpp"

namespace ZealBeyond
{
enum Appearance {
    AWAKENING = 73,
    BEYOND = 74
};

enum Material {
    RED_EYES = 0x200,
    WHITE_FACE = 0x400,
    WHITE_BODY = 0x800,
    WHITE_HAIR = 0x1000,
    MATERIAL_MASK = RED_EYES | WHITE_FACE | WHITE_BODY | WHITE_HAIR
};

void selectCasterFace(u16 faceNo);
void prepare(SNsbResource *resource);
void updateAppearance();
}
