	.data
	.global gRoutePicturePath
gRoutePicturePath:
	.asciz "/data_iz/pic2d/menu/SMPractice.SPF_"
	.global gClearConditionPath
gClearConditionPath:
	.asciz "/data_iz/logic/ClearCondition.dat"
	.byte 0, 0
	.global gOpenConditionPath
gOpenConditionPath:
	.asciz "/data_iz/logic/OpenCondition.dat"
	.byte 0, 0, 0
	.global gRouteTitlePath
gRouteTitlePath:
	.asciz "/data_iz/logic/BattleRouteTitle.dat"
	.global gDefaultRouteTitleFormat
gDefaultRouteTitleFormat:
	.byte 0x25, 0x73, 0
	.byte 0
	.global gHiddenRouteTitle
gHiddenRouteTitle:
	.byte 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0
	.byte 0
	.global gRouteTitleFormat
gRouteTitleFormat:
	.byte 0x25, 0x73, 0
	.byte 0
	.global gHiddenClearCondition
gHiddenClearCondition:
	.byte 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0
	.byte 0
	.global gHiddenOpenCondition
gHiddenOpenCondition:
	.byte 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0x81, 0x48, 0
	.byte 0
