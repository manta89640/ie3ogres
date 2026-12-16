	.data
	.global sActSfpName
sActSfpName:
	.asciz "SPSAct.SPF_"
	.balign 4, 0
	.global sEmblemPkhName
sEmblemPkhName:
	.asciz "mgu_tu.pkh"
	.balign 4, 0
	.global sTeamNamePkhName
sTeamNamePkhName:
	.asciz "mgu_td.pkh"
	.balign 4, 0
	.global sHomeEmblemPkbName
sHomeEmblemPkbName:
	.asciz "mgu_tu.pkb"
	.balign 4, 0
	.global sHomeTeamNamePkbName
sHomeTeamNamePkbName:
	.asciz "mgu_td.pkb"
	.balign 4, 0
	.global sAwayEmblemPkbName
sAwayEmblemPkbName:
	.asciz "mgu_tu.pkb"
	.balign 4, 0
	.global sAwayTeamNamePkbName
sAwayTeamNamePkbName:
	.asciz "mgu_td.pkb"
	.balign 4, 0
	.global sActionTimerFmt
sActionTimerFmt:
	.asciz "%02d:%02d"
	.balign 4, 0
