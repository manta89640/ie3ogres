// clang-format off
#include "CMainAdventureScreenTaisenRule.hpp"
#include "TaisenRouteSprites.hpp"
#include <stdio.h>
// clang-format on

struct RuleSpriteNames
{
    char *names[12];
};

extern const RuleSpriteNames gRuleSpriteNames;
extern const char gRuleArchiveIndex[];
extern const char gRuleArchiveData[];
extern const char gRuleSpriteFormat[];

int CMainAdventureScreenTaisenRule::signal(int condition)
{
    this->condition = condition;
    return 0;
}

void CMainAdventureScreenTaisenRule::loadFiles()
{
    Archive::ReadNewUncompress(gRuleArchiveIndex, &files[0]);
    Archive::ReadNewUncompress(routePath, &files[1]);
}

#pragma opt_propagation off
#pragma opt_rotateloops off
void CMainAdventureScreenTaisenRule::loadSprites()
{
    RuleSpriteNames entries = gRuleSpriteNames;
    char name[64];
    char path[64];
    s32 offset;
    size_t size;
    sprintf(path, gRuleArchiveData);
    for (int i = 0; i < 12; ++i) {
        sprintf(name, gRuleSpriteFormat, entries.names[i]);
        if (Archive::SFPGetOffsetAndSize(name, static_cast<char *>(files[0].data), &offset, &size))
            sprites[i] = LoadRouteSheet(g3DPlaneCtrl, path, FALSE, offset, size);
    }
    copyRoute();
    releaseFiles(1);
}
#pragma opt_rotateloops reset
#pragma opt_propagation reset
