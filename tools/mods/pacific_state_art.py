"""The Pacific sleeve breaks into a rolling surf barrel and spinning vinyl grooves."""

from math import atan2, cos, degrees, hypot, pi, sin, tau
from pathlib import Path

from PIL import Image

import hissatsu_kit as kit
from abbey_road_art import billboard_quad
from crown_head_art import burst_mesh, save, stock
from hissatsu_kit import add3, billboard, pulse, scale3, smooth, span, sub3
from kaen_ippitsu import Track
from miniature_heaven_art import stock_texture
from nitro import author, effectmodel

WHITE = (1, 1, 1)
ARTWORK = Path(__file__).with_name("artwork")
TILES = {"yellow": (0, 0, 128), "breaker": (1, 0, 128), "wax": (1, 1, 64)}


def painted_texture(name):
    if name == "cover":
        with Image.open(ARTWORK / "pacific_sleeve.png") as sleeve:
            tile = sleeve.convert("RGB")
        width, height = 256, 128
    else:
        column, row, size = TILES[name]
        with Image.open(ARTWORK / "pacific_state.png") as atlas:
            side = atlas.width // 2
            x, y = column*side, row*side
            tile = atlas.crop((x+2, y+2, x+side-2, y+side-2)).convert("RGB")
        width = height = size
    if name == "wax":
        mask = Image.new("L", tile.size)
        mask.putdata([0 if r > 145 and g < 90 and b > 145 else 255 for r, g, b in tile.getdata()])
        tile.putalpha(mask)
    tile = tile.convert("RGBA").resize((width, height), Image.Resampling.LANCZOS)
    alpha = [(a*7+127)//255 for a in tile.getchannel("A").tobytes()]
    indexed = tile.convert("RGB").quantize(colors=32, method=Image.Quantize.MEDIANCUT)
    colors = indexed.getpalette()
    palette = [colors[i:i+3] for i in range(0, len(colors), 3)]
    return effectmodel.texture(name, width, height, indexed.tobytes(), alpha, palette, effectmodel.FORMAT_A3I5)


WAKE_LENGTH = 11


def curl():
    def vertex(i, j):
        u, v = i/20, j/WAKE_LENGTH
        angle = -.64-4.8*u
        radius = 1.13-.38*u+.08*sin(4*angle+v*3)
        point = (radius*cos(angle), radius*sin(angle), -.5*u+.18*sin(3*angle))
        return (point, (-4*v, .8*sin(pi*u)), WHITE, f"curl{j}")

    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for j in range(WAKE_LENGTH) for i in range(20)]


def roll_wake(move, crest, sections):
    for f in range(move.SKIP, move.FRAMES):
        crest.show(f, move.ball(f), alpha=31*move.ramp(f, move.SKIP, move.SKIP+11))
        for lag, section in enumerate(sections):
            tick = max(move.SKIP, f-lag)
            x, y, z = move.ball(tick)
            rise = move.ramp(tick, move.SKIP, move.SKIP+7)
            open_water = move.ramp(f-.5*lag, move.SKIP+3, move.SKIP+21)
            radius = 2+8*rise+11*open_water
            twist = 6*(f-move.SKIP)+4*lag
            section.show(f, [x, y*rise, z-2], author.axis(2, twist),
                         [radius, .15+radius*rise, 8*rise])


def bow_waves(move, sections):
    for f in range(move.SKIP-4, move.FRAMES):
        for lag, section in enumerate(sections):
            tick = max(move.SKIP-4, f-lag)
            x, y, z = move.ball(tick)
            width = 2+1.9*lag+.5*sin(.63*tick+lag)
            force = 1-move.ramp(y, 2, 13)
            rise = (.6+3.6*force)*pulse(lag, 3, 3, WAKE_LENGTH-3)
            section.show(f, [x, -.6, z], sc=[width, .1+rise, 1])

    def vertex(i, side, x, y):
        crest = y*(1+.23*sin(1.4*i+side)) if y > 0 else y
        offset = x*(1+.13*sin(i*2.5+side*3*x))
        return ((side*offset, crest, .9*sin(i*4+side)), (x, i/3), WHITE, f"ridge{i}")

    def strips(profile):
        return [[vertex(i, side, *a), vertex(i, side, *b), vertex(i+1, side, *b), vertex(i+1, side, *a)]
                for side in (-1, 1) for i in range(WAKE_LENGTH) for a, b in zip(profile, profile[1:])]

    water = strips([(.18, -1), (.63, .52), (.85, 1), (1.13, .55), (1.7, -1)])
    foam = strips([(.44, .42), (.85, 1.1), (1.4, .35)])
    return water, foam


def spiral(phase):
    quads = []

    def vertex(i, edge):
        u = i/32
        angle = phase+tau*1.78*u
        radius = 1.7+u*6+edge*(1.1+3.3*u)
        return ((radius*cos(angle), radius*sin(angle), -u*76), (2*u, edge), WHITE)

    for i in range(32):
        quads.append([vertex(i, 0), vertex(i, 1), vertex(i+1, 1), vertex(i+1, 0)])
    return quads


SECTIONS = 16


def breaker(current=False):
    def vertex(i, j):
        u, v = i/SECTIONS, j/7
        edge = smooth((u-.73)*4)
        depth = v-.5
        shoulder = v+.036*sin(13*v+19*u)+.035*edge*sin(20*v)
        stagger = edge*(.05*sin(14*v+4*u)-.14*sin(pi*v))+.13*v
        if current:
            uv = (2.2*v+.31*sin(5*u), 2.6*u+.24*v)
            return ((shoulder, stagger, depth+.09), uv, WHITE, f"rib{i}")
        return ((shoulder, stagger, depth), (.97-.94*v+.35*edge*v, .81-.62*u), WHITE, f"rib{i}")
    return [[vertex(i, j), vertex(i, j+1), vertex(i+1, j+1), vertex(i+1, j)]
            for j in range(7) for i in range(SECTIONS)]


def backslope():
    def vertex(i, j):
        u, v = i/7, j/6
        front = max(0, -v)
        run = u+.36*front
        face = (1-smooth(abs(run)))**2*(1-v*v)
        ridge = .05*sin(11*u+6*v)*sin(pi*u)
        skirt = .26*front*(1-front)*(1+cos(5*run))
        point = (-u+.08*sin(v*4), face*(1-front)**3+ridge+skirt-.09, -v)
        return point, (2.9*u+.6*v, 2.1*v-1.6*face), WHITE

    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for i in range(-7, 7) for j in range(-6, 7)]


def streaming_foam():
    def vertex(i, strip, side):
        u = i/SECTIONS
        offset = .17+.33*strip+.09*sin(11*u+4*strip)
        width = .07+.05*sin(23*u+strip)+.23*u**4
        v = offset+side*width
        return ((v, .12*v, v-.29), (3.1*u+.23*strip, side*.49+.5), WHITE, f"rib{i}")

    return [[vertex(i, j, -1), vertex(i+1, j, -1), vertex(i+1, j, 1), vertex(i, j, 1)]
            for j in range(3) for i in range(SECTIONS)]


def crest_foam():
    def vertex(i, edge):
        width = .14+.07*sin(11*i)+.18*(i/SECTIONS)**3
        return (((1-2*edge)*width, 0, -.27), (i/4, .86*edge), WHITE, f"rib{i}")

    def cap(j, edge):
        v = j/10
        lead = .16*sin(pi*v)+.06*sin(15*v)-.13*v
        return ((1.24*v-.12, .68*edge-.26-lead, v-.34), (2*v, .72*edge), WHITE, f"rib{SECTIONS}")

    rim = [[vertex(i, 0), vertex(i, 1), vertex(i+1, 1), vertex(i+1, 0)] for i in range(SECTIONS)]
    return rim+[[cap(j, 0), cap(j, 1), cap(j+1, 1), cap(j+1, 0)] for j in range(10)]


def backwash():
    def vertex(i, edge):
        width = .14+.06*sin(5*i)+.12*(i/SECTIONS)**3
        outward = .95+(1-2*edge)*width
        return ((outward, .12, .56), (i/3, edge), WHITE, f"rib{i}")

    return [[vertex(i, 0), vertex(i, 1), vertex(i+1, 1), vertex(i+1, 0)] for i in range(SECTIONS)]


def whitewater():
    quads = []
    for i in range(12):
        x, y = .56*cos(7*i), .46*sin(9*i)
        w = .16+.23*sin(13*i)**2
        h = w*(1.2+.8*cos(17*i)**2)
        quads.append([((x+dx*w, y+dy*h, .12*sin(i)), ((dx+1)/2, (dy+1)/2), WHITE)
                      for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    return quads


def crest_position(move, f):
    swell = move.ramp(f, 49, 69)
    pitch = move.ramp(f, 61, 81)
    close = move.ramp(f, 84, 103)
    wash = move.ramp(f, 97, 113)
    height = (3+53*swell+6*pulse(f, 77, 9, 12))*(1-.76*close)*(1-.75*wash)
    peak = -43+37*pitch+26*close
    return peak, height


def wave_profile(move, f, u):
    swell = move.ramp(f, 49, 69)
    steep = move.ramp(f, 55, 73)
    pitch = move.ramp(f, 61, 81)
    close = move.ramp(f, 84, 103)
    wash = move.ramp(f, 97, 113)
    peak, height = crest_position(move, f)
    foot = 9-13*steep+17*wash
    crown = .84-.28*pitch-.12*close
    run = span(f, 67, 84)
    fall = 65*run**2
    lip = peak+10+10*steep+17*run-16*close
    if u < crown:
        t = u/crown
        trough = -21-21*steep+32*close
        points = [(foot, -5), (trough, 0), (peak-13-30*steep+17*close, height), (peak, height)]
    else:
        t = (u-crown)/(1-crown)
        plunge = max(-9, height-fall)
        points = [(peak, height), (peak+(lip-peak)*.52, height),
                  (lip-4+7*run, height*.8+plunge*.2), (lip, plunge)]
    v = 1-t
    weights = [v**3, 3*v*v*t, 3*v*t*t, t**3]
    tangent = [-v*v, v*v-2*t*v, 2*t*v-t*t, t*t]
    x, y = [sum(w*d for w, d in zip(weights, axis)) for axis in zip(*points)]
    dx, dy = [sum(w*d for w, d in zip(tangent, axis)) for axis in zip(*points)]
    heading = 90+degrees(atan2(dy, dx))
    edge = move.ramp(u, crown-.16, 1)
    surge = pulse(f, 65+17*u, 6, 8)
    thickness = (6+24*swell+3*surge)*(1-.7*edge)*(1-.55*close)
    thickness *= 1+.82*(1-smooth((u-.15)/.52))*steep
    thickness *= 1-.46*move.ramp(u, .89, 1)*(1-move.ramp(f, 77, 84))
    depth = 10*edge*run+3*sin(11*u-.45*f)*steep
    return [x, y, depth], heading, thickness


def roll_wave(move, f, base, tilt, ribs, spray):
    for i, rib in enumerate(ribs):
        u = i/SECTIONS
        point, heading, width = wave_profile(move, f, u)
        position = add3(base, kit.apply3(point, tilt))
        peel = 19*move.ramp(u, .47, 1)*pulse(f, 80, 14, 11)
        lean = author.axis(0, degrees(atan2(peel, 33)))
        rotation = author.mul3(lean, author.mul3(author.axis(2, heading), tilt))
        rib.show(f, position, rotation, [width, width, hypot(33, peel)])
    for i, plume in enumerate(spray):
        birth = f-(f-54-4*i)%12
        if birth < 54+4*i or f == birth:
            continue
        age = (f-birth)/12
        breaking = birth >= 82
        point, _, _ = wave_profile(move, birth, 1)
        if breaking:
            point[0] += (4-12*i)*age
            point[1] = 3+(54+13*i)*age*(1-age)
            point[2] += 16*age
        else:
            point[0] += (16+4*i)*age
            point[1] += 48*age*(1-age)-12*age*age
            point[2] += 5+5*i+13*age
        position = add3(base, kit.apply3(point, tilt))
        size = (9+16*age)*(1.7 if breaking else 1.3)
        opacity = 29*sin(pi*age)*(1-move.ramp(f, 102, 113))
        plume.show(f, position, billboard(position, move.camera(f)[0], 46*i-80*age),
                   [size, size*(1.2-.6*age), 4], opacity)


def takeoff_spray():
    quads = []
    for i in range(11):
        angle = i*pi/10
        h = .75+.35*sin(9*i)
        lo = (.28*cos(angle), .02, -.28*sin(angle))
        hi = (1.2*cos(angle), h, -1.2*sin(angle))
        quads.append([((x+dx*.44, y, z), ((dx+1)/2, v), WHITE)
                      for (x, y, z), dx, v in ((lo, -1, 1), (lo, 1, 1), (hi, 1, 0), (hi, -1, 0))])
    return quads


SWELL_X = (-245, -87, -52, -33, -20, -10, 0, 10, 20, 33, 52, 87, 245)
SWELL_Z = (-240, -135, -83, -56, -36, -24, -14, -7, 0, 8, 15, 24, 36, 52, 75, 108, 143,
           171, 199, 222, 241, 256, 267, 275, 283, 295, 310, 327, 345, 366, 393,
           418, 442, 464, 488, 507, 526, 545, 565, 605)


def tsunami_water():
    return stock_texture("nami_sea", "effect3d/eff/eff10045001.pac/01.nsbmd", "nami_sea", "nami_sea_pl")


def ocean_mesh():
    def vertex(i, j):
        x, z = SWELL_X[i], SWELL_Z[j]
        shelter = smooth((hypot(x, z)-13)/23)*smooth((hypot(x, z-275)-7)/20)
        phase = .104*z+.073*x+.45*sin(.19*x-.053*z)
        chop = .32*sin(.19*z-.14*x)
        radius = shelter*(.85+.18*cos(.15*x+.08*z))
        orbit = (cos(phase)+chop, sin(phase)+.26*cos(.18*z+.12*x))
        point = (radius*orbit[0], radius*orbit[1], (z-160)/64)
        return point, (x/31+.17*sin(phase), z/34+.16*cos(phase)), WHITE, f"swell{i}"

    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for i in range(len(SWELL_X)-1) for j in range(len(SWELL_Z)-1)]


def animate_ocean(move, f, swells):
    surge = move.ramp(f, 49, 68)*(1-move.ramp(f, 88, 105))
    for i, x in enumerate(SWELL_X):
        offshore = smooth((abs(x)-10)/46)
        tide = .087*x-.21*f
        foreground = smooth((-x-8)/23)*(1-move.ramp(f, 61, 73))
        horizon = 16*surge*smooth((abs(x)-39)/119)
        swell = offshore*(2.1+2.6*surge)*(1+sin(tide))
        level = -.3+horizon+swell*(1-.84*foreground)
        pressure = pulse(f, move.SKIP+abs(x)/5, 4, 15)
        level += pressure*(-1.35 if x == 0 else 2.7*smooth((33-abs(x))/13))
        radius = (1.8+1.5*offshore+(1.6+1.1*offshore)*surge)*(1-.62*foreground)
        rotation = author.axis(2, degrees(-.24*f+.22*sin(tide)))
        swells[i].show(f, [x, level, 160], rotation, [radius, radius, 64])


def breaker_frame(move, f):
    eye, target = move.camera(f)
    axes = billboard(target, eye)
    depth = 48+18*move.ramp(f, 47, 74)
    travel = -19+19*move.ramp(f, 57, 83)+6*move.ramp(f, 86, 100)
    base = add3(target, scale3(axes[6:], -depth))
    base[1] = -4+4*move.ramp(f, 68, 80)
    base = add3(base, scale3(axes[:3], travel))
    return base, billboard(base, eye, -6*pulse(f, 79, 10, 16))


def save_effect(move, slot, name, textures, parts, scroll=None, *, bones=()):
    # Keep depth writes on solid meshes but avoid DS edge marking at the viewport boundary.
    for track, _, _ in parts:
        track.a = [min(alpha, 30) for alpha in track.a]
    save(move, slot, name, textures, parts, scroll, bones=bones)


def stage(move):
    sky = painted_texture("yellow")
    water = painted_texture("breaker")
    cover = painted_texture("cover")
    sea = tsunami_water()
    parts = []

    def part(name, tex, mesh=None):
        track = Track(name, move.FRAMES)
        parts.append((track, tex, mesh or billboard_quad(2, 2)))
        return track

    backdrop = part("sky", sky)
    sleeve = part("sleeve", cover, [[((x, y, 0), (.5+.625*x, .5-1.25*y), WHITE)
                                    for x, y in ((-1, 1), (1, 1), (1, -1), (-1, -1))]])
    sheet = part("sea", sea, ocean_mesh())
    swells = [Track(f"swell{i}", move.FRAMES) for i in range(len(SWELL_X))]
    sheet.scroll_u = -.027
    flecks = stock(10045002, "nami_awa_b")
    slope = part("slope", sea, backslope())
    lip = part("lip", water, breaker())
    current = part("current", sea, breaker(current=True))
    streaks = part("streaks", flecks, streaming_foam())
    slope.scroll_u = sheet.scroll_u
    current.scroll_u = -.028
    streaks.scroll_u = .167
    foam = stock(10045002, "nami_awa")
    froth = stock(10420001, "eff104200_07")
    churn = stock(10045002, "nami_giza")
    outer = part("churn", churn, backwash())
    outer.scroll_u = -.109
    edge = part("edge", froth, crest_foam())
    edge.scroll_u = -.074
    ribs = [Track(f"rib{i}", move.FRAMES) for i in range(SECTIONS+1)]
    spray = [part(f"spray{i}", foam, whitewater()) for i in range(3)]
    spindrift = stock(10403001, "eff104030_05")
    splash = part("takeoff", spindrift, takeoff_spray())
    for f in range(move.SEA_IN, move.FRAMES):
        eye, target = move.camera(f)
        axes = billboard(target, eye)
        right, up, back = axes[:3], axes[3:6], axes[6:]

        def place(track, depth, x, y, w, h):
            ray = add3(add3(scale3(right, x), scale3(up, y)), scale3(back, -1))
            track.show(f, add3(eye, scale3(ray, depth)), axes, [w*depth, h*depth, 1])

        place(backdrop, 240, -.026, -.05, .56, .56)
        if f < 56:
            place(sleeve, 206, -.028, .067+.035*move.ramp(f, 37, 42), .565, .565)
            sleeve.a[f] = round(31*(1-move.ramp(f, 51, 56)))
        sheet.show(f, [0, 0, 0])
        animate_ocean(move, f, swells)
        if 61 <= f < 75:
            age = span(f, 61, 75)
            pos, _ = move.deck(f)
            splash.show(f, pos, author.axis(1, -24), [10+14*age, 4+17*age, 9+11*age],
                        30*pulse(f, move.LIFT, 7, 7))
        if move.BREAKER_IN <= f < move.SKIP:
            base, tilt = breaker_frame(move, min(f, move.CUTS[3][2]))
            roll_wave(move, f, base, tilt, ribs, spray)
            strength = move.ramp(f, move.BREAKER_IN, 53)*(1-move.ramp(f, 110, move.SKIP))
            peak, height = crest_position(move, f)
            shoulder = add3(base, kit.apply3([peak-37, -2, -14], tilt))
            slope.show(f, shoulder, tilt, [94, height*1.12+6, 62], 31*strength)
            current.show(f, base, tilt, alpha=17*strength)
            streaks.show(f, base, tilt, alpha=19*strength)
            for surface in (lip, edge, outer):
                opacity = 15+5*sin(.7*f) if surface is outer else 31
                surface.show(f, base, tilt, alpha=opacity*strength)
    roll = [.37*move.ramp(f, 48, 100)-.185 for f in range(move.FRAMES)]
    scroll = {"sea": (True, .071), "lip": (False, roll), "edge": (True, [0]*move.FRAMES),
              "slope": (True, -.071), "current": (True, .102), "streaks": (True, [0]*move.FRAMES),
              "churn": (True, [0]*move.FRAMES)}
    save_effect(move, 1, "sleeve", [sky, water, cover, sea, foam, froth, churn, spindrift, flecks],
                parts, scroll, bones=ribs+swells)


def impact_rays(count, inner, spread):
    def ray(i, side, edge):
        angle = tau*i/count+side*spread*(.65+.35*edge)
        radius = (1+.19*sin(17*i)) if edge else inner
        return ((radius*cos(angle), radius*sin(angle), 0), ((side+1)*.49, .98*(1-edge)), WHITE)
    return [[ray(i, -1, 0), ray(i, 1, 0), ray(i, 1, 1), ray(i, -1, 1)] for i in range(count)]


def vinyl(move):
    disc = stock(10418001, "pala_impact_05")
    gold = stock(10222001, "ryusei_circle")
    parts = []
    wax = painted_texture("wax")
    deck = Track("deck", move.FRAMES)
    parts.append((deck, wax, billboard_quad(2, 2)))
    for f in range(32, 77):
        base, tilt = move.deck(f)
        spin = 5*f+9*max(0, f-47)
        deck.show(f, base, author.mul3(author.euler([0, 0, spin]), author.mul3(author.axis(0, 90), tilt)),
                  14*(1-move.ramp(f, 69, 77)))
    for i in range(3):
        ring = Track(f"press{i}", move.FRAMES, 30)
        parts.append((ring, disc if i != 1 else gold, burst_mesh()))
        for f in range(move.FRAMES):
            pos = move.ball(f)
            eye, _ = move.camera(f)
            if f < 32:
                u = ((f-1-7*i)%22)/22
                ring.show(f, [pos[0], .26+.12*i, pos[2]], author.euler([90, -6*f, 0]),
                          2.6+10*u, 30*(1-u*u))
            elif f < 69:
                base, tilt = move.deck(f)
                radius = 10+3*i+1.6*move.beat(f)
                normal = author.mul3(author.euler([90, 6*f, 0]), tilt)
                ring.show(f, add3(base, [0, .2+i*.7, 0]), normal, radius, 28)
            elif f < 81:
                u = span(f, 68+2*i, 81)
                pos = [1, 10+37*u, 14]
                ring.show(f, pos, author.euler([75, f*9, i*12-12]), 3+14*sin(pi*u), 28*(1-u))
            elif f < move.CUTS[4][1]:
                if f < move.HIT+i:
                    continue
                age = span(f, move.HIT+i, move.RELEASE+5+i*2)
                pos = add3(move.ball(min(f, move.RELEASE)), [0, 0, -2-i])
                ring.show(f, pos, billboard(pos, eye, 7*f+i*13), 3+i+age*21, 30*(1-age))
            else:
                u = span(f, move.SKIP+2*i, move.SKIP+15+3*i)
                origin = move.ball(move.SKIP)
                ring.show(f, [origin[0], .4+i*.15, origin[2]], author.euler([90, f*5, 0]),
                          1+34*u, 30*sin(pi*u))
    halo = Track("label", move.FRAMES, 30)
    parts.append((halo, gold, burst_mesh()))
    for f in range(move.FLICK, move.FRAMES):
        pos = move.ball(f)
        eye, _ = move.camera(f)
        halo.show(f, pos, billboard(pos, eye, -9*f), 3+.5*move.beat(f)+pulse(f, move.HIT, 0, 5)*4)
    for i in range(2):
        wake = Track(f"echo{i}", move.FRAMES, 24)
        parts.append((wake, disc, burst_mesh()))
        for f in range(move.FLICK+3, 78):
            pos = move.ball(max(move.FLICK, f-2-3*i))
            eye = move.camera(f)[0]
            wake.show(f, pos, billboard(pos, eye, 9*f), 2.5-.42*i, (23-9*i)*(1-move.ramp(f, 68, 78)))
    charge = stock(10006001, "grenade_s_04")
    flash = stock(10011001, "snake_s_05")
    gather = Track("gather", move.FRAMES, 30)
    burst = Track("release", move.FRAMES, 30)
    parts.append((gather, charge, impact_rays(9, .26, .06)))
    parts.append((burst, flash, impact_rays(6, .13, .51)))
    for f in range(move.HIT-7, move.HIT):
        u = span(f, move.HIT-7, move.HIT)
        pos = move.ball(f)
        gather.show(f, pos, billboard(pos, move.camera(f)[0], 43*u), 16-11*u, 29*sin(pi*u))
    for f in range(move.HIT+2, move.RELEASE+6):
        pos = add3(move.ball(min(f, move.RELEASE)), [0, 0, -1.8])
        age = span(f, move.HIT+2, move.RELEASE+5)
        burst.show(f, pos, billboard(pos, move.camera(f)[0], 24+age*12), 4+22*age,
                   31*pulse(f, move.RELEASE, 3, 5))
    save_effect(move, 2, "vinyl", [disc, gold, wax, charge, flash], parts)


def jet():
    def vertex(i, j):
        u, a = j/6, i*tau/10
        r = (1.85+3.2*sin(u*pi))*(1-.8*u**2)
        return ((r*cos(a), r*sin(a), -48*u), (i/5, .99*(1-u)), WHITE)
    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for j in range(6) for i in range(10)]


def fan(side):
    def vertex(i, j):
        u, v = i/15, j/4
        spray = .14*sin(27*u)*v**4
        rise = (v+spray)*sin(pi*u)**.7
        return ((side*(1+12*u+5*rise), 10*rise, -25*u-3*v), (2*u, .99-.86*v), WHITE)
    return [[vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)]
            for j in range(4) for i in range(15)]


def barrel(move):
    water = stock(10403001, "eff104030_03")
    veil = stock(10146001, "w_veil_02")
    ribbon = stock(10248001, "eff102480_02")
    splash = stock(10319001, "tsunami_w_05")
    crest = Track("crest", move.FRAMES, scroll_u=.055)
    parts = [(crest, water, curl())]
    scroll = {"crest": (True, [0]*move.FRAMES)}
    sections = [Track(f"curl{i}", move.FRAMES) for i in range(WAKE_LENGTH+1)]
    roll_wake(move, crest, sections)
    ridges = [Track(f"ridge{i}", move.FRAMES) for i in range(WAKE_LENGTH+1)]
    sea = tsunami_water()
    froth = stock(10045002, "nami_awa")
    for name, texture, mesh in zip(("bank", "foam"), (sea, froth), bow_waves(move, ridges)):
        surface = Track(name, move.FRAMES)
        parts.append((surface, texture, mesh))
        scroll[name] = (True, -.035)
        for f in range(move.SKIP-4, move.FRAMES):
            surface.show(f, move.ball(f), alpha=31*move.ramp(f, move.SKIP-4, move.SKIP+1))
    for i in range(2):
        trail = Track(f"wake{i}", move.FRAMES)
        parts.append((trail, ribbon, spiral(pi*i)))
        trail.scroll_u = .0625
        scroll[trail.name] = (True, [0]*move.FRAMES)
        for f in range(move.RELEASE+1, move.FRAMES):
            pos = move.ball(f)
            direction = sub3(pos, move.ball(max(move.RELEASE, f-6)))
            axis = author.mul3(author.axis(2, f*15), kit.aim(direction))
            trail.show(f, pos, axis, [1, 1, min(1, (f-move.RELEASE)/10)])
    plume = Track("plume", move.FRAMES, 29, scroll_u=.09)
    parts.append((plume, veil, jet()))
    scroll[plume.name] = (True, [0]*move.FRAMES)
    for f in range(move.RELEASE+1, move.FRAMES):
        pos = move.ball(f)
        tail = move.ball(max(move.RELEASE, f-6))
        plume.show(f, pos, kit.aim(sub3(pos, tail)), [1, 1, min(1, (f-move.RELEASE)/6)])
    for side, name in ((-1, "left"), (1, "right")):
        wing = Track(name, move.FRAMES, 30)
        parts.append((wing, splash, fan(side)))
        wing.scroll_u = -.11
        scroll[name] = (True, [0]*move.FRAMES)
        for f in range(move.SKIP-2, move.SKIP+14):
            height = pulse(f, move.SKIP+3, 5, 11)
            x, _, z = move.ball(f)
            wing.show(f, [x, 0, z+4], sc=[1, height, 1], alpha=30*height**.4)
    shock = Track("shock", move.FRAMES, 30)
    star = stock(10080001, "megane_impact")
    parts.append((shock, star, burst_mesh()))
    for f in range(move.HIT, move.HIT+5):
        power = pulse(f, move.HIT, 0, 5)
        pos = add3(move.ball(f), [0, 0, -2])
        eye = move.camera(f)[0]
        shock.show(f, pos, billboard(pos, eye, 70), [power*6, power*9, 1], 30*power)
    spray = stock(10319001, "tsunami_w_06")
    for i in range(8):
        drop = Track(f"drop{i}", move.FRAMES, 30)
        parts.append((drop, spray, billboard_quad(2, 2)))
        for f in range(69, move.FRAMES):
            if f < move.HIT:
                u = span(f, 69+i, 80+i)
                pos = [16*cos(i*2.4+u), 15+33*u, 15+11*sin(i*2.4+u)]
                drop.show(f, pos, billboard(pos, move.camera(f)[0], i*13), [.34, 2.8, 1], 30*sin(pi*u))
                continue
            if move.SKIP <= f < move.SKIP+16:
                u = (f-move.SKIP)/16
                pos = add3(move.ball(move.SKIP), [(i-4)*u*7, (12+i%3*3)*4*u*(1-u), u*54])
                drop.show(f, pos, billboard(pos, move.camera(f)[0], (i-4)*15), [.7, 2.6, 1], 30*(1-u*u))
                continue
            u = (f-move.HIT+3*i*move.ramp(f, 88, 98))%16/16
            a = 2.4*i+u*.84
            r = 2+u*(8+i%4*3)
            pos = add3(move.ball(f), [r*cos(a), r*sin(a), -u*12])
            eye = move.camera(f)[0]
            drop.show(f, pos, billboard(pos, eye, a*180/pi), [1.8+u, .45, 1], 30*(1-u*u))
    # The shared wake joints need unit model scale. Keep the long trails in local coordinates.
    for track, _, polygons in parts[3:]:
        for polygon in polygons:
            polygon[:] = [(scale3(pos, 1/16), uv, rgb) for pos, uv, rgb in polygon]
        track.s = [scale3(scale, 16) for scale in track.s]
    save_effect(move, 3, "tube", [water, veil, ribbon, splash, spray, star, sea, froth], parts, scroll,
                bones=sections+ridges)


def build(move):
    stage(move)
    vinyl(move)
    barrel(move)
