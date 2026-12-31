"""Cast Great Valley players by entrance, independently of the playable squad."""
from great_valley_story import call, functions
from gv_script import (BIANCA, KARYU, LEO, NANRIKU, NARITA, SANZOU, SHITOU, TAJIN,
                       TRICK, VISUAL_ACTOR_OPS, YUGE)


def join_scrimmage_runs(tree):
    # Sanzou covers the near side first, then crosses to the far side before the interception.
    drill, = (tree[b]['block'] for _, fn, b in functions(tree) if fn == 0x1017)
    runner = [{'int': 3006}, {'int': 1}]
    defender = [{'int': 2472}, {'int': 1}]
    if not any(n.get('op') == 0x3058 and n['args'][:2] == defender for n in drill):
        return
    destination = next(n['args'][2:] for n in drill if n.get('op') == 0x305A and n['args'][:2] == defender)
    crossed = False

    def combine(nodes):
        nonlocal crossed
        kept = []
        for index, node in enumerate(nodes):
            if 'block' in node:
                combine(node['block'])
                if index and nodes[index - 1] == call(0x6014, 251) and any(
                        cmd.get('op') == 0x305B and cmd['args'][:2] == runner for cmd in node['block']):
                    crossed = True
            elif node['op'] in VISUAL_ACTOR_OPS or node['op'] == 0x3058:
                args = node['args']
                if args[:2] == defender:
                    if not crossed or node['op'] in (0x3058, 0x3059):
                        continue
                    args[:2] = runner
                elif args[:2] == runner:
                    if crossed and node['op'] not in (0x3058, 0x3059):
                        continue
                    if node['op'] == 0x305B:
                        assert args[-1] == {'int': 90}
                        args[2:] = [*destination, {'int': 326 - 251 - 1}]
            kept.append(node)
        nodes[:] = kept

    combine(drill)
    assert crossed


# Repeated entrances include uniform changes before the actor is released.
SCENE_CAST = {
    32010900: {5: (NANRIKU,) * 4},
    32011100: {12: (KARYU,)},
    32011300: {12: (LEO,), 2338: (KARYU,)},
    32011350: {5: (YUGE,), 2352: (LEO,)},
    32011400: {5: (YUGE,)},
    32011500: {5: (SHITOU,)},
    32020100: {3004: (YUGE,)},
    32020200: {3004: (SANZOU,)},
    32020300: {3004: (LEO, LEO)},
    32020350: {
        2: (TRICK, TRICK, NARITA), 3: (BIANCA, BIANCA, YUGE),
        2352: (TAJIN, TAJIN), 2404: (NARITA, NARITA), 3004: (LEO, LEO, LEO),
        5: (TAJIN,), 2338: (NANRIKU,), 12: (KARYU,),
    },
    32020600: {2352: (SHITOU,), 3004: (LEO,)},
    32020700: {
        2472: (SHITOU, SHITOU), 3004: (None, TRICK, TRICK, NARITA, NARITA),
        2404: (YUGE, YUGE),
    },
    32020800: {12: (14,)},
    32021000: {2404: (TAJIN,), 12: (NARITA,)},
    32021200: {3004: (NARITA,), 12: (SANZOU,)},
    32021700: {5: (SANZOU,)},
    32021850: {5: (SHITOU,), 2404: (TRICK,)},
    32021900: {2404: (SHITOU, SHITOU, SANZOU, SANZOU), 3004: (YUGE, YUGE)},
    32022000: {3004: (None, None, KARYU), 2404: (None, None, NARITA), 2352: (YUGE,), 5: (SHITOU,)},
    32030100: {5: (SHITOU, SHITOU), 12: (SANZOU,)},
    32030600: {
        5: (BIANCA,), 2472: (KARYU,), 3004: (YUGE, NARITA, NARITA),
        2352: (TAJIN, TAJIN), 2404: (TRICK, TRICK), 12: (SANZOU, SANZOU),
    },
    32030800: {2352: (BIANCA, YUGE), 5: (SHITOU,), 2404: (TRICK,), 2472: (NARITA,), 12: (SHITOU,)},
    32031100: {2404: (TAJIN,), 2352: (BIANCA,), 30: (SHITOU,), 3: (YUGE,)},
    32031200: {
        2404: (None, None, None, None, SANZOU, SANZOU),
        3004: (None, None, None, None, SHITOU, SHITOU), 5: (YUGE, YUGE),
    },
    32041300: {11: (NANRIKU, NANRIKU, None, None), 31: (LEO, LEO, None, None)},
    32041500: {11: (LEO, LEO), 12: (KARYU,)},
    32050700: {12: (KARYU,)},
    32052400: {11: (KARYU, KARYU, None, None, TAJIN, TAJIN, TAJIN, TAJIN),
               31: (YUGE, YUGE, None, None, YUGE, YUGE, YUGE, YUGE)},
    32060200: {12: (LEO,)},
    32061800: {11: (SANZOU,) * 4},
    32070200: {12: (SHITOU, SHITOU)},
    32071200: {11: (SANZOU,) * 5, 31: (SHITOU,) * 3},
    32071250: {11: (SANZOU,) * 5, 31: (SHITOU, SHITOU)},
    32080300: {12: (KARYU,)},
    32080400: {12: (KARYU,)},
    32090600: {12: (KARYU,)},
    32090800: {12: (KARYU,)},
    32101600: {11: (SANZOU,) * 4},
    32101650: {11: (SANZOU, SANZOU)},
}
