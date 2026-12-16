#pragma once

// clang-format off
#include "CSubPlayScreenEncount.hpp"
// clang-format on

class CSubPlayScreenAntiShoot : public CSubPlayScreenEncount
{
public:
    CSubPlayScreenAntiShoot(CScreenManager *manager) : CSubPlayScreenEncount(manager) {}
    virtual ~CSubPlayScreenAntiShoot() {}
    /* ov117 0x02124d00 */ virtual void setupParticipants(void);
};
