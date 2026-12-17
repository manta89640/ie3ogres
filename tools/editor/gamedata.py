"""Loads the game's logic tables into editor records and writes them back in the converters' exact JSON format."""

import copy
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "ie3tools"))

import ieutil  # noqa: E402
import table  # noqa: E402

from fields import COMMAND_FIELDS, MEMBER_FIELDS, PLAYER_FIELDS, TEAM_FIELDS, UNITSTAT_PLAIN_SCHEMA  # noqa: E402
from jsonio import read_json, unencodable_chars, write_json_if_changed  # noqa: E402
from strslots import StrTable  # noqa: E402

LOGIC = ROOT / "files" / "data_iz" / "logic"
MAX_UNIT_NO = 0x0FFF
COMMAND_COUNT = 512
MAX_ROSTER_PLAYERS = 16
SAVE_FLAG_ROWS = 0xA40
UNIT_PARAM_HAS_COMMAND = 14


class ValidationError(Exception):
    pass


class GameData:
    def __init__(self, root: Path = ROOT):
        self.logic = root / "files" / "data_iz" / "logic"
        self.docs = {}

    def doc(self, name):
        if name not in self.docs:
            self.docs[name] = read_json(self.logic / name)
        return self.docs[name]

    def load(self):
        self.docs = {}
        players = self.load_players()
        commands = self.load_commands()
        teams = self.load_teams()
        return {
            "players": players,
            "emptyPlayer": next(copy.deepcopy(p) for p in reversed(players) if not p["unitNo"]),
            "blankCommand": blank_command(commands),
            "blankTeam": blank_team(teams),
            "emptyMember": {k: 0 for k in teams[0]["members"][0]},
            "unitChange": copy.deepcopy(self.doc("unitchange.json")["entries"]),
            "commandRefs": self.fixed_command_refs(),
            "teamRefs": self.fixed_team_refs(),
            "npcUnitNos": [e["unitNo"] for e in self.doc("unitno_npc.json")["entries"] if e["unitNo"]],
            "commands": commands,
            "teams": teams,
            "tactics": self.tactics_names(),
        }

    def tactics_names(self):
        names = StrTable(self.doc("tacticscmd.str.json"))
        return {i: names.text(row["nameStrIdx"]) for i, row in enumerate(self.doc("tacticscmd.json")["entries"])}

    def fixed_team_refs(self):
        refs = {}
        for i, game in enumerate(self.doc("games.json")["entries"]):
            refs.setdefault(game["teamId"], []).append(f"games.json entry {i} (match {game['matchId']})")
        for path in sorted(self.logic.glob("TournamentTeam*.dat")):
            data = path.read_bytes()
            for i in range(0, len(data) - 7, 8):
                code = struct.unpack_from("<H", data, i)[0]
                refs.setdefault(code, []).append(f"{path.name} entry {i // 8}")
        return refs

    def fixed_command_refs(self):
        refs = {}
        for cmd_id, row in enumerate(self.doc("command.json")["entries"]):
            for n in (1, 2):
                if row[f"partner{n}Param"] == UNIT_PARAM_HAS_COMMAND:
                    refs.setdefault(row[f"partner{n}Value"], []).append(f"hissatsu {cmd_id}: partner {n} must know it")
        for i, cond in enumerate(self.doc("cmd_cond.json")["entries"]):
            if cond["param2"] == UNIT_PARAM_HAS_COMMAND:
                values = [cond["extra"][k] | cond["extra"][k + 1] << 8 for k in range(0, 8, 2)]
                for value in set(values) - {0}:
                    refs.setdefault(value, []).append(f"cmd_cond.json entry {i} (use condition)")
        return refs

    def unitstat_codec(self):
        stored = table.parse_schema(self.doc("unitstat.json")["schema"])
        plain = table.parse_schema(UNITSTAT_PLAIN_SCHEMA)
        return stored, plain, table.record_size(stored)

    def load_players(self):
        base_rows = self.doc("unitbase.json")["entries"]
        stat_rows = self.doc("unitstat.json")["entries"]
        school_rows = self.doc("uschool.json")["entries"]
        descriptions = StrTable(self.doc("unitbase.str.json"))
        stored, plain, size = self.unitstat_codec()

        players = []
        for base, stat, school in zip(base_rows, stat_rows, school_rows, strict=True):
            raw = bytearray()
            table.encode_record(stored, stat, raw)
            player = {k: v for k, v in base.items() if k not in ("descriptionIdx", "playerType")}
            player["position"] = base["playerType"] >> 5
            player["roleType"] = base["playerType"] & 0x1F
            player["description"] = descriptions.text(base["descriptionIdx"])
            player["schoolId"] = school["schoolId"]
            player |= table.decode_record(plain, ieutil.decrypt_dat(bytes(raw), size), 0)
            players.append(player)
        return players

    def load_commands(self):
        names = StrTable(self.doc("command.str.json"))
        commands = []
        for cmd_id, row in enumerate(self.doc("command.json")["entries"]):
            command = {"id": cmd_id}
            command |= {k: v for k, v in row.items() if k not in ("nameStrIdx", "descStrIdx")}
            command["name"] = names.text(row["nameStrIdx"])
            command["description"] = names.text(row["descStrIdx"])
            commands.append(command)
        return commands

    def load_teams(self):
        return copy.deepcopy(self.doc("team.json")["entries"])

    def save(self, model) -> list[str]:
        self.docs = {}
        errors = validate(model)
        if errors:
            raise ValidationError(errors)
        written = []
        written += self.save_players(model["players"])
        written += self.save_commands(model["commands"])
        written += self.save_teams(model["teams"])
        return written

    def write(self, name, doc) -> list[str]:
        return [name] if write_json_if_changed(self.logic / name, doc) else []

    def save_simple(self, name, entries) -> list[str]:
        doc = self.doc(name)
        return self.write(name, {"schema": doc["schema"], "entries": entries})

    def save_players(self, players) -> list[str]:
        players = order_players(players)
        stored, plain, size = self.unitstat_codec()
        str_doc, slots = StrTable(self.doc("unitbase.str.json")).build([p["description"] for p in players])

        base_schema = self.doc("unitbase.json")["schema"]
        base_rows, stat_rows, school_rows, no_rows = [], [], [], []
        for player, slot in zip(players, slots):
            base = {f["name"]: player.get(f["name"]) for f in base_schema}
            base["descriptionIdx"] = slot
            base["playerType"] = player["position"] << 5 | player["roleType"]
            base_rows.append({f["name"]: base[f["name"]] for f in base_schema})
            raw = bytearray()
            table.encode_record(plain, player, raw)
            stat_rows.append(table.decode_record(stored, ieutil.encrypt_dat(bytes(raw), size), 0))
            school_rows.append({"schoolId": player["schoolId"]})
            no_rows.append({"unitNo": player["unitNo"]})

        written = []
        written += self.write("unitbase.json", {"schema": base_schema, "entries": base_rows})
        written += self.write("unitbase.str.json", str_doc)
        written += self.save_simple("unitstat.json", stat_rows)
        written += self.save_simple("uschool.json", school_rows)
        written += self.save_simple("unitno.json", no_rows)
        return written

    def save_commands(self, commands) -> list[str]:
        commands = sorted(commands, key=lambda c: c["id"])
        texts = [t for c in commands for t in (c["name"], c["description"])]
        str_doc, slots = StrTable(self.doc("command.str.json")).build(texts)

        schema = self.doc("command.json")["schema"]
        rows = []
        for i, command in enumerate(commands):
            row = {}
            for f in schema:
                if f["name"] == "nameStrIdx":
                    row["nameStrIdx"] = slots[2 * i]
                elif f["name"] == "descStrIdx":
                    row["descStrIdx"] = slots[2 * i + 1]
                else:
                    row[f["name"]] = command[f["name"]]
            rows.append(row)

        written = []
        written += self.write("command.json", {"schema": schema, "entries": rows})
        written += self.write("command.str.json", str_doc)
        return written

    def save_teams(self, teams) -> list[str]:
        doc = self.doc("team.json")
        entries = [{k: team[k] for k in ["code"] + [f["name"] for f in doc["schema"]]} for team in teams]
        for entry in entries:
            entry["teamNo"] = entry["code"]
        entries.sort(key=lambda t: t["code"])
        return self.write("team.json", doc | {"entries": entries})


def blank_command(commands):
    unused = next(c for c in commands if c["id"] and not c["name"] and not c["category"])
    return {k: v for k, v in copy.deepcopy(unused).items() if k != "id"}


def blank_team(teams):
    team = copy.deepcopy(teams[0])
    empty_member = {k: 0 for k in team["members"][0]}
    for key, value in team.items():
        if isinstance(value, int):
            team[key] = 0
        elif isinstance(value, list):
            team[key] = [copy.deepcopy(empty_member) if isinstance(v, dict) else 0 for v in value]
    team["name"] = ""
    return team


def order_players(players):
    """Row 0 is the unitNo 0 sentinel, then players sorted by unitNo (the game binary-searches unitno.dat),
    then the empty unitNo 0 rows."""
    sentinel = [p for p in players[:1] if p["unitNo"] == 0]
    rest = players[len(sentinel):]
    used = sorted((p for p in rest if p["unitNo"]), key=lambda p: p["unitNo"])
    empty = [p for p in rest if not p["unitNo"]]
    return sentinel + used + empty


def check_range(errors, where, value, spec):
    lo, hi = spec.get("min"), spec.get("max")
    if not isinstance(value, int) or isinstance(value, bool):
        errors.append(f"{where}: {spec['label']} must be an integer")
    elif (lo is not None and value < lo) or (hi is not None and value > hi):
        errors.append(f"{where}: {spec['label']} = {value} outside {lo}..{hi}")


def check_text(errors, where, value, spec):
    if not isinstance(value, str):
        errors.append(f"{where}: {spec['label']} must be text")
        return
    bad = unencodable_chars(value)
    if bad:
        errors.append(f"{where}: {spec['label']} has characters Shift-JIS cannot encode: {''.join(bad)}")
    elif spec.get("bytes") and len(value.encode("cp932")) > spec["bytes"]:
        errors.append(f"{where}: {spec['label']} is longer than {spec['bytes']} Shift-JIS bytes")


def check_record(errors, where, record, fields):
    for spec in fields:
        key = spec["key"]
        if key not in record:
            errors.append(f"{where}: missing {spec['label']}")
            continue
        value = record[key]
        if spec["type"] == "text":
            check_text(errors, where, value, spec)
        elif spec["type"] == "list":
            if not isinstance(value, list) or len(value) != spec["length"]:
                errors.append(f"{where}: {spec['label']} must have {spec['length']} values")
                continue
            for i, item in enumerate(value):
                check_range(errors, f"{where} {spec['label']}[{i}]", item, spec)
        else:
            check_range(errors, where, value, spec)


def validate(model) -> list[str]:
    errors = []
    seen = set()
    npc = set(model.get("npcUnitNos", []))
    for i, player in enumerate(model["players"]):
        where = f"player row {i} ({player.get('fullname', '?')})"
        check_record(errors, where, player, PLAYER_FIELDS)
        unit_no = player.get("unitNo", 0)
        if unit_no:
            if unit_no in seen:
                errors.append(f"{where}: unitNo {unit_no} is used twice")
            if unit_no in npc:
                errors.append(f"{where}: unitNo {unit_no} is already an NPC unitNo")
            seen.add(unit_no)

    rows = len(model["players"])
    if rows > SAVE_FLAG_ROWS:
        errors.append(f"{rows} player rows; save-file flags only cover {SAVE_FLAG_ROWS}")
    if model["players"] and model["players"][0].get("unitNo"):
        errors.append("player row 0 must stay the unitNo 0 sentinel")

    if len(model["commands"]) != COMMAND_COUNT:
        errors.append(f"the command table must keep exactly {COMMAND_COUNT} entries (the game caps IDs at 0x200)")
    for command in model["commands"]:
        check_record(errors, f"command {command.get('id')} ({command.get('name', '?')})", command, COMMAND_FIELDS)

    codes = set()
    for team in model["teams"]:
        where = f"team {team.get('code')} ({team.get('name', '?')})"
        check_record(errors, where, team, TEAM_FIELDS)
        if team.get("code") in codes:
            errors.append(f"{where}: team code used twice")
        codes.add(team.get("code"))
        members = team.get("members", [])
        for m, member in enumerate(members):
            check_record(errors, f"{where} roster entry {m + 1}", member, MEMBER_FIELDS)
        fielded = [m for m in members if m.get("unitNo")]
        if len(fielded) > MAX_ROSTER_PLAYERS:
            errors.append(f"{where}: {len(fielded)} players; the CPU side loads at most {MAX_ROSTER_PLAYERS}")
        slots = [m["rosterSlot"] for m in fielded if m.get("rosterSlot")]
        if len(slots) != len(set(slots)):
            errors.append(f"{where}: two players share a roster slot")
        if not 0 <= team.get("code", -1) <= 0xFFFF:
            errors.append(f"{where}: team code must be 0..65535")
    return errors
