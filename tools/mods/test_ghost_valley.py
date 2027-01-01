"""Check Ghost Valley's packed team, Extreme route fixture, palettes and nameplates."""
import struct
import zlib

from PIL import Image

from ghost_valley import AWAY, CLONES, MATCH, NAME, SKIN, TEAM
from great_valley import DATA, ROOT, STATS, UNITS, WEAR, YOROI, GameData, ieutil, table
from nitro import nsbtx
from shroud_academy import NODE
from shroud_kit import source_label
from story_archive import read_archive
from test_save import stat_at

BUILT = ROOT/'build/files/data_iz'
LOGIC = BUILT/'logic'


def test_squad():
    game = GameData()
    players = {p['unitNo']: p for p in game.load_players()}
    curves = game.doc('status_up.json')['entries']
    numbers = [i for i, in struct.iter_unpack('<H', (LOGIC/'unitno.dat').read_bytes())]
    stats = (LOGIC/'unitstat.dat').read_bytes()
    _, schema, size = game.unitstat_codec()
    assert len(set(CLONES.values())) == 18 and set(UNITS).isdisjoint(CLONES.values())
    for unit, clone in CLONES.items():
        source, target = players[unit], players[clone]
        row = numbers.index(clone)
        record = ieutil.decrypt_dat(stats[row*size:(row+1)*size], size)
        decoded = table.decode_record(schema, record, 0)
        assert {key: target[key] for key in decoded} == decoded
        expected = dict(source, unitNo=clone, faceNo=clone, facePal2D=clone, skinType=SKIN,
                        defaultWearNo=AWAY, statTotalCap=sum(source[s+'Lv99'] for s in STATS)+70+20)
        for stat in ('gp', 'tp', *STATS):
            expected[stat+'Lv99'] += 10
            assert stat_at(target, stat, 99, curves) == stat_at(source, stat, 99, curves)+10
        assert target == expected, unit

    header = (LOGIC/'team.pkh').read_bytes()
    count, = struct.unpack_from('<H', header, 22)
    start = struct.unpack_from(f'<{count}I', header, 48).index(TEAM)*352
    team = (LOGIC/'team.pkb').read_bytes()[start:start+352]
    assert team[:32].rstrip(b'\0').decode('cp932') == NAME
    assert struct.unpack_from('<H4xH6xH', team, 32) == (TEAM, 563, CLONES[YOROI])
    members = list(struct.iter_unpack('<HBBB3x', team[64:320]))
    assert [m for m in members if m[0]] == [(c, n if n <= 16 else 0, n, 0)
                                           for n, c in enumerate(CLONES.values(), 1)]
    games = (LOGIC/'games.dat').read_bytes()
    assert struct.unpack_from('<HBB2xH', games, MATCH*48) == (TEAM, 1, 99, WEAR)
    fixtures = [(path.name, row[1], row[5], row[8]) for path in LOGIC.glob('PracticeGame*F.dat')
                for row in NODE.iter_unpack(path.read_bytes()) if row[0] & 255 == 1 and (row[5] == TEAM or row[8] == MATCH)]
    assert fixtures == [('PracticeGame10F.dat', 29, TEAM, MATCH)]


def archive(path):
    return dict(read_archive(BUILT/(path+'.pkb'), BUILT/(path+'.pkh')))


def test_art():
    skin = GameData().doc('palskin2d.json')['entries'][SKIN]['colors'][:3]
    faces = archive('face2d/fac')
    index = (BUILT/'pic3d/ih.pkh').read_bytes()
    icons = (BUILT/'pic3d/ih.pkb').read_bytes()
    count, = struct.unpack_from('<H', index, 22)
    size, = struct.unpack_from('<I', index, 28)
    keys = [struct.unpack_from('<I', index, 48+8*i)[0] for i in range(count)]
    sprites = (BUILT/'spr/char/pph.pkb').read_bytes()
    offsets = {k: p for k, p, _, _ in struct.iter_unpack('<4I', (BUILT/'spr/char/pph.pkh').read_bytes())}
    for unit, clone in CLONES.items():
        assert faces[clone*100] == (BUILT/f'face2d/fac/fac{clone:06}00.pac').read_bytes()
        original, ghost = [Image.open(DATA/f'face2d/fac/fac{i:06}00.png') for i in (unit, clone)]
        assert original.getpalette() != ghost.getpalette()
        assert original.point([0]+[1]*255).tobytes() == ghost.point([0]+[1]*255).tobytes()
        source, dest = (keys.index(i)*size for i in (unit, clone))
        assert icons[source:source+size] != icons[dest:dest+size]
        start = offsets[zlib.crc32(f'pph{clone}.plt'.encode())]
        icon = Image.open(DATA/f'pic3d/ih/ih{clone}.png')
        assert struct.unpack_from('<3H', sprites, start+26) == tuple(skin)
        assert icon.getpalette() != Image.open(DATA/f'pic3d/ih/ih{unit:04}.png').getpalette()
    nanriku = Image.open(DATA/f'face2d/fac/fac{CLONES[504]:06}00.png').convert('RGB')
    for point in ((29, 10), (30, 27), (17, 42), (45, 42)):
        red, green, blue = nanriku.getpixel(point)
        assert red > 220 and red > blue > green, point
    for point in ((47, 16), (48, 18), (49, 20)):
        assert nanriku.getpixel(point) == nanriku.getpixel((30, 7))
    meiji = Image.open(DATA/f'face2d/fac/fac{CLONES[3898]:06}00.png').convert('RGB')
    for point in ((12, 48), (54, 49), (10, 55), (58, 56)):
        red, green, blue = meiji.getpixel(point)
        assert red > blue > green, point
    assert len({meiji.getpixel((x, 52)) for x in range(28, 39)}) == 1
    for point in ((17, 46), (48, 46), (33, 41)):
        red, green, blue = meiji.getpixel(point)
        assert red > green > blue, point
    for kind in ('pbf', 'psf', 'pbh', 'psh'):
        packed = archive('model/char/'+kind)
        for unit, clone in CLONES.items():
            base, variant = packed[unit*100], packed[clone*100]
            start = nsbtx.read_tex0(base, nsbtx.find_tex0(base))['palData']
            assert base[:start] == variant[:start] and base[start:] != variant[start:]
            assert variant == (DATA/f'model/char/{kind}/{kind}{clone:06}00.nsbmd').read_bytes()
    for kind in ('po_e', 'mgu_tu', 'pkup_e'):
        original, ghost = [source_label(kind, team) for team in (668, TEAM)]
        assert original.tobytes() == ghost.tobytes() and original.getpalette() != ghost.getpalette()


def test_dakuten():
    for kind, x, y, width, ink in (('po_t', 15, 3, 2, 15), ('po_n', 13, 14, 1, 15),
                                  ('gmdn_s', 10, 3, 2, 14), ('mgu_td', 18, 3, 1, 15),
                                  ('po_s', 107, 11, 1, 15), ('pkup_t', 6, 4, 1, 4)):
        label = source_label(kind, TEAM)
        for row in (y, y+1):
            marks = [label.getpixel((x+i, row)) == ink for i in range(2*width+1)]
            assert marks == [True]*width + [False] + [True]*width, kind
        assert archive('pic2d/team/'+kind)[TEAM] == (BUILT/f'pic2d/team/{kind}/{kind}{TEAM:08}.pac').read_bytes()


if __name__ == '__main__':
    test_squad()
    test_art()
    test_dakuten()
    print('Ghost Valley roster, stats, fixture, art and six dakuten checks passed')
