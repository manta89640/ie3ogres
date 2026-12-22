"""Verify the chapter gate, individual offers and packed recovery messages."""
import struct

from great_valley import DATA, ROOT, UNITS, GameData
from great_valley_story import RECOVERY, call, expr, story, ssd, text


def archive(name):
    files = [DATA / 'script' / (name + ext) for ext in ('.pkb', '.pkh')]
    for path in files:
        assert path.read_bytes() == (ROOT / 'build/files/data_iz/script' / path.name).read_bytes()
    return dict(story.read_archive(*files))


def test_recruits():
    events = archive('eve')
    players = {p['unitNo']: p for p in GameData().load_players()}
    opening = ssd.parse(events[story.CHAPTER_1], False)
    recruits = [i.args[0][1] for i in opening if i.op == 0x403E]
    assert not set(UNITS[11:16]).intersection(recruits)
    recovery = text.tree_from_insts(ssd.parse(events[RECOVERY], False))[1]['block']
    full = recovery[1]['block']
    assert full[-3] == call(0x6008, expr(0x7008, {'var': 'G6'}, 31040000))
    offers = full[-2]['block']
    messages = archive('evet')[RECOVERY]
    assert len(offers) == 10
    for index, unit in enumerate(UNITS[11:16]):
        condition, offer = offers[2*index:2*index+2]
        assert condition == call(0x6008, expr(0x7003, expr(0x4041, unit), 0))
        body = offer['block']
        assert body[-2] == call(0x6008, expr(0x4020))
        assert body[-1]['block'] == [call(0x403E, unit, 8)]
        start, size = map(int, body[2]['args'][0]['str'][1:].split(','))
        assert struct.unpack_from('>I', messages, start)[0] == size
        assert players[unit]['nickname'].encode('cp932') in messages[start+4:start+size]
        assert 'Ｌｖ８'.encode('cp932') in messages[start+4:start+size]


if __name__ == '__main__':
    test_recruits()
    print('Great Valley recruitment checks passed')
