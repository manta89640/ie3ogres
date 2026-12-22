#pragma once

// clang-format off
#include "playscreen/CMainPlayScreenBase.hpp"
// clang-format on

struct SWirelessMatchPayload {
    u32 matchClockFrames;
    u32 matchTime;
    u8 syncState[0x1C];
    u32 goalTimeFrames;
    s16 scorerIdx;
    u8 scoringTeamIdx;
    u8 eventPad;
    s16 goalRecordHead;

    void initHeader(int syncType);
    void setMatchPhase(u8 phase);
    void writeSyncUnits(void);
    void applySyncUnits(void);
    u8 getMatchPhase(void);
    int getSyncType(void);
};

struct SWirelessMatchPacket {
    u8 headerBytes[2];
    u8 sceneId;
    u8 reserved;
    SWirelessMatchPayload payload;
};

struct SFieldEnvData {
    u8 envData[0xA8];
    s16 mapWidth;
    s16 mapHeight;
    s16 pitchWidth;
    s16 pitchHeight;
    u8 pitchSettings[0x0C];
    s16 pitchLeft;
    s16 pitchTop;
    u8 pitchPadding[4];
    s16 wallFlags;
    u16 clearColor;
    u16 passRange;
    u8 envMid[0x0A];
    fx32 fieldOrigin[2];
    fx32 fieldBounds[4];
    fx32 awayGoalBounds[4];
    fx32 homeGoalBounds[4];
    u8 envAreasMid[0x20];
    fx32 awayGoalArea[4];
    fx32 homeGoalArea[4];
    fx32 wallBounds[4];
    fx32 goalCenterPos[2][2];

    BOOL hasAnyPitchWall(void);
    BOOL hasPitchWall(int side);
};

extern SWirelessMatchPacket gWirelessSendPacket;
extern SFieldEnvData gFieldEnvData;

SWirelessMatchPacket *GetWirelessRecvPacket(int slot, int channel);

class CMainPlayScreenEvent3D : public CMainPlayScreenBase
{
public:
    virtual ~CMainPlayScreenEvent3D() {}
    virtual void updateKeys(u16 pressed, u16 held) {}
    virtual void updateTP(TPData *tp) {}
    virtual void init(void);
    virtual void update(BOOL param1);
    virtual void updateLate(void) {}
    virtual void close(void);
    virtual void startWirelessSync(void);
    virtual BOOL isWirelessSyncActive(void);
    virtual BOOL receiveWirelessData(void);
    virtual BOOL canSendWirelessData(void);
    virtual BOOL writeWirelessData(void);

    void applyReceivedSyncData(void);
    void buildSendSyncData(void);

private:
    u32 reservedState;
    u32 savedVisiblePlane;
};
