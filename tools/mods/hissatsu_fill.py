"""Limit overlapping surfaces in custom move effect models before packing."""

from fnmatch import fnmatchcase
import struct

from effects import nsbma
from nitro import model

# Keep the side facing out of each shell, according to its winding.
FRONT = 2
BACK = 1

# Each entry names a group of materials, local scale and optional visible face.
PROFILES = {
    # Brain Force
    10963001: [('break', .72)],
    10963002: [('bubble light pulse*', .64)],
    10963003: [('halo surge', .65)],
    # The Trident
    10960001: [('sea*', .82, BACK), ('wake crest*', .75)],
    # Full Metal Punch
    10965002: [('pulse* impact pressure', .66)],
    # Royal Crest
    10997001: [('core sweep', .44), ('ring*', .32)],
    10997002: [('aura form0', .54), ('wings', .79), ('shield', .87)],
    10997003: [('streams*', (.51, .51, 1)), ('wring* glint*', .49)],
    # Raion
    10996002: [('grab* paw_sp jmp_sp', .5), ('arc_*', .78)],
    10996003: [('hit* diss*', .5)],
    # Dark Legacy
    10994002: [('impfl', .4), ('warp_pla', .62), ('impr0 impr2', .46)],
    10994003: [('core_3d sheath_3d aura_3d', (.88, .88, 1), BACK),
               ('helix_a', (.83, .83, 1), FRONT), ('mach* muz_*', .49)],
    # Ultima Hand
    10992002: [('h_halo* emit_*', .31), ('bolt*', (.72, 1, .72)), ('str*', (.55, .55, 1))],
    10992003: [('sh_core sh_ring', .42), ('crk*', .7)],
    10992004: [('imp_* stop_* dis_sw* rec_rg*', .46)],
    10992005: [('rr*', .5)],
    # Death Bloom
    10991001: [('vine*', 1, FRONT)],
    10991002: [('inner crown', .6, FRONT), ('shell cracks', 1, FRONT), ('star ring*', .33)],
    10991003: [('*', 1, FRONT)],
    10991004: [('flower*', .51)],
    # Zeal Shadow
    10961001: [('life ribbon0', .5)],
    10961003: [('burst', .58)],
    # Raiga
    10989001: [('mane_outer', .88, FRONT)],
    10989002: [('imp_* ball_* b_cg* roar*', .62)],
    10989003: [('el_br rel_* fl_w*', .52), ('fl_spr ch_cor fl_h* ch_g*', .8, FRONT)],
    # Fire Pillar
    10986002: [('pil_core pil_outer collar*', 1, BACK)],
    # Miniature Heaven
    10985001: [('contact kick_ring* blast_star* rays_*', .52)],
    # Kaen Ippitsu
    10983001: [('chain_cone chain_flame', 1, BACK), ('outer_flick vortex_fl* air_swirl0 pivot_enso*', .63)],
    10983002: [('impact_core impact_rays', .78)],
    # Abbey Road
    10981002: [('wake* core*', 1, FRONT), ('press_d', .75)],
    # Twin Raion
    10979003: [('bolt_g* bolt_h* bolt_s?', .69), ('bolt_sh*', .48)],
    10979004: [('hit* diss*', .43)],
    # Constructionman
    10977003: [('shock impact split smoke*', .7)],
    10977004: [('shock impact spin wind', .67)],
    # Multiply Drive
    10976001: [('contact recoil', .49)],
    10976003: [('blast fracture shock star', .49), ('front', .83)],
    # Genjuu Storm
    10974002: [('current*', .68), ('breaker crest', 1, BACK)],
    10974003: [('breaker froth', .85, FRONT), ('flash flare', .45), ('mist', .8, FRONT)],
    # Zeal Beyond
    10973001: [('life ribbon* heart', .5)],
    10973003: [('crash heat sun wave* star', .73)],
    10973004: [('crown breath', .8)],
    # Gehenna
    10972002: [('glow cuff wrist', .8)],
    10972003: [('column band0 band2 band3 jets', .61, BACK), ('maelstrom strike', .45),
               ('ignite shock pressure', .29), ('blast', .23)],
    10972004: [('cinders', .52, FRONT), ('smoke*', .62)],
    # Tempest Break
    10969002: [('flash glow shock*', .46)],
    10969003: [('cloud* jet0 halo flare', .41)],
    # Shot follow-ups
    12001001: [('crash wave*', .73), ('contact release shock* fold*', .51)],
    12002001: [('crash wave*', .73), ('heat sun star', (.51, .51, 1)), ('burst', .43)],
    12001101: [('cloud* halo flare', .41), ('contact release shock*', .39),
               ('jet0', (.58, 1, 1)), ('funnel*', 1, FRONT)],
    12001201: [('shot_trail bow*', 1, FRONT), ('contact', .79)],
    12001301: [('root*', 1, FRONT), ('tip*', .78, FRONT), ('inner outer', (.4, .4, 1), FRONT),
               ('core flare shock* fold* resistance release', .42), ('plume', .64), ('contact', .58)],
    12002301: [('root*', 1, FRONT), ('inner outer', (.7, .7, 1), FRONT), ('core flare', .65)],
    12002101: [('cloud* halo flare', .41)],
    # Pacific State
    10966001: [('spray* streaks', .47)],
    # Deck Lance
    10959004: [('nimbus aura spark', .5)],
}


OMIT = 31
FADES = {
    10963001: [('night', 8)],
    10963002: [('bubble light pulse*', 6)],
    10996001: [('mane_outer', OMIT)],
    10997001: [('ring*', 8), ('eddy flash', OMIT)],
    10997002: [('form0', 9), ('back_glow halo_ring', OMIT)],
    10994002: [('impr0 impr2', 14), ('warp_veil impr1 warp_plb', OMIT)],
    10994003: [('mach*', 17), ('muz_*', 10), ('helix_b', OMIT)],
    10992002: [('emit_* h_halo*', 12), ('bg_dome', OMIT)],
    10992004: [('stop_rg imp_*', 6)],
    10991002: [('outer flare core', OMIT)],
    10961001: [('heart ribbon1', OMIT)],
    10989001: [('*', 21)],
    10989003: [('el_hd el_fl el_ch', 12)],
    10985001: [('contact kick_ring* blast_star* rays_*', 6)],
    10979001: [('mane_outer', OMIT)],
    10979002: [('mane_outer', OMIT)],
    10983001: [('outer_flick vortex_fl*', 4)],
    10974002: [('spindrift lip', OMIT)],
    10973001: [('heart', 11)],
    10972003: [('spindrift band1 heart', OMIT), ('jets', 14), ('blast', 21), ('column', 16), ('band0 band2', 27)],
    10972004: [('cinders', 10)],
    10969002: [('flash shock*', 7)],
    10969003: [('cloud1', OMIT)],
}


def matching_names(code, materials, patterns):
    for pattern in patterns.split():
        matches = [name for name in materials if fnmatchcase(name, pattern)]
        if not matches:
            raise ValueError(f'{code}: missing material {pattern}')
        yield from matches


def scale_vertices(display_list, scale):
    if isinstance(scale, (float, int)):
        scale = (scale,) * 3
    data = bytearray(display_list)
    axes = {0x23: (0, 1, 2), 0x25: (0, 1), 0x26: (0, 2), 0x27: (1, 2)}
    offset = 0
    while offset < len(data):
        commands = data[offset:offset + 4]
        offset += 4
        for op in commands:
            if op in (0x24, 0x28):
                raise ValueError('Expected absolute 16-bit effect vertices')
            for i, axis in enumerate(axes.get(op, ())):
                pos = offset + 2 * i
                value, = struct.unpack_from('<h', data, pos)
                struct.pack_into('<h', data, pos, round(value * scale[axis]))
            offset += model.GX_ARGS[op] * 4
    return bytes(data)


def limit_fill(code, data):
    doc = model.decode(data)
    mesh, = doc['models']
    parts = {}
    for mat, shape in zip(mesh['materials'], mesh['shapes'], strict=True):
        if mat['name'] != shape['name']:
            raise ValueError(f'{code}: expected a named shape per material')
        parts[mat['name']] = mat, shape
    for patterns, scale, *face in PROFILES[code]:
        for name in matching_names(code, parts, patterns):
            mat, shape = parts[name]
            if scale != 1:
                shape['dl'] = scale_vertices(shape['dl'], scale)
            if face:
                record = bytearray(mat['record'])
                record[12] = (record[12] & 0x3f) | (face[0] << 6)
                mat['record'] = bytes(record)
    return model.build(doc)


def fade_tails(code, data):
    doc = nsbma.decode(data)
    anim, = doc['anims']
    channels = {mat['name']: mat['alpha'] for mat in anim['materials']}
    for patterns, floor in FADES[code]:
        for name in matching_names(code, channels, patterns):
            values = channels[name]['data']
            peak = max(values)
            values[:] = [round(peak * (v - floor) / (peak - floor)) if v > floor else 0 for v in values]
    if code in (10979001, 10979002):
        # Finish both lions' exit before the next close-up.
        for channel in channels.values():
            values = channel['data']
            values[73:77] = [values[72] // 2, 0, 0, 0]
    return nsbma.encode(doc)


def budget_effect(code, slots):
    for name, data in slots:
        if code in PROFILES and name == '01.nsbmd':
            data = limit_fill(code, data)
        elif code in FADES and name == '04.nsbma':
            data = fade_tails(code, data)
        yield name, data
