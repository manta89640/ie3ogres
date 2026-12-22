// clang-format off
#include "CLogicThink.hpp"
// clang-format on

void CLogicThink::SetMinnaSortType(st_save_user *user, u8 sortType)
{
    user->minnaSortType = sortType;
}

void CLogicThink::SetPartyMemberMax(st_save_user *user, u8 maximum)
{
    user->partyMemberMax = maximum;
}

void CLogicThink::SetRouteBattleCount(st_save_user *user, u16 count)
{
    user->routeBattleCount = count;
}

void CLogicThink::SetPlayTime(st_save_user *user, u32 frames)
{
    const u32 maxFrames = 1000 * 60 * 60 * 60 - 1;
    user->playTime = frames > maxFrames ? maxFrames : frames;
}

void CLogicThink::SetSaveSlotIdx(st_save_user *user, u8 slot)
{
    user->saveSlotIdx = slot;
}

void CLogicThink::SetRightHand(st_save_user *user, u8 rightHand)
{
    user->rightHand = rightHand;
}

void CLogicThink::SetRpgTitleIdx(st_save_user *user, s8 idx)
{
    user->rpgTitleIdx = idx;
}
