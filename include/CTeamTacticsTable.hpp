#pragma once

#include "cnvdat.h"

class CTeamTacticsTable : public st_save_user
{
public:
    void setBinderTeamOpen(int teamIdx, BOOL open);
    void setBinderSchoolOpen(int schoolIdx, BOOL open);
    void setFieldUsableWc(int fieldIdx, BOOL usable);
};

extern CTeamTacticsTable gTeamTacticsTable;
