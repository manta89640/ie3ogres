#pragma once

// clang-format off
#include <nitro.h>
// clang-format on

struct SMapIcon {
    u8 kind;
    s16 x, y;
};

struct SLeaderTransition {
    u8 parameters[0x38];
};

struct SMapLeaderTransitions {
    u8 mapData[0x4364];
    SLeaderTransition transitions[1];
};

class CRpgWorld
{
public:
    void setMapCameraMode(u8 mode);
    void setMapCameraOption(u8 option);
    int getMapCameraOption();
    void setPlaceEvent(int place, int eventCode);
    int getEnteredPlace();
    void setAdventureMode(int mode);
    void setMapTransitionMode(int mode);
    void setMapCameraAngle(fx32 angle);
    void setMapCameraDistance(fx32 distance);
    int getInteractionUnit();
    int getInteractionInstance();
    int getInteractionCode();
    void setMapEncounterOption(int option);
    int registerEncounterUnit(int unit, int chance, int slot, int flags);
    void enableRandomEncounters(int enabled);
    void setEncounterTableIndex(u8 index);
    void loadEncounterTable(u8 index);
    int chooseEncounterMatch(int group);
    void addMapNotice(int type, int unit);
    void removeMapNotice(int type);
    void setMapNoticeFlag(int enabled, int bit);
    void setMapTracking(int mode);
    void setMapCameraControl(int control);
    void prepareMapWarp(const char *map, int entrance, fx32 x, fx32 y, fx32 z, fx32 angle);
    void setDestinationMap(const char *map, int place);
    void setLeaderActor(int actor);
    void setPlaceRange(int first, int last, int eventCode);
    void clearPlaceRange(int first, int last);
    SMapIcon *getMapIcons();
    SMapLeaderTransitions *getLeaderTransitions();
    void setPendingJoinUnit(int unitNo, int level);
    void getPendingJoinUnit(int *unitNo, int *level);
    BOOL pollMapReady(BOOL keep);
    void notifyEventEnd(void);
    void getScriptResult(int *kind, int *value);
    void setScriptResult(int kind, int value);
    const char *getCurrentMapName(void);
    char *setCaptionText(const char *text);
};

extern CRpgWorld gRpgWorld;
