"""Painted cloud banks, streaming pigment and the rotating funnel for Tempest Break."""

from random import Random
from math import sin, cos, atan2, hypot, pi, exp, dist, tau

import hissatsu_kit as kit
from crown_head_art import save as save_effect
from death_bloom_art import fbm, indexed
from hissatsu_kit import add3, sub3, scale3, pulse, smooth, span, clamp01, billboard
from kaen_ippitsu import Track
from kaen_ippitsu_art import billboard_quad
from nitro import author, effectmodel
from royal_crest_art import paint, glow, rays, ring, GOLD

SKY = [(7,11,30), (14,22,51), (24,33,70), (38,50,86), (53,72,103), (82,96,121),
       (118,122,141), (162,147,146), (188,117,91), (214,101,54), (233,133,59),
       (252,166,65), (255,198,102), (255,226,153), (255,242,196), (255,255,245)]
ICE = [(13,22,57), (25,45,100), (36,89,151), (59,148,198), (119,208,228),
       (189,243,255), (235,251,255), (255,255,255)]
RED = [(121,19,36), (197,36,29), (233,53,16), (250,89,23), (255,146,38),
       (255,205,83), (255,238,167), (255,255,246)]


def save(m, slot, name, textures, parts):
    for track, _, polygons in parts:
        flat = all(pos[2] == 0 for poly in polygons for pos,_,_ in poly)
        track.finalize()
        if slot == 2:
            # Keep one shared ball path in NSBCA, including keys where the material is hidden.
            track.t = [m.ball(f) for f in range(m.FRAMES)]
        for f in range(m.FRAMES):
            if slot == 2 or (track.vis[f] and slot == 3 and f < 192):
                # Project the splash behind the players without moving its screen-space centre.
                eye, target = m.camera(f)
                depth = kit.dot(sub3(track.t[f],eye),kit.unit(sub3(target,eye)))
                clearance = 2.5 if f < 32 and flat else 32
                factor = max(1,(dist(eye,target)+clearance)/max(8,depth))
                track.t[f] = kit.lerp3(eye,track.t[f],factor)
                track.s[f] = scale3(track.s[f],factor)
            track.t[f][1] += m.altitude(f)
        if slot == 2 and flat:
            for scale in track.s:
                scale[2] = 1
        track.t = m.retime(track.t)
        track.s = m.retime(track.s)
        track.r = m.retime(track.r,kit.blend_rotation)
        track.a = [round(a) for a in m.retime(track.a,kit.lerp)]
        track.vis = [slot == 2 or a > 0 for a in track.a]
    save_effect(m, slot, name, textures, parts)


def tempest():
    pixels = []
    for y in range(512):
        for x in range(512):
            u, v = (x-255.5)/130, (y-255.5)/130
            r = hypot(u,v)
            a = atan2(v,u)+5.6*r**.78
            s, t = r*cos(a), r*sin(a)
            cloud = fbm(s*.78, t*.78, 17, 6, 4)-.5
            strokes = fbm(a/tau, 2.3*r+.12*cloud, 29, 13, 3)-.5
            eddy = a+.45*cloud+.18*strokes
            crest = .5+.5*cos(3*eddy+2*sin(2*eddy)+r*7)
            band = .5+.5*cos(5*eddy+1.1*sin(11*eddy)+r*26+cloud*5)
            shade = 3.2+2.8*crest+1.9*band+cloud*12+strokes*7-3.3*min(r,1.07)
            rim = exp(-((r-.225+.055*cos(3*eddy)+.09*cloud)/.115)**2)
            shade += (5.3+3*cos(eddy))*rim + 3.3*exp(-9*r*r)
            pixels.append(max(0,min(15,round(shade))))
    return indexed("tempest",512,512,pixels,SKY)


def brush(x,y):
    t = (y+1)/2
    w = sin(pi*t)**.59
    s = abs(x+.09*sin(6*t)+.04*cos(9*t))
    bristle = .16*sin(46*x+3*t)+.11*cos(107*x-7*t)+.08*sin(17*x+7*t)
    return .94-.64*s+bristle, clamp01((.88*w-s+bristle)*6)*w**.6


def texture(name, shader, colors, w=64, h=32):
    return effectmodel.texture(name, w, h, *paint((w,h),shader,4), colors)


def swirl(turn, width, slope=0):
    def point(t, edge):
        a = turn*t*tau
        radius = 1+edge*width*sin(pi*t)**.55
        if slope:
            radius *= .16+.84*t
        return ((radius*cos(a),radius*sin(a),-slope*t), ((edge+1)/2, t), (1,1,1))
    return [[point(i/30,-1), point(i/30,1), point((i+1)/30,1), point((i+1)/30,-1)] for i in range(30)]


def splinters(seed, count, inner, outer, stretch):
    rng = Random(seed)
    facets = []
    for i in range(count):
        angle = tau*(i+rng.random())/count
        radius = rng.uniform(inner,outer)
        length = stretch*rng.uniform(.35,1.65)
        width = rng.uniform(.009,.03)
        def tip(u,v):
            a = angle+v*length*.87
            r = radius+u*width+v*length*.58
            return ((r*cos(a),r*sin(a),0), ((u+1)/2,(v+1)/2),(1,1,1))
        facets.append([tip(-1,-1),tip(1,-1),tip(1,1),tip(-1,1)])
    return facets


def storm_eye(m,f):
    if f < 48:
        u = span(f,32,47)
        return .09+.34*u, .41-.29*u, 1.16
    if f < 80:
        u = span(f,48,79)
        return .52-.26*u, .12-.29*u, 1.19-.1*u
    if f < 111:
        u = span(f,80,110)
        return -.51+.30*u, -.24+.14*u, 1.2-.18*u
    if f < 134:
        u = span(f,111,133)
        return -.19+.21*u, .47-.28*u, 1.16-.18*u
    if f < 164:
        u = m.ramp(f,134,164)
        return .11*(1-u), .18*(1-u), .94-.21*u
    if f < 192:
        return 0,0,.73+.47*m.ramp(f,170,190)
    u = span(f,192,217)
    return -.47+.26*u, -.17+.36*u,1.16


def sky(m):
    sky_map = tempest()
    mist = texture("mist",brush,ICE)
    sun = texture("sun",brush,GOLD)
    clouds = Track("sky",m.FRAMES)
    parts = [(clouds, sky_map, billboard_quad(1,1))]
    for i in range(3):
        parts.append((Track(f"scud{i}",m.FRAMES,30), (mist,sun,mist)[i],swirl(.59,.17-i*.03)))
    for f in range(32,218):
        eye, target = m.camera(f)
        depth = dist(eye, target)+120
        x,y,zoom = storm_eye(m,f)
        center = add3(eye,kit.apply3(scale3([x,y,-1],depth),billboard(target,eye)))
        wind = f-m.LIFT
        spin = wind*.77+wind**2*.001+2*max(0,f-166)+3*max(0,f-185)
        clouds.show(f,center,billboard(target,eye,spin),depth*zoom,31)
        for i,(tr,_,_) in enumerate(parts[1:]):
            radius = (.15+.073*i+.029*cos(.16*f+i))*(1-.88*m.ramp(f,173,187))
            tr.show(f,add3(center,scale3(kit.unit(sub3(eye,center)),12+6*i)),
                    billboard(target,eye,spin*(2.7+.36*i)+i*130), depth*radius, 20)
    for i,tex in enumerate((sun,mist)):
        spray = Track(f"spray{i}",m.FRAMES,30)
        parts.append((spray,tex,splinters(43+i, 39, .36, .94, .06)))
        for f in range(32,218):
            eye, target = m.camera(f)
            center = add3(target,scale3(kit.unit(sub3(target,eye)),51))
            depth = dist(center,eye)
            wind = (3.5+i)*f+9*max(0,f-m.HIT)
            size = .54+.07*sin(.32*f+i*pi)-.24*m.ramp(f,170,182)+.38*m.ramp(f,182,188)
            spray.show(f,center,billboard(center,eye,wind+90*i),depth*size,28*m.ramp(f,24,40))
    save(m,1,"squall",[sky_map,mist,sun],parts)


def wind_ring(x,y):
    r = hypot(x,y)
    a = atan2(y,x)
    ridge = r+.022*sin(5*a+8*r)+.012*sin(11*a)
    edge = exp(-((ridge-.81)/.041)**2)
    brushwork = .5+.5*cos(5*a+36*r+.66*sin(12*a))
    wake = exp(-((ridge-.7)/.14)**2)*brushwork
    return .32+.62*edge+.35*wake, clamp01(edge+.85*wake)*clamp01(12*(1-r))


def starburst(seed):
    rng = Random(seed)
    strips = []
    for i in range(29):
        a = tau*(i+rng.uniform(-.32,.32))/29
        length = rng.uniform(.42,1.12)
        width = rng.uniform(.019,.065)
        def corner(edge,end):
            r = length if end else .06
            w = edge*width*(.11 if end else 1)
            return ((r*cos(a)-w*sin(a),r*sin(a)+w*cos(a),0),((edge+1)*.5,.2+.8*end),(1,1,1))
        strips.append([corner(-1,0),corner(1,0),corner(1,1),corner(-1,1)])
    return strips


def corona(x,y):
    r = hypot(x,y)
    angle = atan2(y,x)
    streak = .5+.5*cos(5*angle-17*r+.35*sin(9*angle))
    rim = exp(-((r-.64)/.126)**2)
    haze = clamp01((1-r)*3)**1.5
    return .28+.57*rim+.15*streak, clamp01(rim+.73*haze+.3*streak*haze)


def trail_head(track,m,f,alpha):
    pos = m.ball(f)
    eye,_ = m.camera(f)
    axis = kit.unit(sub3(eye,pos))
    width,vertical,length = m.ball_scale(f)
    if m.HIT <= f <= m.RELEASE+1:
        track.show(f,pos,m.ball_rotation(f),[3.5*width,3.5*vertical,1],alpha)
        return
    height = (width**2*axis[2]**2+length**2*(1-axis[2]**2))**.5
    track.show(f,pos,billboard(pos,eye,up=(0,0,1)),[3.5*width,3.5*height,1],alpha)


def winding_strip(rows):
    return [a+b[::-1] for a,b in zip(rows,rows[1:])]


def polar(radius,angle,z):
    return radius*cos(angle),radius*sin(angle),z


def wind_glass(x,y):
    a = pi*x+2*y
    streak = .5+.5*cos(6*a+sin(9*a-4*y))
    return .57+.41*streak, .85+.15*streak


def wind_shell():
    mesh = []
    for band in range(8):
        rows = []
        for j in range(17):
            angle = j*tau/16
            row = []
            for k in (band,band+1):
                latitude = pi*k/8
                radius = 2.68*sin(latitude)
                row.append((polar(radius,angle,2.68*cos(latitude)),(j/16,k/8),(1,1,1)))
            rows.append(row)
        mesh.extend(winding_strip(rows))
    return mesh


def cloud_tube():
    mesh = []
    for sector in range(9):
        rows = []
        for j in range(12):
            t = j/11
            row = []
            for k in (sector,sector+1):
                a = k*tau/9
                r = (2.5+3.2*sin(pi*t)**.7+.46*cos(3*a+sin(11*t)))*(1-t)**.42
                row.append((polar(r,a,-t),(k/9,t),(1,1,1)))
            rows.append(row)
        mesh.extend(winding_strip(rows))
    return mesh


def slipstream(phase,width,offset):
    mesh = []
    for arm in range(4):
        angle = phase+arm*pi/2
        rows = []
        for j in range(18):
            t = j/17
            depth = t*(.91+.09*cos(5*angle))
            flare = sin(pi*t)**.7
            radius = 2.3+offset+(3.4+offset)*sin(pi*t*.95)**.7
            radius += .58*flare*sin(13*t+3*angle)
            row = []
            for side in (-1,1):
                edge = side*width*(.14+.86*flare)*(1-.67*t)
                point = polar(radius+edge*.7,angle+.19*edge,-depth)
                row.append((point,((1+side)*.5,.1+.9*t),(1,1,1)))
            rows.append(row)
        mesh.extend(winding_strip(rows))
    return mesh


def hail():
    rng = Random(496)
    mesh = []
    for i in range(32):
        t = rng.uniform(.05,.92)
        r = 2.8+rng.uniform(2,6)*sin(t*pi)**.6
        angle = tau*rng.random()
        length = rng.uniform(.038,.19)
        width = rng.uniform(.07,.34)
        rows = []
        for j in range(4):
            u = j/3
            w = width*(1-u)**.72
            rows.append([(polar(r+side*w+u,angle+.04*side,-t-length*u),((1+side)*.5,.2+.65*u),(1,1,1))
                         for side in (-1,1)])
        mesh.extend(winding_strip(rows))
    return mesh


def cloud_streak(x,y):
    angle = pi*x
    eddy = .5+.5*cos(4*angle+sin(5*angle+sin(9*y)))
    grain = (.5+.5*sin(13*angle+sin(11*y)))**4
    return .13+.43*eddy+.24*grain, clamp01((1+y)*1.8)


def pass_trails(m,parts,paints,cloud,glass):
    shell = Track("shell",m.FRAMES,30)
    core = Track("column",m.FRAMES,30)
    outer = Track("squall",m.FRAMES,30)
    inner = Track("braid",m.FRAMES,30)
    gold = Track("filigree",m.FRAMES,30)
    spray = Track("hail",m.FRAMES,30)
    jets = Track("streaks",m.FRAMES,30)
    parts.extend([(core,cloud,cloud_tube()),(outer,paints[1],slipstream(0,1.38,.24)),
                  (inner,paints[1],slipstream(.79,1.08,-.63)),
                  (gold,paints[2],slipstream(.41,.43,.85)),(spray,paints[1],hail()),
                  (jets,paints[1],slipstream(1.18,.48,-.52)),(shell,glass,wind_shell())])
    for start,end in ((m.LIFT,m.PORT),(m.PORT,m.STARBOARD),(m.STARBOARD,m.HIT)):
        up = (0,0,1)
        for f in range(start,end):
            if 111 <= f < 134:
                continue
            tip = m.ball(f)
            tail = m.ball(max(start,f-17))
            delta = sub3(tip,tail)
            length = dist(tip,tail)
            if f == start:
                delta = sub3(m.ball(f+1),tip)
            direction = kit.aim(delta,up)
            up = kit.apply3([0,1,0],direction)
            fade = m.ramp(f,start,start+(2 if start == m.LIFT else 4))*(1-m.ramp(f,end-5,end))
            age = f-start
            width = (.86+.06*sin(.56*f))*m.ramp(age,0,6)
            length = min(length*1.19,44)
            if f < 32:
                width *= .8
                length *= .8
            if f >= 134:
                length = max(19,length)
                width *= 1.22
            head = m.ball_rotation(f) if m.STARBOARD <= f <= m.STARBOARD+9 else direction
            shell.show(f,tip,head,m.ball_scale(f),30*fade)
            nose = kit.aim(sub3(tip,m.ball(max(start,f-6))),up) if age else direction
            jets.show(f,tip,nose,[width,width,.65*length],28*fade)
            surge = sin(age*.84)
            for track,radius,depth,opacity in (
                    (core,1,1,29),(outer,1,1+.07*surge,30),(inner,.95,.86-.08*surge,29),
                    (gold,1,1.07+.07*cos(age),29),(spray,1+.09*cos(.4*age),.86+.24*surge,30)):
                track.show(f,tip,direction,[width*radius,width*radius,length*depth],opacity*fade)


def strokes(m):
    paints = [texture(name, brush, colors,64,64) for name,colors in (("red",RED),("blue",ICE),("amber",GOLD))]
    cloud = texture("cloud",cloud_streak,STORM,32,64)
    light = texture("light",glow,GOLD)
    spark = texture("spark",rays,GOLD,64,64)
    parts = []
    glass = texture("glass",wind_glass,ICE,32,16)
    pass_trails(m,parts,paints,cloud,glass)
    shine = Track("glow",m.FRAMES,30)
    flash = Track("flash",m.FRAMES,30)
    parts.extend([(shine,light,billboard_quad(1,1)),(flash,spark,billboard_quad(1,1))])
    for f in range(m.LIFT,m.RELEASE+1):
        eye,_ = m.camera(f)
        pos = m.ball(f)
        hit = max(pulse(f,a,2,9) for a in (m.LIFT,m.PORT,m.STARBOARD,m.HIT) if f >= a)
        shine.show(f,pos,billboard(pos,eye),8+5*hit,13+15*hit if f < m.HIT else 28)
        if hit:
            flash.show(f,pos,billboard(pos,eye),14*(2-hit),hit*30)
    for i in range(3):
        arc = Track(f"gust{i}",m.FRAMES,30)
        parts.append((arc,paints[i],swirl(.46,.19)))
        for f in range(m.HIT,m.HIT+9):
            eye,_ = m.camera(f)
            u = span(f,m.HIT,m.HIT+8)
            pos = m.ball(f)
            arc.show(f,pos,billboard(pos,eye,120*i+3*m.press_twist(f)),4+33*(1-(1-u)**2),29*(1-u*u))
    for i in range(2):
        shard = Track(f"shards{i}",m.FRAMES,30)
        parts.append((shard,paints[i+1],splinters(891+i,24,.29,.85,.22)))
        for start in (m.LIFT,m.PORT,m.STARBOARD,m.HIT):
            for f in range(start,start+11):
                eye,_ = m.camera(f)
                origin = m.ball(f)
                u = span(f,start,start+10)
                scale = (4+23*(1-(1-u)**2))*(1.6 if start==m.HIT else 1.32 if start==m.STARBOARD else 1)
                shard.show(f,origin,billboard(origin,eye,100*i),scale,30*(1-u*u))
    for i in range(3):
        curl = Track(f"draw{i}",m.FRAMES,30)
        parts.append((curl,paints[i],swirl(.66,.165)))
        for f in range(m.HIT+2,m.RELEASE+2):
            eye,_ = m.camera(f)
            u = span(f,m.HIT+2,m.RELEASE+1)
            pos = m.ball(f)
            radius = 4+28*(1-u)**1.3
            curl.show(f,pos,billboard(pos,eye,120*i+3*m.press_twist(f)),radius,30*sin(pi*u)**.55)
    shock = texture("shock",wind_ring,ICE,64,64)
    for layer in range(2):
        wave = Track(f"shock{layer}",m.FRAMES,30)
        parts.append((wave,shock,billboard_quad(1,1)))
        for start in (m.LIFT,m.PORT,m.STARBOARD,m.HIT):
            for f in range(start+layer,start+10):
                center = m.ball(f)
                eye,_ = m.camera(f)
                u = span(f,start+layer,start+9)
                radius = (3+24*(1-(1-u)**3))*(1.8 if start == m.HIT else 1)
                radius *= 1-.25*layer
                axis = billboard(center,eye,41*start)
                if start == m.STARBOARD and layer == 0:
                    axis = kit.aim([.83,.31,.46])
                wave.show(f,center,axis,[radius,radius*(.8-.29*layer),1],
                          (30-9*layer)*(1-u*u))
    blast = Track("rupture",m.FRAMES,30)
    parts.append((blast,paints[1],starburst(31)))
    for f in range(m.STARBOARD,m.STARBOARD+7):
        pos = m.ball(f)
        eye,_ = m.camera(f)
        u = span(f,m.STARBOARD,m.STARBOARD+6)
        blast.show(f,pos,billboard(pos,eye),7+22*u,30*pulse(f,m.STARBOARD+2,2,4))
    save(m,2,"pigment",paints+[cloud,glass,light,spark,shock],parts)


def jetstream(seed):
    rng = Random(seed+110)
    mesh = []
    for _ in range(15):
        radius = rng.uniform(7,22)
        start = rng.uniform(-.08,.58)
        angle = rng.uniform(0,tau)
        width = rng.uniform(.35,2.2)
        def point(i,edge):
            u = i/5
            t = start + .49*u
            a = angle + 1.85*t
            r = (radius+edge*width)*(.43+1.32*t)
            return ((r*cos(a),r*sin(a),-68*t),((edge+1)/2,u),(1,1,1))
        for i in range(5):
            mesh.append([point(i,-1),point(i,1),point(i+1,1),point(i+1,-1)])
    return mesh


STORM = [(6,10,27),(12,19,45),(23,35,73),(35,53,93),(58,92,133),(94,151,193),(171,226,251),(243,255,255)]


def wall_cloud(x,y):
    r = hypot(x,y)
    a = atan2(y,x)+r*5.2
    cloud = fbm(.74*r*cos(a),.74*r*sin(a),41,8,4)
    grain = fbm(a/tau,r*2,4,13,2)
    curl = .5+.5*cos(4*a+3*cloud+12*r)
    ridge = .31+.28*cloud+.17*curl+.13*grain
    shade = .1+.71*cloud+.31*grain+.23*curl-.45*r
    return shade, clamp01((ridge-r)*9)*clamp01((r-.11)*15)


def lightning(seed):
    rng = Random(17+seed)
    mesh = []
    for strand in range(5):
        angle = tau*strand/5 + rng.uniform(-.4,.4)
        path = []
        for i in range(13):
            t = i/12
            a = angle+2.6*t+rng.uniform(-.24,.24)
            r = 3.4+14*t+rng.uniform(-2,2)
            path.append([r*cos(a),r*sin(a),-40*t+rng.uniform(-1.3,1.3)])
        for i,(a,b) in enumerate(zip(path,path[1:])):
            n = kit.unit(kit.cross(sub3(b,a),[0,0,1]))
            def pair(p, width):
                return [(add3(p,scale3(n,sign*width)),((1+sign)/2,.5),(1,1,1)) for sign in (-1,1)]
            mesh.append(pair(a,.53-.024*i)+pair(b,.51-.024*i)[::-1])
            if i in (3,7):
                tip = [1.45*b[0],1.45*b[1],b[2]-4]
                mesh.append(pair(a,.28)+pair(tip,.04)[::-1])
    return mesh


def flight(m):
    ice = texture("wind",brush,ICE)
    gold = texture("sun",brush,GOLD)
    shock = texture("wave",ring,ICE,64,64)
    core = texture("core",corona,ICE,64,64)
    cloud = texture("thunder",wall_cloud,STORM,64,64)
    bolt = texture("fork",lambda x,y:(1-.39*abs(x),clamp01(1.9-1.92*abs(x))),ICE,16,8)
    parts = []
    for i in range(3):
        head = Track(f"cloud{i}",m.FRAMES,30)
        parts.append((head,cloud,billboard_quad(1,1)))
        for f in range(m.RELEASE-1,m.FRAMES):
            b = m.ball(f)
            eye,_ = m.camera(f)
            d = kit.unit(sub3(b,m.ball(f-1)))
            u = m.ramp(f,m.RELEASE-1,m.RELEASE+6)
            center = sub3(b,scale3(d,(1.8+i*9)*u))
            head.show(f,center,billboard(center,eye,(.2-.05*i)*m.release_spin(f)+i*100),u*(14+8*i+1.3*cos(.39*f)),29*u)
    for i in range(3):
        stream = Track(f"funnel{i}",m.FRAMES,30)
        parts.append((stream, (ice,gold,ice)[i],swirl(1.68,.54 if i!=1 else .29,4)))
        for f in range(m.RELEASE,m.FRAMES):
            pos = m.ball(f)
            u = m.ramp(f,m.RELEASE,m.RELEASE+6)
            spin = author.euler([0,0,m.release_spin(f)/3+120*i])
            direction = kit.aim(sub3(pos,m.ball(f-1)))
            stream.show(f,pos,author.mul3(spin,direction),[17*u,17*u,15*u],30*u)
    for i,tex in enumerate((cloud,)):
        plume = Track(f"jet{i}",m.FRAMES,30)
        parts.append((plume,tex,billboard_quad(1,1)))
        for f in range(m.RELEASE+1,m.FRAMES):
            pos = m.ball(f)
            eye,_ = m.camera(f)
            u = m.ramp(f,m.RELEASE,m.RELEASE+7)
            axis = kit.unit(sub3(pos,m.ball(f-1)))
            a = tau*m.release_spin(f)/1080+tau*i/3
            tail = add3(sub3(pos,scale3(axis,56*u)),[6*u*cos(a),6*u*sin(a),0])
            plume.show(f,add3(scale3(pos,.55),scale3(tail,.45)),kit.ribbon(tail,pos,eye),[19*u,48*u,1],30*u)
    light = Track("halo",m.FRAMES,30)
    flash = Track("flare",m.FRAMES,30)
    parts.extend([(light,core,billboard_quad(1,1)), (flash,gold,starburst(496))])
    for f in range(m.HIT,m.FRAMES):
        d = f-m.RELEASE
        pos = m.ball(f)
        eye,_ = m.camera(f)
        axis = billboard(pos,eye,m.press_twist(f)+m.release_spin(f)/8)
        trail_head(light,m,f,30)
        flash.show(f,pos,axis,6+48*pulse(d,1,4,8),12+18*pulse(d,1,5,8))
    for i,start in enumerate((m.RELEASE-1,)):
        wave = Track(f"pulse{i}",m.FRAMES,30)
        parts.append((wave,shock,billboard_quad(1,1)))
        for f in range(start,start+16):
            u = span(f,start,start+15)
            wave.show(f,m.ball(start),author.euler([9,0,0]),4+34*u,30*(1-u*u))
    for i,tex in enumerate((gold,ice)):
        sparks = Track(f"wake{i}",m.FRAMES,30)
        parts.append((sparks,tex,splinters(620+i,23,.33,.98,.15)))
        for f in range(m.RELEASE-3,m.FRAMES):
            eye,_ = m.camera(f)
            pos = m.ball(f)
            u = ((f-m.RELEASE+3+i*4)%13)/13
            onset = m.ramp(f,m.RELEASE-3,m.RELEASE+4)
            center = sub3(pos,scale3(kit.unit(sub3(pos,m.ball(f-1))),u*34))
            sparks.show(f,center,billboard(center,eye,m.release_spin(f)/6+120*i),onset*(7+u*31),30*sin(pi*u)**.45)
    for i,tex in enumerate((ice,gold)):
        blade = Track(f"jetstream{i}",m.FRAMES,30)
        parts.append((blade,tex,jetstream(i)))
        for f in range(m.RELEASE-2,m.FRAMES):
            b = m.ball(f)
            rotation = author.mul3(author.euler([0,0,m.release_spin(f)/3+180*i]),kit.aim(sub3(b,m.ball(f-1))))
            u = m.ramp(f,m.RELEASE-2,m.RELEASE+5)
            blade.show(f,b,rotation,[u,u,u],29)
    for i in range(2):
        forks = Track(f"forks{i}",m.FRAMES,30)
        parts.append((forks,bolt,lightning(i)))
        for f in range(m.RELEASE,m.FRAMES):
            b = m.ball(f)
            direction = kit.aim(sub3(b,m.ball(f-1)))
            spin = author.euler([0,0,m.release_spin(f)/8+109*i])
            strength = (.55+.45*cos(1.2*f+pi*i))*m.ramp(f,m.RELEASE,m.RELEASE+4)
            forks.show(f,b,author.mul3(spin,direction),.83+.22*strength,31*strength)
    save(m,3,"break",[ice,gold,shock,core,cloud,bolt],parts)


def build(move):
    sky(move)
    strokes(move)
    flight(move)
