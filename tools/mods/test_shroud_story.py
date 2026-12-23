"""Verify the Daybreak challenge, goal scenes and victory-only Chapter 8 handoff."""
import struct
import zlib

import shroud_story as arc
from great_valley import DATA, ROOT, WEAR, MANUALS, YOROI
from great_valley_story import call, expr, functions, ssd, story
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
        body = messages[offset+4:offset+size]
        assert len(body) == size-4 and body.endswith(b'\0')
        yield body.rstrip(b'\0').decode('cp932')


def check_lodge_speakers(nodes):
    def actions(sequence):
        for node in sequence:
            if 'block' in node:
                yield from actions(node['block'])
            else:
                yield node

    cast, depth = set(), {}
    for node in actions(nodes):
        op, args = node.get('op'), node.get('args', [])
        if op == 0x301A:
            speaker = args[1]['int']
            assert speaker in cast and speaker in depth
            assert depth[speaker] < 10, f'{speaker} speaks before walking into the group'
        elif op in (0x3058, 0x3059, 0x305A, 0x3066) and args[1] == {'int':1}:
            unit = args[0]['int']
            if op == 0x3058:
                cast.add(unit)
            elif op in (0x305A, 0x3066):
                assert unit in cast
                depth[unit] = args[4]['fixed']
            else:
                cast.remove(unit)
                del depth[unit]
    assert not cast and not depth


def test_exhibition():
    games = (ROOT / 'build/files/data_iz/logic/games.dat').read_bytes()
    assert struct.unpack_from('<HBBHH4xH6xI', games, arc.EXHIBITION*48) == (
        TEAM, 1, SHROUD_LEVEL, DAYBREAK, WEAR, 0, arc.MATCH_SCRIPT)
    assert struct.unpack_from('<H', games, 23*48)[0] == 54
    script, messages = (archive(bank)[arc.ORPHEUS] for bank in ('eve', 'evet'))
    assert arc.patch_event(script, messages) == (script, messages)
    tree = arc.script_tree(script)
    bodies = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in functions(tree)}
    assert bodies[60][-1] == call(0x2023, 23)
    assert call(0x2017, 35) in bodies[61] and call(0x2017, 40) in bodies[62]
    lobby, victory = bodies[63], bodies[64]
    assert max(bodies) == 64 and lobby.count(arc.MARKER) == 1
    challenge = lobby[lobby.index(arc.MARKER):]
    assert [n for n in challenge if n.get('op') == 0x2023] == [call(0x2023, arc.EXHIBITION)]
    assert [n['args'][1]['str'] for n in challenge if n.get('op') == 0x3011] == ['E307', 'E210', 'E306']
    assert challenge[-len(arc.kickoff()):] == arc.kickoff()
    assert arc.RESUME not in challenge and call(0x2018, 81200) not in challenge
    assert tree[-3] == call(0x3001, 64, 4115)
    assert tree[-2] == call(0x6012, expr(0x7003, {'var':'G8'}, arc.AFTER_MATCH), expr(0x7003, {'var':'G9'}, 1))
    check_lodge_speakers(challenge)
    check_lodge_speakers(victory[:victory.index(arc.RESUME)])
    positions = {node['args'][0]['int']: node['args'][2:] for node in victory[:victory.index(arc.RESUME)]
                 if node.get('op') == 0x305A}
    leo, mirror = positions[arc.LEO], positions[arc.MIRROR]
    assert leo[:2] == mirror[:2] and mirror[0]['fixed'] >= 0
    assert 1 < mirror[2]['fixed'] - leo[2]['fixed'] < 1.5
    assert victory.count(call(0x3059, arc.MIRROR, 1)) == 1
    fade = victory.index(call(0x3005, 0, 20))
    assert fade < victory.index(call(0x3059, arc.MIRROR, 1)) < victory.index(arc.RESUME)
    assert victory.count(arc.RESUME) == 1 and victory[-1] == call(0x2013)
    assert victory.count(call(0x2018, 81200)) == 1
    assert victory[victory.index(call(0x6008, expr(0x7004, {'var':'G27'}, 0)))+1]['block'] == [
        call(0x4073, {'var':'G27'}, 16)]
    assert call(0x7001, {'ptr':'G9'}, 0) in arc.kickoff()
    assert call(0x4073, arc.BIANCA, 7) in challenge
    assert call(0x4073, arc.TRICK, 10) in challenge
    assert not any(i.op == 0x403E and i.args[0] == (1, arc.MIRROR) for i in ssd.parse(script, False))
    lines = list(dialogue(script, messages))
    assert not any('ナイツオブクィーン' in line or 'ユニコーン' in line for line in lines)
    print(f'{len(lines)} windows after Orpheus, lodge cast and victory-only airport return checked')


def test_match():
    scripts, messages = archive('mch'), archive('mcht')
    script = scripts[arc.MATCH_SCRIPT]
    assert arc.match_script(scripts[34010000]) == (script, messages[arc.MATCH_SCRIPT])
    tree = arc.script_tree(script)
    bodies = {tree[i]['args'][0]['int']:tree[b]['block'] for i, _, b in functions(tree)}
    assert bodies[44][-2:] == [call(0x7001, {'ptr':'G9'}, 1), call(0x200C)]
    assert bodies[22][-2] == call(0x6008, expr(0x7006, expr(0x4006, 1), expr(0x4006, 2)))
    game_over = bodies[22][-1]['block']
    assert game_over[0] == call(0x7001, {'ptr':'G9'}, 3)
    assert game_over[-3:] == [call(0x2000, 1, {'str':'go_01'}, 180), call(0x307C), call(0x4016, 1)]
    assert call(0x200C) not in game_over
    assert not any(i.op in (0x40C9, 0x407F, 0x40BE) for i in ssd.parse(script, False))
    assert bodies[43][-1] == call(0x4067, 5)
    halftime = bodies[38]
    recruit = call(0x403E, arc.MIRROR, 34, 16, 0, 1, 1)
    enter = halftime.index(recruit)
    slide = call(0x3003, 3, arc.SLIDE, 4097)
    assert bodies[45][-1] == call(0x4067, arc.TACKLE_DELAY)
    assert 0 < arc.TACKLE_DELAY < 22
    assert slide in bodies[46] and slide not in halftime
    injury = bodies[46]
    assert injury.index(slide) < injury.index(call(0x406B, arc.BIANCA, 3600, 1)) < injury.index(call(0x4060, arc.TRICK))
    assert halftime.index(call(0x406B, arc.BIANCA, 0)) < enter
    assert enter < halftime.index(call(0x412C, 1))
    for i, _, b in functions(tree):
        phase = {45:1, 46:2, 47:3}.get(tree[i]['args'][0]['int'])
        if phase:
            assert tree[b-1] == call(0x6012, expr(0x7003, {'var':'F3'}, phase))
    portraits = [i for i, node in enumerate(halftime) if node.get('op') == 0x301A
                 and node['args'][1] == {'int': arc.MIRROR}]
    assert portraits and portraits[-1] < enter
    registrations = [i for i in ssd.parse(script, False) if i.op == 0x403E and i.args[0] == (1, arc.MIRROR)]
    assert len(registrations) == 1
    assert call(0x7001, {'ptr':'F4'}, expr(0x4072, arc.BIANCA)) in halftime
    loop = halftime[halftime.index(call(0x412C, 1))+2]['block']
    prompt = loop[1]['block']
    assert call(0x301C, 5, 1, 0, 0, 0, 0) in prompt
    assert call(0x307E, 25) in prompt
    check = arc.text.format_tree([prompt[-2]])
    assert f'eq(op_4072({arc.MIRROR}), F4)' in check
    assert f'eq(op_4041({arc.BIANCA}), 2)' in check
    for unit in (arc.MIRROR, arc.LEO, YOROI, arc.TRICK):
        if unit != arc.MIRROR:
            assert f'eq(op_4041({unit}), 1)' in check
        assert call(0x40CD, unit, 1) in halftime and call(0x40CD, unit, 0) in bodies[44]
    assert not any(i.op == 0x4073 and i.args[0] == (1, arc.MIRROR) for i in ssd.parse(script, False))
    assert any(call(0x4073, arc.BIANCA, expr(0x4072,arc.MIRROR), 1) in node.get('block', []) for node in bodies[44])
    assert any(call(0x403F, arc.MIRROR, 1, 1) in node.get('block', []) for node in bodies[44])
    assert bodies[38][-1] == call(0x4067, 0)
    assert call(0x40C8, arc.SALEM, 1, 5) in bodies[45]
    assert call(0x40C8, arc.TRICK) in bodies[47]
    for index, side, moves in [(45, 2, [arc.BLOOM, arc.BLOOM_KEEPER, arc.BLOOM_NET, arc.CONCEDE]),
                               (47, 1, [arc.BLOOM, arc.WALL, arc.TWIN, arc.INFERNO, arc.INFERNO_KEEPER, arc.INFERNO_NET, arc.CELEBRATE])]:
        nodes = bodies[index]
        assert [n['args'][1]['int'] for n in nodes if n.get('op') == 0x3003] == moves
        assert [n['args'][0]['int'] for n in nodes if n.get('op') == 0x404E] == [side]
        assert sum(n.get('op') == 0x40C8 for n in nodes) == 1
        assert not any(n.get('op') in (0x3051, 0x3053, 0x3054) for n in nodes)
        reaction = nodes.index(call(0x3003, 3, moves[-1], 4097))
        assert nodes.index(call(0x404E, side, expr(0x7009, expr(0x4006, side), 1))) < reaction
        assert nodes[reaction-1] == call(0x3013, 0, 0, 500)
        assert nodes[reaction+1] == call(0x3018, 0, 0, 500)
        assert nodes[reaction+2] == dict(call(0x3075, 0, 0, 500), wait=0)
        assert not any(n.get('op') == 0x409F for n in nodes)
    packed = ROOT/'build/files/data_iz/script'
    acts = dict(story.read_archive(*(packed / ('act.'+ext) for ext in ('pkb','pkh'))))
    for event in (arc.BLOOM, arc.BLOOM_KEEPER, arc.BLOOM_NET, arc.CONCEDE,
                  arc.INFERNO, arc.INFERNO_KEEPER, arc.INFERNO_NET, arc.CELEBRATE):
        assert not any(i.op == 0x3013 for i in ssd.parse(acts[event], False)), (event, 'unexpected BGM stop')
    for event in (arc.CONCEDE, arc.CELEBRATE):
        ops = [inst.op for inst in ssd.parse(acts[event], False)]
        assert ops.count(0x3051) == ops.count(0x3052) == ops.count(0x3054) == 1
        assert ops.count(0x3053) == ops.count(0x30F2) == 3
        assert b'goalImg' in acts[event]
        assert not any(op in ops for op in (0x404E, 0x40C8, 0x4008))
    assert call(0x7001, {'ptr':'L1'}, expr(0x401B, 1)) in arc.script_tree(acts[arc.CONCEDE])[1]['block']
    for event, locals_ in [(arc.CONCEDE, {2:arc.SALEM}), (arc.CELEBRATE, {1:arc.TRICK, 2:arc.LEO, 3:arc.MIRROR}),
                           (arc.BLOOM, {1:arc.SALEM,4:475}), (arc.WALL,{1:YOROI,5:473}),
                           (arc.SLIDE,{1:arc.BIANCA,2:32768+arc.SANADA,4:122}),
                           (arc.TWIN,{1:arc.LEO,2:arc.MIRROR,3:arc.SALEM,4:486}),
                           (arc.INFERNO,{1:arc.LEO,2:arc.TRICK,3:arc.MIRROR,5:487})]:
        body = arc.script_tree(acts[event])[1]['block']
        for slot, value in locals_.items():
            assert call(0x7001, {'ptr':f'L{slot}'}, value) in body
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
    players = {p['unitNo']:p for p in arc.GameData().load_players()}
    assert players[arc.LEO]['faceNo'] != players[arc.MIRROR]['faceNo'] == arc.MIRROR
    assert MANUALS[857] == 473 and all(players[YOROI][f'learn{i}Command'] != 473 for i in range(4))
    lines = list(dialogue(script, messages[arc.MATCH_SCRIPT]))
    assert len(lines) >= 55
    assert any('ビアンカに代えて' in line and 'カゲレオ' in line for line in lines)
    print(f'{len(lines)} match windows, Salem goal, substitution, Garrison, Twin Raion and Raiou Inferno checked')


def test_mirror():
    from PIL import Image
    from mirror_leo import LEO, MIRROR, MINI, palette_word
    built = ROOT/'build/files/data_iz'
    players = {p['unitNo']:p for p in arc.GameData().load_players()}
    assert len(players[MIRROR]['description'].splitlines()) == 2
    assert players[MIRROR]['facePal2D'] == MIRROR
    assert players[MIRROR]['faceNo2D'] == players[LEO]['faceNo2D']
    allowed = {'nickname','fullname','description','furiganaName','unitNo','faceNo','facePal2D'}
    assert {k for k in players[LEO] if players[LEO][k] != players[MIRROR][k]} == allowed
    for folder, prefix, scale in [('face2d/fac','fac',100), ('pic3d/ih','ih',1)]:
        images = [Image.open(DATA/folder/f'{prefix}{number*scale:0{8 if scale==100 else 4}}.png') for number in (LEO, MIRROR)]
        assert images[0].tobytes() == images[1].tobytes()
        assert images[0].getpalette() != images[1].getpalette()
        if prefix == 'fac':
            packed = dict(story.read_archive(*(built/(folder+ext) for ext in ('.pkb','.pkh'))))
            assert packed[LEO*scale] != packed[MIRROR*scale]
        else:
            keys = (built/'pic3d/ih.pkh').read_bytes()
            size, = struct.unpack_from('<I', keys, 28)
            count, = struct.unpack_from('<H', keys, 22)
            offsets = {struct.unpack_from('<I', keys, 48+8*i)[0]:i*size for i in range(count)}
            data = (built/'pic3d/ih.pkb').read_bytes()
            assert data[offsets[LEO]:offsets[LEO]+size] != data[offsets[MIRROR]:offsets[MIRROR]+size]
    for prefix in ('pbf','psf','pbh','psh'):
        folder = built/'model/char'
        pack = dict(story.read_archive(*(folder/(prefix+ext) for ext in ('.pkb','.pkh'))))
        original, mirror = (pack[unit*100] for unit in (LEO,MIRROR))
        palette = nsbtx.read_tex0(original, nsbtx.find_tex0(original))['palData']
        assert original[:palette] == mirror[:palette]
        assert original[palette:] != mirror[palette:]
        if prefix.endswith('f'):
            assert original[palette:palette+16] == mirror[palette:palette+16]
        else:
            assert struct.unpack_from('<16H', mirror, palette) == tuple(map(palette_word, range(16)))
    sprites = built/'spr/char'
    rows = {k:(start,n) for k,start,n,_ in struct.iter_unpack('<4I', (sprites/'pph.pkh').read_bytes())}
    start, size = rows[zlib.crc32(f'pph{MIRROR}.plt'.encode())]
    assert size == 32
    colours = struct.unpack_from('<16H', (sprites/'pph.pkb').read_bytes(), start)
    assert all(colours[i] == palette_word(shade) for i, shade in MINI.items())
    print('Mirror Leo portraits, mini sprites and both sizes of head models checked')


if __name__ == '__main__':
    test_exhibition()
    test_match()
    test_mirror()
