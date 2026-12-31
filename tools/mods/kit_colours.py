"""Compile outfield shirt swatches into a wearNo-indexed table for match setup."""
import csv
import json
import sys
from pathlib import Path


def oklab(swatch):
    def linear(byte):
        value = byte / 255
        return value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4

    r, g, b = map(linear, bytes.fromhex(swatch.removeprefix('#')))
    l = (0.4122214708*r + 0.5363325363*g + 0.0514459929*b) ** (1/3)
    m = (0.2119034982*r + 0.6806995451*g + 0.1073969566*b) ** (1/3)
    s = (0.0883024619*r + 0.2817188376*g + 0.6299787005*b) ** (1/3)
    return (round(100 * (0.2104542553*l + 0.7936177850*m - 0.0040720468*s)),
            round(100 * (1.9779984951*l - 2.4285922050*m + 0.4505937099*s)),
            round(100 * (0.0259040371*l + 0.7827717662*m - 0.8086757660*s)))


def shirts(colours, wear):
    entries = {}
    for row in colours:
        home = int(row['home_wear'])
        kind = wear[home]['kind']
        if home in entries or kind not in (1, 5):
            raise ValueError(f'Invalid or duplicate home shirt {home}')
        away = int(row['away_wear'] or 0)
        if away:
            if away != home + 2 or [r['kind'] for r in wear[home:home+4]] != list(range(kind, kind+4)):
                raise ValueError(f'Invalid pair for {row["kit"]}')
            entries[away] = (*oklab(row['away_rgb']), -2)
        entries[home] = (*oklab(row['home_rgb']), 2 if away else 0)
    missing = {i for i, r in enumerate(wear) if r['kind'] in (1, 3, 5, 7)} - entries.keys()
    if missing:
        raise ValueError(f'Missing outfield shirts {sorted(missing)}')
    return entries


if __name__ == '__main__':
    colours, wearset, output = map(Path, sys.argv[1:])
    wear = json.loads(wearset.read_text(encoding='utf-8'))['entries']
    with colours.open(encoding='utf-8') as source:
        entries = shirts(csv.DictReader(source), wear)
    with output.open('w') as header:
        for i in range(len(wear)):
            header.write('    {%d, %d, %d, %d},\n' % entries.get(i, (-1, 0, 0, 0)))
