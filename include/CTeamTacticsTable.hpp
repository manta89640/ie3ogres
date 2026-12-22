#pragma once

#include <nitro.h>

class CTeamTacticsTable
{
public:
    void setBinderTeamOpen(int teamIdx, BOOL open);
    void setBinderSchoolOpen(int schoolIdx, BOOL open);
    void setFieldUsableWc(int fieldIdx, BOOL usable);
};

extern CTeamTacticsTable gTeamTacticsTable;
