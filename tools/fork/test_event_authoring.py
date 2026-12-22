"""Exercise a new event, dialogue, game record and match script in a temporary directory."""

import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "files/data_iz"
sys.path.insert(0, str(ROOT / "tools"))
from editor.actscript import build
from ie3tools.table import encode_entries


def pack_copy(directory, kind, code, source):
    folder = directory / kind
    folder.mkdir()
    manifest = build.read_manifest(DATA / "script" / kind / "pack.json")
    filename = f"{kind}{code}.{kind}"
    manifest["entries"] = [{"code": code, "file": filename}]
    (folder / filename).write_text(source, encoding="utf-8")
    build.write_manifest(folder / "pack.json", manifest)
    script = folder / f"{kind}.pkb", folder / f"{kind}.pkh"
    text = folder / f"{kind}t.pkb", folder / f"{kind}t.pkh"
    build.compile_archive(folder / "pack.json", *script, ROOT / "build/tools/ie3tools/pack", None, *text)
    scripts = dict(build.read_archive(*script)[1])
    banks = dict(build.read_archive(*text)[1])
    return build.decompile_script(scripts[code], banks[code])


class EventAuthoringTest(unittest.TestCase):
    def test_match_display_opcodes(self):
        commands = [
            ("304d", "separate_encounter_units", " 1, 2"),
            ("304e", "show_encounter_power", " &"),
            ("304f", "advance_encounter_power", " 36 &"),
            ("3050", "reset_encounter_power", ""),
            ("3051", "load_goal_scoreboard", ""),
            ("3052", "show_goal_scoreboard", " &"),
            ("3053", "update_goal_scoreboard", " 70 &"),
            ("3054", "release_goal_scoreboard", ""),
            ("3056", "stage_goal", " 2, 3"),
            ("3077", "advance_set_piece_kick", " 2 &"),
            ("3078", "load_tp_gauge", " -1"),
            ("3079", "show_tp_gauge", ""),
        ]
        for code, name, args in commands:
            with self.subTest(name=name):
                raw = build.compile_source(f"op_{code}{args}\n")
                self.assertEqual(build.compile_source(f"{name}{args}\n"), raw)
                self.assertEqual(build.decompile_script(raw).strip(), name + args)

    def test_new_match(self):
        games = json.loads((DATA / "logic/games.json").read_text())
        rows = games["entries"]
        index = len(rows)
        record = dict(rows[36], matchId=65000, scriptCode=34999999, teamId=17, itemLevel=5)
        rows.append(record)
        encoded = encode_entries(games["schema"], rows)
        offset = index * 48
        self.assertEqual(len(encoded), offset + 48)
        self.assertEqual(struct.unpack_from("<H", encoded, offset)[0], 17)
        self.assertEqual(struct.unpack_from("<H", encoded, offset + 12)[0], 5)
        code = struct.unpack_from("<I", encoded, offset + 20)[0]
        self.assertEqual(code, record["scriptCode"])
        self.assertEqual(struct.unpack_from("<H", encoded, offset + 46)[0], 65000)

        event = (DATA / "script/eve/eve32010300.eve").read_text(encoding="utf-8")
        match = (DATA / "script/mch/mch34010036.mch").read_text(encoding="utf-8")
        event = event.replace("op_2023 36", f"op_2023 {index}").replace("なった！", "なったよ！", 1)
        line = 'show_message @"{試合|しあい}だ！", ""'
        match = match.replace("0x1003 {", f"0x1003 {{\n    {line}", 1)
        with tempfile.TemporaryDirectory() as tmp:
            story = pack_copy(Path(tmp), "eve", 32999999, event)
            opening = pack_copy(Path(tmp), "mch", code, match)
        self.assertIn(f"op_2023 {index}", story)
        self.assertIn("apply_match_record L32", story)
        self.assertIn("queue_game_mode 2", story)
        self.assertIn("if not(event_exists(F2))", story)
        self.assertIn("override_match_settings map_field_id(current_map_name()), 0, 0", opening)
        self.assertIn("なったよ！", story)
        self.assertIn("unit_nickname(L46)", story)
        self.assertIn("not(has_companion(L48))", story)
        self.assertIn("party_actor_unit(0)", story)
        self.assertIn("load_script_slot 2, G26", opening)
        self.assertIn(f"0x1003 {{\n    {line}", opening)


if __name__ == "__main__":
    unittest.main()
