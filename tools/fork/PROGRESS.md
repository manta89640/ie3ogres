# Decomp progress log (fork)

| date | TU (asm file) | result | commit / wip |
|------|---------------|--------|--------------|
| 2026-12-16 | commonscreen.s, commonsubscreen.s, commonmainscreen.s | wip: all methods match, CommonSubScreen D0/D1 placement unresolved | wip/CommonScreen |
| 2026-12-16 | cameracontroller.s (+ init/arm9_init_020874b0.s) | match (needs `#pragma opt_propagation off` on setRpgPerspective) | decompile CameraController.cpp |
