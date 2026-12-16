
	.include "/macros/function.inc"
	.include "/include/overlay66.inc"

	.data
	.global gTournamentPathFormat
gTournamentPathFormat:
	.asciz "%spic3d/script/tn%02d.pac_"
	.balign 4
	.global gTournamentDataDir
gTournamentDataDir:
	.asciz "/data_iz/"
