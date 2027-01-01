"""Install the two custom Taisen hosts and their field events."""
import tempfile
from pathlib import Path

from english_clubs import FIRST_TEAM
from great_valley_story import call, encode, expr, functions, ssd, story, text
from shroud_academy import EXTREME_TITLE, TEAM
from shroud_story import Dialogue, fixed

PRINCIPAL = 36110526
RAIMON_GATE = 35020740
STEEL_TOWER = 35020160
RAIMON_TEACHER = 1623
BLACK_SUIT = 1758
SPECIAL_NPC = 26
GAME_CLEARED = expr(0x7004, {'var': 'G11'}, 0)


def event_id(unit):
    return 36000000 + 100 * unit + SPECIAL_NPC


def place_host(unit, x, y, z):
    return [call(0x3058, unit, SPECIAL_NPC),
            call(0x305A, unit, SPECIAL_NPC, fixed(x), fixed(y), fixed(z)),
            call(0x305C, unit, SPECIAL_NPC, fixed(0))]


def steel_tower(script):
    tree = text.tree_from_insts(ssd.parse(script, False))
    field = tree[1]['block']
    assert call(0x3058, 1691, 7) in field[1]['block']
    if field[-2] == call(0x6008, GAME_CLEARED):
        assert field[-1]['block'][0] == call(0x3058, BLACK_SUIT, SPECIAL_NPC)
        del field[-2:]
    field.extend([call(0x6008, GAME_CLEARED), {'block': place_host(BLACK_SUIT, 3.5, 3.3, -4)}])
    return encode(tree)


def raimon_gate(script):
    tree = text.tree_from_insts(ssd.parse(script, False))
    # Follow the gate students' visibility during story scenes.
    students, = (n['block'] for n in tree[1]['block'] if call(0x3058, 1540, 6, 401) in n.get('block', []))
    teacher = place_host(RAIMON_TEACHER, 8, .07, 14)
    if teacher[0] in students:
        start = students.index(teacher[0])
        del students[start:start+3]
    students.extend(teacher)
    return encode(tree)


def challenge(events, messages, unit, bank, team, question, farewell):
    # The field VM resolves 0x20xx calls, including the board menu, within the active event.
    template = text.tree_from_insts(ssd.parse(events[PRINCIPAL], False))
    start = next(i for i, kind, _ in functions(template) if kind == 4131)
    helpers = template[:start]
    assert [kind for _, kind, _ in functions(helpers)] == list(range(0x2000, 0x2044))
    windows = (i.args[0][1] for i in text.insts_from_tree(helpers) if i.op == 0x301D)
    end = max(sum(map(int, ref[1:].split(','))) for ref in windows if ref.startswith('@'))
    lines = Dialogue(messages[PRINCIPAL][:end])
    portrait = call(0x301A, 1, unit, 0, 1)
    prompt = lines.window(question)
    prompt['wait'] = 0
    select = call(0x30F5, bank)
    select['wait'] = 0
    clear = call(0x7001, {'ptr': 'G63'}, 0)
    board = call(0x2024, expr(0x4045, 0), 0)
    launch = [
        call(0x3013, 0, 0, 1000), call(0x3005, 0), call(0x2022, 10),
        call(0x7001, {'ptr': 'G10'}, 4), call(0x4058, 4),
        call(0x7001, {'ptr': 'G26'}, expr(0x40CA, 2)), call(0x4048, expr(0x40CA, 2)), call(0x4016, 2),
    ]
    # Select the save bank without marking its stock route opened.
    accept = [
        call(0x301E), call(0x7001, {'ptr': 'G63'}, team), select,
        call(0x3005, 0), call(0x2041), call(0x306D, 64), call(0x301E), board, call(0x3004, 0),
        call(0x6008, expr(0x7003, {'var': 'F5'}, 255)), {'block': launch},
    ]
    offer = [
        portrait, prompt, call(0x3057), call(0x6008, expr(0x4020)), {'block': accept},
        call(0x600C, 1), {'block': [call(0x301E)]},
    ]
    if unit == BLACK_SUIT:
        offer = [call(0x6008, GAME_CLEARED), {'block': offer}]
    talk = [call(0x201B), *offer, call(0x6008, expr(0x7004, {'var': 'G10'}, 4)),
            {'block': [clear, call(0x3004, 0), call(0x201E)]}]
    result = [board, call(0x2034, 65535, expr(0x4027)), call(0x3004, 0),
              portrait, lines.window(farewell), call(0x301E), call(0x4097), clear, call(0x201E)]
    tree = [
        *helpers, call(0x3001, 69, 4131), call(0x6012, expr(0x7003, {'var': 'G10'}, 1)), {'block': talk},
        call(0x3001, 70, 4115), call(0x6012, expr(0x7003, {'var': 'G10'}, 4), expr(0x7003, {'var': 'G8'}, 10)),
        {'block': result},
        call(0x3001, 71, 4133), call(0x6012, 1), {'block': [clear, call(0x201E)]},
    ]
    return encode(tree), bytes(lines.data)


def install_hosts(events, messages):
    events[STEEL_TOWER] = steel_tower(events[STEEL_TOWER])
    events[RAIMON_GATE] = raimon_gate(events[RAIMON_GATE])
    extreme, clubs = event_id(BLACK_SUIT), event_id(RAIMON_TEACHER)
    events[extreme], messages[extreme] = challenge(
        events, messages, BLACK_SUIT, 0, TEAM, EXTREME_TITLE + 'に|挑戦するか？', 'また　ここで待っているぞ。')
    events[clubs], messages[clubs] = challenge(
        events, messages, RAIMON_TEACHER, 1, FIRST_TEAM, 'イングランドのクラブに挑戦する？', 'また　試合をしよう！')


def install():
    paths = {name: [story.SCRIPTS / (name + ext) for ext in ('.pkb', '.pkh')] for name in ('eve', 'evet')}
    records = {name: dict(story.read_archive(*pair)) for name, pair in paths.items()}
    install_hosts(records['eve'], records['evet'])
    with tempfile.TemporaryDirectory() as temp:
        for name, pair in paths.items():
            targets = [Path(temp) / path.name for path in pair]
            story.pack(sorted(records[name].items()), *targets, compress=name == 'eve')
            assert dict(story.read_archive(*targets)) == records[name]
            for path, target in zip(pair, targets):
                path.write_bytes(target.read_bytes())


if __name__ == '__main__':
    install()
