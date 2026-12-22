#include <cassert>
#include <cstdint>

typedef std::uint16_t u16;
#include "ShootParticipants.hpp"

int main()
{
    const u16 kidou = 30, gouenji = 10, endou = 1;
    const u16 inazumaBreak[] = {gouenji, endou};
    const u16 twoPlayer[] = {gouenji, 0};
    const u16 solo[] = {0, 0};
    ShootParticipants shot;

    shot.record(kidou, inazumaBreak, false);
    assert(shot.contains(kidou));
    assert(shot.contains(gouenji));
    assert(shot.contains(endou));
    assert(!shot.contains(7));
    assert(!shot.contains(gouenji | 0x8000));

    shot.record(7, solo, true);
    assert(shot.contains(gouenji));
    assert(shot.contains(7));
    assert(!shot.contains(8));

    shot.record(8, solo, false);
    assert(!shot.contains(gouenji));
    assert(!shot.contains(kidou));
    assert(!shot.contains(7));

    shot.record(kidou, twoPlayer, true);
    assert(shot.contains(8));
    assert(shot.contains(gouenji));
    assert(!shot.contains(endou));
    assert(!shot.contains(0));

    const u16 awayPartners[] = {endou | 0x8000, gouenji | 0x8000};
    shot.record(kidou | 0x8000, awayPartners, false);
    assert(shot.contains(gouenji | 0x8000));
    assert(!shot.contains(gouenji));
}
