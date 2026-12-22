# Event script opcodes: flow, script calls, screen and sprites

Handlers are `CSceneScriptThread` members in `src/script/CSceneScriptThreadCommands.cpp`.
Every handler is called once per frame until it sets `event->complete`; `state` is its step
counter, `variable[]` its per-event scratch. Opcode categories: `1xxx`/`2xxx` call a function
of the same file (`event_1xxx_2xxx`), `3xxx` commands, `4xxx` queries, `6xxx` flow, `7xxx`
expressions (`event_6xxx`, `event_7xxx` are switches; `event_3xxx`/`event_4xxx` index
pointer-to-member tables, still asm).

## Flow (6xxx)
| Op | Handler | Args | Behaviour |
|---|---|---|---|
| 6001 | scriptBlockBegin | depth, partner | Links the block to its `6002` (variable[3]); depth in variable[0]. |
| 6002 | scriptBlockEnd | depth, partner | Loops back to its `while`/`for` owner while its condition holds (resets the body's events); clears labels deeper than `depth`. |
| 6008 | scriptIf | cond | Runs the next block when cond != 0, else marks it complete. |
| 6009 | scriptWhile | cond | Re-evaluated each time the block end loops back. |
| 600A | scriptFor | ptr, init, limit, step | `*ptr = init - step` once, then `*ptr += step` per pass; inclusive limit (`<` when step < 0). |
| 600B | scriptSwitch | value | Jumps to the first matching `case` at its depth, else `default`, else skips the block. |
| 600C | scriptElse | depth | Skips its block when the preceding `if` was taken. |
| 600D | scriptCase | depth, value... | True when the enclosing switch value is one of the values. |
| 600E | scriptBreak | depth | Leaves the innermost while/for/switch/timeline/at_frame. |
| 600F | scriptContinue | depth | Restarts the innermost while/for. |
| 6010 | scriptReturn | value | Sets the thread return value and cancels every event not yet started. |
| 6011 | scriptDefault | depth | Switch default label. |
| 6012 | scriptGuard | value... | Result 1 when every value is nonzero (overload guard). |
| 6013 | scriptTimeline | start | Waits until the thread clock reaches `start`, then runs its children against a nested clock. |
| 6014 | scriptAtFrame | frame | Inside a timeline: runs its block once the clock reaches `frame`; siblings run in parallel. |
| 6FFF | scriptNative | func, args... | Calls the native function pointer `func(event)` every frame. |

## Script calls
| Op | Handler | Args | Behaviour |
|---|---|---|---|
| 1xxx/2xxx | event_1xxx_2xxx | args... | Runs the function with that header number in the same file on a sub-thread and waits. |
| 3003 | scriptCallExternal | type, code, function, args... | Loads script (type, code) into slot 11, runs `function`, waits, unloads. |
| 3095 | scriptStartFunctionSlot | slot (13..15), code, loops | Loads script `code` into `slot` and starts its `0x2000` function as a background function slot. |
| 3097 | scriptNoOperation | - | Completes immediately. |

## Screen, scenes and movies
| Op | Handler | Args | Behaviour |
|---|---|---|---|
| 3002 | scriptWait | frames, keys? | Waits `frames` ticks; a held key in `keys` ends it; negative frames wait for a key (default mask 0x2F0F). Skipped while skipping. |
| 3004 | scriptFadeIn | mode, frames? | `CSceneDirection::fadeIn`, default 8 frames; waits for the fade. |
| 3005 | scriptFadeOut | mode, frames? | Same for fade out. |
| 3006 | scriptSwitchSceneBlack | which | Fades the main screen to black and switches to saved scene `which`; waits. |
| 3010 | scriptPlayMovie | name, keepScene | Switches to the movie scene (unless keepScene), plays `name`, restores the scene. |
| 3070 | scriptDebugPrint | fmt, args... | Formats `SCRIPT PRINT[ %s ]` and drops it (debug build only printed it). |
| 307B | scriptInitFieldSprites | - | Re-creates the field sprites (`initField(0x40, TRUE)`) and waits for the load. |
| 307C | scriptFinalizeFieldSprites | - | Releases the field sprites. |
| 307D | scriptReturnToPlayScene | - | In match mode, queues the return to the play scene. |
| 307E | scriptRequestScreen | screen, param | Opens a menu/screen through the scene director (sets `gSceneParams.scriptScreenActive`) and waits for it to close. |
| 3085 | scriptWaitMapTransition | - | Waits for the RPG world map-ready flag. |
| 3086 | scriptWaitScreenRequest | - | Waits until a requested screen has closed. |
| 309B | scriptWaitBrightness | screen | Meant to wait for brightness on both/main/sub; the original zeroes `screen` first, so it always checks both. |

## 2D sprites (slots 0..7)
| Op | Handler | Args | Behaviour |
|---|---|---|---|
| 3008 | scriptLoadSprite | slot, file, cell?, vram? | Loads a sprite and waits for the upload. |
| 3009 | scriptFreeSprite | slot | Frees it. |
| 300A/300B | scriptMoveSprite | slot, x, y, frames, mode | Moves to (x, y) over frames (0 when skipping); waits. |
| 300C | scriptSetSpriteScale | slot, sx, sy | Scale in percent. |
| 300D | scriptSetSpriteDepth | slot, depth | Plane depth. |
| 300E | scriptShowSprite | slot, visible | Waits until the sprite is uploaded. |
| 300F | scriptSpriteFullscreen | slot | Makes it a 256x192 background once uploaded. |
| 306A | scriptFadeSpriteAlpha | slot, from, to, frames | Alpha tween (snaps when skipping); waits. |
| 3087 | scriptSetSpriteAnchor | slot, ax, ay | Anchor in percent. |
| 3088 | scriptMoveSpriteToUnit | slot, unit, sub, x, y, z, frames | Moves the sprite to a unit's screen position plus offset; waits. |
