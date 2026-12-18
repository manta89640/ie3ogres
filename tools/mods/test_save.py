#!/usr/bin/env python3
"""A melonDS save that resumes at the start of chapter 1 with Inazuma Japan at a chosen level, full GP/TP and
each player's learned hissatsu set. Usage: test_save.py [--level N] [--data REPO] [--out FILE]."""

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import iesave  # noqa: E402

MOVE_SLOTS = 4


def stat_at(player, key, level, curves):
    lv1, lv99 = player[f"{key}Lv1"], player[f"{key}Lv99"]
    curve = curves[player[f"{key}Curve"]].get("curve") if player[f"{key}Curve"] < len(curves) else None
    if not curve:
        return lv1
    return lv1 + int((lv99 - lv1) * curve[max(0, min(98, level - 1))] / 100)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--level", type=int, default=50)
    parser.add_argument("--data", type=Path, default=HERE.parents[1], help="repo whose game data to read (e.g. the mod worktree)")
    parser.add_argument("--name", default="えんどう")
    parser.add_argument("--out", type=Path, default=Path("ie3ogre.jp.sav"))
    args = parser.parse_args()

    sys.path.insert(0, str(args.data / "tools" / "editor"))
    from gamedata import GameData  # noqa: E402

    players = {p["unitNo"]: p for p in GameData().load()["players"] if p.get("unitNo")}
    curves = json.loads((args.data / "files" / "data_iz" / "logic" / "status_up.json").read_text(encoding="utf-8"))["entries"]
    fields = iesave.chapter1_candidate(name=args.name, level=args.level)
    for i, unit in enumerate(iesave.CH1_LINEUP):
        player = players.get(unit)
        if not player:
            continue
        prefix = f"data.UnitData.unit_save[{i}]."
        fields[prefix + "st_current_"] = stat_at(player, "gp", args.level, curves)
        fields[prefix + "tp_current_"] = stat_at(player, "tp", args.level, curves)
        moves = [player[f"learn{k}Command"] for k in range(MOVE_SLOTS)
                 if player[f"learn{k}Command"] and player[f"learn{k}Level"] <= args.level]
        for k, move in enumerate(moves):
            fields[prefix + f"spCmd_[{k}]"] = move
    image = iesave.build(fields, cnt=1)
    problems = iesave.parse(image)["_problems"]
    if any(problems.values()):
        raise SystemExit(f"generated save fails its own checks: {problems}")
    args.out.write_bytes(image)
    gouenji = players.get(10)
    print(f"wrote {args.out} ({len(image)} bytes): chapter 1, Lv{args.level}; Gouenji's moves: "
          + ", ".join(str(m) for m in [gouenji[f'learn{k}Command'] for k in range(MOVE_SLOTS)] if m))


if __name__ == "__main__":
    main()
