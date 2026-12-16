#pragma once

#include <nitro.h>

class CWirelessUtil
{
public:
    int getLocalAid(void);
    u16 getConnectedAidBitmap(void);
    int getSignalLevel(void);
    void setSyncMode(int mode);
    void FUN_02047a10(void);

    u8 wirelessData[0x5C];
    u32 connectionRole;
    u8 rolePadding[4];
    u8 isHost;
};

extern CWirelessUtil gWirelessUtil;
