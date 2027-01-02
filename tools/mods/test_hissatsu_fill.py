"""Check generated scanline fixes against the effect packs used by the game."""

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import hissatsu_kit as kit
import abbey_road
import chainmail
import chainmail_art
import constructionman
import dark_legacy
import death_bloom
import deck_lance
import field_shots
import fire_hashira
import full_metal_punch
import gehenna
import gehenna_art
import genjuu_storm
import genjuu_storm_art
import hissatsu_goals as goals
import hissatsu_keeper_impacts as keeper
import kaen_ippitsu
import miniature_heaven
import multiply_drive
import pacific_state
import raiga
import raion
import royal_crest
import tempest_break
import tempest_break_art
import twin_raion
import ultima_hand
import zeal_beyond
from effects import nsbma
from hissatsu_fill import FADES, OMIT, PROFILES, matching_names
from nitro import model

EFFECTS = kit.DATA / 'effect3d/eff'


def test_materials():
    for code, rules in PROFILES.items():
        path = EFFECTS / f'eff{code}.pac/01.nsbmd'
        mesh, = model.decode(path.read_bytes())['models']
        faces = {mat['name']: mat['record'][12] >> 6 for mat in mesh['materials']}
        seen = set()
        for patterns, _, *face in rules:
            for name in matching_names(code, faces, patterns):
                assert name not in seen, (code, name)
                seen.add(name)
                if face:
                    assert faces[name] == face[0], (code, name)
    for code, rules in FADES.items():
        path = EFFECTS / f'eff{code}.pac/04.nsbma'
        anim, = nsbma.decode(path.read_bytes())['anims']
        peaks = {mat['name']: max(mat['alpha']['data']) for mat in anim['materials']}
        for patterns, floor in rules:
            for name in matching_names(code, peaks, patterns):
                assert (peaks[name] == 0) == (floor == OMIT), (code, name)


def generate_effects():
    for move in (abbey_road, dark_legacy, death_bloom, miniature_heaven, raiga, raion, royal_crest, twin_raion):
        move.build_effect_pacs()
    for move in (fire_hashira, kaen_ippitsu):
        move.build_effect_pacs(*move.build_motion_pacs())
    for shot in (field_shots.ZealShadow, field_shots.BrainForce, field_shots.Trident):
        shot().art()

    ultima_hand.build_motion_pacs()
    ultima_hand.build_effect_pacs()
    punch = full_metal_punch.FullMetalPunch()
    punch.keeper = full_metal_punch.dive(0)
    ultima_hand._compute_ref_hand_tracks(punch.keeper)
    joints = full_metal_punch.machine()
    punch.motion(joints)
    punch.fittings(joints)

    ball = constructionman.motion()
    bones = constructionman.giant()
    for blocked in (False, True):
        constructionman.impacts(ball, bones, blocked)

    genjuu_storm_art.guardian(genjuu_storm)
    genjuu_storm_art.sea(genjuu_storm)
    genjuu_storm_art.pressure(genjuu_storm)
    chainmail_art.restraints(chainmail.Chainmail())
    deck_lance.forge(deck_lance.DeckLance())
    multiply_drive.art.build(multiply_drive, multiply_drive.motion())
    pacific_state.art.build(pacific_state)
    zeal_beyond.art.build(zeal_beyond)
    tempest_break_art.build(tempest_break)
    gehenna_art.build(gehenna.motion())
    for goal in (goals.ZEAL, goals.TEMPEST, goals.INFERNO, goals.BLOOM):
        finish = goals.Finish(goal, goals.ball_path(goal))
        if goal == goals.BLOOM:
            goals.nightshade_shot(finish)
        elif goal == goals.INFERNO:
            goals.wildfire(finish)
        else:
            goals.finish_flight(finish)
        finish.write()
        keeper.KeeperImpact(goal).effects()


def test_regeneration():
    meshes = set(PROFILES) | {10957002, 10957003, 10957004, 10974001}
    expected = {(code, '01.nsbmd') for code in meshes} | {(code, '04.nsbma') for code in FADES}
    write = kit.write_pac
    checked = set()

    def compare(directory, slots):
        if directory.parent != EFFECTS:
            return
        output = Path(folder) / directory.name
        write(output, slots)
        code = int(directory.stem[3:])
        for name in ('01.nsbmd', '04.nsbma'):
            if (code, name) in expected:
                assert (output / name).read_bytes() == (directory / name).read_bytes(), (directory, name)
                checked.add((code, name))

    with TemporaryDirectory() as folder, patch.object(kit, 'write_pac', compare), patch.object(kit, 'add_pack_entries'):
        generate_effects()
    assert checked == expected, expected - checked
    print(f'Checked {len(checked)} regenerated effect files')


if __name__ == '__main__':
    test_materials()
    test_regeneration()
