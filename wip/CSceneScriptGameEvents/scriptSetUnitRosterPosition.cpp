BOOL CSceneScriptThread::scriptSetUnitRosterPosition(SScriptEvent *event, s32 *result)
{
    UScriptVariable argv[32];
    MI_CpuFill8(argv, 0, sizeof(argv));
    event->next = this->evaluateArguments(event, argv);
    event->complete = 1;
    event->state++;
    int teamIdx = 1;
    if (argv[2].i != 2) {
        teamIdx = 0;
    }
    STeamRoster *roster = gLogicThink.getTeamRoster(teamIdx);
    u16 unitNo = argv[0].i;
    if (teamIdx == 1) {
        unitNo |= 0x8000;
    }
    int newPos = argv[1].i;
    int oldPos = roster->findUnitPosition(unitNo);
    if (oldPos == 0) {
        oldPos = roster->findEmptyPosition();
    }
    u16 otherNo = roster->getUnitNo(newPos - 1);
    gLogicThink.setUnitRosterPosition(teamIdx, unitNo, newPos, TRUE);
    Unit *unit = FindActiveUnitByNo(unitNo, FALSE);
    Unit *other = FindActiveUnitByNo(otherNo, FALSE);
    fx32 unitX, unitY;
    unitX = unitY = FX32_MIN;
    fx32 otherX = FX32_MIN;
    fx32 otherY = FX32_MIN;
    if (unit != NULL && unit->isOnField() && unit->fieldPresence != NULL) {
        unitX = unit->fieldPresence->pos.x;
        unitY = unit->fieldPresence->pos.y;
    }
    if (other != NULL && other->isOnField() && other->fieldPresence != NULL) {
        otherX = other->fieldPresence->pos.x;
        otherY = other->fieldPresence->pos.y;
    }
    if (unit != NULL && unit->thinkState != NULL) {
        if (newPos >= 1 && newPos <= 11) {
            gLogicThink.deployUnitToFieldByNo(unitNo, newPos, otherX, otherY);
        } else {
            gLogicThink.benchUnitByNo(unitNo, newPos);
        }
    }
    if (other != NULL && other->thinkState != NULL) {
        if (oldPos >= 1 && oldPos <= 11) {
            gLogicThink.deployUnitToFieldByNo(otherNo, oldPos, unitX, unitY);
        } else {
            gLogicThink.benchUnitByNo(otherNo, oldPos);
        }
    }
    if (gUtilGame != NULL) {
        gUtilGame->updateFieldUnits(TRUE, FALSE);
    }
    if (result != NULL) {
        *result = 1;
    }
    return TRUE;
}
