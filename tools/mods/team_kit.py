"""Install custom team lettering and kits on the Great Valley base models."""
from PIL import Image

from english_kits import LABELS, TILES, lettering, ramp, set_pixels, stock_pixels
from great_valley import DATA, colors, register_png
from nitro import nsbtx
from shroud_kit import nameplate, register_texture, source_label


def team_graphics(temp, team, name, remap, pickup_name=None):
    badge = source_label('mgu_tu', team)
    pickup = Image.new('P', (40, 40))
    pickup.putpalette(badge.getpalette())
    pickup.paste(badge, (4, 4))
    images = {'pkup_e': pickup}
    for kind in LABELS:
        if kind == 'po_s':
            image = nameplate(kind, (), badge, remap)
        else:
            image = nameplate(kind, TILES['po_t'][-3:] if kind == 'po_t' else ())
        lettering(image, pickup_name if kind == 'pkup_t' and pickup_name else name, kind)
        images[kind] = image
    for kind, image in images.items():
        image.save(temp/'team.png', bits=4)
        register_png(temp/'team.png', DATA/'pic2d/team'/kind, f'{kind}{team:08}.png')


def team_uniform(variant, team, kit, kits, badge_rows, pattern):
    keeper = variant % 2 == 0
    main, trim, accent, shorts, number = kits[variant-1]
    data = bytearray((DATA/f'model/char/ptb/ptb00510{1+keeper}.nsbtx').read_bytes())
    model = nsbtx.read_tex0(data, nsbtx.find_tex0(data))
    cloth = (.47, .57, .63, .69, .75, .81, .87, .93, 1, 1.09)
    if keeper:
        shirt = ramp(trim, (.4, .55, .68, .79, .91, 1)) + ramp(accent, (.66, 1)) + ramp(main, cloth[2:])
        portrait = (0, 6, 9, 11, 13, 15, 1, 3, 5, 4, 2)
    else:
        shirt = ramp(trim, (.51, .7, .87, 1)) + ramp(accent, (.68, 1)) + ramp(main, cloth)
        portrait = (6, 7, 8, 12, 15, 1, 2, 3, 4, 5, 0)
        raw = (DATA/'model/char/ptb/ptb002401.nsbtx').read_bytes()
        stock = nsbtx.read_tex0(raw, nsbtx.find_tex0(raw))
        pixels = stock_pixels(stock, 'uni00')
        for i, tone in enumerate(pixels):
            x, y = i % 64, i // 64
            if x >= 43:
                if tone < 6:
                    pixels[i] = tone-2
                continue
            pixels[i] = pattern(x, y, tone)
        set_pixels(data, model, 'uni00', pixels)
    badge = bytearray(256)
    for y, row in enumerate(badge_rows, 5):
        badge[y*16:y*16+10] = bytes(int(pixel, 16) for pixel in row)
    set_pixels(data, model, 'sch00', badge)
    palettes = {
        'uni00': shirt, 'pants00': ramp(shorts, tuple(.32 + .05*i for i in range(16))),
        'socks00': ramp(trim, (.62, .77, 1)) + ramp(main, (.51, .65, .79, .9, 1)),
        'no00': ['000000'] + [number]*15,
        'sch00': bytes(source_label('po_e', team).getpalette()).hex(' ', 3).split(),
        'uni01': ramp(main, cloth[::2]) + [main, '191431', 'fff7de'],
    }
    for key, palette in palettes.items():
        start = model['palData'] + model['palettes'][key+'_pl']
        data[start:start+len(palette)*2] = colors(' '.join(palette))
    register_texture(100*kit+variant, data)
    return ' '.join(shirt[i] for i in portrait)
