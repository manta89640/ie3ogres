"""Act script opcode names, argument specs and notes (docs/fork/act-script.md).

An argument spec is "name:kind" with an optional "?" (may be left out) or "..." (repeats). Kinds: int,
fixed, str, frames, unit, slot, var, ptr, cond, any, clip_camera, clip_effect, clip_ball, clip_player, code.
"""

GROUPS = ["flow", "expression", "script", "screen", "sprite", "sound", "message", "camera", "player", "ball", "effect", "match", "query", "other"]

OPCODES: dict[int, dict] = {}


def op(code: int, name: str, group: str, args: str = "", doc: str = "", expr: bool = False):
    OPCODES[code] = {"name": name, "group": group, "args": [a.strip() for a in args.split(",") if a.strip()],
                     "doc": doc, "expr": expr}


op(0x3001, "function", "flow", "index:int, number:int, param:int...", "Function header: number 0x1001 is the act entry point, 0x2000+n a subroutine; call args are copied into the listed locals.")
op(0x6001, "block_begin", "flow", "depth:int, partner:int", "Raw block start; the text form writes { instead.")
op(0x6002, "block_end", "flow", "depth:int, partner:int", "Raw block end; the text form writes } instead.")
op(0x6008, "if", "flow", "cond:cond", "Runs the next block when cond is nonzero; the condition is evaluated once.")
op(0x6009, "while", "flow", "cond:cond", "Repeats the next block while cond is nonzero.")
op(0x600A, "for", "flow", "var:ptr, init:int, limit:int, step:int", "for (*var = init; *var <= limit; *var += step), limit inclusive (>= when step < 0).")
op(0x600B, "switch", "flow", "value:int", "Jumps to the matching case in the next block, else default; cases fall through until break.")
op(0x600C, "else", "flow", "depth:int", "Follows an if block; `else N` then `if cond {` is else-if.")
op(0x600D, "case", "flow", "depth:int, value:int...", "Switch case label (depth = its own nesting depth).")
op(0x600E, "break", "flow", "depth:int", "Leaves the innermost while/for/switch/timeline/at_frame block (depth = its own nesting depth).")
op(0x600F, "continue", "flow", "depth:int", "Restarts the innermost while/for.")
op(0x6010, "return", "flow", "value:int", "Sets the return value and cancels every statement that has not started yet.")
op(0x6011, "default", "flow", "depth:int", "Switch default label.")
op(0x6012, "guard", "flow", "value:int...", "Right after a function header: that overload is used only when all values are nonzero.")
op(0x6013, "timeline", "flow", "start:frames", "Scene: starts a local clock and runs its at_frame children against it; blocks until all of them finish.")
op(0x6014, "at_frame", "flow", "frame:frames", "Inside a timeline: runs its block once the timeline clock reaches frame (1/60 s ticks); siblings run in parallel.")
op(0x6FFF, "native", "flow", "function:int, arg:any...", "Calls a native function pointer every frame (not used by act scripts).")

op(0x7001, "set", "expression", "var:ptr, value:int", "*var = value; waits for multi-frame queries in value.")
op(0x7002, "not", "expression", "a:int", "a == 0", True)
op(0x7003, "eq", "expression", "a:int, b:int", "a == b", True)
op(0x7004, "ne", "expression", "a:int, b:int", "a != b", True)
op(0x7005, "lt", "expression", "a:int, b:int", "a < b", True)
op(0x7006, "le", "expression", "a:int, b:int", "a <= b", True)
op(0x7007, "gt", "expression", "a:int, b:int", "a > b", True)
op(0x7008, "ge", "expression", "a:int, b:int", "a >= b", True)
op(0x7009, "add", "expression", "a:int, b:int", "a + b", True)
op(0x700A, "sub", "expression", "a:int, b:int", "a - b", True)
op(0x700B, "mul", "expression", "a:int, b:int", "a * b", True)
op(0x700C, "div", "expression", "a:int, b:int", "a / b, truncated", True)
op(0x700D, "mod", "expression", "a:int, b:int", "a % b", True)
op(0x700E, "or", "expression", "a:int, b:int...", "Bitwise OR of all arguments.", True)
op(0x700F, "and", "expression", "a:int, b:int...", "Bitwise AND of all arguments.", True)
op(0x7010, "rand", "expression", "min:int, max:int", "Random integer in [min, max].", True)
op(0x7011, "streq", "expression", "a:str, b:str", "String equality.", True)
op(0x7012, "int_to_fx", "expression", "a:int", "a << 12", True)
op(0x7013, "fx_to_int", "expression", "a:fixed", "a >> 12", True)

op(0x2003, "call_2003", "script", "arg:any...", "Runs the function with header number 0x2003 in this file and waits for it.")
op(0x2009, "call_2009", "script", "arg:any...", "Runs the function with header number 0x2009 in this file and waits for it.")
op(0x3002, "wait", "script", "frames:frames, keys:int?", "Waits frames ticks (1/60 s); a key in the mask ends it early; negative waits for a key.")
op(0x3003, "call_external", "script", "type:int, code:code, function:int, arg:any...", "Loads another script file, runs one of its functions and waits.")
op(0x30F0, "setup_begin", "script", "", "Sets the thread's setup flag (thread+0x290) around the name plate set-up.")
op(0x30F1, "setup_end", "script", "", "Clears the thread's setup flag.")

op(0x3004, "fade_in", "screen", "mode:int, duration:frames?", "Fades in (mode 0 both, 1 main, 2 sub screen; +0x10 from black, +0x20 from white); waits for the fade (8 frames when 0).")
op(0x3005, "fade_out", "screen", "mode:int, duration:frames?", "Fades out (mode 0 both, 1 main, 2 sub; +0x10 black, +0x20 white); waits for the fade.")
op(0x30FB, "nameplate_create", "screen", "style:int, unit:unit, command:int", "Builds the hissatsu name plate (move name and grade) for a unit's command.")
op(0x30FC, "nameplate_show", "screen", "visible:int", "Shows (1) or hides (0) the name plate.")
op(0x30FD, "nameplate_destroy", "screen", "", "Frees the name plate.")

op(0x3008, "load_sprite", "sprite", "slot:slot, file:str, cell:int?, vram:int?", "Loads a 2D sprite into slot 0..7 (mbv_*: hissatsu name banner, tcv_*, else pic3d/script/NAME.pac_); waits for the upload.")
op(0x3009, "free_sprite", "sprite", "slot:slot", "Frees a 2D sprite slot.")
op(0x300A, "set_sprite_pos", "sprite", "slot:slot, x:int, y:int", "Puts a sprite at screen pixels (x, y).")
op(0x300B, "move_sprite", "sprite", "slot:slot, x:int, y:int, frames:frames", "Moves a sprite linearly to (x, y) pixels over frames ticks; waits until it arrives.")
op(0x300C, "set_sprite_scale", "sprite", "slot:slot, sx:int, sy:int", "Sprite scale in percent.")
op(0x300E, "show_sprite", "sprite", "slot:slot, visible:int", "Shows or hides a sprite (waits for its upload).")
op(0x300F, "sprite_fullscreen", "sprite", "slot:slot", "Makes a sprite a 256x192 full-screen background.")

op(0x3011, "set_bgm", "sound", "channel:int, name:str, fade:int, mode:int", "Selects the next music track. Mode 1 skips waiting for playback.")
op(0x3012, "play_bgm", "sound", "channel:int, delay:frames, fade:int, mode:int", "Starts pending music. Mode 2 waits for current playback.")
op(0x3013, "stop_bgm", "sound", "channel:int, delay:frames, fade:int", "Stops BGM channel 0/1 after delay ticks with a fade (1000 or 1500 in the data).")
op(0x3014, "load_se_bank", "sound", "bank:int, name:str", "Loads NAME.SEW as sound-effect bank (2 -> the hissatsu bank); waits until it is ready.")
op(0x3015, "play_se", "sound", "bank:int, index:int, delay:frames?, interval:frames?, count:int?", "Plays sound effect index of bank (0 common, 2 the hissatsu .SEW) after delay, count times every interval ticks.")
op(0x30F2, "play_result_jingle", "sound", "", "Plays J06/J18/J19.SAD depending on the match result.")

op(0x3016, "stop_se", "sound", "bank:int, index:int", "Stops a previously scripted sound effect.")
op(0x3017, "play_stream", "sound", "slot:int, name:str, delay:frames, option:int", "Opens stream 0 and starts it after the delay.")
op(0x3018, "stop_stream", "sound", "slot:int, delay:frames, fade:int", "Stops the selected stream after the delay.")
op(0x304D, "separate_encounter_units", "match", "first:unit, second:unit", "Separates the two players after an encounter outside a scripted event.")
op(0x304E, "show_encounter_power", "match", "delay:frames?, mode:int?", "Displays the attacker and defender power values after the delay.")
op(0x304F, "advance_encounter_power", "match", "delay:frames?", "Advances the encounter power display to its next state.")
op(0x3050, "reset_encounter_power", "match", "delay:frames?", "Resets both encounter power panels.")
op(0x3051, "load_goal_scoreboard", "match", "", "Loads the goal scoreboard graphics.")
op(0x3052, "show_goal_scoreboard", "match", "delay:frames?", "Shows the goal scoreboard after the delay.")
op(0x3053, "update_goal_scoreboard", "match", "delay:frames?", "Advances the penalty turn and refreshes the displayed score.")
op(0x3054, "release_goal_scoreboard", "match", "delay:frames?", "Releases the goal scoreboard graphics.")
op(0x3056, "stage_goal", "match", "side:int, variant:int?", "Positions the stage at the goalkeeper. Side 1 selects the player team. Omitting the variant or using 0 hides the goal. Variant 1 keeps it and 2 to 4 load replacement models.")
op(0x3077, "apply_command_costs", "match", "command_type:int, delay:frames?", "Applies encounter, keeper, shooter or tactics costs after the delay.")
op(0x3078, "load_tp_gauge", "match", "target:int", "Prepares the TP gauge for a unit number, the player team (-1) or the opponent (-2).")
op(0x3079, "show_tp_gauge", "match", "delay:frames?", "Shows the TP gauge after the delay.")
op(0x3055, "wait_stream", "sound", "slot:int, delay:frames, option:int", "Waits for stream 0 to finish, then for the specified delay.")
op(0x3075, "resume_bgm", "sound", "channel:int, delay:frames, fade:int", "Resumes saved music on the selected channel.")
op(0x3089, "play_match_bgm", "sound", "sequence:int, stream:int, checkPrevious:int", "Requests P%02d on channel 0 and SR_%03d on channel 1 for nonzero IDs.")
op(0x308A, "play_previous_bgm", "sound", "channel:int, delay:frames", "Replays the previous track after the delay.")
op(0x309A, "unload_se_bank", "sound", "bank:int", "Releases the selected sound effect bank.")
op(0x3019, "open_message_with_speakers", "message", "name:str, settings:any...", "Opens a window and sets both speaker slots.")
op(0x301A, "open_unit_message", "message", "settings:any...", "Selects a speaker using unit data.")
op(0x301B, "open_portrait_message", "message", "settings:any...", "Configures a portrait for dialogue.")
op(0x301C, "open_message_window", "message", "settings:int...", "Opens the message window with six layout arguments.")
op(0x301D, "show_message", "message", "text:str, values:any...", "Formats text with substitutions and waits for message flag 2 to clear.")
op(0x301E, "close_message", "message", "", "Requests the end of the message and waits for the window.")
op(0x3057, "show_yes_no_choice", "message", "", "Displays a yes/no prompt and waits for selection.")
op(0x306B, "set_text_speed", "message", "preset:int", "Selects a text delay preset from -1 to 4.")
op(0x306C, "set_text_input_flags", "message", "mask:int", "Sets the selected input bits.")
op(0x306D, "clear_text_input_flags", "message", "mask:int", "Clears the selected input bits.")
op(0x308E, "show_picture_choice", "message", "first:int, second:int", "Displays a picture choice and waits for selection.")
op(0x3092, "hold_message", "message", "", "Holds the current message.")
op(0x301F, "create_player", "player", "unit:unit, sub:int, quality:int", "Creates a player model slot for a unit (quality 1 = ps* high-detail models).")
op(0x3020, "free_player", "player", "unit:unit, sub:int", "Releases a player model slot.")
op(0x3021, "set_player_pos", "player", "unit:unit, sub:int, x:fixed, y:fixed, z:fixed", "Puts a player at a world position.")
op(0x3022, "move_player", "player", "unit:unit, sub:int, x:fixed, y:fixed, z:fixed, frames:frames", "Moves a player linearly over frames ticks; waits until it arrives.")
op(0x3023, "set_player_rot_y", "player", "unit:unit, sub:int, angle:fixed, frames:frames?", "Turns a player to angle degrees (tweened over frames).")
op(0x3025, "load_player_motion", "player", "unit:unit, sub:int, unused:int?, act:code?", "Loads the unit's motion pac pcm<act><body type> (act defaults to set_act_code); waits for the load.")
op(0x3026, "play_player_clip", "player", "unit:unit, sub:int, clip:clip_player, end:int?", "Plays a motion clip by name; end 0 holds/chains, 1 loops. Waits for the clip end unless looping.")
op(0x30F3, "wait_chars_loaded", "player", "", "Completes once every active character model is loaded.")

op(0x3028, "wait_player_clip", "player", "unit:unit, sub:int", "Forces a wait using the same completion flags as play_player_clip.")
op(0x3083, "set_player_shadow", "player", "unit:unit, sub:int, enable:int", "Toggles the player model shadow.")
op(0x3084, "set_player_shadow_offset", "player", "unit:unit, sub:int, x:int, z:int", "Adjusts the player model shadow offset.")
op(0x3029, "load_ball", "ball", "slot:slot, model:int?", "Loads ball model ball%04d into a ball slot.")
op(0x302A, "free_ball", "ball", "slot:slot", "Releases a ball slot.")
op(0x302B, "set_ball_pos", "ball", "slot:slot, x:fixed, y:fixed, z:fixed", "Puts the ball at a world position.")
op(0x302D, "load_ball_motion", "ball", "slot:slot, unused:int?, act:code?", "Loads the ball clip pac bal<act><model>.")
op(0x302E, "play_ball_clip", "ball", "slot:slot, clip:clip_ball, end:int?", "Plays a ball clip by name; waits for the clip end unless looping.")

op(0x3031, "load_effect", "effect", "slot:slot, n:int, act:code?", "Loads effect eff<act*100+n> into an effect slot (act defaults to set_act_code; 0 with n 1..6 = shared effects).")
op(0x3032, "free_effect", "effect", "slot:slot", "Releases an effect slot.")
op(0x3033, "set_effect_pos", "effect", "slot:slot, x:fixed, y:fixed, z:fixed, frames:frames?", "Effect position (world units, or screen pixels in mode 4); tweened over frames.")
op(0x3035, "set_effect_rot", "effect", "slot:slot, rx:fixed, ry:fixed, rz:fixed, frames:frames?", "Effect rotation in degrees; tweened over frames.")
op(0x3037, "set_effect_scale", "effect", "slot:slot, scale:fixed, sy:fixed?, sz:fixed?", "Effect scale (uniform with one value).")
op(0x3038, "play_effect_clip", "effect", "slot:slot, clip:clip_effect, end:int?", "Plays an effect clip by name; end 2 plays once and holds, 1 loops. Waits for the clip end unless looping.")
op(0x303B, "set_effect_mode", "effect", "slot:slot, mode:int, unit:unit?, sub:int?, own_rot:int?, flip:int?", "Effect space: 0 hidden, 1 world, 2 camera-relative, 3 attached to a player, 4 screen pixels.")

op(0x3FFF, "load_item_icon", "other", "target:int, item:int", "Loads an item icon texture into a model (not used by act scripts).")

op(0x309C, "refresh_party", "script", "", "Rebuilds active party units.")
op(0x4002, "unit_nickname", "message", "unit:unit", "Returns the nickname from the thread's unit record for a %s substitution.", expr=True)
op(0x4099, "item_name", "message", "item:int", "Returns an item name for a %s substitution, or null if unavailable.", expr=True)
op(0x4016, "queue_game_mode", "script", "mode:int, eventCode:code?", "Queues the next mode (2 play, 3 adventure). A nonzero event code replaces slot 2.")
op(0x403D, "override_match_settings", "match", "field:int, opponent:int, rule:int", "Overrides the pending field, opponent and rule. Zero keeps the existing setting.")
op(0x4020, "first_choice_selected", "message", "", "Returns true when the dialogue cursor is on option zero.", expr=True)
op(0x4047, "load_script_slot", "script", "slot:int, code:code", "Requests a match in slot 1 or a story event in slot 2, 3 or 10.")
op(0x409C, "choice_index", "message", "", "Returns the signed dialogue cursor index.", expr=True)
op(0x4046, "apply_match_record", "match", "row:int", "Loads the zero-based games.json row, including its match script.")
op(0x40C0, "adjust_stamina_percent", "match", "unit:unit, percent:int, useMax:int", "Adds a percentage of current stamina, or maximum stamina when useMax is 1.")
op(0x40C1, "adjust_tp_percent", "match", "unit:unit, percent:int, useMax:int", "Adds a percentage of current TP, or maximum TP when useMax is 1.")
op(0x40D8, "format_caption", "script", "format:str, value:any...", "Formats a short string in a 20-byte buffer.", expr=True)
op(0x40DC, "match_end_rule", "query", "", "Returns the rule used in end-of-period event conditions.", expr=True)
op(0x40E8, "team_match_id", "query", "side:int", "Returns the match identifier for the player (1) or opponent (2).", expr=True)
op(0x412B, "apply_dungeon_match", "match", "", "Applies the current dungeon encounter's game record.")
op(0x4005, "camera_sequence_frames", "camera", "clip:clip_camera...", "Returns the total frame count of the camera clips.", expr=True)
op(0x4027, "current_map_name", "query", "", "Returns the current RPG map name for map comparisons and field lookup.", expr=True)
op(0x4029, "session_script_value", "query", "", "Reads the session byte cleared during mode setup.", expr=True)
op(0x402A, "return_zero", "query", "", "Evaluates its arguments and always returns zero.", expr=True)
op(0x4031, "unit_school", "query", "unit:unit", "Reads the saved school number for an active player or the base school number otherwise.", expr=True)
op(0x4040, "party_count", "query", "mode:int", "1 starters, 2 substitutes, 3 roster, 4 active outside roster, 16 companions, otherwise all active.", expr=True)
op(0x4041, "party_status", "query", "unit:unit", "0 absent, 1 starter, 2 substitute, 4 outside roster.", expr=True)
op(0x4042, "roster_count", "query", "", "Counts players on the user team roster.", expr=True)
op(0x4043, "companion_count", "query", "", "Counts the occupied companion slots on the player team.", expr=True)
op(0x4044, "has_companion", "query", "unit:unit", "Checks whether a unit occupies one of the four player companion slots.", expr=True)
op(0x4045, "party_actor_unit", "query", "slot:int", "Returns the map actor's unit number for slots 0 to 3 or extra slot 4. Returns zero if absent.", expr=True)
op(0x4070, "world_result_kind", "query", "", "Returns the RPG world result kind.", expr=True)
op(0x4071, "world_result_value", "query", "", "Returns the RPG world result value.", expr=True)
op(0x407A, "camera_rotation_x", "camera", "", "Returns the X rotation in fixed-point degrees.", expr=True)
op(0x407B, "camera_rotation_y", "camera", "", "Returns the Y rotation in fixed-point degrees.", expr=True)
op(0x409F, "set_bgm_gain", "sound", "gain:int", "Sets the unsigned 16-bit background music gain.")
op(0x40B7, "event_exists", "query", "code:code", "Checks the event archive index and then a loose event file.", expr=True)
op(0x40B8, "unlock_movie", "script", "movie:int", "Sets the movie flag using a one-based movie number.")
op(0x40BD, "unit_gender", "query", "unit:unit", "Returns 1 male, 2 female, 0 unspecified or -1 for a missing unit record.", expr=True)
op(0x40BE, "unlock_taisen_match", "match", "match:int, route:int, secondMask:int, battleFlag:int", "Sets the match bit in the selected route mask or sets battle result bit 1 when battleFlag is nonzero.")
op(0x40D2, "iz_type", "query", "", "Reads the IZ_TYPE configuration value.", expr=True)
op(0x40D3, "ignore_min_players", "match", "enabled:int", "Controls the minimum player count override.")
op(0x40DF, "set_unit_tp", "match", "unit:unit, tp:int, side:int?", "Sets current TP on the first matching unit. Side 1 player, 2 opponent, otherwise either.")
op(0x40E0, "unit_tp", "query", "unit:unit, side:int?", "Reads current TP, or zero when absent. Side 1 player, 2 opponent, otherwise either.", expr=True)
op(0x40E1, "command_tp_cost", "query", "unit:unit, command:int, base:int, side:int?", "Nonzero base selects the unmodified cost. Zero applies unit modifiers. Side 1 player, 2 opponent, otherwise either.", expr=True)
op(0x40E2, "map_field_id", "query", "map:str", "Looks up the match field ID for a map name.", expr=True)
op(0x4048, "unload_event", "script", "code:code", "Cancels a queued event or requests unloading by event code.")
op(0x404A, "unit_level", "query", "unit:unit", "Reads the active player's saved level or returns zero if absent.", expr=True)
op(0x4077, "assign_uniform_number", "match", "unit:unit, number:int", "Assigns the player's uniform number.")
op(0x408A, "set_companion_position", "script", "unit:unit, position:int", "Moves a companion to position 1 through 4, swapping occupied positions. Returns false if absent.", expr=True)
op(0x408C, "money", "query", "", "Reads the current money balance.", expr=True)
op(0x408E, "add_money", "script", "amount:int", "Adds a signed amount and clamps the balance to 0 through 999999.")
op(0x408F, "add_friendship_points", "script", "amount:int", "Adds a signed amount and clamps friendship points to 0 through 999999.")
op(0x4096, "team_average_level", "query", "", "Returns the player team's average level.", expr=True)

_BY_NAME = {entry["name"]: code for code, entry in OPCODES.items()}
assert len(_BY_NAME) == len(OPCODES), "duplicate mnemonic"
_BY_NAME["advance_set_piece_kick"] = 0x3077

# Former names still accepted by the parser, so `build.py reformat` can rewrite sources after a rename.
ALIASES: dict[str, int] = {}


def mnemonic(code: int) -> str:
    entry = OPCODES.get(code)
    return entry["name"] if entry else f"op_{code:04x}"


def opcode_of(name: str) -> int | None:
    if name in _BY_NAME:
        return _BY_NAME[name]
    if name in ALIASES:
        return ALIASES[name]
    if name.startswith("op_") and len(name) == 7:
        try:
            return int(name[3:], 16)
        except ValueError:
            return None
    return None


def catalog() -> dict:
    return {"groups": GROUPS, "ops": [{"op": code, **entry} for code, entry in sorted(OPCODES.items())]}
