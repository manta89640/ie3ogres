"""Exercise linked ARM scene dispatch, draw visibility, joint selection and materials."""
import struct

from elftools.elf.elffile import ELFFile
from unicorn import UC_HOOK_CODE
from unicorn.arm_const import UC_ARM_REG_LR, UC_ARM_REG_PC, UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3

import raiou_inferno
import tempest_break
from test_training import BUILD, ROOT, Training

DISPATCH = '_ZN18CSceneScriptThread10event_3xxxEP12SScriptEventPl'
SETUP = '_ZN18CSceneScriptThread18scriptSetSetupModeEP12SScriptEventPli'
ICON = '_ZN18CSceneScriptThread18scriptLoadItemIconEP12SScriptEventPl'
EXTENDED = '_ZN18CSceneScriptThread20scriptExtendedActionEP12SScriptEventPl'
VISIBLE = '_ZN18CSceneScriptThread22scriptSetPlayerVisibleEP12SScriptEventPl'
ARGUMENTS = '_ZN18CSceneScriptThread22evaluateArgumentsClearEP12SScriptEventP15UScriptVariable'
DRAW = '_ZN14CompositeModel4drawEv'
PART = '_ZN6CModel8drawPartEb'
GEOMETRY = '_ZN6CModel12drawGeometryEv'
RESOURCE = '_ZN6CModel9getResMdlEv'
ACTOR, STATE, OBJECT, MATRICES = 0x02250000, 0x02251000, 0x02252000, 0x02253000


def intercept(game, callbacks):
    def hook(cpu, address, size, context):
        args = [cpu.reg_read(r) for r in (UC_ARM_REG_R0, UC_ARM_REG_R1, UC_ARM_REG_R2, UC_ARM_REG_R3)]
        result = callbacks[address](*args)
        cpu.reg_write(UC_ARM_REG_R0, result or 0)
        cpu.reg_write(UC_ARM_REG_PC, cpu.reg_read(UC_ARM_REG_LR))

    for address in callbacks:
        game.cpu.hook_add(UC_HOOK_CODE, hook, begin=address, end=address)


def check_actions(game):
    thread, event, inst, result = 0x02260000, 0x02261000, 0x02262000, 0x02263000
    game.write(event, 'I', inst)
    table = game.symbols['gSceneActions']
    original = game.cpu.mem_read(table, 273 * 8)
    actions = list(struct.iter_unpack('<II', original))
    assert sum(bool(target) for target, adjustment in actions) == 176
    assert all(adjustment == 0 for target, adjustment in actions)
    special = {0x30f0: SETUP, 0x30f1: SETUP, 0x3112: VISIBLE, 0x3fff: ICON}
    targets = {i: target or game.symbols[EXTENDED] for i, (target, _) in enumerate(actions, 0x3001)}
    targets.update({i: game.symbols[name] for i, name in special.items()})
    targets.update({i: game.symbols[EXTENDED] for i in (0x3000, 0x3113, 0x3ffe)})
    calls = []

    def handler(self, current, value, enabled):
        assert (self, current) == (thread, event)
        assert game.cpu.mem_read(value, 4) == struct.pack('<I', 1)
        calls.append((game.cpu.reg_read(UC_ARM_REG_PC), enabled))
        game.write(value, 'I', 83)
        return 0

    intercept(game, {address: handler for address in set(targets.values())})
    for opcode, expected in targets.items():
        game.write(inst + 4, 'H', opcode)
        game.write(result, 'I', 0)
        assert game.call(DISPATCH, thread, event, result) == 0
        assert game.cpu.mem_read(result, 4) == struct.pack('<I', 83)
        assert len(calls) == 1 and calls[0][0] == expected, hex(opcode)
        if expected == game.symbols[SETUP]:
            assert calls[0][1] == (opcode == 0x30f0)
        calls.clear()
    assert game.call(DISPATCH, thread, event, 0) == 0
    assert original == game.cpu.mem_read(table, len(original))


def check_visibility(game):
    thread, event, direction, manager, slot = 0x02260000, 0x02261000, 0x02262000, 0x02264000, 0x02265000
    game.write(thread, 'I', direction)
    game.write(direction + 0x1570, 'IIHH', 37, 1, 0, 1)
    game.write(game.symbols['g3DGameChar'], 'I', manager)
    game.write(manager + 4, 'III', 1, ACTOR, slot)
    game.write(slot + 8, 'III', 0x101, 3 << 8, ACTOR)
    game.write(ACTOR + 0x99c, 'I', 0x105)

    def arguments(self, current, args, unused):
        game.write(args, 'III', 37, sub, visible)

    intercept(game, {game.symbols[ARGUMENTS]: arguments})
    for sub, visible, flags in [(0, 0, 5), (1, 1, 5), (0, 1, 0x105)]:
        assert game.call(VISIBLE, thread, event, event + 64)
        assert game.cpu.mem_read(ACTOR + 0x99c, 4) == struct.pack('<I', flags)
        assert game.cpu.mem_read(slot + 8, 4) == struct.pack('<I', 0x101)


def check_draw(game):
    body, shoes, hair, face = [ACTOR + 0x1bc * i for i in range(4)]
    for part in (body, shoes, hair, face):
        game.write(part + 8, 'I', OBJECT)
    game.write(body + 0x40, 'H', 2)
    game.write(body + 0x49, 'b', 3)
    game.write(face + 0xd, 'b', 12)
    game.write(face + 0x10, 'I', body)
    game.write(body + 0x14, 'I', MATRICES)
    game.write(OBJECT + 0x2c, 'I', body)
    game.write(STATE + 4, 'II', OBJECT, 0x10)
    rotations, parts, reads, roots = [], [], [], []
    symbols = game.symbols

    def draw_part(part, push, unused, extra):
        assert push == 1
        parts.append(part)
        if part == body and flags & 2:
            mask = struct.unpack('<II', game.cpu.mem_read(symbols['sPlayerJoints'], 8))
            assert mask == (body, (1 << 3) | (1 << 12))
        return 1

    intercept(game, {
        symbols['buildRotationMatrixXYZ']: lambda matrix, x, y, z: rotations.append((x, y, z)),
        symbols['NNS_G3dGeBufferOP_N']: lambda *args: None,
        symbols['NNS_G3dGlbFlushVP']: lambda *args: roots.append(len(parts)),
        symbols[PART]: draw_part,
        symbols['NNS_G3dGetCurrentMtx']: lambda matrix, *args: reads.append(matrix),
    })
    game.write(ACTOR + 0x978, 'III', 1, 2, 3)
    game.write(ACTOR + 0x99c, 'I', 0)
    assert game.call(DRAW, ACTOR) == 0 and not parts and not rotations
    game.write(ACTOR + 0x99c, 'I', 0x100)
    selection = symbols['sPlayerJoints']
    for flags, matrices, expected in [(2, MATRICES, [0, 1, 2]), (2, 0, [0, 1, 2, 3]), (0, MATRICES, [0, 1, 2, 3])]:
        game.write(body + 0x40, 'H', flags)
        game.write(body + 0x14, 'I', matrices)
        parts.clear()
        rotations.clear()
        roots.clear()
        assert game.call(DRAW, ACTOR) == 1 and parts == [body, shoes, hair, face]
        assert rotations == [(1, 2, 3)] and roots == expected
        assert game.cpu.mem_read(selection, 8) == bytes(8)
    game.write(shoes + 8, 'I', 0)
    parts.clear()
    roots.clear()
    assert game.call(DRAW, ACTOR) == 1 and parts == [body, hair, face] and roots == [0, 1, 2]
    for owner, flags, expected in [(body, 2, [3, 12, 32]), (hair, 2, [0, 3, 12, 32]), (body, 4, [0])]:
        game.write(selection, 'II', owner, (1 << 3) | (1 << 12))
        game.write(body + 0x40, 'H', flags)
        reads.clear()
        for node in (0, 3, 12, 32):
            game.write(STATE + 0xae, 'B', node)
            game.call('captureModelJoint', STATE)
        assert reads == [MATRICES + 48 * node for node in expected], reads


def check_materials(game):
    model, materials = 0x02270000, 0x02270100
    game.write(ACTOR + 8, 'I', OBJECT)
    game.write(ACTOR + 0x43, 'B', 1)
    game.write(model + 8, 'I', materials - model)
    game.write(model + 0x18, 'B', 2)
    game.write(materials + 5, 'B', 2)
    game.write(materials + 10, 'H', 16)
    game.write(materials + 20, 'HHII', 4, 0, 64, 128)
    intercept(game, {game.symbols[RESOURCE]: lambda *args: model,
                     game.symbols['drawWithinGeometryBudget']: lambda *args: None})
    for offset in (64, 128):
        game.write(materials + offset + 4, 'III', 0xabcdffff, 42, 0xffffffff)
    for color, alpha in ((0, 0), (0x1234, 15), (0x7fff, 31)):
        game.write(ACTOR + 14, 'H', color)
        game.write(ACTOR + 0x4b, 'B', alpha)
        game.call(GEOMETRY, ACTOR)
        for offset in (64, 128):
            expected = (0xabcd8000 | color, 42, 0xffe0ffff | (alpha << 16))
            assert struct.unpack('<III', game.cpu.mem_read(materials + offset + 4, 12)) == expected


def check_render_errors(game):
    display = 0x04000060
    stats = game.symbols['gRenderStats']
    game.cpu.mem_map(0x04000000, 0x1000)
    intercept(game, {game.symbols[name]: lambda *args: None for name in (
        'G3X_ClearFifo', 'G3X_Reset', 'G3X_ResetMtxStack', 'MI_WaitDma', 'NNS_G3dGeFlushBuffer'
    )})
    for method in ('_ZN9C3DDevice5resetEv', '_ZN9C3DDevice11finishFrameEv'):
        for flags in (0, 0x1000, 0x2000, 0x3000):
            game.write(stats + 4, 'II', 5, 7)
            game.write(display, 'H', flags | 0x19)
            game.call(method, OBJECT)
            counts = struct.unpack('<II', game.cpu.mem_read(stats + 4, 8))
            assert counts == (5 + bool(flags & 0x1000), 7 + bool(flags & 0x2000)), (method, flags, counts)


if __name__ == '__main__':
    for act, generated in [(109690, tempest_break.script()), (109780, raiou_inferno.act_script())]:
        assert (ROOT / f'files/data_iz/script/act/act00{act}.act').read_text() == generated
    with (BUILD / 'main.nef').open('rb') as file:
        symbols = {s.name: s['st_value'] for s in ELFFile(file).get_section_by_name('.symtab').iter_symbols()
                   if s['st_value']}
    for check in (check_actions, check_visibility, check_draw, check_materials, check_render_errors):
        game = Training()
        game.symbols.update(symbols)
        check(game)
        print(check.__name__, 'passed')
