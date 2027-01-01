"""Verify the packed Another Valley fixture, formation, drop and artwork."""
import struct

from another_valley import INAZUMA_JAPAN, KIT, MEIJI, NAME, ROSTER, TEAM, UNIFORM, WEAR, YOSHIMINE
from gv_tryouts import OORU
from great_valley import GameData, TEAM as GREAT_VALLEY, UNITS, ieutil
from shroud_academy import ANOTHER_BONUS, ANOTHER_MATCH, NODE, TEAM_K, TEAM_K_MATCH
from shroud_kit import source_label
from test_ghost_valley import BUILT, LOGIC, archive
from test_great_valley import check_technique_banners
from test_shroud_academy import check_kit


def test_squad():
    game = GameData()
    teams = {t['code']: t for t in game.load_teams()}
    participants = {m['unitNo'] for code in (16, 17) for m in teams[code]['members'][:11]}
    assert len(participants) == 22 and len(ROSTER) == 11
    assert set(ROSTER) == participants - set(UNITS[:11])
    header = (LOGIC/'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    start = struct.unpack_from(f'<{count}I', header, 48).index(TEAM)*352
    record = (LOGIC/'team.pkb').read_bytes()[start:start+352]
    assert record[:32].rstrip(b'\0').decode('cp932') == NAME == 'アナザーヴァリー'
    formation = teams[INAZUMA_JAPAN]['fmtNormal']
    assert formation == 1
    assert struct.unpack_from('<HH2xH6xH', record, 32) == (TEAM, formation, WEAR, MEIJI)
    lineup = [m for m in struct.iter_unpack('<HBBB3x', record[64:320]) if m[0]]
    assert lineup == [(unit, slot, slot, 0) for slot, unit in enumerate(ROSTER, 1)]
    assert ROSTER[:2] == (OORU, YOSHIMINE)
    keeper = next(p for p in game.load_players() if p['unitNo'] == OORU)
    assert keeper['position'] == 1
    catch = game.load_commands()[keeper['learn0Command']]
    assert keeper['learn0Level'] <= 30 and catch['category'] == 8 and catch['partnerCount'] == 0


def test_fixture():
    nodes = list(NODE.iter_unpack((LOGIC/'PracticeGame10F.dat').read_bytes()))
    assert nodes[22][5] == TEAM and nodes[22][6].rstrip(b'\0').decode('cp932') == NAME
    assert nodes[22][8:11] == (ANOTHER_MATCH, 0, 23)
    games = (LOGIC/'games.dat').read_bytes()
    assert struct.unpack_from('<HBB8xH', games, ANOTHER_MATCH*48) == (TEAM, 1, 99, ANOTHER_BONUS)
    assert struct.unpack_from('<H10xH', games, TEAM_K_MATCH*48) == (TEAM_K, TEAM_K_MATCH)
    bonuses = (LOGIC/'clbonus.dat').read_bytes()
    assert struct.unpack_from('<3H6B', bonuses, ANOTHER_BONUS*24+10) == (UNIFORM, 989, 925, 25, 20, 1, 0, 15, 0)
    assert struct.unpack_from('<3H', bonuses, TEAM_K_MATCH*24+10) == (982, 1002, 925)
    item = ieutil.decrypt_dat((LOGIC/'item.dat').read_bytes()[UNIFORM*44:UNIFORM*44+44], 44)
    assert item[:29].rstrip(b'\0').decode('cp932') == NAME + 'ウェア'
    assert struct.unpack_from('<B8xH', item, 29) == (21, WEAR)
    assert list(struct.iter_unpack('<H', (LOGIC/'itemsortlist.dat').read_bytes())).count((UNIFORM,)) == 1


def test_crest():
    for kind, diagonal in (('po_e', 53), ('mgu_tu', 26)):
        badge = source_label(kind, TEAM)
        valley = source_label(kind, GREAT_VALLEY)
        width = badge.width
        assert badge.size == valley.size and badge.getbbox() == valley.getbbox()
        assert badge.getpalette()[:12] == valley.getpalette()[:12]
        assert badge.getpalette()[24:] == valley.getpalette()[24:]
        frame = (0, 0, width, width*5//16)
        assert badge.crop(frame).tobytes() == valley.crop(frame).tobytes()
        for left in (0, width*3//4):
            corner = badge.crop((left, width*5//16, left+width//4, width//2))
            assert max(corner.tobytes()) < 11
        for offset in range(1, width//2):
            y = diagonal - offset
            for x in (offset, width-1-offset):
                assert badge.getpixel((x, y)) >= 11 and badge.getpixel((x, y-1)) == 1


def test_art():
    for kind in ('po_e', 'mgu_tu', 'pkup_e', 'po_s', 'po_t', 'po_n', 'pkup_t', 'mgu_td', 'gmdn_s'):
        folder = 'pic2d/team/'+kind
        assert archive(folder)[TEAM] == (BUILT/f'{folder}/{kind}{TEAM:08}.pac').read_bytes()
    small = source_label('mgu_tu', TEAM)
    assert small.getpalette() == source_label('po_e', TEAM).getpalette()
    assert small.tobytes() == source_label('pkup_e', TEAM).crop((4, 4, 36, 36)).tobytes()
    check_technique_banners(GameData())
    check_kit(KIT, WEAR)


if __name__ == '__main__':
    test_squad()
    test_fixture()
    test_crest()
    test_art()
    print('Another Valley checks passed')
