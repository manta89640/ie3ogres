#!/usr/bin/env python3
"""Debug helper to teach any hissatsu to any player in files/data_iz/logic/unitstat.json.

Examples:
  .venv/bin/python tools/mods/teach_move.py --player とらまる --move デスブルーム
  .venv/bin/python tools/mods/teach_move.py --player 10 --move 474 --slot 0 --level 1 --min-tp 120
  .venv/bin/python tools/mods/teach_move.py --list-player 3001
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "editor"))

from gamedata import GameData  # noqa: E402


def _resolve_command(commands, move_spec):
    if isinstance(move_spec, int) or (isinstance(move_spec, str) and move_spec.isdigit()):
        cid = int(move_spec)
        if 0 <= cid < len(commands):
            return commands[cid]
        raise ValueError(f"command ID {cid} out of range")
    exact = [c for c in commands if c.get("name") == move_spec]
    if exact:
        return exact[0]
    partial = [c for c in commands if move_spec in (c.get("name") or "")]
    if len(partial) == 1:
        return partial[0]
    if len(partial) > 1:
        names = ", ".join(f"{c['id']}:{c['name']}" for c in partial[:8])
        raise ValueError(f"ambiguous move {move_spec!r}: {names}")
    raise ValueError(f"move {move_spec!r} not found")


def _resolve_player(players, player_spec):
    if isinstance(player_spec, int) or (isinstance(player_spec, str) and player_spec.isdigit()):
        uid = int(player_spec)
        for p in players:
            if p.get("unitNo") == uid:
                return p
        raise ValueError(f"player unitNo {uid} not found")
    for key in ("nickname", "fullname"):
        exact = [p for p in players if p.get("unitNo") and p.get(key) == player_spec]
        if exact:
            return exact[0]
    partial = [p for p in players if p.get("unitNo") and (
        player_spec in (p.get("nickname") or "") or player_spec in (p.get("fullname") or "")
    )]
    if len(partial) == 1:
        return partial[0]
    if len(partial) > 1:
        names = ", ".join(f"{p['unitNo']}:{p['nickname']}" for p in partial[:8])
        raise ValueError(f"ambiguous player {player_spec!r}: {names}")
    raise ValueError(f"player {player_spec!r} not found")


def teach_move(player_spec, move_spec, slot_idx=None, replace_cmd=None, level=1, min_tp=None):
    """Teach `move_spec` (ID or name) to `player_spec` (unitNo or name) and persist unitstat.json."""
    game = GameData()
    doc = game.load()
    cmd = _resolve_command(doc["commands"], move_spec)
    player = _resolve_player(doc["players"], player_spec)
    cmd_id = cmd["id"]

    # Pick target slot: explicit slot -> existing slot already holding cmd_id -> replace_cmd -> Lv100/empty -> slot 0
    if slot_idx is not None:
        if not (0 <= slot_idx < 4):
            raise ValueError(f"slot must be 0..3, got {slot_idx}")
        idx = slot_idx
    else:
        idx = next((i for i in range(4) if player[f"learn{i}Command"] == cmd_id), None)
        if idx is None and replace_cmd is not None:
            rep = _resolve_command(doc["commands"], replace_cmd)["id"]
            idx = next((i for i in range(4) if player[f"learn{i}Command"] == rep), None)
        if idx is None:
            idx = next((i for i in range(4) if player[f"learn{i}Command"] == 0), None)
        if idx is None:
            idx = next((i for i in range(4) if player[f"learn{i}Level"] >= 100), None)
        if idx is None:
            idx = 0

    prev_cmd = player[f"learn{idx}Command"]
    prev_lv = player[f"learn{idx}Level"]
    player[f"learn{idx}Command"] = cmd_id
    player[f"learn{idx}Level"] = level

    if min_tp is None and cmd.get("tpCost", 0) > 0:
        min_tp = max(cmd["tpCost"] + 30, 99)
    if min_tp is not None:
        if player["tpLv1"] < min_tp:
            player["tpLv1"] = min_tp
        if player["tpLv99"] < max(min_tp + 40, 150):
            player["tpLv99"] = max(min_tp + 40, 150)

    written = game.save(doc)
    return {
        "unitNo": player["unitNo"],
        "nickname": player["nickname"],
        "slot": idx,
        "prev_cmd": prev_cmd,
        "prev_lv": prev_lv,
        "cmd_id": cmd_id,
        "cmd_name": cmd["name"],
        "level": level,
        "written": written,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--player", help="player unitNo or Japanese nickname/fullname")
    parser.add_argument("--move", help="hissatsu command ID or Japanese name")
    parser.add_argument("--slot", type=int, default=None, help="learn slot 0..3 (default: auto)")
    parser.add_argument("--replace", default=None, help="existing move ID/name to replace")
    parser.add_argument("--level", type=int, default=1, help="learn level (default: 1)")
    parser.add_argument("--min-tp", type=int, default=None, help="minimum Lv1 TP to guarantee usability")
    parser.add_argument("--list-player", help="print a player's current 4 moves and exit")
    args = parser.parse_args()

    if args.list_player:
        game = GameData()
        doc = game.load()
        p = _resolve_player(doc["players"], args.list_player)
        cmds = {c["id"]: c["name"] for c in doc["commands"]}
        print(f"{p['unitNo']} {p['nickname']} (TP {p['tpLv1']}..{p['tpLv99']}):")
        for i in range(4):
            cid = p[f"learn{i}Command"]
            print(f"  slot {i}: {cid:3d} {cmds.get(cid, '')!r} (Lv {p[f'learn{i}Level']})")
        return

    if not args.player or not args.move:
        parser.error("--player and --move are required (or use --list-player)")
    res = teach_move(args.player, args.move, slot_idx=args.slot, replace_cmd=args.replace,
                     level=args.level, min_tp=args.min_tp)
    print(f"taught {res['cmd_name']} ({res['cmd_id']}) to {res['nickname']} ({res['unitNo']}) "
          f"in slot {res['slot']} at Lv{res['level']} (replaced {res['prev_cmd']} Lv{res['prev_lv']})")


if __name__ == "__main__":
    main()
