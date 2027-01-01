"""テンペストブレイク. A rising drive, overhead kick and flying side volley feed a three-player strike in the eye of a gale."""

import sys
from math import cos, dist, exp, pi, sin, tanh

import hissatsu_kit as kit
import royal_crest as volley
import twin_raion_art as audio
from actscript.store import Store
from gamedata import GameData
from hissatsu_kit import DATA, add3, sub3, scale3, lerp3, smooth, span, ease_out, pulse
from nitro import author

SLOT, ACT, BANK = 496, 109690, "3D_9690"
NAME = "テンペストブレイク"
RAIOU_INFERNO = 487
ELEMENT, WOOD, FIRE, EARTH = 15, 2, 3, 4
TEMPEST_CONDITION = 43
LIFT, PORT, STARBOARD, TAKEOFF, HIT, RELEASE = 21, 65, 97, 121, 170, 185
POSE_CUTS = [("00", 0, 31), ("01", 32, 47), ("02", 48, 79), ("03", 80, 110),
        ("04", 111, 133), ("05", 134, 163), ("06", 164, 191),
        ("07", 192, 217), ("08", 218, 242)]
FRAMES = POSE_CUTS[-1][2]+1
SPEED = (.625, .875, .625, .625, .625, .5, .5, .625, .5)

# Extra subdivisions at the plant, backswing, contact and recoil. Keep every original contact key.
SUBDIVISIONS = [(7,16,2),(13,16,3),(21,22,2),
                (49,59,2),(65,68,2),(76,79,2),
                (82,92,2),(97,100,2),(108,110,2),
                (112,119,2),(150,160,2),(170,173,2),(175,183,2),(188,191,2)]
KEYS = []
for frame in range(FRAMES):
    steps = max((n for a,b,n in SUBDIVISIONS if a <= frame < b),default=1)
    KEYS.extend(frame+i/steps for i in range(steps))
TICKS = {int(f):i for i,f in enumerate(KEYS) if f.is_integer()}
CUTS = [(name,TICKS[a],TICKS[b]) for name,a,b in POSE_CUTS]


def retime(values, blend=lerp3):
    return [values[int(f)] if f.is_integer() else blend(values[int(f)],values[int(f)+1],f-int(f))
            for f in KEYS]

STORM_HEIGHT = 230.0


def altitude(f):
    return STORM_HEIGHT if POSE_CUTS[1][1] <= f < POSE_CUTS[-1][1] else 0.0


VISIBLE = [(1,), (), (2,), (3,), (1,), (1,2,3), (1,2,3), (), ()]
EFFECTS = {1:range(8), 2:(0,1,2,3,5,6), 3:(6,7,8)}
LEFT, RIGHT, EYE = [-23, 47, 7], [23, 69, 14], [0, 44, 24]


def ramp(f, a, b):
    return smooth(span(f, a, b))


def arc(a, b, u, bow):
    return add3(lerp3(a, b, u), scale3(bow, 4*u*(1-u)))


def impact_time(f,contact):
    return contact+(0,.22,.62,1.25,2.3,3.6,5,6.35,7.7,9)[f-contact]


VOLLEY_NORMAL = kit.unit([.929,.362,.073])


def ball(f):
    volley_drive = 8*ramp(f,STARBOARD+3,STARBOARD+6)*(1-ramp(f,STARBOARD+9,132))
    if STARBOARD < f <= STARBOARD+3:
        return sub3(RIGHT,scale3(VOLLEY_NORMAL,(.43,1.15,2.15)[f-STARBOARD-1]))
    for contact in (PORT,STARBOARD):
        if contact < f < contact+10:
            f = impact_time(f,contact)
            break
    if f <= LIFT:
        u = 1-span(f,0,LIFT)
        return add3(volley.BALL_GROUND,[-2.3*u,0,11.2*u])
    if f <= PORT:
        u = span(f,LIFT,PORT)
        clear = ease_out(span(f,LIFT,LIFT+8),2)*(1-u)
        sweep = ease_out(span(PORT-f,0,6),2)*u
        rise = 11*clear*(1-ramp(f,32,PORT-6))
        return add3(arc(volley.BALL_GROUND,LEFT,u,[5,15,0]),[-6*clear,rise,13*clear+16*sweep])
    if f <= STARBOARD:
        u = span(f,PORT,STARBOARD)
        burst = ease_out(span(f,PORT,PORT+7),2)*(1-u)
        return add3(arc(LEFT,RIGHT,u,[0,7,6]),[16.9*burst,14*burst,1.2*burst])
    if f < HIT:
        u = span(f, STARBOARD, HIT)
        departure = ease_out(span(f,STARBOARD,STARBOARD+13),2)*(1-u)
        swing = 12*sin(pi*span(f,118,HIT))**2
        return add3(arc(RIGHT,EYE,u,[7,6,8]),[-20*departure-swing-volley_drive,-10*departure-.32*volley_drive,6*departure+3*sin(pi*u)])
    if f <= RELEASE:
        u = span(f,HIT,RELEASE)
        pressure = 3.1*ease_out(u,2)+4.4*u+4.5*u**4
        tremor = .13*sin(2.6*(f-HIT))*sin(pi*u)
        return add3(EYE,[tremor+2.7*sin(2*pi*u),.2*u-tremor-2*sin(pi*u),pressure])
    u = f-RELEASE
    return [0, 44.2-.42*u-.0021*u*u, 36+6.5*u+.031*u*u]


def pose(joints, name, *keys):
    values = kit.pose_track([(f, angles) for f,*angles in keys], FRAMES)
    joints[name]["r"] = [author.euler(v) for v in values]


def move_hips(joints, f, center):
    root = joints["root"]
    root["t"][f] = sub3(center, kit.apply3(joints["waist"]["t"][f], root["r"][f]))


def align(joints, chain, contact, point, target, frames):
    delta = sub3(target, kit.world_point(joints, chain, contact, point))
    for f in frames:
        root = joints["root"]["t"]
        root[f] = add3(root[f], delta)


BOOT = ["leg3R", "leg2R", "leg1R", "waist", "root"]
BROW = ["head", "chest", "waist", "root"]


def ball_scale(f):
    if STARBOARD <= f <= STARBOARD+9:
        flatten = pulse(f,STARBOARD+2,2,2)
        stretch = pulse(f,STARBOARD+5,2,4)
        width = 1+.43*flatten-.18*stretch
        return [width,width,1-.56*flatten+.91*stretch]
    crush = (.32*ramp(f,HIT,HIT+2)+.24*pulse(f,HIT+2,2,4)+.33*ramp(f,HIT+6,RELEASE))
    crush *= 1-ramp(f,RELEASE,RELEASE+2)
    snap = pulse(f,RELEASE+2,2,11)
    swell = 1+.4*ramp(f,HIT-7,HIT)+.24*ramp(f,RELEASE,RELEASE+7)
    width = (1-crush)**-.38*(1-.22*snap)
    flex = .35*pulse(f,HIT+2,2,4)+.42*ramp(f,HIT+6,RELEASE)*(1-ramp(f,RELEASE,RELEASE+2))
    return scale3([width*(1-.86*flex),width*(1+.52*flex),1-crush+1.45*snap],swell)


def press_twist(f):
    return 30*ramp(f,HIT-1,RELEASE)


def release_spin(f):
    return 59*(TICKS[f]-TICKS[RELEASE]) if f > RELEASE else 0


def ball_rotation(f):
    if STARBOARD <= f <= STARBOARD+9:
        axis = lerp3(VOLLEY_NORMAL,[.77,.4,-.53],ramp(f,STARBOARD+3,STARBOARD+5))
        return kit.aim(axis)
    if f < LIFT:
        return author.euler([320*(1-span(f,0,LIFT)),0,0])
    if f < PORT:
        return author.axis(0,-19*(f-LIFT))
    if f < STARBOARD:
        return author.mul3(author.axis(0,-19*(PORT-LIFT)),author.axis(2,-30*(f-PORT)))
    if f < HIT:
        return author.mul3(kit.aim([.77,.4,-.53]),author.axis(2,43*(f-STARBOARD-9)))
    spin = 3*press_twist(f)+release_spin(f)
    topspin = 29*max(0,f-RELEASE-13)
    return author.euler([topspin,0,spin])


def ball_local(f,delta):
    return kit.apply3(delta,kit.transpose(ball_rotation(f)))


def boot_mesh(size):
    model = kit.api.model_json(f"model/char/pbs/pbs00{size:02}01.nsbmd")
    ankle = next(i for i,n in enumerate(model["nodes"]) if n["name"] == "leg3R")
    return {tuple(mesh["positions"][3*i:3*i+3])
            for mesh in model["meshes"] for i,b in enumerate(mesh["bind"])
            if model["bindings"][b].get("node") == ankle}


def front_contact(mesh):
    # Strike the upper bevel just behind the toe.
    top = [v for v in mesh if v[2] > 2 and v[1] > -1]
    toe = max(mesh,key=lambda v:v[2])
    a,b = sorted(top)
    n = kit.unit(kit.cross(sub3(toe,a),sub3(b,a)))
    if n[1] < 0:
        n = scale3(n,-1)
    return add3(lerp3(lerp3(a,b,.5),toe,.73),scale3(n,2))


def sole_target(j, f, angle):
    radial = kit.apply3([0,1,0],author.euler([0,0,angle]))
    outward = add3(scale3(radial,.8),[0,0,-.6])
    x = kit.cross(radial,[0,0,1])
    rotation = kit.basis(x,outward,kit.cross(x,outward))
    # The contact point on the flattened ball has its surface normal along the sole.
    radii = scale3(ball_scale(f),2)
    normal = ball_local(f,outward)
    support = [r*r*n for r,n in zip(radii,normal)]
    surface = kit.apply3(scale3(support,1/kit.dot(normal,support)**.5),ball_rotation(f))
    target = add3(ball(f),surface)
    parent = kit.IDENTITY
    for name in BOOT[1:]:
        parent = author.mul3(parent,j[name]["r"][f])
    local = author.mul3(rotation,kit.transpose(parent))
    lock = ramp(f,HIT-5,HIT)*(1-ramp(f,RELEASE,RELEASE+5))
    foot = j["leg3R"]["r"]
    foot[f] = kit.blend_rotation(foot[f],local,lock)
    return target


def verify_contacts(j,role,mesh,sole):
    for f in range(HIT,RELEASE+1):
        p = sub3(kit.world_point(j,BOOT,f,sole),ball(f))
        radius = dist([x/s for x,s in zip(ball_local(f,p),ball_scale(f))],[0,0,0])
        if abs(radius-2) > .001:
            raise ValueError(("Sole contact",role,f,radius))
    if role == 1:
        gap = dist(kit.world_point(j,BOOT,LIFT,front_contact(mesh)),ball(LIFT))
    elif role == 2:
        top = [v for v in mesh if v[2]>2 and v[1]>-1]
        instep = lerp3(*top,.5)
        gap = abs(dist(kit.world_point(j,BOOT,PORT,instep),LEFT)-2)
    else:
        gap = abs(dist(kit.world_point(j,BOOT,STARBOARD,sole),RIGHT)-2)
    if gap > .08:
        raise ValueError(("First touch",role,gap))


def overhead(j,mesh):
    pose(j,"root",(48,-12,-108,14),(58,-48,-97,10),(65,-89,-82,6),(72,-129,-68,-15),(79,-149,-43,-21))
    pose(j,"waist",(48,5,18,4),(59,19,-25,-8),(65,2,1,0),(73,-13,17,15))
    pose(j,"chest",(48,17,-19,0),(58,-17,31,4),(65,12,4,0),(75,30,-26,-14))
    pose(j,"head",(48,4,-26,0),(58,26,-15,0),(65,33,0,0),(76,16,25,0))
    pose(j,"leg1R",(48,24,7,-8),(58,7,6,-10),(61,-37,0,-12),(65,-101,0,-5),(69,-139,-6,-11),(79,-95,0,-18))
    pose(j,"leg2R",(48,71,0,0),(57,109,0,0),(61,89,0,0),(65,14,0,0),(70,19,0,0),(79,91,0,0))
    pose(j,"leg3R",(48,29,0,0),(61,12,0,0),(65,48,0,0),(72,33,0,0))
    pose(j,"leg1L",(48,-69,0,16),(57,-124,0,11),(62,-63,0,14),(66,5,0,8),(75,18,0,9))
    pose(j,"leg2L",(48,95,0,0),(56,12,0,0),(62,22,0,0),(69,67,0,0),(79,98,0,0))
    for side,s in (("L",1),("R",-1)):
        pose(j,"arm1"+side,(48,0,41,-s*45),(56,11,-42,-s*12),(64,0,18,s*22),(72,0,48,-s*20),(79,0,-26,-s*52))
        pose(j,"arm2"+side,(48,0,-s*82,0),(59,0,-s*23,0),(68,0,-s*53,0),(76,0,-s*30,0))
    for f in range(48,80):
        t = f-PORT
        move_hips(j,f,add3(LEFT,[.66*t,.24*t-.047*t*t,.18*t]))
    top = [v for v in mesh if v[2]>2 and v[1]>-1]
    instep = lerp3(*top,.5)
    align(j, BOOT, PORT,add3(instep,[0,2,0]),LEFT,range(48,80))


def side_volley(j,mesh):
    pose(j,"root",(80,7,76,-7),(88,0,35,-19),(94,5,12,-29),(97,0,-9,-41),(103,11,-61,-37),(110,25,-127,-22))
    pose(j,"waist",(80,-13,21,0),(93,-9,41,10),(97,0,0,0),(106,15,-24,11))
    pose(j,"chest",(80,7,-34,1),(93,7,-55,16),(97,0,-26,-7),(104,13,27,3),(110,20,33,5))
    pose(j,"leg1R",(80,-12,0,-18),(89,-89,8,-22),(94,-81,3,-41),(97,-10,0,-28),(103,-28,-12,-12),(110,-53,0,-6))
    pose(j,"leg2R",(80,88,0,0),(90,124,0,0),(94,115,0,0),(97,10,0,0),(101,24,0,0),(110,104,0,0))
    pose(j,"leg3R",(80,16,0,0),(90,26,0,0),(97,0,0,0),(103,31,0,0))
    pose(j,"leg1L",(80,-63,0,17),(89,-17,0,25),(97,23,0,43),(105,-26,0,24),(110,-55,0,15))
    pose(j,"leg2L",(80,36,0,0),(90,77,0,0),(97,106,0,0),(105,85,0,0),(110,36,0,0))
    pose(j,"leg3L",(80,28,0,0),(96,42,0,0),(110,16,0,0))
    for side,s in (("L",1),("R",-1)):
        pose(j,"arm1"+side,(80,0,36,-s*35),(90,0,63,s*23),(97,0,-47,-s*21),(106,0,-30,-s*41))
        pose(j,"arm2"+side,(80,0,-s*76,0),(91,0,-s*23,0),(97,0,-s*48,0),(108,0,-s*78,0))
    for f in range(80,111):
        t = f-STARBOARD
        move_hips(j,f,add3(RIGHT,[-.8*t+1.7*pulse(f,93,6,4)-2.6*ramp(f,97,101),-.28*t-.045*t*t,.18*t]))
    heel = [0,min(v[1] for v in mesh)-2,1.45]
    align(j,BOOT,STARBOARD,heel,RIGHT,range(80,111))
    for f in range(80,111):
        j["head"]["r"][f] = volley.safe_look_at(j,f,ball(f),max_yaw=65)


def lead(j, rig, mesh):
    pose(j,"waist",(0,27,26,11),(10,18,-20,7),(16,29,-39,-9),(21,2,22,-10),(28,-24,51,-8),
         (111,29,-15,8),(118,43,-37,8),(123,1,-29,-6),(140,-9,-42,3),(154,-15,-57,6),
         (164,-8,-36,3),(170,1,8,0),(179,7,17,0),(189,33,69,12))
    pose(j,"chest",(0,7,-21,0),(13,9,40,9),(19,3,12,10),(24,5,-32,-9),(31,9,-49,3),
         (111,11,19,1),(118,14,22,-9),(125,-17,9,6),(140,-8,17,2),(157,-16,37,-3),
         (165,4,43,-12),(170,18,3,-16),(184,31,-17,0),(191,40,-21,7))
    for side,s in (("L",1),("R",-1)):
        pose(j,"arm1"+side,(0,6,29,-53*s),(14,0,-49,11*s),(21,0,19,4*s),(29,0,58,-14*s),
             (111,0,15,-42*s),(118,0,57*s,-38*s),(125,0,-62,24),(135,0,18,-57*s),
             (149,0,-37,-32*s),(158,0,-60,22),(165,0,-19,4*s),(171,0,57,-18*s),(188,0,71,-22))
        pose(j,"arm2"+side,(0,0,-78*s,0),(14,0,-25*s,0),(23,0,-37*s,0),(31,0,-46*s,0),
             (111,0,-57*s,0),(119,0,-31*s,0),(127,0,-53*s,0),(141,0,-107*s,0),
             (158,0,-24*s,0),(173,0,-61*s,0),(190,0,-26*s,0))
    boot_angle = author.euler([4,-9,0])
    impact = sub3(ball(LIFT),kit.apply3(front_contact(mesh),boot_angle))
    swing = kit.pose_track([(5,[-37,83,-47]),(10,[-20,111,-46]),(16,[10,110,8]),
                            (18,[-6,111,3]),(19,[-22,108,-37]),(20,[-31,87,-46]),(23,[-62,39,14]),
                            (27,[-97,14,43]),(31,[-111,28,38])],32)
    plant = kit.pose_track([(0,[3,2,-9]),(6,[3.7,3,-5]),(12,[3.8,1.5,-1.8]),
                            (23,[3.8,1.5,-1.8]),(27,[3.8,2.4,-1.8]),(31,[3.8,1.5,-1.8])],32)
    lift = -min(v[1] for v in mesh)
    for f in range(32):
        hip = [.6+1.45*ramp(f,11,22), rig["waist_y"]-1.25-1.25*pulse(f,16,6,5)+pulse(f,26,4,5),
               -8.6+5.3*ramp(f,0,19)+1.5*ramp(f,19,31)]
        hip[1] += (7-rig["leg"])*(.29*(1-ramp(f,8,14))+.27*pulse(f,19,2,2))
        hip[1] += .17*pulse(f,22,1,2)
        move_hips(j,f,hip)
        plant[f][1] = max(plant[f][1],lift)
        kit.place_foot(j,"L",f,sub3(plant[f],j["root"]["t"][f]),foot_frame=kit.yaw(15))
        j["head"]["r"][f] = volley.safe_look_at(j,f,ball(f))
    kit.place_foot(j,"R",LIFT,sub3(impact,j["root"]["t"][LIFT]),foot_frame=boot_angle)
    strike = [kit.leg_frames(j,"R",LIFT)[0],j["leg2R"]["r"][LIFT],j["leg3R"]["r"][LIFT]]
    for f,(thigh,knee,ankle) in enumerate(swing):
        outward = -4-12*pulse(f,16,9,5)-6*ramp(f,21,27)
        angles = ([thigh,0,outward],[knee,0,0],[ankle,-9,0])
        for i,bone in enumerate(("leg1R","leg2R","leg3R")):
            turn = kit.blend_rotation(author.euler(angles[i]),strike[i],pulse(f,LIFT,2,3))
            if i == 0:
                turn = author.mul3(turn,kit.transpose(j["waist"]["r"][f]))
            j[bone]["r"][f] = turn
        foot = j["leg3R"]["r"][f]
        if foot[0]+foot[4]+foot[8] < 2:
            raise ValueError(("Excess ankle rotation",f))
        if kit.world_point(j,BOOT,f)[0] >= kit.world_point(j,["leg3L","leg2L","leg1L","waist","root"],f)[0]:
            raise ValueError("Crossed feet on the opening kick")
    boots = {key:joint["r"][:32] for key,joint in j.items() if key.startswith("leg")}
    pose(j,"root",(111,0,0,0),(121,0,0,0),(130,7,68,18),(134,0,130,-8))
    pose(j,"leg1R",(121,15,0,-9),(134,26,0,-8))
    pose(j,"leg2R",(121,19,0,0),(134,104,0,0))
    pose(j,"leg3R",(121,20,0,0),(134,20,0,0))
    pose(j,"leg1L",(121,-58,0,6),(129,-108,0,13),(134,-102,0,13))
    pose(j,"leg2L",(121,77,0,0),(134,86,0,0))
    pose(j,"leg3L",(121,17,0,0),(134,17,0,0))
    for key, rotations in boots.items():
        j[key]["r"][:32] = rotations
    for f in range(111,122):
        move_hips(j,f,[0,rig["waist_y"]-1.2-3.1*pulse(f,117,6,4),-7+3*span(f,111,121)])
        for side,sign in (("L",1),("R",-1)):
            target = [sign*2.7,1.5,-6+sign*2]
            kit.place_foot(j,side,f,sub3(target,j["root"]["t"][f]))
        j["head"]["r"][f] = volley.safe_look_at(j,f,[12,50,25])
    for f in range(122,134):
        u = span(f,121,134)
        hip = arc([0,rig["waist_y"]-1.2,-4], [-6,31,1], u, [0,2,0])
        move_hips(j,f,hip)
        j["head"]["r"][f] = volley.safe_look_at(j,f,ball(f),max_yaw=53)


def turbine(j, role, sole):
    bearing = (90, -30, -150)[role-1]
    old = {key:joint["r"][:134] for key,joint in j.items()}
    entry = ((0,130),(-150,-28),(149,42))[role-1]
    pose(j,"root",(134,*entry,bearing-98),(149,entry[0]*.35,-65,bearing-48),
         (161,-12,-37,bearing-18),(169,0,-4,bearing-3),(174,0,1,bearing+4),
         (184,5,8,bearing+27),(191,21,64,bearing+81))
    pose(j,"waist",(134,-11,-34,14),(146,-19,-42,9),(159,-14,-51,4),(165,-8,-23,0),
         (170,0,9,0),(182,4,12,0),(191,28,55,19))
    pose(j,"chest",(134,2,31,9),(150,-8,38,-6),(159,-17,43,-8),(165,9,31,-3),
         (170,17,-4,11),(182,20,-21,0),(191,22,-32,16))
    pose(j,"leg1R",(134,26,0,-8),(144,-47,0,-11),(157,29,0,-6),(163,9,0,-8),
         (167,-43,0,-9),(170,-72,0,-2),(183,-77,0,-3),(191,-141,0,-6))
    pose(j,"leg2R",(134,104,0,0),(145,124,0,0),(161,110,0,0),(166,101,0,0),
         (168,63,0,0),(170,12,0,0),(182,8,0,0),(190,39,0,0))
    pose(j,"leg3R",(134,20,0,0),(162,24,0,0),(170,42,0,0),(191,31,0,0))
    pose(j,"leg1L",(134,-102,0,13),(146,-96,0,16),(157,-78,0,11),(164,-89,0,9),
         (170,13,0,9),(183,28,0,16),(191,-4,0,6))
    pose(j,"leg2L",(134,86,0,0),(144,117,0,0),(159,9,0,0),(170,16,0,0),(188,72,0,0))
    pose(j,"leg3L",(134,17,0,0),(167,33,0,0),(191,13,0,0))
    for side,s in (("L",1),("R",-1)):
        pose(j,"arm1"+side,(134,0,18,-57*s),(149,0,-37,-32*s),(158,0,-60,22),
             (165,0,-19,4*s),(171,0,57,-18*s),(188,0,71,-22))
        pose(j,"arm2"+side,(134,0,-53*s,0),(141,0,-107*s,0),(158,0,-24*s,0),
             (173,0,-61*s,0),(190,0,-26*s,0))
    for key, rotations in old.items():
        j[key]["r"][:134] = rotations
    for f in range(134,192):
        move_hips(j,f,[0,0,0])

    targets = {f:sole_target(j,f,bearing-3+press_twist(f))
               for f in range(HIT-5,RELEASE+6)}

    def contact_hip(f):
        return sub3(targets[f],kit.world_point(j,BOOT,f,sole))

    strike = sub3(contact_hip(HIT),EYE)
    for f in range(134,192):
        if f < HIT:
            u = span(f,134,HIT)
            lead_in = author.euler([0,0,-118*(1-u)**1.42])
            radial = kit.apply3([0,1,0], author.euler([0,0,bearing]))
            orbit = add3(strike,scale3(radial, (22+3*role)*(1-u)**.85))
            hip = add3(EYE,kit.apply3(orbit,lead_in))
            hip[2] -= 16*(1-u)
        elif f <= RELEASE:
            hip = contact_hip(f)
            last = hip
        else:
            t = f-RELEASE
            hip = add3(last,kit.apply3([-.6*t,1.65*t,-.8*t],author.euler([0,0,bearing+27])))
        move_hips(j,f,hip)
        j["head"]["r"][f] = volley.safe_look_at(j,f,ball(f),max_yaw=53)


def verify_clearance(j,role,mesh):
    left_boot = ["leg3L","leg2L","leg1L","waist","root"]
    for i,(_, start, end) in enumerate(POSE_CUTS):
        if role not in VISIBLE[i] or i == 4:
            continue
        for f in range(start,end+1):
            center = add3(ball(f),[0,altitude(f),0])
            for chain in (BOOT,left_boot):
                for point in mesh:
                    delta = sub3(kit.world_point(j,chain,f,point),center)
                    if sum((v/s)**2 for v,s in zip(ball_local(f,delta),ball_scale(f))) < 1.92**2:
                        raise ValueError(("Boot inside ball",role,f))
                if dist(kit.world_point(j,chain[1:],f),center) < 3.15:
                    raise ValueError(("Knee inside ball",role,f))
            if dist(kit.world_point(j,["waist","root"],f,[0,2,0]),center) < 5.4:
                raise ValueError(("Torso inside ball",role,f))
            if dist(kit.world_point(j,BROW,f,[0,3.5,.25]),center) < 6.45:
                raise ValueError(("Head inside ball",role,f))


def drive_through(joints,sole):
    ankle = joints["leg3R"]["r"]
    strike = kit.IDENTITY
    for name in BOOT:
        strike = author.mul3(strike,joints[name]["r"][STARBOARD])
    for f in range(STARBOARD+1,STARBOARD+4):
        leg = kit.IDENTITY
        for name in BOOT[1:]:
            leg = author.mul3(leg,joints[name]["r"][f])
        ankle[f] = author.mul3(strike,kit.transpose(leg))
        target = add3(ball(f),scale3(VOLLEY_NORMAL,2*ball_scale(f)[2]))
        align(joints,BOOT,f,sole,target,[f])


def player(nodes, role, mesh):
    joints = {n["name"]:dict(t=[n["t"]]*FRAMES,r=[n["r"]]*FRAMES) for n in nodes}
    if role == 1:
        lead(joints,volley.body_rig(nodes),mesh)
    elif role == 2:
        overhead(joints,mesh)
    else:
        side_volley(joints,mesh)
    sole = [0,min(v[1] for v in mesh),1.45]
    turbine(joints,role,sole)
    verify_contacts(joints,role,mesh,sole)
    contact = (LIFT,PORT,STARBOARD)[role-1]
    for joint in joints.values():
        for axis in ("t","r"):
            original = list(joint[axis])
            for f in range(contact+1,contact+10):
                t = impact_time(f,contact)
                blend = kit.blend_rotation if axis == "r" else lerp3
                joint[axis][f] = blend(original[int(t)],original[int(t)+1],t-int(t))
    if role == 3:
        drive_through(joints,sole)
    for f in range(FRAMES):
        joints["root"]["t"][f] = add3(joints["root"]["t"][f],[0,altitude(f),0])
    verify_clearance(joints,role,mesh)
    return joints


def framing(f):
    b = ball(f)
    if f < 32:
        u = 0.35 * span(f, 0, 31) + 0.65 * ramp(f, 0, 31)
        return (add3([-39+5*u, 6+2*u, 16+3*u], kit.shake(f, LIFT, 1.1)),
                [1-u, 8.2+16.5*span(f,LIFT,31)**1.17, -3+2.6*(1-u)+13*ramp(f,LIFT,31)])
    if f < 48:
        u = span(f, 32, 48)
        return add3(b, [10-23*u, -14, 32+16*u]), add3(b, [5-10*u, 8-18*u, 0])
    if f < 80:
        u = span(f,48,80)
        look = add3(LEFT,[-7+15*u,-16+10*ramp(f,48,65),-1])
        look = lerp3(look,b,.22*pulse(f,57,9,8)+.78*ramp(f,65,76))
        eye = add3(look,[-23+39*u,-8+14*u,53-9*pulse(f,65,8,9)])
        return add3(eye,kit.shake(f,PORT,2.1)),look
    if f < 111:
        u = span(f,80,111)
        look = add3(RIGHT,[18-16*u,-6+10.5*ramp(f,80,94),-1])
        look = lerp3(look,b,.53*pulse(f,99,5,5)+.84*ramp(f,99,106))
        eye = add3(look,[-17+33*u,5-10*u,56-5*pulse(f,97,8,10)])
        return add3(eye,kit.shake(f,STARBOARD,2.45)),look
    if f < 134:
        u_pre = span(f, 111, TAKEOFF)
        u = span(f, TAKEOFF, 134)
        h = 21*u
        base_eye = add3([-24+9*u_pre+21*u, 9-5*u_pre+h-4*u, 45-12*u_pre+17*u],kit.shake(f,TAKEOFF,2))
        base_look = [2*(1-u_pre), 12-2*u_pre+h, -6+2*u_pre+5*u]
        return base_eye, base_look
    if f < 164:
        u = span(f,134,164)
        a = -.49+.74*u
        d = 151-61*u
        look = [0,41+4*u,12+9*u]
        return add3(look,[d*sin(a),19-22*u,d*cos(a)]),look
    if f < 192:
        push, back = ramp(f,163,HIT+2), ramp(f,RELEASE-2,192)
        creep = span(f, HIT, RELEASE)
        eye = [-56+24*push+6*creep-18*back, 22+14*push-3*creep-5*back, 62-12*push-8*creep+34*back]
        look = [0, 44-1.5*push+back, 24+8*ramp(f,169,185)+14*back]
        return eye, look
    if f < 218:
        u = span(f, 192, 218)
        b0 = ball(192)
        chase_z = b0[2] + (b[2] - b0[2]) * 0.68
        return [-56+22*u, b[1]+14-20*u, chase_z+26+20*u], add3(b, [0, -3+9*u, -5-10*u])
    u = span(f, 218, 242)
    b0 = ball(218)
    chase_z = b0[2] + (b[2] - b0[2]) * 0.56
    return [34-26*u, b[1]+8-6*u, chase_z+96-18*u], add3(b,[10*(1-u)**2,-6*(1-u)**2,0])


def camera(f):
    eye,look = framing(f)
    for beat,strength,eye_amp,look_amp in (
        (LIFT, .12, 1.4, 0.9),
        (PORT, .15, 2.2, 1.5),
        (STARBOARD, .32, 3.0, 2.1),
        (TAKEOFF, .09, 1.6, 1.0),
        (HIT, .21, 3.8, 2.8),
        (RELEASE, .12, 4.6, 3.4),
        (192, .0, 2.4, 1.8),
        (218, .0, 2.2, 1.6),
    ):
        if beat-3 <= f <= beat+8:
            if strength > 0:
                kick = strength*(pulse(f,beat+1,4,5)-.36*pulse(f,beat+5,3,2))
                eye = lerp3(eye,look,kick)
            ed, ld = kit.shake_dual(f, beat, eye_amp, look_amp, decay=2.2, length=8)
            eye = add3(eye, ed)
            look = add3(look, ld)
    return eye,look


def roll(f):
    return (-6*pulse(f, 30, 21, 18) - 14*pulse(f, PORT-6, 11, 14) + 16*pulse(f, STARBOARD-8, 9, 18)
            - 22*pulse(f, 134, 18, 30) + 18*pulse(f, HIT+4, 8, 18) + 12*pulse(f, 204, 12, 14)
            - 11*pulse(f, 226, 8, 16))


def pack(folder, prefix, slot, files):
    code = ACT*100 + slot
    name = f"{prefix}{code}.pac"
    kit.write_pac(DATA/folder/name, files)
    kit.add_pack_entries(DATA/folder/"pack.json", [{"code":code, "file":name}])


def clips(suffix, cuts=CUTS):
    return author.build_ctb([(n+suffix,a,b,SPEED[int(n)]) for n,a,b in cuts])


def motion():
    rig = "model/pac/cmr/cmr10002000.pac/00.nsbmd"
    shots = [[add3(p,[0,altitude(f),0]) for p in camera(f)] for f in range(FRAMES)]
    eyes, targets = map(retime,zip(*shots))
    rolls = retime([roll(f) for f in range(FRAMES)],kit.lerp)

    def raised_camera(f):
        return eyes[f],targets[f]

    data = kit.camera_nsbca(kit.node_list(rig), CUTS, raised_camera, rolls.__getitem__, orient_eye=True)
    pack("model/pac/cmr", "cmr", 0, [("00.nsbmd", (DATA/rig).read_bytes()), ("01.nsbca", data),
                                    ("02.ctb", clips("_cm"))])

    def animate(folder, prefix, slot, suffix, joints, role=None):
        cuts, keys = [], []
        for i, (name, a, b) in enumerate(CUTS):
            if role and role not in VISIBLE[i]:
                continue
            cuts.append((name, len(keys), len(keys)+b-a))
            keys.extend(range(a, b+1))
        tracks = []
        for joint in joints.values():
            track = {}
            for axis,values in joint.items():
                samples = retime(values,kit.blend_rotation if axis == "r" else lerp3)
                track[axis] = [samples[f] for f in keys]
            tracks.append(track)
        data = author.build_nsbca(prefix, len(keys), tracks)
        pack(folder, prefix, slot, [("00.bin", b""), ("01.ctb", clips(suffix, cuts)), ("02.nsbca", data),
                                    ("03.bin", b""), ("04.bin", b""), ("05.bin", b"")])

    for size in range(3):
        nodes = kit.node_list(f"model/char/pbb/pbb00{size:02}00.nsbmd")
        mesh = boot_mesh(size)
        for role in (1,2,3):
            animate("model/char/pcm", "pcm", 100*(role-1)+size, "_at", player(nodes, role, mesh), role)
    nodes = kit.node_list("model/obj/ball_nsbmd/ball00000001.nsbmd")
    joints = {n["name"]: dict(t=[n["t"]]*FRAMES, r=[n["r"]]*FRAMES) for n in nodes}
    waist = joints["waist"]
    waist["s"] = []
    for f in range(FRAMES):
        waist["t"][f] = add3(ball(f), [0,altitude(f),0])
        waist["r"][f] = ball_rotation(f)
        waist["s"].append(ball_scale(f))
    animate("model/pac/bal_pac", "bal", 1, "_bl", joints)


SOUNDS = [
    ("plant", .34, 82, .10, [("4050", 8, .74, 1, 0)]),
    ("swing", .26, 84, .09, [("4220", 5, .91, 1, 0)]),
    ("lift", .88, 116, .34, [("4050", 1, 1.18, 1, 0), ("2480", 10, .96, .82, 0), ("0950", 4, 1.19, .48, .05)]),
    ("draft", 1.16, 78, .41, [("064", 291, .78, 1, 0), ("3450", 3, .85, .6, .05)]),
    ("turn", .58, 91, .20, [("3450", 6, .83, 1, 0), ("2330", 1, .84, .6, .06)]),
    ("thunder", 1.02, 118, .43, [("2680", 11, .85, 1, 0), ("4050", 1, .96, .84, 0), ("0950", 4, .68, .84, .04)]),
    ("sweep", .84, 87, .27, [("3290", 0, .84, 1, 0), ("111", 200, 1.4, .7, .06)]),
    ("volley", 1.05, 127, .43, [("4050", 1, .99, .95, 0), ("2680", 11, .8, .87, .008),
                              ("0950", 5, .85, .83, .035), ("1350", 16, 1.15, .54, .125)]),
    ("jump", .63, 101, .23, [("4020", 1, .94, 1, 0), ("4270", 9, 1.04, .5, 0)]),
    ("gale", 1.62, 93, .23, [("111", 200, .63, .86, 0), ("064", 291, .67, 1, .16)]),
    ("whip", .23, 92, .09, [("4220", 5, 1.4, 1, 0), ("3290", 0, 1.35, .62, 0)]),
    ("hit", .72, 127, .23, [("4050", 1, .88, 1, 0), ("2680", 11, .65, .98, .009), ("0950", 2, .89, .92, .024)]),
    ("strain", .57, 105, .07, [("3450", 3, 1.12, 1, 0), ("3450", 6, 1.3, .61, .24)]),
    ("break", 1.46, 127, .63, [("0950", 5, .79, 1, 0), ("2610", 4, .83, .86, .02), ("0950", 4, .64, .63, .102)]),
    ("rush", 1.78, 95, .34, [("111", 200, .75, 1, 0), ("064", 291, .48, .87, 0)]),
]
CUES = [(11,"plant"), (15,"swing"), (LIFT,"lift"), (25,"draft"), (46,"turn"), (59,"swing"),
        (PORT,"thunder"), (70,"sweep"), (84,"turn"), (92,"whip"), (STARBOARD,"volley"), (101,"sweep"),
        (114,"plant"), (TAKEOFF,"jump"), (126,"sweep"), (132,"gale"), (143,"turn"), (156,"swing"),
        (164,"whip"), (HIT,"hit"), (HIT+4,"strain"), (RELEASE,"break"), (RELEASE+4,"rush"),
        (215,"sweep"), (235,"whip")]

# Resonance in Hz and decay in seconds for the ball, ground and air bursts.
IMPACTS = {"plant":(121,.046), "lift":(108,.091), "thunder":(82,.133), "volley":(73,.161),
           "jump":(94,.076), "hit":(75,.154), "break":(60,.229)}


def sound_bank():
    directory = DATA/"sound"
    entries = audio._bank_entries(directory)
    sounds = []
    with (directory/"sound.pkb").open("rb") as archive:
        for name,seconds,velocity,fade,layers in SOUNDS:
            rate = 22050 if name in IMPACTS else 16364
            length = round(seconds*rate)
            mix = audio.mix(length,*[(audio.ie3_wave(archive,entries,bank,sample,rate,speed),gain,round(delay*rate))
                                      for bank,sample,speed,gain,delay in layers])
            if name in IMPACTS:
                pitch,decay = IMPACTS[name]
                for i,level in enumerate(mix):
                    t = i/rate
                    phase = 2*pi*(pitch*t+3.1*(1-exp(-t/.019)))
                    body = sin(phase)+.54*sin(2.04*phase)+.32*sin(3.08*phase)
                    snap = sin(5.6*phase)*exp(-t/.021)
                    mix[i] = tanh(level/22800+1.55*body*exp(-t/decay)+.64*snap)
                mix = audio.reverb(mix,rate,seconds*1.2,.28,tail=0)
            elif name in ("strain","gale"):
                for i in range(length):
                    u = i/length
                    mix[i] = u*mix[i]+12500*u*u*sin(2*pi*seconds*(79*u+98*u**3))
            pcm = audio.normalise(audio.fade_tail(mix,rate,fade),peak=24300 if name in IMPACTS else 20300)
            sounds.append((name,kit.dse_encode_adpcm(pcm),rate,velocity))
    audio.install_bank(directory,BANK,sounds,tune_to_rate=True)


def script():
    lines = ["function 1, 4097 {"]

    def add(*commands):
        lines.extend("    "+c for c in commands)

    add("set &L1, op_4009()", "set &L5, op_400b()", f"set &L2, op_408b(L1, {SLOT}, 0)",
        f"set &L3, op_408b(L1, {SLOT}, 1)", "fade_out 1", f"op_304a {ACT}", "op_3047",
        f'load_se_bank 2, "{BANK}"', "if eq(op_4003(L1), 2) {", "    op_3074 5", "}")
    for role in (1,2,3):
        extra = "" if role == 1 else f", 0, {ACT+role-1}"
        add(f"create_player L{role}, 0, {min(role,2)}", f"load_player_motion L{role}, 0{extra}",
            f"set_player_pos L{role}, 0, 0.0, 0.0, 0.0")
    add("wait_chars_loaded &", "load_ball 0, 1", "load_ball_motion 0", "set_ball_pos 0, 0.0, 0.0, 0.0",
        "load_effect 0, 0, 4", "set_effect_mode 0, 0", "set_effect_pos 0, 128.0, 96.0, -150.0",
        "set_effect_scale 0, 8.0")
    for slot in EFFECTS:
        add(f"load_effect {slot}, {slot}", f"set_effect_pos {slot}, 0.0, -500.0, 0.0")
    add("setup_begin &", f'load_sprite 0, "mbv_c{SLOT}"', "set_sprite_pos 0, 360, 162", "show_sprite 0, 1",
        "op_3087 0, 50, 0", "op_3078 L1", "op_3079", "nameplate_create 0, L1, L5", "nameplate_show 1",
        "setup_end &", 'set &L4, sub(op_4005("08_cm"), 9)', "fade_in 1 &")
    sounds = {s[0]:i for i,s in enumerate(SOUNDS, 1)}
    for i, (n, first, last) in enumerate(POSE_CUTS):
        add("timeline 0 {", "    at_frame 0 {")
        for role in (1,2,3):
            visible = role in VISIBLE[i]
            add(f"        op_3083 L{role}, 0, {int(visible)} &",
                f"        set_player_pos L{role}, 0, 0.0, {0.0 if visible else -500.0}, 0.0 &")
            if visible != (i == 0 or role in VISIBLE[i-1]):
                add(f"        set_player_visible L{role}, 0, {int(visible)} &")
            if visible:
                add(f'        play_player_clip L{role}, 0, "{n}_at" &')
        add(f'        play_ball_clip 0, "{n}_bl" &', f"        op_3081 0, {int(i != 4)} &")
        for slot, active in EFFECTS.items():
            add(f"        set_effect_pos {slot}, 0.0, {0.0 if i in active else -500.0}, 0.0 &")
            if (i in active) != (i == 0 or i-1 in active):
                add(f"        set_effect_mode {slot}, {int(i in active)} &")
            if i in active:
                add(f'        play_effect_clip {slot}, "{n}_ef", 2 &')
        add(f'        op_3048 "{n}_cm" &', "    }")
        events = [(max(1, round((TICKS[f]-TICKS[first])/SPEED[i])+1), f"play_se 2, {sounds[name]} &")
                  for f, name in CUES if first <= f <= last]
        if i == 1:
            events.append((1, "move_sprite 0, 128, 162, 13 &"))
        if i == 3:
            events.append((max(1, round((TICKS[STARBOARD]-TICKS[first])/SPEED[i])), 'set_effect_mode 0, 4 &'))
            events.append((max(1, round((TICKS[STARBOARD]-TICKS[first])/SPEED[i])), 'play_effect_clip 0, "00", 1 &'))
        if i in (4, 5):
            events.append((0, "set_effect_mode 0, 0 &"))
        if i == 6:
            hit_tick = max(1, round((TICKS[HIT]-TICKS[first])/SPEED[i]))
            events.append((0, "set_effect_mode 0, 0 &"))
            events.append((hit_tick, "set_effect_mode 0, 4 &"))
            events.append((hit_tick, 'play_effect_clip 0, "00", 1 &'))
            events.append((hit_tick, "op_3077 3 &"))
        if i in (7, 8):
            events.append((0, "set_effect_mode 0, 4 &"))
            events.append((0, 'play_effect_clip 0, "00", 1 &'))
        if i == 8:
            events.append((1, "move_sprite 0, -104, 162, 16 &"))
        for tick, command in sorted(events):
            add(f"    at_frame {tick} {{", "        "+command, "    }")
        if i == 8:
            add("    at_frame L4 {", "        fade_out 1", "    }")
        add("}")
    add(*(f"free_player L{role}, 0" for role in (1,2,3)), "free_ball 0", *(f"free_effect {i}" for i in range(4)),
        "free_sprite 0", "nameplate_destroy", "op_304c")
    return "\n".join(lines)+"\n}\n"


def lettering():
    banners = DATA/"pic3d/script/mbv_c"
    plates = DATA/"pic2d/cmd/mbd_c"
    banner = banners/f"mbv_c{SLOT}.png"
    plate = plates/f"mbd_c{SLOT:08d}.png"
    pieces = [(404,116,156), (256,6,28), (430,6,43), (207,84,156)]
    letters = [kit.cut_glyph(banners/f"mbv_c{i}.png", kit.BANNER_INK, left, right)
               for i, left, right in pieces]
    kana = [(293,38,45), (322,65,71), (256,8,19), (275,40,47), (275,48,53),
            (288,48,56), (170,18,24), (167,64,70), (167,71,77)]
    menu = [kit.cut_glyph(plates/f"mbd_c{i:08d}.png", kit.PLATE_INK, left, right)
            for i, left, right in kana]
    if kit.lay_out(letters, [2]*3, 0)[1] > 188:
        raise ValueError("Name too wide")
    kit.banner_png(banner, banners/"mbv_c207.png", letters, [2]*3, cell=192)
    banner.with_suffix(".json").write_text((banners/"mbv_c207.json").read_text().replace('"w": 160', '"w": 192'))
    kit.add_pack_entries(banners/"pack.json", [{"name": f"mbv_c{SLOT}.pac_", "file": banner.name}])
    gaps = [1]*(len(menu)-1)
    assert kit.lay_out(menu, gaps, 9)[1] <= 78
    kit.plate_png(plate, plates/"mbd_c00000207.png", menu, gaps)
    path = plates/"meson.build"
    text = path.read_text()
    if plate.name not in text:
        prev = f"    'mbd_c{SLOT-1:08d}.png',\n"
        assert prev in text
        path.write_text(text.replace(prev, prev + f"    '{plate.name}',\n"))


def install_command(game):
    commands = game.load_commands()
    if commands[SLOT]["actCode"] != ACT and any(commands[SLOT][k] for k in ("category", "name", "actCode")):
        raise ValueError(f"Command {SLOT} occupied")
    base = commands[RAIOU_INFERNO]
    assert (base["tpCost"], base["power"]) == (67,120)
    conditions = game.doc('cmd_cond.json')['entries']
    rule = dict(condType=5, param1=33, param2=ELEMENT, param3=0, extra=[WOOD, 0, FIRE, 0, EARTH, 0, 0, 0])
    assert not conditions[TEMPEST_CONDITION]['condType'] or conditions[TEMPEST_CONDITION] == rule
    conditions[TEMPEST_CONDITION] = rule
    game.save_simple('cmd_cond.json', conditions)
    commands[SLOT] = dict(base, id=SLOT, name=NAME, actCode=ACT, growthType=2, element=1, conditionIdx=TEMPEST_CONDITION,
                          partner1Param=ELEMENT, partner1Value=WOOD, partner2Param=ELEMENT, partner2Value=EARTH,
                          description="[風/かぜ]　ＴＰ６７　３[人/にん]\n火・林・山が１人ずつ")
    game.save_commands(commands)


def main():
    import tempest_break_art
    game = GameData()
    install_command(game)
    lettering()
    motion()
    tempest_break_art.build(sys.modules[__name__])
    store = Store()
    (store.save if ACT in store.codes() else store.create)(ACT, script())
    sound_bank()


if __name__ == "__main__":
    main()
