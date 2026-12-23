"""Verify both training routes, the Daybreak match and the Chapter 8 handoff."""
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


def test_exhibition():
    games = (ROOT / 'build/files/data_iz/logic/games.dat').read_bytes()
    for game, opponent, level, field, script in [
            (arc.EXHIBITION, TEAM, SHROUD_LEVEL, DAYBREAK, arc.MATCH_SCRIPT),
            (arc.ENGLAND, 50, 32, 102, arc.PRACTICE_SCRIPT), (arc.USA, 53, 32, 105, arc.PRACTICE_SCRIPT)]:
        assert struct.unpack_from('<HBBHH4xH6xI', games, game*48) == (opponent, 1, level, field, WEAR, 0, script)
    assert struct.unpack_from('<H', games, 23*48)[0] == 54
    script, messages = (archive(bank)[arc.ORPHEUS] for bank in ('eve', 'evet'))
    assert arc.patch_event(script, messages) == (script, messages)
    tree = arc.script_tree(script)
    bodies = {tree[i]['args'][0]['int']: tree[b]['block'] for i, _, b in functions(tree)}
    assert bodies[60][-1] == call(0x2023, 23)
    assert call(0x2017, 35) in bodies[61] and call(0x2017, 40) in bodies[62]
    for i, fn, body in functions(tree):
        index = tree[i]['args'][0]['int']
        if index >= 64:
            handler, step = [(4119, arc.TRAINING), (4115, arc.REVIEW_ENGLAND), (4115, arc.REVIEW_USA),
                             (4119, arc.ARRIVAL), (4115, arc.AFTER_MATCH)][index-64]
            assert fn == handler and tree[body-1] == call(0x6012, expr(0x7003, {'var':'G8'}, step))
    lobby, practice, challenge, result = (bodies[n] for n in (63,64,67,68))
    assert lobby.count(arc.MARKER) == 1
    assert lobby[-4] == practice[-4] == call(0x6008, expr(0x4020))
    assert lobby[-3]['block'][-2:] == arc.change_map(arc.TRAINING, 'mr22b02')
    for answer, step, game in [(-3, arc.REVIEW_ENGLAND, arc.ENGLAND), (-1, arc.REVIEW_USA, arc.USA)]:
        assert practice[answer]['block'][-4:] == arc.kickoff(step, game)
    for path in (bodies[65], bodies[66]):
        assert path[-2:] == arc.change_map(arc.ARRIVAL, 'mr22i03')
    assert challenge[-4:] == arc.kickoff(arc.AFTER_MATCH, arc.EXHIBITION)
    assert call(0x4073, arc.BIANCA, 7) in challenge
    assert call(0x4073, arc.TRICK, 10) in challenge
    assert not any(i.op == 0x403E and i.args[0] == (1, arc.MIRROR) for i in ssd.parse(script, False))
    decline = lobby[-1]['block']
    assert decline[decline.index(arc.RESUME):] == result[result.index(arc.RESUME):]
    assert result.count(call(0x2018, 81200)) == 1 and result[-1] == call(0x2013)
    lines = list(dialogue(script, messages))
    assert lines.count(arc.QUESTION) == 1
    print(f'{len(lines)} windows after Orpheus, both training routes and airport return checked')


def test_match():
    scripts, messages = archive('mch'), archive('mcht')
    practice = arc.friendly(scripts[34010000])
    assert scripts[arc.PRACTICE_SCRIPT] == arc.encode(practice)
    script = scripts[arc.MATCH_SCRIPT]
    assert arc.match_script(scripts[34010000]) == (script, messages[arc.MATCH_SCRIPT])
    tree = arc.script_tree(script)
    bodies = {tree[i]['args'][0]['int']:tree[b]['block'] for i, _, b in functions(tree)}
    finish, = [practice[b]['block'] for _, fn, b in functions(practice) if fn == 4100]
    assert bodies[44][-len(finish):] == finish
    for script_id in (arc.MATCH_SCRIPT, arc.PRACTICE_SCRIPT):
        assert not any(i.op in (0x40C9, 0x407F, 0x40BE) for i in ssd.parse(scripts[script_id], False))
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
    for index, side, moves in [(45, 2, [arc.BLOOM, arc.BLOOM_KEEPER, arc.BLOOM_NET]),
                               (47, 1, [arc.BLOOM, arc.WALL, arc.TWIN, arc.INFERNO, arc.INFERNO_KEEPER, arc.INFERNO_NET])]:
        nodes = bodies[index]
        assert [n['args'][1]['int'] for n in nodes if n.get('op') == 0x3003] == moves
        assert [n['args'][0]['int'] for n in nodes if n.get('op') == 0x404E] == [side]
    packed = ROOT/'build/files/data_iz/script'
    acts = dict(story.read_archive(*(packed / ('act.'+ext) for ext in ('pkb','pkh'))))
    for event in (arc.BLOOM, arc.BLOOM_KEEPER, arc.BLOOM_NET, arc.INFERNO, arc.INFERNO_KEEPER, arc.INFERNO_NET):
        assert not any(i.op == 0x3013 for i in ssd.parse(acts[event], False)), (event, 'unexpected BGM stop')
    for event, locals_ in [(arc.BLOOM, {1:arc.SALEM,4:475}), (arc.WALL,{1:YOROI,5:473}),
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
