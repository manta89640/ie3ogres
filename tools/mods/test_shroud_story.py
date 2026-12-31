"""Verify the Daybreak checkpoint, match pacing, auto-sub, outdoor aftermath and airport handoff."""
import struct
import zlib

import shroud_story as arc
from great_valley import DATA, JACKET, ROOT, STATS, WEAR, YOROI
from great_valley_story import call, expr, functions, ssd, story, text
from gv_fields import finals_recruits
from shroud_academy import DAYBREAK, SHROUD_LEVEL, TEAM
from test_great_valley_recruits import archive
from nitro import nsbtx


def dialogue(script, messages):
    commands = ssd.parse(script, False)
    marker = ssd.Inst(0x3070, 1, [(3, "Daybreak")])
    for command in commands[commands.index(marker):] if marker in commands else commands:
        if command.op != 0x301D:
            continue
        key = command.args[0][1]
        if not key.startswith('@'):
            continue
        offset, size = map(int, key[1:].split(','))
        assert struct.unpack_from('>I', messages, offset)[0] == size
        body = messages[offset + 4:offset + size]
        assert len(body) == size - 4 and body.endswith(b'\0')
        yield body.rstrip(b'\0').decode('cp932')


def check_staged_speakers(nodes, initial_cast=()):
    def actions(sequence):
        for node in sequence:
            if 'block' in node:
                yield from actions(node['block'])
            else:
                yield node

    cast = set(initial_cast)
    depth = {u: 0.0 for u in initial_cast}
    for node in actions(nodes):
        op, args = node.get('op'), node.get('args', [])
        if op == 0x301A:
            speaker = args[1]['int']
            assert speaker in cast and speaker in depth, f'unspawned speaker {speaker}'
            assert depth[speaker] < 10, f'{speaker} speaks before walking into the group ({depth[speaker]})'
        elif op in (0x3058, 0x3059, 0x305A, 0x3066) and len(args) >= 2 and args[1] == {'int': 1}:
            unit = args[0]['int']
            if op == 0x3058:
                cast.add(unit)
            elif op in (0x305A, 0x3066):
                assert unit in cast
                depth[unit] = args[4]['fixed']
            else:
                cast.discard(unit)
                depth.pop(unit, None)
    return cast, depth


def walk(nodes):
    for node in nodes:
        if 'block' in node:
            yield from walk(node['block'])
        else:
            yield node


def test_exhibition():
    games = (ROOT / 'build/files/data_iz/logic/games.dat').read_bytes()
    assert struct.unpack_from('<HBBHH4xH6xI', games, arc.EXHIBITION * 48) == (
        TEAM, 1, SHROUD_LEVEL, DAYBREAK, WEAR, arc.STORY_BONUS, arc.MATCH_SCRIPT)
    assert struct.unpack_from('<H', games, 23 * 48)[0] == 54

    eve, evet = archive('eve'), archive('evet')
    field = eve[arc.CHAPTER_8]
    assert arc.patch_field(field) == field
    ftree = arc.script_tree(field)
    fblocks = {ftree[i]['args'][0]['int']: (ftree[i]['args'][1]['int'], ftree[b - 1], ftree[b]['block'])
               for i, _, b in functions(ftree) if ftree[i]['args'][0]['int'] >= 140}
    assert set(fblocks) == {140, 141, 142}
    assert fblocks[142][0] == 4119 and fblocks[142][2] == finals_recruits()
    assert fblocks[140][0] == 4119 and call(0x3058, arc.LEO, 1, JACKET) in fblocks[140][2]
    assert fblocks[141][0] == 4116 and fblocks[141][2] == [call(0x2018, arc.ORPHEUS)]

    script, messages = eve[arc.ORPHEUS], evet[arc.ORPHEUS]
    assert arc.patch_event(script, messages) == (script, messages)
    tree = arc.script_tree(script)
    bodies = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in functions(tree)}
    guards = {tree[i]['args'][0]['int']: tree[b - 1] for i, _, b in functions(tree) if b == i + 2}
    assert bodies[60][-1] == call(0x2023, 23)
    assert call(0x2017, 35) in bodies[61] and call(0x2017, 40) in bodies[62]
    assert max(bodies) == 69

    # Block 63 returns full overworld control with SHROUD_WAIT so the player can save/prep after Orpheus.
    lobby = bodies[63]
    assert lobby.count(arc.MARKER) == 1
    post_orpheus = lobby[lobby.index(arc.MARKER):]
    assert arc.RESUME in post_orpheus and post_orpheus[-1] == call(0x2013)
    assert call(0x2018, arc.SHROUD_WAIT) in post_orpheus
    assert call(0x2018, arc.AIRPORT_FLAG) not in post_orpheus
    assert call(0x3058, arc.LEO, 1, WEAR) in post_orpheus

    # Block 64: unified night intro with time-skip card, SHROUD_READY flag, and Yes/No departure choice.
    intro = bodies[64]
    assert [n['args'][1]['str'] for n in walk(intro) if n.get('op') == 0x3011] == ['E307', 'E210', 'E306']
    assert call(0x202A, 1, {'str': 'edn_bg00'}, 0) in intro
    assert call(0x2018, arc.SHROUD_READY) in intro
    assert call(0x3057) in intro
    assert [n for n in walk(intro) if n.get('op') == 0x2023] == [call(0x2023, arc.EXHIBITION)]
    assert call(0x4073, arc.BIANCA, 7) in list(walk(intro))
    assert call(0x4073, arc.TRICK, 10) in list(walk(intro))
    assert any(n.get('op') == 0x305F for n in walk(intro))
    assert any(n.get('op') == 0x2004 for n in walk(intro))
    yes_branch = intro[intro.index(call(0x6008, expr(0x4020))) + 1]['block']
    no_branch = intro[intro.index(call(0x600C, 1)) + 1]['block']
    assert yes_branch[-len(arc.kickoff()):] == arc.kickoff()
    assert no_branch[-1] == call(0x2013)
    pre_choice = intro[:intro.index(call(0x6008, expr(0x4020)))]
    cast, _ = check_staged_speakers(pre_choice, initial_cast=(arc.LEO,))
    assert cast == {arc.LEO, YOROI, arc.BIANCA, arc.TRICK}

    # Block 65: repeat talk skips intro and asks Yes/No directly.
    rematch = bodies[65]
    assert call(0x3057) in rematch and call(0x2023, arc.EXHIBITION) in list(walk(rematch))

    # Block 66: non-destructive defeat/draw regroup restores roster and returns overworld control.
    defeat = bodies[66]
    assert guards[66] == call(0x6012, expr(0x7003, {'var': 'G8'}, arc.AFTER_MATCH), expr(0x7003, {'var': 'G9'}, 3))
    assert defeat[-1] == call(0x2013)
    assert call(0x2018, arc.AIRPORT_FLAG) not in defeat
    assert defeat[defeat.index(call(0x6008, expr(0x7004, {'var': 'G27'}, 0))) + 1]['block'] == [
        call(0x4073, {'var': 'G27'}, 16)]

    # Block 67 -> 68 -> 69: victory transitions outdoors (mr22b02) for aftermath, then back to mr22i03 for airport.
    assert guards[67] == call(0x6012, expr(0x7003, {'var': 'G8'}, arc.AFTER_MATCH), expr(0x7003, {'var': 'G9'}, 1))
    unlocks = [call(0x4059, YOROI, 473), call(0x4059, arc.LEO, 486), call(0x4059, arc.LEO, 487)]
    assert bodies[67][:3] == unlocks
    assert not any(node.get('op') in (0x404B, 0x4059) for node in walk(defeat))
    assert call(0x2017, arc.OUTDOOR_AFTERMATH) in bodies[67]
    assert any(n.get('op') == 0x4090 and n['args'][0] == {'str': 'mr22b02'} for n in bodies[67])

    after = bodies[68]
    assert guards[68] == call(0x6012, expr(0x7003, {'var': 'G8'}, arc.OUTDOOR_AFTERMATH))
    cast_after, _ = check_staged_speakers(after)
    assert not cast_after
    positions = {node['args'][0]['int']: node['args'][2:] for node in after if node.get('op') == 0x305A}
    assert {arc.LEO, arc.MIRROR, YOROI, arc.TRICK, arc.KARYU, arc.CAPTAIN, arc.KEEPER} <= set(positions)
    leo, mirror = positions[arc.LEO], positions[arc.MIRROR]
    assert leo[:2] == mirror[:2] and 1 < mirror[2]['fixed'] - leo[2]['fixed'] < 1.5
    fade = after.index(call(0x3005, 0, 20))
    assert fade < after.index(call(0x3059, arc.MIRROR, 1))
    assert call(0x2017, arc.RETURN_LODGE) in after
    assert any(n.get('op') == 0x4090 and n['args'][0] == {'str': 'mr22i03'} for n in after)

    handoff = bodies[69]
    assert guards[69] == call(0x6012, expr(0x7003, {'var': 'G8'}, arc.RETURN_LODGE))
    assert handoff.count(arc.RESUME) == 1 and handoff[-1] == call(0x2013)
    assert handoff.count(call(0x2018, arc.AIRPORT_FLAG)) == 1
    assert arc.AIRPORT_OBJ in handoff

    assert not any(i.op == 0x403E and i.args[0] == (1, arc.MIRROR) for i in ssd.parse(script, False))
    lines = list(dialogue(script, messages))
    assert any('その夜' in line for line in lines)
    assert not any('ナイツオブクィーン' in line or 'ユニコーン' in line for line in lines)
    assert len(lines) <= 95, f'event dialogue bloated ({len(lines)} windows)'
    print(f'{len(lines)} event windows, lodge save checkpoint, outdoor aftermath and airport handoff checked')


def test_match():
    scripts, messages = archive('mch'), archive('mcht')
    script = scripts[arc.MATCH_SCRIPT]
    assert arc.match_script(scripts[34010000]) == (script, messages[arc.MATCH_SCRIPT])
    tree = arc.script_tree(script)
    bodies = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in functions(tree)}
    assert call(0x2014) not in list(walk(bodies[22]))
    assert not any(n.get('op') == 0x4016 and n['args'] == [{'int': 1}] for n in walk(bodies[22]))
    assert bodies[44][-1] == call(0x200C)
    exit_text = arc.text.format_tree(bodies[44])
    assert 'gt(op_4006(1), op_4006(2))' in exit_text and 'set &G9, 1' in exit_text and 'set &G9, 3' in exit_text
    assert not any(i.op in (0x40C9, 0x407F, 0x40BE) for i in ssd.parse(script, False))
    assert bodies[43][-1] == call(0x4067, 5)

    # 1H beats: min 5 goal, min 24 injury.
    assert bodies[45][-1] == call(0x4067, arc.TACKLE_DELAY)
    assert 0 < arc.TACKLE_DELAY < 22
    slide = call(0x3003, 3, arc.SLIDE, 4097)
    injury = bodies[46]
    assert slide in injury and slide not in bodies[38]
    assert injury.index(slide) < injury.index(call(0x406B, arc.BIANCA, 3600, 1)) < injury.index(call(0x4060, arc.TRICK))

    # Halftime: clean auto-sub into Bianca's slot (no forced manual menu loop) and immediate 2H open play.
    halftime = bodies[38]
    recruit = call(0x403E, arc.MIRROR, 34, 16, 0, 1, 1)
    enter = halftime.index(recruit)
    assert halftime.index(call(0x406B, arc.BIANCA, 0)) < enter
    assert call(0x4073, arc.MIRROR, {'var': 'F4'}, 1) in halftime[enter:]
    assert call(0x4120) in halftime[enter:] and call(0x411D) in halftime[enter:]
    assert not any(n.get('op') == 0x307E for n in walk(halftime))
    assert halftime[-1] == call(0x4067, arc.GARRISON_DELAY) and arc.GARRISON_DELAY > 0
    for unit in (arc.MIRROR, arc.LEO, YOROI, arc.TRICK):
        assert call(0x40CD, unit, 1) in halftime and call(0x40CD, unit, 0) in bodies[44]
    assert any(call(0x4073, arc.BIANCA, expr(0x4072, arc.MIRROR), 1) in node.get('block', []) for node in bodies[44])
    assert any(call(0x403F, arc.MIRROR, 1, 1) in node.get('block', []) for node in bodies[44])

    # 2H split into two beats: Garrison block at min 3 (live play resumes!), Twin Raion + Raiou Inferno at min 13.
    for i, _, b in functions(tree):
        phase = {45: 1, 46: 2, 47: 3, 48: 4}.get(tree[i]['args'][0]['int'])
        if phase:
            assert tree[b - 1] == call(0x6012, expr(0x7003, {'var': 'F3'}, phase))
    garrison, counter = bodies[47], bodies[48]
    knights = (arc.KAGE_SHITOU, arc.KAGE_YUGE)
    for scene, expected in ((halftime, [*knights, *knights]), (garrison, list(reversed(knights)))):
        portraits = [n for n in scene if n.get('op') == 0x301A and n['args'][1]['int'] in knights]
        assert portraits == [call(0x301A, 1, unit, 0, 2, arc.kagami.WEAR) for unit in expected]
    intro = list(dialogue(arc.encode(halftime[:enter]), messages[arc.MATCH_SCRIPT]))
    assert any('かげヨロイ' in line and 'ザ・ギャリソン' in line for line in intro)
    assert not any(n.get('op') == 0x4059 for n in walk(halftime))
    assert not any(n.get('op') in (0x403E, 0x4073) and n['args'][0].get('int') in knights for n in walk(tree))
    block = list(dialogue(arc.encode(garrison), messages[arc.MATCH_SCRIPT]))
    assert block[3:5] == ['よろいっ　足もとだっ！！', 'ザ・ギャリソン！！']
    assert [n['args'][1]['int'] for n in garrison if n.get('op') == 0x3003] == [arc.BLOOM, arc.WALL]
    assert garrison[-1] == call(0x4067, arc.COUNTER_DELAY) and arc.COUNTER_DELAY >= 8
    assert not any(n.get('op') == 0x404E for n in garrison)
    assert call(0x40C8, arc.SALEM, 1, 5) in bodies[45]
    assert call(0x40C8, arc.TRICK) in counter
    for index, side, moves in [(45, 2, [arc.BLOOM, arc.BLOOM_KEEPER, arc.BLOOM_NET, arc.CONCEDE]),
                               (48, 1, [arc.TWIN, arc.INFERNO, arc.INFERNO_KEEPER, arc.INFERNO_NET, arc.CELEBRATE])]:
        nodes = bodies[index]
        assert [n['args'][1]['int'] for n in nodes if n.get('op') == 0x3003] == moves
        assert [n['args'][0]['int'] for n in nodes if n.get('op') == 0x404E] == [side]
        assert sum(n.get('op') == 0x40C8 for n in nodes) == 1
        reaction = nodes.index(call(0x3003, 3, moves[-1], 4097))
        assert nodes.index(call(0x404E, side, expr(0x7009, expr(0x4006, side), 1))) < reaction
        assert nodes[reaction - 1] == call(0x3013, 0, 0, 500)
        assert nodes[reaction + 1] == call(0x3018, 0, 0, 500)
        assert nodes[reaction + 2] == dict(call(0x3075, 0, 0, 500), wait=0)

    packed = ROOT / 'build/files/data_iz/script'
    acts = dict(story.read_archive(*(packed / ('act.' + ext) for ext in ('pkb', 'pkh'))))
    for event, source in arc.build_scripted_acts(story.SCRIPTS / 'act').items():
        assert ssd.parse(acts[event], False) == text.insts_from_tree(text.parse_text(source)), event
    for event in (arc.BLOOM, arc.BLOOM_KEEPER, arc.BLOOM_NET, arc.CONCEDE,
                  arc.INFERNO, arc.INFERNO_KEEPER, arc.INFERNO_NET, arc.CELEBRATE):
        assert not any(i.op == 0x3013 for i in ssd.parse(acts[event], False)), (event, 'unexpected BGM stop')
    for event in (arc.CONCEDE, arc.CELEBRATE):
        ops = [inst.op for inst in ssd.parse(acts[event], False)]
        assert ops.count(0x3051) == ops.count(0x3052) == ops.count(0x3054) == 1
        assert ops.count(0x3053) == ops.count(0x30F2) == 3
        assert b'goalImg' in acts[event]
        assert not any(op in ops for op in (0x404E, 0x40C8, 0x4008))
    for event, locals_ in [(arc.CONCEDE, {2: arc.SALEM}), (arc.CELEBRATE, {1: arc.TRICK, 2: arc.LEO, 3: arc.MIRROR}),
                           (arc.BLOOM, {1: arc.SALEM, 4: 475}), (arc.WALL, {1: YOROI, 5: 473}),
                           (arc.SLIDE, {1: arc.BIANCA, 2: 32768 + arc.SANADA, 4: 122}),
                           (arc.TWIN, {1: arc.LEO, 2: arc.MIRROR, 3: arc.SALEM, 4: 486}),
                           (arc.INFERNO, {1: arc.LEO, 2: arc.TRICK, 3: arc.MIRROR, 5: 487})]:
        body = arc.script_tree(acts[event])[1]['block']
        for slot, value in locals_.items():
            assert call(0x7001, {'ptr': f'L{slot}'}, value) in body
    for event, code, bank, side, net_clip in [
            (arc.BLOOM_KEEPER, 120023, '3D_9910', 1, None), (arc.BLOOM_NET, 120013, '3D_9911', None, 'pressure'),
            (arc.INFERNO_KEEPER, 120022, '3D_9780', 2, None), (arc.INFERNO_NET, 120012, '3D_9780', None, 'goal00')]:
        body = arc.script_tree(acts[event])[1]['block']
        assert call(0x304A, code) in body
        cut = arc.text.format_tree(body)
        assert bank in cut and 'op_400b()' not in cut and 'play_effect_clip 1, "00_ef"' in cut
        if side is not None:
            assert f'op_401b({side})' in cut and 'play_player_clip L1, 0, "00_df_s0"' in cut
        else:
            assert f'op_3043 16, "{net_clip}"' in cut

    players = {p['unitNo']: p for p in arc.GameData().load_players()}
    assert players[arc.LEO]['faceNo'] != players[arc.MIRROR]['faceNo'] == arc.MIRROR
    for unit, expected in ((YOROI, [(482, 1), (466, 13), (488, 30), (473, 100)]),
                           (arc.LEO, [(468, 1), (477, 19), (486, 100), (487, 100)])):
        player = players[unit]
        assert [(player[f'learn{i}Command'], player[f'learn{i}Level']) for i in range(4)] == expected
    assert garrison[garrison.index(call(0x3003, 3, arc.WALL, 4097))-1] == call(0x4059, YOROI, 473)
    for act, command in ((arc.TWIN, 486), (arc.INFERNO, 487)):
        start = counter.index(call(0x3003, 3, act, 4097))
        assert counter[start-1] == call(0x4059, arc.LEO, command)
    assert not any(n.get('op') == 0x4059 and n['args'][0] == {'int': arc.MIRROR} for n in walk(tree))
    lines = list(dialogue(script, messages[arc.MATCH_SCRIPT]))
    assert any('サーレム、うしろだ！' in line for line in lines)
    assert any('わかってる！！' in line for line in lines)
    assert len(lines) <= 65, f'match dialogue bloated ({len(lines)} windows)'
    print(f'{len(lines)} match windows, auto-sub, split 2H beats and live phantom voice checked')


def test_mirror():
    from PIL import Image
    from mirror_leo import LEO, MIRROR, MINI, palette_word
    built = ROOT / 'build/files/data_iz'
    players = {p['unitNo']: p for p in arc.GameData().load_players()}
    assert len(players[MIRROR]['description'].splitlines()) == 2
    assert players[MIRROR]['facePal2D'] == MIRROR
    assert players[MIRROR]['faceNo2D'] == players[LEO]['faceNo2D']
    allowed = {'nickname', 'fullname', 'description', 'furiganaName', 'unitNo', 'faceNo', 'facePal2D'}
    from test_save import stat_at
    leo, mirror = players[LEO], players[MIRROR]
    assert (leo['defaultWearNo'], mirror['defaultWearNo']) == (JACKET, WEAR)
    allowed.add('defaultWearNo')
    allowed.update(stat + level for stat in STATS for level in ('Lv1', 'Lv99'))
    assert {k for k in leo if not k.startswith('learn') and leo[k] != mirror[k]} == allowed
    assert mirror['nickname'] == 'かげレオ' and mirror['element'] == 1
    assert [(mirror[f'learn{i}Command'], mirror[f'learn{i}Level']) for i in range(4)] == [
        (468, 1), (125, 12), (477, 19), (486, 45)]
    curves = arc.GameData().doc('status_up.json')['entries']
    for level in range(1, 100):
        differences = [stat_at(mirror, stat, level, curves) - stat_at(leo, stat, level, curves) for stat in STATS]
        assert sum(differences) == 0 and all(1 <= abs(delta) <= 2 for delta in differences)
    for folder, prefix, scale in [('face2d/fac', 'fac', 100), ('pic3d/ih', 'ih', 1)]:
        images = [Image.open(DATA / folder / f'{prefix}{number * scale:0{8 if scale == 100 else 4}}.png')
                  for number in (LEO, MIRROR)]
        assert images[0].getpalette() != images[1].getpalette()
        if prefix == 'fac':
            original, mirror = images
            mask = [0] + [1]*255
            assert original.point(mask).tobytes() == mirror.point(mask).tobytes()
            hair = mirror.copy()
            hair.paste(0, (16, 27, 48, 54))
            for _, slot in hair.getcolors():
                if slot:
                    red, green, blue = hair.getpalette()[3*slot:3*slot+3]
                    assert red <= green < blue, slot
            portrait = mirror.convert('RGB')
            for point in ((17, 39), (46, 40), (31, 45), (24, 45), (32, 53)):
                red, green, blue = portrait.getpixel(point)
                assert red > green > blue, point
            packed = dict(story.read_archive(*(built / (folder + ext) for ext in ('.pkb', '.pkh'))))
            assert packed[MIRROR * scale] == (built / folder / f'fac{MIRROR:06}00.pac').read_bytes()
            assert packed[LEO * scale] != packed[MIRROR * scale]
        else:
            assert images[0].tobytes() == images[1].tobytes()
            keys = (built / 'pic3d/ih.pkh').read_bytes()
            size, = struct.unpack_from('<I', keys, 28)
            count, = struct.unpack_from('<H', keys, 22)
            offsets = {struct.unpack_from('<I', keys, 48 + 8 * i)[0]: i * size for i in range(count)}
            data = (built / 'pic3d/ih.pkb').read_bytes()
            assert data[offsets[LEO]:offsets[LEO] + size] != data[offsets[MIRROR]:offsets[MIRROR] + size]
    for prefix in ('pbf', 'psf', 'pbh', 'psh'):
        folder = built / 'model/char'
        pack = dict(story.read_archive(*(folder / (prefix + ext) for ext in ('.pkb', '.pkh'))))
        original, mirror = (pack[unit * 100] for unit in (LEO, MIRROR))
        palette = nsbtx.read_tex0(original, nsbtx.find_tex0(original))['palData']
        assert original[:palette] == mirror[:palette]
        assert original[palette:] != mirror[palette:]
        if prefix.endswith('f'):
            assert original[palette:palette + 16] == mirror[palette:palette + 16]
        else:
            assert struct.unpack_from('<16H', mirror, palette) == tuple(map(palette_word, range(16)))
    sprites = built / 'spr/char'
    rows = {k: (start, n) for k, start, n, _ in struct.iter_unpack('<4I', (sprites / 'pph.pkh').read_bytes())}
    start, size = rows[zlib.crc32(f'pph{MIRROR}.plt'.encode())]
    assert size == 32
    colours = struct.unpack_from('<16H', (sprites / 'pph.pkb').read_bytes(), start)
    assert all(colours[i] == palette_word(shade) for i, shade in MINI.items())
    print('Mirror Leo portraits, mini sprites and both sizes of head models checked')


if __name__ == '__main__':
    test_exhibition()
    test_match()
    test_mirror()
