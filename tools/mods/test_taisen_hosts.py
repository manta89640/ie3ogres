"""Check the packed Taisen hosts, postgame flag and original NPCs."""
import struct
from hashlib import sha256

from great_valley import GameData, ROOT
from great_valley_story import call, expr, functions, ssd, text
from taisen_hosts import (BLACK_SUIT, RAIMON_TEACHER, STEEL_TOWER, RAIMON_GATE,
                          event_id, install_hosts)
from test_great_valley_recruits import archive

# Event and dialogue bytes together, before the first custom route (b2127c2f5^).
ORIGINALS = {
    36110526: 'd93961aa31df07de3fadd802a01e432cf136be09f4d719de8bc3a5725a17d746',
    36156509: '76dc8e63a006cc274c411b9d03e7e9a3c66d1e9dc91df589f20b385d22e5e233',
    36154006: 'f9907290ae8967f52cad58cef7abe3176560c42adb17491c22d4e839c24c9672',
}


def test_hosts():
    events, messages = archive('eve'), archive('evet')
    for code, digest in ORIGINALS.items():
        assert sha256(events[code] + messages[code]).hexdigest() == digest
    rebuilt, lines = events.copy(), messages.copy()
    install_hosts(rebuilt, lines)
    assert (rebuilt, lines) == (events, messages)

    npc_ids = {u for u, in struct.iter_unpack('<H', (ROOT / 'build/files/data_iz/logic/unitno_npc.dat').read_bytes())}
    players = {player['unitNo'] for player in GameData().load_players()}
    assert {BLACK_SUIT, RAIMON_TEACHER} <= npc_ids - players
    for area, unit, bank, team, title in (
        (STEEL_TOWER, BLACK_SUIT, 0, 669, 'エクストリーム対戦ルート'),
        (RAIMON_GATE, RAIMON_TEACHER, 1, 673, 'イングランドのクラブ'),
    ):
        tree = text.tree_from_insts(ssd.parse(events[area], False))
        field = tree[1]['block']
        spawn = call(0x3058, unit, 26)
        index, = (i for i, node in enumerate(field) if spawn in node.get('block', []))
        actors = field[index]['block']
        if area == STEEL_TOWER:
            assert field[index-1] == call(0x6008, expr(0x7004, {'var': 'G11'}, 0))
        else:
            assert call(0x3058, 1540, 6, 401) in actors and call(0x3058, 1565, 9) in actors
        code = event_id(unit)
        assert title.encode('cp932') in messages[code]
        script = ssd.parse(events[code], False)
        assert not any(i.op == 0x30F6 for i in script)
        assert [i.args for i in script if i.op == 0x30F5] == [[(1, bank)]]
        tree = text.tree_from_insts(script)
        handlers = {kind: tree[b]['block'] for _, kind, b in functions(tree)}
        helpers = {kind for kind in handlers if 0x2000 <= kind < 0x2100}
        assert {op.op for op in script if 0x2000 <= op.op < 0x2100} <= helpers
        assert any(op.get('op') == 0x307E and op['args'] == [{'int': 7}] for op in handlers[0x2041])
        talk = handlers[4131]
        if bank == 0:
            assert talk[1] == call(0x6008, expr(0x7004, {'var': 'G11'}, 0))
            talk = talk[2]['block']
        prompt = talk.index(call(0x3057))
        assert talk[prompt+1] == call(0x6008, expr(0x4020))
        accept = talk[prompt+2]['block']
        assert call(0x7001, {'ptr': 'G63'}, team) in accept
        board = call(0x2024, expr(0x4045, 0), 0)
        assert board in accept and handlers[4115][0] == board
        end = [call(0x7001, {'ptr': 'G63'}, 0), call(0x201E)]
        assert handlers[4115][-2:] == handlers[4133] == end


if __name__ == '__main__':
    test_hosts()
    print('Taisen hosts and restored NPCs OK')
