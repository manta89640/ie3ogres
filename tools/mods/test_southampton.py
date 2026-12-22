"""Check the Knights route reward and the packed Southampton uniforms after make mod."""
import struct
import zlib

from great_valley import DATA, ROOT, GameData, colors, ieutil, table
from actscript.build import load_compression, read_archive
from southampton_kit import CREST, PALETTE, PORTRAITS
from test_great_valley_uniforms import portrait_palettes, texture, indices

BUILT = ROOT / 'build/files/data_iz'


def test_reward():
    logic = BUILT / 'logic'
    node = (logic / 'PracticeGame0F.dat').read_bytes()[12*74:13*74]
    assert node[12:38].split(b'\0')[0].decode('cp932') == 'ナイツオブクィーン'
    match, = struct.unpack_from('<H', node, 60)
    team, bonus = struct.unpack_from('<H10xH', (logic / 'games.dat').read_bytes(), match*48)
    assert team == 50 and match == bonus == 79
    game = GameData()
    for name in ('clbonus', 'wearset'):
        doc = game.doc(name + '.json')
        schema = table.parse_schema(doc['schema'])
        data = bytearray()
        for row in doc['entries']:
            table.encode_record(schema, row, data)
        assert data == (logic / (name + '.dat')).read_bytes()
    rewards = game.doc('clbonus.json')['entries']
    assert rewards[bonus]['dropItems'] == [969, 995, 924]
    assert rewards[bonus]['dropRates'] == [25, 20, 5]
    assert rewards[8]['dropItems'][:2] == [955, 975]
    item = ieutil.decrypt_dat((logic / 'item.dat').read_bytes()[969*44:970*44], 44)
    assert item[:29].split(b'\0')[0].decode('cp932') == 'サウサンプトンウェア'
    assert struct.unpack_from('<B8xH', item, 29) == (21, 565)
    order = [n for n, in struct.iter_unpack('<H', (logic / 'itemsortlist.dat').read_bytes())]
    assert order.count(969) == 1
    assert all(team['wearNo'] != 565 for team in game.load_teams())


def sprites(name):
    path = BUILT / 'spr/char' / name
    data = path.with_suffix('.pkb').read_bytes()
    rows = list(struct.iter_unpack('<4I', path.with_suffix('.pkh').read_bytes()))
    assert [r[0] for r in rows] == sorted(set(r[0] for r in rows))
    return {key: data[start:start+size] for key, start, size, _ in rows}


def test_uniforms():
    for suffix in ('pkb', 'pkh'):
        path = f'face2d/ppu.{suffix}'
        assert (BUILT / path).read_bytes() == (DATA / path).read_bytes()
    for folder, prefix in [('model/char', 'ptb'), ('face2d', 'fab')]:
        archive = BUILT / folder / prefix
        packed = dict(read_archive(archive.with_suffix('.pkb'), archive.with_suffix('.pkh')))
        sources = list((DATA / folder / prefix).glob(prefix + ('0052*.nsbtx' if prefix == 'ptb' else '52*.png')))
        assert len(sources) == (4 if prefix == 'ptb' else 14)
        for source in sources:
            expected = source if prefix == 'ptb' else archive / (source.stem + '.pac')
            assert packed[int(source.stem[3:])] == expected.read_bytes()
    bodies = sprites('pcb')
    palettes = sprites('ppb')
    portraits = portrait_palettes()
    wear = GameData().doc('wearset.json')['entries']
    for variant in range(1, 5):
        row = wear[564 + variant]
        code = 5200 + variant
        assert code == row['teamNo']*100 + row['param9'] == row['palette'] == row['param6']
        assert row['type'] == (1 if variant % 2 else 2) and row['param5'] == 3
        mini = struct.unpack('<16H', palettes[zlib.crc32(f'ppb{code:04}.plt'.encode())])
        original = texture(2801 if variant % 2 else 1502)
        kit = texture(code)
        assert kit['textures'] == original['textures']
        badge = indices(kit, 'sch00')
        pixels = [n for b in badge for n in (b & 15, b >> 4)]
        rows = [''.join(str(n) if n else '.' for n in pixels[i:i+16]) for i in range(0, 256, 16)]
        assert rows == ['.'*16]*2 + [row + '.'*6 for row in CREST] + ['.'*16]
        assert set(pixels) == set(range(7)) and kit['textures']['sch00']['transparent0']
        palette = kit['palData'] + kit['palettes']['sch00_pl']
        assert kit['data'][palette:palette+32] == PALETTE
        shirt = struct.unpack_from('<16H', kit['data'], kit['palData'] + kit['palettes']['uni00_pl'])
        accents = (2, 5) if variant % 2 else (10, 15)
        assert mini[11:13] == tuple(shirt[i] for i in accents)
        assert portraits[code][1:12] == struct.unpack('<11H', colors(PORTRAITS[code]))
        assert len(set(portraits[code][1:12])) == 11
        for body in (DATA / 'face2d/fab').glob(f'fab{code}*.png'):
            data = body.read_bytes()
            start = data.index(b'PLTE') + 7
            assert data[start:start+33] == bytes.fromhex(PORTRAITS[code])
        if variant % 2:
            assert indices(kit, 'uni00') != indices(original, 'uni00')
    unpack = load_compression().lz_uncompress
    for role in (4, 24):
        for size in (0, 1):
            for mode in (0, 50):
                code = size*10000 + role*100 + mode
                stock, edited = [unpack(bodies[zlib.crc32(f'pcb{n:08}.pac_'.encode())])
                                 for n in (code, code + 3000000)]
                start, length = struct.unpack_from('<II', stock, 12)
                assert stock != edited and stock[:start] == edited[:start]
                assert stock[start+length:] == edited[start+length:]
                for a, b in zip(stock, edited, strict=True):
                    assert bool(a & 15) == bool(b & 15) and bool(a >> 4) == bool(b >> 4)


if __name__ == '__main__':
    test_reward()
    test_uniforms()
    print('Southampton route and uniform checks passed')
