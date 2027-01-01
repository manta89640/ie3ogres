"""Rebuild the Great Valley player study from the fork and a stock Git revision."""
import argparse
import csv
import json
import struct
import subprocess
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from statistics import mean

from great_valley import GameData, ROOT, STATS, UNITS, ieutil, table
from shroud_academy import NODE

STOCK = 'f2f24ed05cdf3c5bc9870261d15606f62859b75d'
FOCUS = dict(zip((*UNITS, 3948), (
    'Karyu Shitou Yoroi Yuge Nanriku Narita Bianca Leo Tajin Trick Sanzou Meiji '
    'Robotex Dream Yoshimine Suma Salem Bartemi Kage-Reo').split(), strict=True))
ELEMENTS = ('None', 'Wind', 'Wood', 'Fire', 'Earth')
POSITIONS = ('', 'GK', 'DF', 'MF', 'FW')
ROLES = {'Shot': (9, 0), 'Save': (10, 0), 'Dribble': (25, 0), 'Block': (27, 0),
         'Screen': (28, 2), 'Counter': (32, 4), 'Long': (9, 1), 'Chain': (9, 8)}
AURAS = {9: (53, 70), 10: (51,), 25: (55, 72), 27: (54, 71)}
BUILDS = ('Natural', 'Trained', 'Notebook', 'Solo', 'Books', 'Twice', 'Prize')
BEATS = {1: 4, 2: 1, 3: 2, 4: 3}


def stock_game(revision):
    game = GameData()
    for name in ('unitbase', 'unitbase.str', 'unitstat', 'uschool', 'command', 'command.str',
                 'lvup_command', 'unitcalc', 'calcbase'):
        path = f'{name}.json'
        game.docs[path] = json.loads(subprocess.check_output(
            ['git', 'show', f'{revision}:files/data_iz/logic/{path}'], cwd=ROOT))
    return game


def manuals(game):
    items = game.doc('item.json')
    schema = table.parse_schema(items['schema'])
    result = {}
    for item, row in enumerate(items['entries']):
        raw = bytearray()
        table.encode_record(schema, row, raw)
        record = ieutil.decrypt_dat(raw, 44)
        if record[29] == 15:
            result[int.from_bytes(record[30:32], 'little')] = item
    return result


def supplies(game):
    sources = {}
    for shop, row in enumerate(struct.iter_unpack('<32H', (game.logic/'shop.dat').read_bytes())):
        if shop != 3:
            for item in row:
                sources.setdefault(item, set()).add(f'shop {shop}')
    matches = game.doc('games.json')
    records = table.encode_entries(matches['schema'], matches['entries'])
    rewards = game.doc('clbonus.json')['entries']
    for route in range(12):
        for node in NODE.iter_unpack((game.logic/f'PracticeGame{route}F.dat').read_bytes()):
            kind = node[0] & 255
            if kind == 2:
                for item in (node[5], int.from_bytes(node[6][-2:], 'little')):
                    sources.setdefault(item, set()).add(f'route {route} chest {node[1] & 255}')
            elif kind in (1, 3):
                bonus, = struct.unpack_from('<H', records, node[8]*48+12)
                reward = rewards[bonus]
                for item, rate in zip(reward['dropItems'], reward['dropRates']):
                    if rate:
                        sources.setdefault(item, set()).add(f'route {route} match {node[8]}')
    return sources


def allocate(stats, budget, weights):
    trained = list(stats)
    for index in sorted(range(7), key=weights.__getitem__, reverse=True):
        if not weights[index]:
            break
        gain = min(50, budget)
        trained[index] += gain
        budget -= gain
    return trained


def cost_rate(skills):
    saving = 75 if 60 in skills else 100
    return saving * (120 if 61 in skills else 100) // 100


def base_power(weights, stats, move_power):
    total = sum(w * value for w, value in zip(weights[6:13], stats, strict=True))
    base = (total + weights[5] * move_power) * 41 // 4096
    return base * (100 + weights[1]) // 100


def combination_stats(leader, *helpers):
    if not helpers:
        return leader
    weights = (60, 40) if len(helpers) == 1 else (50, 25, 25)
    return [sum(w * v for w, v in zip(weights, values, strict=True)) // 100
            for values in zip(leader, *helpers, strict=True)]


def final_power(base, roll, matchup, affinity, percent, kanpeki, link, partners=0):
    power = base + base * roll // 100
    power += power * matchup // 100
    power += power * affinity // 100
    power = power * percent // 100
    if kanpeki:
        power = power * 115 // 100
    power += power * (0, 3, 5)[partners] // 100
    if link:
        power += power // 5
    return power


def write_rows(path, rows):
    with path.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


class Study:
    def __init__(self, game, stock=False):
        self.stock = stock
        self.players = {p['unitNo']: p for p in game.load_players()
                        if p['unitNo'] and p['tpLv99'] and (p['unitNo'] < 3931 or p['unitNo'] == 3948)}
        self.commands = game.load_commands()
        self.weights = [r['weights'] for r in game.doc('unitcalc.json')['entries']]
        self.params = [r['value'] for r in game.doc('calcbase.json')['entries']]
        self.sources = {} if stock else supplies(game)
        self.manuals = {} if stock else {j: item for j, item in manuals(game).items() if item in self.sources}
        growth = {r['growthType']: max(step['powerBonus'] for step in r['grades'] if step['usesNeeded'] < 255)
                  for r in game.doc('lvup_command.json')['entries']}
        self.peak = [m['power'] + growth.get(m['growthType'], 0) for m in self.commands]
        self.moves = {i: tuple(p[f'learn{j}Command'] for j in range(4)) for i, p in self.players.items()}
        self.stats = {i: [p[k+'Lv99'] for k in STATS] for i, p in self.players.items()}
        self.budget = {i: p['statTotalCap'] - sum(self.stats[i]) for i, p in self.players.items()}
        self.options = {}
        self.results = {}

    def name(self, i):
        return self.players[i]['nickname'] if self.stock else FOCUS.get(i, self.players[i]['nickname'])

    def eligible(self, move, role):
        kind, flags = ROLES[role]
        return move['category'] == {9: 7, 10: 8, 25: 5, 27: 6, 28: 6, 32: 7}[kind] and (
            not flags or move['flags'] & flags)

    def permitted(self, p, j):
        condition = self.commands[j]['conditionIdx']
        if not condition:
            return True
        if 2 <= condition <= 6:
            return p['bodyType'] in {2: (0,), 3: (1,), 4: (2,), 5: (0, 2), 6: (0, 1)}[condition]
        if 34 <= condition <= 37:
            return p['position'] == condition-33
        if condition in (30, 33):
            return p['gender'] == (2 if condition == 30 else 1)
        if condition in (31, 32):
            return p['element'] == (3 if condition == 31 else 1)
        if condition == 43:
            return p['element'] in (2, 3, 4)
        return condition in (50, 51) and p['unitNo'] == 15

    def book_moves(self, role, p):
        element = p['element']
        key = role, element, p['gender'], p['bodyType'], p['unitNo'] == 15
        if key not in self.options:
            choices = [self.commands[j] for j in self.manuals]
            choices = [m for m in choices if self.eligible(m, role) and self.permitted(p, m['id']) and m['power']]
            best = {}
            for m in sorted(choices, key=lambda m: (abs(m['tpCost']), -self.peak[m['id']], m['partnerCount'])):
                group = (m['element'] == element, m['partnerCount'])
                if self.peak[m['id']] > best.get(group, 0):
                    best[group] = self.peak[m['id']]
                    self.options.setdefault(key, []).append(m['id'])
        return self.options[key]

    def percent(self, kind, skills, penalty=100, procs=(), group=None):
        multiplier = penalty
        boosts = AURAS.get(kind, ())
        if group and kind in (9, 25, 27) and group != {9: 4, 25: 2, 27: 3}[kind]:
            boosts = (None, *boosts[1:])
        for j in (*boosts[:1], 61):
            if j in skills:
                multiplier = multiplier * self.commands[j]['power'] // 100
        for proc in procs:
            multiplier = multiplier * proc // 100
        for j in (*boosts[1:], 77):
            if j in skills:
                multiplier = multiplier * self.commands[j]['power'] // 100
        return multiplier

    def best(self, i, role, build):
        kind, _ = ROLES[role]
        p, known = self.players[i], self.moves[i]
        budget = 0 if build == 'Natural' else max(0, self.budget[i] + (0 if build == 'Trained' else 20))
        tp = p['tpLv99'] + (0 if build == 'Natural' else 20)
        w = self.weights[kind]
        stats = allocate(self.stats[i], budget, w[6:13])
        element = p['element']
        native = [j for j in known if self.eligible(self.commands[j], role)]
        if build == 'Solo':
            native = [j for j in native if not self.commands[j]['partnerCount']]
        books = build in ('Books', 'Twice', 'Prize')
        taught = self.book_moves(role, p) if books else []
        available = [61, 77, *AURAS.get(kind, ())]
        if build == 'Twice':
            available.append(60)
        if build == 'Prize':
            available.append(83)
        available = [j for j in available if j not in known and j in self.manuals and self.permitted(p, j)]
        best = None
        for slots in range(3 if books else 1):
            for additions in combinations(available, slots):
                skills = known + additions
                rate = cost_rate(skills)
                limit = tp // (2 if build == 'Twice' else 1)
                percent = self.percent(kind, skills)
                candidates = native if slots == 2 else native + taught
                for j in candidates:
                    m = self.commands[j]
                    cost = abs(m['tpCost']) * rate // 100
                    if not cost or cost > limit:
                        continue
                    same = self.params[6] if element == m['element'] else 0
                    link = kind == 9 and m['partnerCount'] and (84 in skills or j == 487)
                    base = base_power(w, stats, self.peak[j])
                    power = final_power(base, w[2] // 2, 0, same, percent, 83 in skills, link,
                                        0 if self.stock else m['partnerCount'])
                    extra = additions if j in known else (j,) + additions
                    key = power, -cost, -m['partnerCount'], -len(extra), -j
                    if not best or key > best[0]:
                        best = key, j, extra, base, stats
        return best

    def rank(self, role, build):
        board = {}
        for i in self.players:
            result = self.best(i, role, build)
            if result:
                board[i] = result
        counts = Counter(v[0][0] for v in board.values())
        rank = 1
        ranks = {}
        for power in sorted(counts, reverse=True):
            ranks[power] = rank
            rank += counts[power]
        self.results[role, build] = {i: (ranks[key[0]], key[0], -key[1], j, extra, base, stats)
                                     for i, (key, j, extra, base, stats) in sorted(
                                         board.items(), key=lambda pair: pair[1][0], reverse=True)}

    def run(self):
        for role in ROLES:
            builds = ('Notebook',) if self.stock else BUILDS if role not in ('Long', 'Chain', 'Counter') else ('Notebook',)
            for build in builds:
                self.rank(role, build)

    def rolls(self, i, opponent, role, build, distance=0, mode=0, gear=0, action=None):
        kind = ROLES[role][0]
        group = None
        if action:
            j, stats, group = action
            extra = ()
            base = base_power(self.weights[kind], stats, self.peak[j])
        else:
            _, _, _, j, extra, base, stats = self.results[role, build][i]
        skills, opposition = self.moves[i] + extra, self.moves[opponent]
        p = self.players[i]
        elem = p['element']
        m = self.commands[j]
        advantage = BEATS[elem] == self.players[opponent]['element'] and 66 not in skills + opposition
        matchup = (self.commands[62]['power'] if 62 in skills else self.params[5]) if advantage else 0
        affinity = self.params[6] if elem == m['element'] else 0
        penalty = 90 if 57 + p['gender'] in opposition else 100
        link = kind == 9 and m['partnerCount'] and (84 in skills or j == 487)
        w = self.weights[kind]
        if gear:
            boosted = stats.copy()
            boosted[0 if kind == 9 else 2] += gear
            base = base_power(w, boosted, self.peak[j])
        effects = []
        if 65 in skills:
            effects.append([(100, .9), (150, .1)])
        if 67 in skills:
            effects.append([(100 + x, .2) for x in range(5)])
        if 68 in skills:
            effects.append([(150, .1)] + [(100 - x, .18) for x in range(5)])
        distribution = Counter()
        for outcomes in product(*effects):
            chance = 1
            for _, likelihood in outcomes:
                chance *= likelihood
            multiplier = self.percent(kind, skills, penalty, [v for v, _ in outcomes], group)
            for roll in range(w[2]):
                raw = base + base * roll // 100
                raw += raw * w[4] * mode // 100
                power = final_power(raw, 0, matchup, affinity, multiplier, 83 in skills, link,
                                    0 if self.stock else m['partnerCount'])
                power += int(power * distance / 100)
                distribution[power] += chance / w[2]
        return distribution

    def odds(self, attacker, defender, build, goal=True, distance=0, mode=0, gear=0):
        shot, save = ('Shot', 'Save') if goal else ('Dribble', 'Block')
        left = self.rolls(attacker, defender, shot, build, distance, mode, gear)
        right = self.rolls(defender, attacker, save, build, gear=gear)
        return compare(left, right, shot)

    def export(self, path):
        rows = []
        for (role, build), board in self.results.items():
            for i, (rank, power, cost, j, extra, base, stats) in board.items():
                p = self.players[i]
                move = self.commands[j]
                tp = p['tpLv99'] + (0 if build == 'Natural' else 20)
                rows.append(dict(role=role, build=build, rank=rank, eligible=len(board), id=i, name=self.name(i),
                                 full_name=p['fullname'], position=POSITIONS[p['position']], element=ELEMENTS[p['element']],
                                 power=power, move=move['name'], move_id=j, partners=move['partnerCount'],
                                 manuals=' / '.join(self.commands[k]['name'].strip() for k in extra),
                                 cost=cost, tp=tp, uses=tp//cost, gp=p['gpLv99'] + (0 if build == 'Natural' else 20),
                                 **dict(zip('kick body guard control speed guts stamina'.split(), stats)),
                                 learned=' / '.join(self.commands[k]['name'].strip() for k in self.moves[i])))
        write_rows(path, rows)


OPPOSITE = {'Shot': 'Save', 'Save': 'Shot', 'Block': 'Dribble', 'Dribble': 'Block'}
SEQUENCES = {
    'GK': {'G': 35, 'GG': 45, 'GGG': 20},
    'DF': {'B': 40, 'BB': 30, 'BD': 20, 'D': 10},
    'MF': {'D': 20, 'B': 20, 'BD': 30, 'DS': 15, 'S': 15},
    'FW': {'S': 35, 'SS': 30, 'DS': 25, 'D': 10},
}
LETTERS = {'Shot': 'S', 'Save': 'G', 'Dribble': 'D', 'Block': 'B'}


def panel(stock):
    groups = {}
    for role in OPPOSITE:
        board = stock.results[role, 'Notebook']
        selected = []
        for element in range(1, 5):
            ids = [i for i in board if stock.players[i]['element'] == element
                   and i not in FOCUS and i not in (3088, 3321)]
            selected.extend(ids[n] for n in (0, 9, 39))
        groups[role] = selected
    return groups


def compare(left, right, role):
    if role == 'Shot':
        return sum(a * b for x, a in left.items() for y, b in right.items() if x > y)
    if role == 'Save':
        return 1 - compare(right, left, 'Shot')
    return sum(a * b * x**3 / (x**3 + y**3) for x, a in left.items() for y, b in right.items())


def sequence_score(actions, sequence, tp):
    best = 0
    for choices in product(*(actions[k] for k in sequence)):
        if sum(cost for cost, _ in choices) <= tp:
            chance = 1
            for _, success in choices:
                chance *= success
            best = max(best, chance)
    return best


def kit_scores(study, groups, out):
    rows = []
    defenses = {}
    for i, p in study.players.items():
        pos = POSITIONS[p['position']]
        trained = study.stats[i].copy()
        budget = max(0, study.budget[i] + 20)
        if pos == 'MF':
            trained[1] += min(50, (budget + 1) // 2)
            trained[2] += min(50, budget // 2)
        else:
            trained[0 if pos == 'FW' else 2] += min(50, budget)
        tp = p['tpLv99'] + 20
        rate = cost_rate(study.moves[i])
        row = dict(position=pos, id=i, player=study.name(i), name=p['fullname'], element=ELEMENTS[p['element']],
                   speed=trained[4], tp=tp, kick=trained[0], body=trained[1], guard=trained[2])
        actions = {key: [] for key in LETTERS.values()}
        solo = {key: [] for key in LETTERS.values()}
        for role, letter in LETTERS.items():
            if not any(letter in seq for seq in SEQUENCES[pos]):
                continue
            other = OPPOSITE[role]
            for j in study.moves[i]:
                m = study.commands[j]
                if not study.eligible(m, role):
                    continue
                cost = abs(m['tpCost']) * rate // 100
                if cost > tp:
                    continue
                rates = []
                for rival in groups[other]:
                    key = rival, other, p['element'], 66 in study.moves[i], 58 in study.moves[i], 59 in study.moves[i]
                    if key not in defenses:
                        defenses[key] = study.rolls(rival, i, other, 'Notebook')
                    attack = study.rolls(i, rival, role, None, action=(j, trained, p['position']))
                    rates.append(compare(attack, defenses[key], role))
                actions[letter].append((cost, mean(rates)))
                if not m['partnerCount']:
                    solo[letter].append(actions[letter][-1])
        for label, options in [('supported', actions), ('isolated', solo)]:
            value = 0
            for seq, weight in SEQUENCES[pos].items():
                chance = sequence_score(options, seq, tp)
                row[label+'_'+seq] = round(100 * chance, 3)
                value += chance * weight
            row[label] = round(value, 4)
        row['index'] = round((row['supported'] * 3 + row['isolated']) / 4, 4)
        rows.append(row)
    for pos in SEQUENCES:
        group = [row for row in rows if row['position'] == pos]
        for metric in ('index', 'supported', 'isolated'):
            ordered = sorted((r[metric] for r in group), reverse=True)
            for row in group:
                row[metric+'_rank'] = ordered.index(row[metric]) + 1
        print(pos, len(group), ' '.join(f"{r['player']}#{r['id']}={r['index']:.1f}"
                                      for r in sorted(group, key=lambda r: -r['index'])[:8]))
    rows.sort(key=lambda row: (row['position'], row['index_rank']))
    keys = dict.fromkeys(k for row in rows for k in row)
    write_rows(out, [keys | row for row in rows])


def matchups(study, groups, out):
    rows = []
    for build in ('Notebook', 'Books', 'Twice', 'Prize'):
        for role, other in OPPOSITE.items():
            board = study.results[role, build]
            for i in dict.fromkeys([*FOCUS, *groups[role], *list(board)[:10]]):
                if i not in board:
                    continue
                rivals = list(dict.fromkeys([*groups[other], *FOCUS]))
                for rival in rivals:
                    if rival not in study.results[other, build] or i == rival:
                        continue
                    left = study.rolls(i, rival, role, build)
                    right = study.rolls(rival, i, other, build)
                    rows.append(dict(build=build, role=role, player=study.name(i), id=i, opponent=study.name(rival),
                                     rival=rival, panel=rival in groups[other],
                                     win_pct=round(100 * compare(left, right, role), 3)))
    write_rows(out, rows)


def shot_stats(study, player):
    return allocate(study.stats[player], study.budget[player]+20, study.weights[9][6:13])


def combinations_with_trick(study, out):
    rows = []
    for i in (*FOCUS, 3322, 3369, 2476, 10):
        if i == 460:
            continue
        p = study.players[i]
        stats = shot_stats(study, i)
        for j in dict.fromkeys((*study.moves[i], *study.manuals)):
            move = study.commands[j]
            if move['category'] != 7 or not move['partnerCount'] or not study.permitted(p, j):
                continue
            if j in (496, 510):
                if p['element'] not in (2, 4):
                    continue
            elif move['partner1Param'] != 23 or move['partner2Param'] not in (0, 23):
                continue
            extras = () if j in study.moves[i] else (j,)
            extras += tuple(k for k in (77, 61) if k not in study.moves[i])[:2-len(extras)]
            skills = study.moves[i]+extras+(53, 70)
            rate = cost_rate(skills)
            cost = abs(move['tpCost']) * rate // 100
            tp = p['tpLv99']+20
            if cost > tp:
                continue
            helpers = [shot_stats(study, 460)]
            if move['partnerCount'] == 2:
                helpers.append(stats)
            base = base_power(study.weights[9], combination_stats(stats, *helpers), study.peak[j])
            power = final_power(base, 10, 0, 10 if move['element'] == p['element'] else 0,
                                study.percent(9, skills), 83 in skills, True, move['partnerCount'])
            rows.append(dict(player=study.name(i), id=i, move=move['name'], move_id=j, power=power,
                             cost=cost, uses=tp//cost, extra_partner=move['partnerCount']-1,
                             added=' / '.join(study.commands[k]['name'] for k in extras)))
    write_rows(out/'trick.csv', sorted(rows, key=lambda r: -r['power']))


def scenarios(study, out):
    shots = []
    for build in ('Notebook', 'Books', 'Twice'):
        for i in (3909, 686, 460, 3802, 3844, 3322, 3369, 2476, 10):
            for keeper in (2421, 954, 3754, 1, 2381, 2361):
                for distance, gear in ((0, 0), (-20, 0), (-30, 0), (0, 18)):
                    chance = study.odds(i, keeper, build, distance=distance, gear=gear)
                    shots.append(dict(build=build, shooter=study.name(i), id=i, keeper=study.name(keeper),
                                      keeper_id=keeper, distance_pct=distance, both_gear=gear,
                                      goal_pct=round(chance*100, 3)))
    write_rows(out/'finishing.csv', shots)
    chains = []
    for opener, move, partners in [(3909, 492, ()), (686, 475, ()), (3802, 487, (460, 3948)),
                                    (460, 496, (686, 3749)), (3844, 467, (460, 485)),
                                    (3844, 467, (485, 3749))]:
        candidates = [(460, 483), (686, 278), (3844, 250), (3798, 151)]
        for steps in [(), *((c,) for c in candidates), *product(candidates, repeat=2)]:
            used = [opener, *partners, *(i for i, j in steps)]
            if len(set(used)) != len(used):
                continue
            assert all(study.commands[j]['flags'] & 8 and j in study.moves[i] for i, j in steps)
            assert all(study.commands[move]['power'] > study.commands[j]['power'] for i, j in steps)
            actor = steps[-1][0] if steps else opener
            p = study.players[actor]
            stats = shot_stats(study, actor)
            if partners:
                stats = combination_stats(shot_stats(study, opener), *(shot_stats(study, i) for i in partners))
            mastery = move in study.moves[actor]
            strength = study.peak[move] if mastery else study.commands[move]['power']
            base = base_power(study.weights[9], stats, strength)
            same = p['element'] == study.commands[move]['element']
            link = partners and 460 in (opener, *partners)
            skills = study.moves[actor]
            for team in (False, True):
                coefficient = study.percent(9, skills + ((53, 70) if team else ()))
                power = final_power(base, 10, 0, 10 if same else 0, coefficient, 83 in skills, link, len(partners))
                before = power
                for chainer, _ in steps:
                    contribution = power // 10
                    power += contribution + (contribution // 5 if chainer == 460 else 0)
                chains.append(dict(opener=study.name(opener), move=study.commands[move]['name'],
                                   partners=' / '.join(map(study.name, partners)),
                                   chain=' > '.join(study.name(i) for i, _ in steps), both_auras=team,
                                   final=study.name(actor), move_power=strength, affinity=same,
                                   combination_bonus=bool(link), before_chain=before, final_power=power))
    write_rows(out/'chains.csv', chains)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stock', default=STOCK)
    parser.add_argument('--out', type=Path, default=ROOT/'build'/'player-study')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for label in ('stock', 'valley'):
        data = Study(stock_game(args.stock), True) if label == 'stock' else Study(GameData())
        data.run()
        if data.stock:
            groups = panel(data)
        else:
            write_rows(args.out/'manuals.csv', [
                dict(move=j, name=data.commands[j]['name'], item=item, sources=' / '.join(sorted(data.sources[item])))
                for j, item in sorted(data.manuals.items())])
            combinations_with_trick(data, args.out)
            scenarios(data, args.out)
            matchups(data, groups, args.out/'matchups.csv')
        kit_scores(data, groups, args.out/(label+'-kits.csv'))
        data.export(args.out / (label + '.csv'))
        print(label, len(data.players), 'players')
        for (role, build), board in data.results.items():
            if build in ('Notebook', 'Books', 'Twice'):
                print(role, build, len(board), ' '.join(f'{data.name(i)}#{i}={board[i][1]}' for i in list(board)[:6]))
