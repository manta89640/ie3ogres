#pragma once

#include <nitro.h>

struct SDungeonCell {
    u8 doors;
    u8 depth;
    u16 flags;
};

struct SDungeonCourseHeader {
    u8 width;
    u8 height;
    u8 pathLength;
    u8 roomCount;
    u8 treasureRoomCount;
    u8 reserved[11];
    u16 matchTableId;
    u16 treasureTableId;
};

struct SDungeonPos {
    int x;
    int y;
};

struct SDungeonCourse {
    SDungeonCourseHeader header;
    u16 treasureItemId;
    u16 treasureItemCount;
    u8 reserved[12];
    SDungeonCell cells[16][16];
    SDungeonPos startPos;
    SDungeonPos goalPos;
    SDungeonPos curPos;
    u8 courseType;
    u8 width;
    u8 height;
    u8 pathLength;
    u8 roomCount;
};

struct SDungeonMatchEntry {
    u16 weight;
    u16 unitNo;
    u16 gameId;
    u16 reserved;
};

struct SDungeonTreasureEntry {
    u16 weight;
    u16 itemId;
    u16 itemCount;
};

class CDungeonManager
{
public:
    CDungeonManager();
    void startCourse(int courseType);
    void releaseCourse(void);
    SDungeonCourse *getCourse(void);
    void moveDirection(int dir);
    void selectRoomMatch(void);
    u16 selectMatchCaptainUnit(void);
    u16 getCurrentGameId(void);
    void selectRoomTreasure(void);
    BOOL buildMainPath(int *dirCounts, int x, int y, int enterDir, int step);
    void expandBranchRooms(void);
    void assignRoomEvents(void);

    SDungeonCourse *course;
    SDungeonMatchEntry matchEntries[32];
    SDungeonTreasureEntry treasureEntries[8];
    s16 selectedMatchIdx;
};

extern CDungeonManager *gDungeonManager;
