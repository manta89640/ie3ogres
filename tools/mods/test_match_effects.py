"""Exercise real command battles in melonDS, including the transition back to the field."""

import argparse
import json
import struct
from pathlib import Path
from tempfile import TemporaryDirectory

from ingame_capture import ROOT, OpeningMatchReplay, play_opening_match
from test_mod_save import opening_fixture

# Command, base act, number of local effect packs used by the normal block.
BLOCKS = ((480, 109860, 2), (479, 109870, 3), (482, 109840, 3),
          (478, 109880, 3), (488, 109770, 3), (491, 109740, 3))


def tap(core, x, y, wait):
    for _ in range(4):
        core.frame(0, (x, y))
    core.run(wait)


def ready_effects(core, manager, world_only=True):
    slots = core.u32(manager + 20)
    return {core.u32(s) for s in range(slots, slots + core.u32(manager + 12) * 60, 60)
            if core.u8(s + 11) == 3 and (not world_only or core.u8(s + 10) == 1)}


def main_heap(core, allocator):
    chunk = core.u32(allocator + 40)
    end = chunk + core.u32(allocator + 60)
    free = []
    while chunk:
        size, following = core.u32(chunk + 4), core.u32(chunk + 12)
        assert chunk + 16 + size == (following or end), "Broken main heap chain"
        if not core.u8(chunk):
            free.append(size)
        chunk = following
    return sum(free), max(free, default=0)


def select_block(core, command):
    manager = core.u32(core.address("gActiveUnitMan"))
    slots = core.u32(manager + 8)
    defender = core.u32(slots + 4)
    save = core.u32(defender + 0x68)
    assert core.u16(save + 0x38) == 482
    struct.pack_into("<H", core.mv, save - 0x02000000 + 0x38, command)

    # Bring the second defender into the challenge as the opponent receives the pass.
    for i in range(12):
        core.frame(0, (int(175 - 79*i/11), int(62 + 92*i/11)))
    core.run(335)
    buttons = core.video()[354*1024:380*1024]
    assert buttons.count(bytes((146, 146, 56, 255))) > 1500, "Missing command buttons"
    tap(core, 129, 177, 50)
    choices = core.video()[354*1024:380*1024]
    assert choices.count(bytes((162, 81, 32, 255))) > 300, "Missing move selection"
    return save + 0x36


def check_block(core, command, act, count):
    tp_address = select_block(core, command)
    initial_tp = core.u16(tp_address)
    tap(core, 42, 174, 36)

    effects = core.u32(core.address("g3DGameEffect"))
    allocator = core.address("gAllocator")
    expected = {act*100 + i for i in range(1, count + 1)}
    core.run(80)
    clock = core.address("gGameData")
    step = core.u16(core.address("gMatchFrameTimer") + 0xC0)
    # A loading stall can precede back-to-back updates. Wait for two regular cycles.
    updates = []
    for _ in range(12):
        previous = core.u32(clock + 4)
        core.run(1)
        updates.append(core.u32(clock + 4) != previous)
        if updates[-4:] == [True, False, True, False]:
            break
    else:
        raise AssertionError(f"{command} did not settle into half-rate updates")
    start = [core.u32(clock + offset) for offset in (0, 4)]
    core.run(120)
    elapsed = [core.u32(clock + offset) - value for offset, value in zip((0, 4), start)]
    assert elapsed == [60 * step * 4 // 5] * 2, (command, "hissatsu clock", elapsed)
    # Castle Wall hides its first world effect until a later camera cut.
    ready = ready_effects(core, effects, world_only=False)
    visible = ready_effects(core, effects)
    assert expected <= ready, (command, "missing effects", expected - ready)
    free, largest = main_heap(core, allocator)
    print(f"{command} loaded {count} effects, {free} bytes free, largest block {largest}", flush=True)
    if command == 480:
        core.run(40)
        frame = core.video()[196*1024:340*1024]
        fire = sum(r > 200 and 50 < g < 200 and b < 90
                   for b, g, r in zip(frame[::4], frame[1::4], frame[2::4]))
        assert fire > 2000, f"Fire pillar missing ({fire} flame pixels)"
        print(f"Fire Pillar pillar visible with {fire} flame pixels")
    for _ in range(80):
        core.run(10)
        visible.update(ready_effects(core, effects))
        if not ready_effects(core, effects, world_only=False) & expected:
            break
    else:
        raise AssertionError(f"{command} did not release its effects")
    assert expected <= visible, (command, "hidden effects", expected - visible)
    core.run(120)
    pool = core.address("Vram::sTexPool")
    assert core.u32(pool + 16) == 22 * 1024, f"{command} did not restore field sprites"
    main_heap(core, allocator)
    commands = json.loads((ROOT / "files/data_iz/logic/command.json").read_text())["entries"]
    cost = commands[command]["tpCost"]
    spent = initial_tp - core.u16(tp_address)
    assert spent == cost, (command, "TP spent", spent, "expected", cost)


def stage_move(core, command, record, act, game, commands, slots):
    """Reuse a live block selection to exercise other scripts with match resources resident."""
    def write(address, fmt, *values):
        struct.pack_into("<" + fmt, core.mv, address - 0x02000000, *values)

    category = record["category"]
    for index in (480, command):
        write(commands + 36*index + 28, "I", act)
    tap(core, 42, 174, 10)

    # Supply the records queried by the selected script before the 3D scene starts.
    encounter = core.u32(game + 0x204) + 24*core.u8(game + 0x19e)
    shot = core.u32(game + 0x200) + 24*core.u8(game + 0x19f)
    intercept = core.u32(game + 0x208) + 48*core.u8(game + 0x1a3)
    caster, opponent = 1, 19
    if category == 5:
        write(encounter, "H", command)
        write(encounter + 4, "B", caster)
        write(encounter + 7, "B", opponent)
        write(encounter + 18, "B", 1)
        write(encounter + 21, "B", 1)
    if category == 6:
        write(encounter + 2, "H", command)
    if category == 8:
        write(shot + 8, "HHBB", 140, command, opponent, caster)
    else:
        write(shot + 8, "HHBB", command if category == 7 else 140, 162, caster, opponent)
    save_result = 1 if record["catchType"] == 1 else 2
    write(shot + 17, "B", save_result if category == 8 else 0)
    write(intercept + 32, "BxHBxHBB", caster, command, opponent, command, opponent, 4 << 4)

    player, first, second = (core.u32(slots + 4*i) for i in (0 if category == 8 else caster, 2, 3))
    save = core.u32(player + 0x68)
    # Two shared scripts look up partners using the original command number.
    write(save + 0x38, "H", {218: 140, 219: 207}.get(command, command))
    write(save + 0x1c, "HH", core.u16(first + 0x4e), core.u16(second + 0x4e))
    if command == 487:
        write(core.u32(first + 0x68) + 0x38, "H", 483)
        write(core.u32(second + 0x68) + 0x38, "H", 468)


def requirements(source):
    base = None
    effects = set()
    actors = 0
    for line in source.splitlines():
        words = line.strip().replace(",", "").split()
        if not words:
            continue
        if words[0] == "op_304a":
            base = int(words[1])
        elif words[0] == "create_player":
            actors += 1
        elif words[0] == "load_effect":
            family = int(words[3]) if len(words) > 3 else base
            effects.add(family*100 + int(words[2]))
    return effects, actors


def check_moves(core, include_stock):
    data = ROOT / "files/data_iz"
    commands = json.loads((data / "logic/command.json").read_text())["entries"]
    packs = json.loads((data / "effect3d/eff/pack.json").read_text())["entries"]
    available = {entry["code"] for entry in packs}
    tp_address = select_block(core, 480)
    initial_tp = core.u16(tp_address)
    selection = core.save()
    allocator = core.address("gAllocator")
    effects = core.u32(core.address("g3DGameEffect"))
    chars = core.u32(core.address("g3DGameChar"))
    game = core.u32(core.address("gUtilGame"))
    table = core.u32(core.address("gLogicThink") + 0x7d4)
    slots = core.u32(core.u32(core.address("gActiveUnitMan")) + 8)
    failures = []
    results = []
    for command, record in enumerate(commands):
        if record["category"] not in (5, 6, 7, 8):
            continue
        acts = [record["actCode"], record["actCodeAlt"]]
        if command == 499:
            acts.append(109681)
        for act in acts:
            if not act or (not include_stock and act < 109000):
                continue
            source = (data / f"script/act/act{act:08d}.act").read_text()
            if act == 103000:
                source = source[source.index("op_304a 103000"):]  # Unevolved God Hand
            required, actors = requirements(source)
            missing = required - available
            if missing:
                print(f"{command}/{act} absent from effect archive: {sorted(missing)}")
                if missing - {10259010, 10415010}:
                    failures.append((command, act, "missing files", sorted(missing)))
            core.load(selection)
            stage_move(core, command, record, act, game, table, slots)
            # Some scripts free a player on the first camera cut.
            ready = 0
            loaded = set()
            for frames in (60, 24, 24, 24, 24):
                core.run(frames)
                loaded.update(ready_effects(core, effects, world_only=False))
                models = core.u32(chars + 12)
                count = sum(core.u8(models + i*28 + 13) == 3 for i in range(core.u32(chars + 4)))
                ready = max(ready, count)
            missing = required.intersection(available) - loaded
            if missing or not ready or ready < actors:
                failures.append((command, act, sorted(missing), ready, actors))
            free, largest = main_heap(core, allocator)
            results.append((largest, free, command, act))
            if act >= 109000:
                for _ in range(50):
                    if not ready_effects(core, effects) & required:
                        break
                    core.run(20)
                else:
                    failures.append((command, act, "effects not released"))
                spent = initial_tp - core.u16(tp_address)
                if spent != record["tpCost"]:
                    failures.append((command, act, "TP spent", spent, "expected", record["tpCost"]))
                main_heap(core, allocator)
    print(f"Checked {len(results)} scripts. Smallest free blocks (largest, total, command, act): {sorted(results)[:3]}")
    assert not failures, failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", choices=["custom", "all"], help="Also stage move scripts in the live encounter")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        rom = Path(directory) / 'opening.nds'
        opening_fixture(rom)
        run_matches(OpeningMatchReplay(rom), args.scan)


def run_matches(core, scan):
    play_opening_match(core, shoot=False)
    tap(core, 135, 30, 332)
    defending = core.save()
    for case in BLOCKS:
        core.load(defending)
        check_block(core, *case)
    if scan:
        core.load(defending)
        check_moves(core, scan == "all")


if __name__ == "__main__":
    main()
