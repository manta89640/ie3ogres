#pragma once

#include "KanpekiNoDaishou.hpp"

namespace ShroudAcademy {

enum { Story = 669, Rematch = 672 };
enum Player {
    Reizen = 345, Koumyouji = 367, Sanada = 431, Urabe = 525, Akechi = 387, Shinma = 401, Akutagawa = 534,
    Denkou = 540, Kusanagi = 512, Kongou = 327, Fukikoshi = 451, Genbu = 305, Hiryuu = 593, Kanu = 487
};
enum Move {
    AngelBall = 471, KillerFields = 344, GrandQuake = 188, SouthernCrossCut = 339, SigmaZone = 375,
    BrainForce = 450, BunshinDeathZone = 463, ZealRocket = 449, FujinNoMai = 350, MaouTheHand = 428,
    NoEscape = 377, GenjuuStorm = 491, AirRide = 356, GodBreak = 303
};

struct Training {
    u16 player;
    u16 rematchMove;
};

inline void teach(st_unit_save &unit, int team, int level)
{
    if (team != Story && team != Rematch) {
        return;
    }
    static const Training training[] = {
        {Reizen, AngelBall},
        {Koumyouji, KillerFields},
        {Sanada, GrandQuake},
        {Urabe, SouthernCrossCut},
        {Akechi, SigmaZone},
        {Shinma, BrainForce},
        {Akutagawa, BunshinDeathZone},
        {Denkou, ZealRocket},
        {Kusanagi, FujinNoMai},
        {Kongou, MaouTheHand},
        {Fukikoshi, NoEscape},
        {Genbu, GenjuuStorm},
        {Hiryuu, AirRide},
        {Kanu, GodBreak}
    };
    for (unsigned i = 0; i < sizeof(training) / sizeof(training[0]); ++i) {
        if (unit.unitNo == training[i].player) {
            unit.spCmd_[4] = KanpekiNoDaishou::SkillId;
            if (team == Rematch && level == 99) {
                unit.spCmd_[5] = training[i].rematchMove;
            }
            return;
        }
    }
}

}
