#pragma once

// clang-format off
#include "CSubPlayScreenEncount.hpp"
// clang-format on

class CSubPlayScreenShoot : public CSubPlayScreenEncount
{
public:
    CSubPlayScreenShoot(CScreenManager *manager) : CSubPlayScreenEncount(manager) {}
    virtual ~CSubPlayScreenShoot() {}
    /* ov116 0x02124d00 */ virtual void setupParticipants(void);
};
