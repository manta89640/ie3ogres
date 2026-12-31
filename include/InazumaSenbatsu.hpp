#pragma once

namespace InazumaSenbatsu {

enum { Team = 684 };
enum Move {
    BigMoves = 61, Konshin = 77, Kanpeki = 83, DemonCut = 121, GrandQuake = 188, Mountain = 392, DeathBloom = 475
};

struct Training {
    u16 player;
    u16 first;
    u16 second;
};

inline void teach(st_unit_save &unit, int team)
{
    if (team != Team || !unit.teamIdx_) return;
    static const Training training[] = {
        {2421, Konshin, Kanpeki},
        {2264, Konshin, Kanpeki},
        {2835, Kanpeki, Mountain},
        {3223, BigMoves, Konshin},
        {2476, Kanpeki, GrandQuake},
        {3069, Konshin, Kanpeki},
        {3427, Konshin, Kanpeki},
        {3755, BigMoves, Kanpeki},
        {3312, BigMoves, Kanpeki},
        {3090, Konshin, Kanpeki},
        {3071, Konshin, Kanpeki},
        {2361, BigMoves, Kanpeki},
        {2463, BigMoves, Kanpeki},
        {3429, Konshin, Kanpeki},
        {3369, Kanpeki, DemonCut},
        {3231, Kanpeki, DeathBloom}
    };
    for (unsigned i = 0; i < sizeof(training) / sizeof(training[0]); ++i) {
        if (unit.unitNo == training[i].player) {
            unit.spCmd_[4] = training[i].first;
            unit.spCmd_[5] = training[i].second;
            return;
        }
    }
}

}
