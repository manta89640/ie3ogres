"""Editor labels, enums and limits for every editable field (meanings from the asm readers, see docs/fork/game-data.md)."""

from pathlib import Path

LOGIC = Path(__file__).resolve().parents[2] / "files" / "data_iz" / "logic"

STAT_NAMES = [("shoot", "Kick"), ("dribble", "Body"), ("defense", "Guard"), ("pass", "Control"),
              ("speed", "Speed"), ("guts", "Guts"), ("luck", "Stamina")]


def _stat_schema():
    schema = []
    for key in ("gp", "tp"):
        schema += [{"name": f"{key}Lv1", "type": "u16"}, {"name": f"{key}Lv99", "type": "u16"},
                   {"name": f"{key}Curve", "type": "u8"}, {"name": f"{key}Reserved", "type": "u8[3]"}]
    for key, _ in STAT_NAMES:
        schema += [{"name": f"{key}Lv1", "type": "u8"}, {"name": f"{key}Lv99", "type": "u8"},
                   {"name": f"{key}Curve", "type": "u8"}, {"name": f"{key}Reserved", "type": "u8"}]
    for slot in range(4):
        schema += [{"name": f"learn{slot}Command", "type": "u16"}, {"name": f"learn{slot}Level", "type": "u8"},
                   {"name": f"learn{slot}Grade", "type": "u8"}]
    schema += [{"name": "statTotalCap", "type": "u16"},
               {"name": "shootRate", "type": "u8"}, {"name": "shootRateGrowth", "type": "s8"},
               {"name": "passRate", "type": "u8"}, {"name": "passRateGrowth", "type": "s8"},
               {"name": "skillRate", "type": "u8"}, {"name": "skillRateGrowth", "type": "s8"},
               {"name": "moveRate", "type": "u8"}, {"name": "reserved45", "type": "u8"},
               {"name": "limitBreakBit", "type": "u8"}, {"name": "reserved47", "type": "u8"}]
    return schema


UNITSTAT_PLAIN_SCHEMA = _stat_schema()

ELEMENTS = {0: "none", 1: "Wind 風", 2: "Wood 林", 3: "Fire 火", 4: "Earth 山"}
POSITIONS = {0: "none", 1: "GK", 2: "DF", 3: "MF", 4: "FW"}
CURVE_HELP = "status_up.json row; only rows 0-5 hold curves, 6-11 keep the Lv1 value"


def read_sjis_names(name, size):
    data = (LOGIC / name).read_bytes()
    return {i: data[o : o + size].split(b"\0", 1)[0].decode("cp932") or "-" for i, o in enumerate(range(0, len(data), size))}


def enums():
    return {
        "element": ELEMENTS,
        "position": POSITIONS,
        "gender": {0: "none", 1: "male", 2: "female"},
        "bodyType": {0: "normal (M)", 1: "large (L)", 2: "small (S)"},
        "roleType": {0: "none", 1: "trait 1", 2: "trait 2", 3: "trait 3", 4: "trait 4", 5: "trait 5"},
        "school": read_sjis_names("schinfo.dat", 32),
        "category": {0: "none / unused", 1: "basic dribble", 2: "basic block", 3: "basic shoot", 4: "basic catch",
                     5: "hissatsu dribble", 6: "hissatsu block", 7: "hissatsu shoot", 8: "hissatsu keeper",
                     9: "skill (passive)", 20: "system (pass, clear, PK)"},
        "catchType": {0: "catch", 1: "punching", 2: "punching 2"},
        "commandFlags": {0: "long shoot (ロング)", 1: "shoot block (SB, block move)", 2: "shoot block (SB, shoot move)",
                         3: "shoot chain (SC)"},
        "unitParam": {0: "none", 1: "unitNo", 10: "body type", 11: "position", 14: "has hissatsu (ID)",
                      15: "element", 16: "gender", 23: "max TP >=", 0x51: "unitNo in cmd_cond list"},
        "learnGrade": {0: "start (grade 0)", 2: "grade 2", 3: "grade 3", 5: "grade 5"},
        "aiCmdMode": ai_cmd_modes(),
        "rosterSlot": {0: "not in roster", **{i: f"{i} starter" if i <= 11 else f"{i} bench" for i in range(1, 17)}},
    }


def ai_cmd_modes():
    modes = {0: "use when TP allows", 1: "never"}
    for v in range(2, 14):
        stat = "TP" if (v - 2) // 3 % 2 == 0 else "ST"
        modes[v] = f"{stat} threshold {[30, 50, 80][(v - 2) % 3]}% (group {(v - 2) // 3})"
    for v in range(14, 24):
        modes[v] = f"match-time period rule {v - 14}"
    for v in range(24, 28):
        modes[v] = f"only vs {POSITIONS[v - 23]}"
    return modes


def num(key, label, group, lo, hi, **extra):
    return {"key": key, "label": label, "group": group, "type": "int", "min": lo, "max": hi} | extra


def enum(key, label, group, name, lo=0, hi=255, **extra):
    return {"key": key, "label": label, "group": group, "type": "enum", "enum": name, "min": lo, "max": hi} | extra


def text(key, label, group, size=None, **extra):
    return {"key": key, "label": label, "group": group, "type": "text", "bytes": size} | extra


def player_fields():
    g_id, g_look, g_attr, g_stat, g_ai = "Identity", "Appearance", "Attributes", "Growth (Lv1 -> Lv99)", "AI and limits"
    fields = [
        num("unitNo", "unitNo", g_id, 0, 0x0FFF, help="1..4095, unique; 0 marks an empty slot. Rows are kept sorted by unitNo."),
        text("fullname", "Full name", g_id, 27),
        text("nickname", "Nickname", g_id, 15),
        text("furiganaName", "Furigana", g_id, 31),
        text("description", "Description", g_id, None, multiline=True,
             help="[漢字/かな] is ruby; \\n breaks lines. Saved to unitbase.STR."),
        enum("schoolNo", "School", g_id, "school", 0, 63, help="schinfo.dat; 1 is the general recruit pool"),
        enum("schoolId", "School (uschool.dat)", g_id, "school", 0, 255, help="Usually equal to School"),
        num("faceNo", "3D/2D face", g_look, 0, 0xFFFF, help="face2d portrait faceNo*100+n and p?h/p?f head models"),
        num("bodyNo", "Body model", g_look, 0, 255),
        num("skinType", "Skin palette", g_look, 0, 15, help="0 = default; 1..15 palskin rows"),
        num("faceNo2D", "Overworld head sprite", g_look, 0, 0xFFFF),
        num("facePal2D", "Overworld head palette", g_look, 0, 0xFFFF),
        num("defaultWearNo", "Default kit (wearset row)", g_look, 0, 560),
        enum("bodyType", "Body type", g_look, "bodyType", 0, 2),
        enum("gender", "Gender", g_attr, "gender", 0, 2),
        num("age", "Age", g_attr, 0, 99, help="99 = unknown"),
        enum("position", "Position", g_attr, "position", 0, 7),
        enum("roleType", "Trait", g_attr, "roleType", 0, 31, help="low 5 bits of playerType; the search 'trait' filter"),
        enum("element", "Element", g_attr, "element", 0, 4),
        num("levelCurve", "EXP curve", g_attr, 0, 15, help="lvup_exp.json row (1..15; 0 only on empty rows)"),
        num("roleFlags", "Special param (0x5E)", g_attr, 0, 0xFFFF, help="Only set on 11 special players; meaning unknown"),
        num("positionFlags", "Recruit param (0x63)", g_attr, 0, 255, help="170..229 on recruitable players; meaning unknown"),
        num("clubFlags", "Club flags", g_attr, 0, 0xFFFF, hidden=True),
        num("recruitFlags", "Recruit flags", g_attr, 0, 255, hidden=True),
        num("extraFlags", "Extra flags", g_attr, 0, 255, hidden=True),
        num("gpLv1", "GP Lv1", g_stat, 0, 999), num("gpLv99", "GP Lv99", g_stat, 0, 999),
        num("gpCurve", "GP curve", g_stat, 0, 11, help=CURVE_HELP),
        num("tpLv1", "TP Lv1", g_stat, 0, 999), num("tpLv99", "TP Lv99", g_stat, 0, 999),
        num("tpCurve", "TP curve", g_stat, 0, 11, help=CURVE_HELP),
    ]
    for key, label in STAT_NAMES:
        fields += [num(f"{key}Lv1", f"{label} Lv1", g_stat, 0, 255), num(f"{key}Lv99", f"{label} Lv99", g_stat, 0, 255),
                   num(f"{key}Curve", f"{label} curve", g_stat, 0, 11, help=CURVE_HELP)]
    fields += [
        num("statTotalCap", "Training cap (sum of stats)", g_ai, 0, 0xFFFF, help="0 = no limit; +20 after the limit break"),
        num("limitBreakBit", "Limit-break flag bit", g_ai, 0, 255),
        num("shootRate", "AI shoot %", g_ai, 0, 100), num("passRate", "AI pass %", g_ai, 0, 100),
        num("skillRate", "AI skill %", g_ai, 0, 100), num("moveRate", "AI move %", g_ai, 0, 100),
        num("shootRateGrowth", "AI shoot %/level", g_ai, -128, 127, hidden=True),
        num("passRateGrowth", "AI pass %/level", g_ai, -128, 127, hidden=True),
        num("skillRateGrowth", "AI skill %/level", g_ai, -128, 127, hidden=True),
    ]
    for key in ("gpReserved", "tpReserved"):
        fields.append({"key": key, "label": key, "group": g_stat, "type": "list", "length": 3, "min": 0, "max": 255, "hidden": True})
    for key, _ in STAT_NAMES:
        fields.append(num(f"{key}Reserved", f"{key}Reserved", g_stat, 0, 255, hidden=True))
    fields += [num("reserved45", "reserved45", g_ai, 0, 255, hidden=True), num("reserved47", "reserved47", g_ai, 0, 255, hidden=True)]
    return fields


def learn_fields():
    fields = []
    for slot in range(4):
        fields += [
            {"key": f"learn{slot}Command", "label": "Hissatsu", "group": "Learn", "type": "ref", "ref": "command", "min": 0, "max": 511},
            num(f"learn{slot}Level", "Level", "Learn", 0, 100, help="1..99 learned at that level; 100 = by event only; 0 = empty"),
            enum(f"learn{slot}Grade", "Start grade", "Learn", "learnGrade", help="Initial use count = threshold of this grade"),
        ]
    return fields


def command_fields():
    g_main, g_cost, g_partner, g_misc = "Hissatsu", "Cost and power", "Partners and conditions", "Script and flags"
    return [
        text("name", "Name", g_main, 31),
        text("description", "Description", g_main, None, multiline=True, help="Saved to command.STR; [漢字/かな] is ruby"),
        enum("category", "Category", g_main, "category"),
        enum("element", "Element", g_main, "element", 0, 4),
        num("tpCost", "TP cost", g_cost, -32768, 32767),
        num("stCost", "Extra GP cost (x0.1)", g_cost, 0, 255),
        num("power", "Power / effect %", g_cost, 0, 255, help="Signed in the match power calc: keep <=127 for categories 5-8"),
        num("growthType", "Growth type", g_cost, 0, 255, help="lvup_command growthType (0 = no growth)"),
        enum("catchType", "Catch type", g_cost, "catchType", help="Keeper moves only"),
        {"key": "flags", "label": "Flags", "group": g_misc, "type": "flags", "enum": "commandFlags", "min": 0, "max": 255, "wide": True},
        num("conditionIdx", "Use condition (cmd_cond)", g_partner, 0, 63, help="0 = none"),
        num("partnerCount", "Partners", g_partner, 0, 2),
        enum("partner1Param", "Partner 1 condition", g_partner, "unitParam"),
        num("partner1Value", "Partner 1 value", g_partner, -32768, 32767),
        enum("partner2Param", "Partner 2 condition", g_partner, "unitParam"),
        num("partner2Value", "Partner 2 value", g_partner, -32768, 32767),
        num("actCode", "Act script code", g_misc, 0, 0xFFFFFFFF, help="act.pkb script that directs the move"),
        num("actCodeAlt", "Act script (shoot block / chain)", g_misc, 0, 0xFFFFFFFF),
        num("basicParam", "Basic move param", g_misc, 0, 255),
        {"key": "reserved02", "label": "reserved02", "group": g_misc, "type": "list", "length": 2, "min": 0, "max": 255, "hidden": True},
        num("reserved0E", "reserved0E", g_misc, 0, 255, hidden=True),
        {"key": "reserved15", "label": "reserved15", "group": g_misc, "type": "list", "length": 3, "min": 0, "max": 255, "hidden": True},
    ]


def team_fields():
    g_main, g_gear, g_ai = "Team", "Equipment", "AI rates"
    return [
        text("name", "Name", g_main, 31),
        num("teamNo", "teamNo (= code)", g_main, 0, 0xFFFF, hidden=True),
        num("fmtNormal", "Formation", g_main, 0, 0xFFFF, help="fmt.pkb code"),
        num("fmtMini", "4v4 formation", g_main, 0, 0xFFFF),
        num("wearNo", "Kit (wearset)", g_gear, 0, 0xFFFF),
        num("wearNoNext", "Next kit", g_gear, 0, 0xFFFF),
        num("teamNameNoNext", "Next name no.", g_main, 0, 0xFFFF),
        num("homeUniformFlg", "Home uniform flag", g_gear, 0, 255),
        num("emblemNo", "Emblem", g_gear, 0, 255),
        {"key": "captainUnitNo", "label": "Captain", "group": g_main, "type": "ref", "ref": "player", "min": 0, "max": 0xFFFF},
        num("defaultShoes", "Shoes (item ID)", g_gear, 0, 0xFFFF, help="0 = keep each player's"),
        num("defaultShoesGK", "GK shoes (item ID)", g_gear, 0, 0xFFFF),
        num("defaultGlove", "Glove (item ID)", g_gear, 0, 0xFFFF),
        num("shootRateCorrect", "Shoot rate +/-", g_ai, -128, 127),
        num("passRateCorrect", "Pass rate +/-", g_ai, -128, 127),
        num("skillRateCorrect", "Skill rate +/-", g_ai, -128, 127),
        num("moveRateCorrect", "Move rate +/-", g_ai, -128, 127),
        num("nameTerminator", "nameTerminator", g_main, 0, 255, hidden=True),
        {"key": "reserved", "label": "reserved", "group": g_main, "type": "list", "length": 6, "min": 0, "max": 255, "hidden": True},
    ]


def member_fields():
    return [
        num("unitNo", "Player", "Member", 0, 0x0FFF),
        enum("rosterSlot", "Slot", "Member", "rosterSlot", 0, 255, help="1-11 starters, 12-16 bench, 0 = not fielded"),
        num("uniformNo", "No.", "Member", 0, 255, help="Shirt number; 0 = pick a free one"),
        num("levelOffset", "Lv +", "Member", 0, 98, help="Added to the match's base level"),
        enum("aiCmdMode", "Hissatsu AI", "Member", "aiCmdMode", help="When the CPU uses this player's hissatsu"),
        num("reserved", "reserved", "Member", 0, 0xFFFF, hidden=True),
    ]


PLAYER_FIELDS = player_fields() + learn_fields()
COMMAND_FIELDS = command_fields()
TEAM_FIELDS = team_fields()
MEMBER_FIELDS = member_fields()

NOTES = {
    "learnset": "Four hissatsu per player (unitstat.dat). Level 100 means the move is unlocked by an event, not by levelling.",
    "roster": "The CPU side fields at most 16 players: keep slots 1-16 unique. Level = match base level + Lv +.",
}


def metadata():
    return {
        "playerFields": [f for f in PLAYER_FIELDS if not f["key"].startswith("learn")],
        "playerLearnFields": learn_fields(),
        "commandFields": COMMAND_FIELDS,
        "teamFields": TEAM_FIELDS,
        "memberFields": MEMBER_FIELDS,
        "enums": enums(),
        "notes": NOTES,
        "limits": {"maxUnitNo": 0x0FFF, "commandCount": 512, "maxRosterPlayers": 16, "saveFlagRows": 0xA40},
    }
