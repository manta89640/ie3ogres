"""Red Arrows formation, Kaen Ippitsu brush flames and audio for 皇帝ペンギンＲ."""

import math
from pathlib import Path

import kaen_ippitsu_art as ki_art
from hissatsu_kit import DATA, clamp01
from nitro import effectmodel as em
from nitro import model

# ---------------------------------------------------------------- Red Arrows Palettes

# Glossy RAF Red Arrows aerobatic red smoke (bright signal-red core -> soft warm rose-red wisps)
PAL_RA_SMOKE_RED = [
    (124, 12, 22),   # 0: deep crimson outer edge
    (176, 18, 30),   # 1: rich signal crimson
    (216, 26, 38),   # 2: vivid RAF Signal Red
    (240, 42, 52),   # 3: bright luminous aerobatic red
    (252, 74, 80),   # 4: billowy warm red smoke body
    (255, 118, 120), # 5: sunlit coral-red cloud puff
    (255, 168, 168), # 6: bright soft rose-red core
    (255, 218, 218), # 7: sunlit white-pink smoke crest
]

# Crisp RAF Red Arrows white aerobatic smoke accent
PAL_RA_SMOKE_WHITE = [
    (148, 164, 188),
    (172, 188, 212),
    (194, 208, 228),
    (212, 224, 240),
    (228, 236, 248),
    (240, 246, 254),
    (248, 252, 255),
    (255, 255, 255),
]

# Crisp RAF Red Arrows royal-blue aerobatic smoke accent
PAL_RA_SMOKE_BLUE = [
    (12, 36, 116),
    (18, 56, 156),
    (28, 80, 196),
    (46, 110, 228),
    (78, 142, 244),
    (124, 178, 252),
    (176, 212, 255),
    (224, 238, 255),
]

# Ground burst ember/turf smoke (warm fire-red & gold puff)
PAL_GROUND_PUFF = [
    (132, 16, 20),
    (188, 28, 24),
    (232, 56, 28),
    (252, 100, 38),
    (255, 148, 64),
    (255, 192, 110),
    (255, 226, 168),
    (255, 248, 224),
]


def _rgb_to_bgr555(r, g, b):
    return ((r >> 3) & 31) | (((g >> 3) & 31) << 5) | (((b >> 3) & 31) << 10)


# ---------------------------------------------------------------- Red Arrows Penguin NSBMD Recolor

PENGUIN_RA_PALETTE = [
    (104,  12,  24),  # 0: deep ruby-cherry shadow & clean calm eye outline (NOT black/angry!)
    (164,  16,  30),  # 1: rich RAF Red Arrows red shade
    (204,  22,  36),  # 2: bright RAF Signal Red midtone
    (232,  30,  44),  # 3: vivid gloss Signal Red body
    (248,  52,  62),  # 4: bright scarlet-cherry highlight
    (232,  92,   8),  # 5: beak orange shade
    (255, 108, 112),  # 6: glossy RAF Signal Red specular highlight!
    (248, 140,  24),  # 7: beak bright orange
    (184, 196, 216),  # 8: belly crisp cool-white shadow
    ( 16,  64, 192),  # 9: RAF Royal Blue collar & wingtip stripe!
    (204, 214, 232),  # A: belly soft white
    ( 52, 116, 236),  # B: bright RAF Blue highlight stripe
    (224, 232, 244),  # C: belly bright white
    (176, 212, 252),  # D: pale sky-white collar transition
    (240, 244, 252),  # E: pure white belly
    (255, 255, 255),  # F: brilliant pure white (belly center, calm eye glint, wingtip stripe!)
]


def _set_4bpp_px(buf, x, y, val):
    idx = y * 16 + (x >> 1)
    if x & 1:
        buf[idx] = (buf[idx] & 0x0F) | ((val & 0xF) << 4)
    else:
        buf[idx] = (buf[idx] & 0xF0) | (val & 0xF)


def build_red_arrows_penguin_nsbmd(preview_png=None):
    """Clone Koutei Penguin No. 2 (`eff10039010`), recolor plumage to glossy RAF Signal Red,
    keep calm non-angry face, and paint crisp RAF white & royal-blue aerodynamic wingtip stripes."""
    src = DATA / "effect3d" / "eff" / "eff10039010.pac" / "01.nsbmd"
    dec = model.decode(src.read_bytes())
    tex = dec["tex0"]

    # 1. Replace 16-color palette with bright RAF Red Arrows palette
    pal_bytes = bytearray()
    for r, g, b in PENGUIN_RA_PALETTE:
        c = _rgb_to_bgr555(r, g, b)
        pal_bytes.extend((c & 0xFF, (c >> 8) & 0xFF))
    tex["palData"] = bytes(pal_bytes)

    td = bytearray(tex["texData"])
    # Left flipper chevron: crisp white stripe + royal-blue twin stripe
    for x, y, val in [
        (0, 15, 0xF), (1, 15, 0xF), (2, 15, 0xF), (3, 16, 0xE),
        (0, 16, 0xB), (1, 16, 0x9), (2, 16, 0x9), (3, 17, 0x9),
        (0, 17, 0x9), (1, 17, 0x9),
        # Right flipper matching wingtip stripe
        (28, 12, 0xF), (29, 12, 0xF), (30, 12, 0xF), (31, 12, 0xE),
        (28, 13, 0x9), (29, 13, 0x9), (30, 13, 0xB), (31, 13, 0x9),
    ]:
        _set_4bpp_px(td, x, y, val)
    tex["texData"] = bytes(td)

    if preview_png is not None:
        from PIL import Image
        im = Image.new("RGB", (32, 32))
        for y in range(32):
            for x in range(32):
                b = td[y * 16 + (x >> 1)]
                v = (b >> 4) & 0xF if (x & 1) else (b & 0xF)
                im.putpixel((x, y), PENGUIN_RA_PALETTE[v])
        Path(preview_png).parent.mkdir(parents=True, exist_ok=True)
        im.resize((256, 256), Image.NEAREST).save(preview_png)

    return model.build(dec)


# ---------------------------------------------------------------- Red Arrows Smoke & Burst Textures

def make_smoke_textures():
    """Bake seamless billowy Red Arrows aerobatic smoke ribbons & burst textures (DS A5I3)."""

    # 1. Seamless billowing aerobatic smoke trail ribbon (32x64, seamless V for UV scroll)
    def smoke_ribbon_shader(u, v):
        along = ((v + 1.0) * 0.5) % 1.0
        # Gently billowing turbulent smoke plume centerline + puffy width modulation
        sway = 0.08 * math.sin(along * math.pi * 2.0 + 0.4) + 0.04 * math.cos(along * math.pi * 4.0)
        puff = 0.14 * math.sin(along * math.pi * 6.0) + 0.10 * (
            ki_art.fbm(u * 1.6, v * 1.4, seed=211, freq_x=4, freq_y=4, octaves=3) * 2.0 - 1.0
        )
        hw = 0.72 + puff
        du = abs(u - sway)
        nd = du / max(hw, 0.12)
        if nd >= 1.04:
            return 0.0, 0.0
        # Soft billowing cloud-edge alpha with thick opaque aerobatic smoke core
        n_edge = ki_art.fbm(u * 2.2, v * 2.0, seed=233, freq_x=4, freq_y=4, octaves=3)
        alpha = (1.0 - ki_art._smoothstep(0.42, 1.04, nd + 0.12 * (n_edge - 0.5))) * 0.94
        core = clamp01(1.0 - nd)
        # Warm bright sunlit crest in center, rich saturated signal-red toward edges
        heat = clamp01(0.10 + 0.76 * (core ** 0.85) + 0.16 * n_edge * core)
        return heat, clamp01(alpha)

    # 2. Billowing smoke puff / ground burst ring (32x32)
    def smoke_puff_shader(u, v):
        r = math.hypot(u, v)
        if r > 0.98:
            return 0.0, 0.0
        ang = math.atan2(v, u)
        lobe = 0.76 + 0.12 * math.sin(ang * 5.0 + 0.3) + 0.08 * math.cos(ang * 3.0 - 0.8)
        n = ki_art.fbm(u * 2.0, v * 2.0, seed=313, freq_x=4, freq_y=4, octaves=2)
        nd = r / max(0.2, lobe + 0.12 * (n - 0.5))
        if nd > 1.02:
            return 0.0, 0.0
        a = (1.0 - ki_art._smoothstep(0.46, 1.02, nd)) * 0.92
        h = clamp01(0.14 + 0.84 * ((1.0 - clamp01(nd)) ** 0.75) + 0.10 * (n - 0.5))
        return h, clamp01(a)

    s_idx, s_alp = ki_art._paint_a5i3((32, 32), smoke_ribbon_shader, samples=3, max_alpha=28)
    p_idx, p_alp = ki_art._paint_a5i3((32, 32), smoke_puff_shader, samples=3, max_alpha=28)

    return {
        "smoke_red":   em.texture("kpr_smk_r", 32, 32, s_idx, s_alp, PAL_RA_SMOKE_RED),
        "puff_red":    em.texture("kpr_puf_r", 32, 32, p_idx, p_alp, PAL_RA_SMOKE_RED),
        "puff_ground": em.texture("kpr_puf_g", 32, 32, p_idx, p_alp, PAL_GROUND_PUFF),
    }


# ---------------------------------------------------------------- Smoke Ribbon & Fiery Ball Mantle Geometry

def unit_smoke_segment(width_start=3.6, width_end=5.4, segs=3):
    """Camera-facing smoke ribbon segment along local +Y (0.0 -> 1.0), sized dynamically via
    `kit.ribbon(p_head, p_tail, eye)` so multi-segment penguin contrails curve smoothly in 3D!"""
    polys = []
    for i in range(segs):
        t0, t1 = i / segs, (i + 1) / segs
        hw0 = 0.5 * (width_start + (width_end - width_start) * t0)
        hw1 = 0.5 * (width_start + (width_end - width_start) * t1)
        rgb = (1.0, 1.0, 1.0)
        polys.append([
            ((-hw0, t0, 0.0), (0.0, 1.0 - t0 * 1.4), rgb),
            (( hw0, t0, 0.0), (1.0, 1.0 - t0 * 1.4), rgb),
            (( hw1, t1, 0.0), (1.0, 1.0 - t1 * 1.4), rgb),
            ((-hw1, t1, 0.0), (0.0, 1.0 - t1 * 1.4), rgb),
        ])
    return polys


def fiery_ball_mantle(radius=3.2, length=12.5, width=3.2, turns=1.65, start_ang=0.0, segs=16):
    """Tightly swirling 3D ink-flame particle sheath wrapping around and trailing slightly off the
    flying ball (aligned along local -Z tail with nose at +Z = +2.6)."""
    polys = []
    prev = None
    for j in range(segs + 1):
        t = j / segs
        z = 2.6 - t * length
        ang = start_ang + t * turns * 2.0 * math.pi
        rad = radius * (0.42 + 0.92 * math.sin(math.pi * clamp01(t * 0.92 + 0.08)))
        cx, cy = rad * math.cos(ang), rad * math.sin(ang)
        nx, ny = math.cos(ang), math.sin(ang)
        hw = width * 0.5 * (0.55 + 0.55 * math.sin(math.pi * t))
        p0 = (cx - nx * hw * 0.35, cy - ny * hw * 0.35, z + hw * 0.65)
        p1 = (cx + nx * hw * 0.55, cy + ny * hw * 0.55, z - hw * 0.65)
        v_uv = 1.0 - t * 2.0
        if prev is not None:
            rgb = (1.0, 1.0, 1.0)
            polys.append([
                (prev[0], (0.0, prev[2]), rgb),
                (prev[1], (1.0, prev[2]), rgb),
                (p1,      (1.0, v_uv),    rgb),
                (p0,      (0.0, v_uv),    rgb),
            ])
        prev = (p0, p1, v_uv)
    return polys


def _part(name, polygons, texture, poly_id=1, repeat=(False, False)):
    return {
        "name": name,
        "polygons": polygons,
        "texture": texture,
        "alpha": 31,
        "cull": "none",
        "polyId": poly_id,
        "repeat": repeat,
    }


def _make_compact_ki_textures():
    ki_full = ki_art.make_textures()

    def down2x(tex, new_w, new_h):
        old_w, old_h = tex["width"], tex["height"]
        raw = tex["texels"]
        sx, sy = old_w // new_w, old_h // new_h
        out = bytearray(new_w * new_h)
        for y in range(new_h):
            for x in range(new_w):
                out[y * new_w + x] = raw[(y * sy) * old_w + (x * sx)]
        return {
            "name": tex["name"],
            "width": new_w,
            "height": new_h,
            "format": tex["format"],
            "texels": bytes(out),
            "palette": tex["palette"],
        }

    return {
        "spin_flame": ki_full["spin_flame"],
        "ember": ki_full["ember"],
        "rib_orange":   down2x(ki_full["rib_orange"],   16, 32),  # 0.5KB
        "rib_scarlet":  down2x(ki_full["rib_scarlet"],  16, 32),  # 0.5KB
        "ippitsu_red":  ki_full["ippitsu_stroke"],  # 2.0KB (full 32x64 signature stroke!)
        "ippitsu_tail": down2x(ki_full["ippitsu_tail"], 16, 32),  # 0.5KB
        "enso_scarlet": ki_full["enso_scarlet"],                  # 1.0KB (32x32)
        "impact_rays":  ki_full["impact_rays"],                   # 4.0KB (razor-sharp 64x64 starburst!)
        "impact_sc":    down2x(ki_full["impact_sc"],    16, 16),  # 0.25KB
        "ball_halo":    down2x(ki_full["ball_halo"],    16, 16),  # 0.25KB
    }


def build_effect_nsbmds(
    boot_arc_fn, boot_arc_eye, n_boot_slices,
    goal_arc_fn, goal_width_fn, goal_arc_eye_fn, n_goal_slices,
    n_smoke_segs=3,
):
    """Build the smoke and ground effects separately from the aerial fire."""
    smk = make_smoke_textures()
    ki = _make_compact_ki_textures()

    eff1_parts = []
    pid = 1
    # 5 penguins x n_smoke_segs articulated red smoke plumes (progressively widening like real jet smoke!)
    seg_widths = [(2.6, 4.4), (4.2, 6.4), (6.0, 8.2)]
    for pi in range(5):
        for si in range(n_smoke_segs):
            w0, w1 = seg_widths[min(si, len(seg_widths) - 1)]
            eff1_parts.append(
                _part(f"smk_p{pi}_{si}", unit_smoke_segment(w0, w1, segs=3), "kpr_smk_r", pid, repeat=(False, True))
            )
            pid += 1

    # Ground eruption puffs when the 5 penguins burst from the pitch + L1's upward kick burst
    for gi in range(3):
        eff1_parts.append(_part(f"gburst_{gi}", ki_art.billboard_quad(7.5 + gi * 1.8, 7.5 + gi * 1.8), "kpr_puf_g", pid))
        pid += 1
    eff1_parts.append(_part("kick1_burst", ki_art.billboard_quad(10.0, 10.0), "kpr_puf_r", pid))
    pid += 1

    eff1_tex = [smk["smoke_red"], smk["puff_red"], smk["puff_ground"]]
    nsbmd1 = em.build("kpr_eff01", eff1_parts, eff1_tex)

    eff2_parts = [
        _part("leg_coil0", ki_art.spin_ribbon(1.85, 3.25, 0.0, 8.8, 5.9, 1.32, 0.0, 24), "ki_flame", 1),
        _part("leg_coil1", ki_art.spin_ribbon(2.05, 3.5, 0.4, 7.2, 4.6, 1.08, math.pi, 20), "ki_flame", 2),
        _part("impact_rays",  ki_art.billboard_quad(16.0, 16.0), "ki_imp_r",  3),
        _part("impact_core",  ki_art.billboard_quad(10.0, 10.0), "ki_imp_s",  4),
        _part("impact_enso",  ki_art.billboard_quad(17.5, 17.5), "ki_ens_sc", 5),
        _part("impact_splat", ki_art.spinning_embers(43), "ki_ember", 6),
        _part("ball_wrap0",   fiery_ball_mantle(radius=3.5, length=14.5, width=3.8, turns=1.7, start_ang=0.0),
              "ki_rib_or", 7, repeat=(False, True)),
        _part("ball_wrap1",   fiery_ball_mantle(radius=4.1, length=16.0, width=4.0, turns=-1.5, start_ang=math.pi),
              "ki_rib_sc", 8, repeat=(False, True)),
        _part("ball_head",    ki_art.billboard_quad(7.6, 7.6), "ki_halo", 9),
        _part("ball_embers0", ki_art.spinning_embers(41), "ki_ember", 10),
        _part("ball_embers1", ki_art.spinning_embers(42), "ki_ember", 11),
        # Supersonic Mach shockwave rings & fiery aerodynamic nose-cone (reuses existing textures: 0 extra VRAM!)
        _part("shot_cone",    ki_art.shot_speed_cone(length=22.0, r_front=2.0, r_back=8.2, segs=10),
              "ki_rib_or", 12, repeat=(True, True)),
        _part("sonic_ring0",  ki_art.billboard_quad(15.5, 15.5), "ki_ens_sc", 13),
        _part("sonic_ring1",  ki_art.billboard_quad(18.5, 18.5), "ki_ens_sc", 14),
    ]

    # Real 3D boot-sweep whip arc behind L2's flaming boot
    boot_slices = []
    for i in range(n_boot_slices):
        u0 = max(0.0, i / n_boot_slices - (0.02 if i > 0 else 0.0))
        u1 = min(1.0, (i + 1) / n_boot_slices + (0.015 if i < n_boot_slices - 1 else 0.0))
        polys, origin, sx, sy, sz = ki_art.camera_facing_ribbon_slice(
            boot_arc_fn, u0, u1,
            lambda u: 8.0 * (0.35 + 0.65 * math.sin(math.pi * (u ** 0.85))),
            eye_ref=boot_arc_eye, segs=4, v_scale=1.0,
        )
        eff2_parts.append(
            _part(f"karc_seg{i}", polys, "ki_rib_or" if i % 2 == 0 else "ki_rib_sc", 15 + i, repeat=(False, True))
        )
        boot_slices.append({
            "name": f"karc_seg{i}",
            "u0": i / n_boot_slices,
            "u1": (i + 1) / n_boot_slices,
            "origin": origin,
            "basis": list(sx) + list(sy) + list(sz),
        })

    # EXACT Kaen Ippitsu unified red calligraphic ink-flame brushstroke trail (boot -> goal!)
    goal_slices = []
    for i in range(n_goal_slices):
        u0 = max(0.0, i / n_goal_slices - (0.010 if i > 0 else 0.0))
        u1 = min(1.0, (i + 1) / n_goal_slices + (0.010 if i < n_goal_slices - 1 else 0.0))
        u_mid = 0.5 * (u0 + u1)
        is_tail = (i == 0)
        eye_ref = goal_arc_eye_fn(u_mid) if callable(goal_arc_eye_fn) else goal_arc_eye_fn
        polys, origin, sx, sy, sz = ki_art.camera_facing_ribbon_slice(
            goal_arc_fn, u0, u1, goal_width_fn,
            eye_ref=eye_ref, segs=3, v_scale=1.0,
        )
        eff2_parts.append(
            _part(
                f"arc_seg{i}",
                polys,
                "ki_ip_tail" if is_tail else "ki_ip_red",
                20 + i,
                repeat=(False, not is_tail),
            )
        )
        goal_slices.append({
            "name": f"arc_seg{i}",
            "u0": i / n_goal_slices,
            "u1": (i + 1) / n_goal_slices,
            "origin": origin,
            "basis": list(sx) + list(sy) + list(sz),
        })

    eff2_tex = [
        ki["spin_flame"], ki["ember"], ki["rib_orange"], ki["rib_scarlet"],
        ki["ippitsu_red"], ki["ippitsu_tail"],
        ki["enso_scarlet"], ki["impact_rays"], ki["impact_sc"],
        ki["ball_halo"],
    ]
    nsbmd2 = em.build("kpr_eff02", eff2_parts, eff2_tex)
    return nsbmd1, nsbmd2, [p["name"] for p in eff1_parts], [p["name"] for p in eff2_parts], boot_slices, goal_slices


# ---------------------------------------------------------------- Blended Authentic IE3 Sound Bank (3D_9820)

REAL_IE3_CUES = [
    ("summon_rush",  "3D_116",  77, 100),
    ("whistle",      "3D_116",  78, 127),
    ("turf_burst",   "3D_116",  79, 117),
    ("kick1_launch", "3D_116",  80, 127),
    ("penguin_soar", "3D_116",  81,  85),
    ("sky_whoosh",   "3D_4020",  1, 100),
    ("leg_arc",      "3D_4220",  5,  83),
    ("kick_smash",   "3D_014",  56, 127),
    ("impact_boom",  "3D_4270", 10, 110),
    ("shot_roar",    "3D_4020",  6, 111),
    ("flame_sweep",  "3D_2330",  1, 100),
]


def install_sound_bank(sound_dir: Path, bank: str):
    ki_art.install_real_ie3_sound_bank(sound_dir, bank, cue_specs=REAL_IE3_CUES, template_bank="3D_4420")
