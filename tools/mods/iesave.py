#!/usr/bin/env python3
"""Inazuma Eleven 3 (JP) save codec (asm/recordmanager.s, bfmt/cnvdat.bin): build(fields) -> 64 KiB EEPROM image,
parse(image) -> fields keyed info./head./data./pass. paths with [i] indices (see dump_paths())."""
import os, struct, zlib, random

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEFAULT_CNVDAT = os.environ.get('IE3_CNVDAT', os.path.join(REPO, 'files/data_iz/bfmt/cnvdat.bin'))

M, A = 0x5D588B65, 0x269EC3
COPY_SIZE, ENC_SIZE = 0x8000, 0x7F80
MAGIC = b'INAZUMA_ELEVEN3\0'
HEAD_VERSION, HEAD_SIZE, PASS_SIZE, INFO_SIZE = 0x19150A04, 0x598C, 0x4FD8, 0x40

# ---------------------------------------------------------------- bfmt schema
class Schema:
    def __init__(self, data):
        d = data
        self.version, self.crc, ne, ns = struct.unpack_from('<IIHH', d, 0)
        E = 0x10; S = E + ne * 8; T = S + ns * 2
        offs = struct.unpack_from('<%dH' % ns, d, S)
        strs = []
        for i in range(ns):
            o = T + offs[i]; strs.append(d[o:d.index(b'\0', o)].decode('latin1'))
        self.strs = strs
        self.entries = []
        for i in range(ne):
            t, n, l, ti, ls = struct.unpack_from('<HHHBB', d, E + i * 8)
            self.entries.append(dict(type=t & 0x1fff, dummy=bool(t & 0x2000), bitf=bool(t & 0x4000),
                                     name=strs[n] if n < ns else '', count=l,
                                     signed=bool(ti & 0x80), bits=ti & 0x7f, L=ls))
        self.byname = {}
        for i, e in enumerate(self.entries):
            if e['bits'] == 0x7f and e['type']:
                self.byname.setdefault(strs[e['type']], i)
        self._lay = {}

    @staticmethod
    def align(off, bits):  # FUN_020603c4
        for k in range(16):
            if bits <= (8 << k):
                a = 1 << min(k, 2)
                return (off + a - 1) & ~(a - 1)
        return off

    def _members(self, i):
        out = []
        while True:
            e = self.entries[i]
            if e['type'] == 0 or e['bits'] == 0x7f:
                return out, i
            if e['type'] == 3:  # inline anonymous struct, ends at a type-0 entry
                sub, end = self._members(i + 1)
                out.append((e, sub)); i = end + 1
            else:
                out.append((e, None)); i += 1

    def struct_members(self, name):
        return self._members(self.byname[name] + 1)[0]

    def _sub(self, e, sub):
        return sub if sub is not None else self.struct_members(self.strs[e['type']])

    def maxalign(self, mems):  # FUN_02060a5c
        return max((e['bits'] >> 3) if e['type'] == 2 else self.maxalign(self._sub(e, sub)) for e, sub in mems)

    def _layout(self, mems, path):
        off = 0; fields = []; bfc = 0; bfpos = 0
        for e, sub in mems:
            if e['type'] == 2:
                eb = e['bits'] >> 3
                off = self.align(off, eb * 8)
                if e['bitf']:
                    if bfc == 0 or bfc != e['bits']:
                        bfc, bfpos = e['bits'], e['L']
                        fields.append((path + e['name'], off, e, True)); off += eb * e['count']
                    else:
                        bfpos += e['L']
                        fields.append((path + e['name'], off - eb, e, True))
                        if bfpos > bfc: bfpos -= e['bits']
                        elif bfpos == bfc: bfc = 0
                    continue
                for k in range(e['count']):
                    fields.append((path + e['name'] + ('[%d]' % k if e['count'] > 1 else ''), off + k * eb, e, False))
                off += eb * e['count']
            else:
                sm = self._sub(e, sub)
                a = self.maxalign(sm) * 8
                off = self.align(off, a)
                ssize, sf = self._layout(sm, '')
                esz = self.align(ssize, a)
                for k in range(e['count']):
                    p = path + e['name'] + ('[%d]' % k if e['count'] > 1 else '') + '.'
                    fields += [(p + fp, off + k * esz + fo, fe, fb) for fp, fo, fe, fb in sf]
                off += esz * e['count']
        return off, fields

    def layout(self, name):
        if name not in self._lay:
            self._lay[name] = self._layout(self.struct_members(name), '')
        return self._lay[name]

    def normalize(self, name, mem):  # mode 1 walk (FUN_0206162c): truncate to L bits, sign-extend, clear dummies
        for p, off, e, bf in self.layout(name)[1]:
            if bf: continue
            eb = e['bits'] >> 3; L = e['L']
            if e['dummy']:
                mem[off:off + eb] = bytes(eb); continue
            v = int.from_bytes(mem[off:off + eb], 'little') & ((1 << L) - 1)
            if e['signed'] and L and (v >> (L - 1)) & 1:
                v |= ((1 << (eb * 8)) - 1) ^ ((1 << L) - 1)
            mem[off:off + eb] = v.to_bytes(eb, 'little')

    def pack(self, name, mem):  # mode 0 (FUN_020616a4): L low bits per element, LSB-first
        acc = 0; nb = 0
        for p, off, e, bf in self.layout(name)[1]:
            if e['dummy'] or not e['L']: continue
            v = 0 if bf else int.from_bytes(mem[off:off + (e['bits'] >> 3)], 'little') & ((1 << e['L']) - 1)
            acc |= v << nb; nb += e['L']
        return acc.to_bytes((nb + 7) // 8, 'little')

    def unpack(self, name, data):  # mode 2 (FUN_02061750); bitfields are read but never stored by the game
        size, fields = self.layout(name)
        mem = bytearray(size); acc = int.from_bytes(data, 'little'); nb = 0
        for p, off, e, bf in fields:
            if e['dummy']: continue
            eb = e['bits'] >> 3; L = e['L']
            v = (acc >> nb) & ((1 << L) - 1); nb += L
            if bf: continue
            if e['signed'] and L and (v >> (L - 1)) & 1:
                v |= ((1 << (eb * 8)) - 1) ^ ((1 << L) - 1)
            mem[off:off + eb] = v.to_bytes(eb, 'little')
        return mem, (nb + 7) // 8

_schema = None
def schema(path=DEFAULT_CNVDAT):
    global _schema
    if _schema is None:
        _schema = Schema(open(path, 'rb').read())
    return _schema

# ---------------------------------------------------------------- encryption (FUN_0205ffb0)
def _lcg(s): return (s * M + A) & 0xffffffff
def _excl(j): return 4 <= j <= 0x13

def _key_positions(n4):
    q = (n4 & 0xffff) >> 4
    s = 0xB5BDCF5A
    p = 0x20 + (((s >> 16) * q >> 16) & 0xffff if q else s >> 16)
    out = []
    for _ in range(12):
        s = _lcg(s); r = s >> 16
        if q: r = (r * q) >> 16
        p += (r & 0xffff) + 2
        out.append(p)
    return out

def _shuffle_targets(k0, n4):
    s = k0; t = []
    for _ in range(256):
        s = _lcg(s); t.append(s >> 16)
    return [(j + ((t[j & 0xff] * n4) >> 16)) % n4 for j in range(n4)]

def encrypt(buf, key=None):
    b = bytearray(buf); n4 = len(b) - 12
    if key is None: key = bytes(random.getrandbits(8) for _ in range(12))
    k0, k1, k2 = struct.unpack('<III', key)
    s = k2
    for j in range(n4):
        s = _lcg(s); r = (s >> 16) >> 13
        if not _excl(j): x = b[j]; b[j] = ((x | x << 8) >> (8 - r)) & 0xff
    s = k1
    for j in range(n4):
        s = _lcg(s)
        if not _excl(j): b[j] ^= (s >> 16) >> 8
    tg = _shuffle_targets(k0, n4)
    for j in range(n4 - 1, -1, -1):
        k = tg[j]
        if not _excl(j) and not _excl(k): b[j], b[k] = b[k], b[j]
    for i, p in enumerate(_key_positions(n4)):
        b[n4 + i] = b[p]; b[p] = key[i]
    return bytes(b)

def decrypt(buf):
    b = bytearray(buf); n4 = len(b) - 12
    key = bytearray(12)
    for i, p in enumerate(_key_positions(n4)):
        key[i] = b[p]; b[p] = b[n4 + i]
    k0, k1, k2 = struct.unpack('<III', key)
    tg = _shuffle_targets(k0, n4)
    for j in range(n4):
        k = tg[j]
        if not _excl(j) and not _excl(k): b[j], b[k] = b[k], b[j]
    s = k1
    for j in range(n4):
        s = _lcg(s)
        if not _excl(j): b[j] ^= (s >> 16) >> 8
    s = k2
    for j in range(n4):
        s = _lcg(s); r = (s >> 16) >> 13
        if not _excl(j): x = b[j]; b[j] = ((x | x << 8) >> r) & 0xff
    return bytes(b), bytes(key)

# ---------------------------------------------------------------- field access
SECTIONS = (('info', 'SRecordInfo', ''), ('work', 'st_data', ''), ('pass', 'SRecordPass', 'savePassData.'))

def _index(sch):
    idx = {}
    for p, off, e, bf in sch.layout('SRecordInfo')[1]: idx['info.' + p] = ('info', off, e, bf)
    for p, off, e, bf in sch.layout('st_data')[1]: idx[p] = ('work', off, e, bf)  # head.* / data.*
    for p, off, e, bf in sch.layout('SRecordPass')[1]: idx['pass.' + p[len('savePassData.'):]] = ('pass', off, e, bf)
    return idx

def dump_paths(prefix=''):
    return [p for p in _index(schema()) if p.startswith(prefix)]

def _get(mem, off, e):
    eb = e['bits'] >> 3
    return int.from_bytes(mem[off:off + eb], 'little', signed=e['signed'])

def _set(mem, off, e, v):
    eb = e['bits'] >> 3
    mem[off:off + eb] = (v & ((1 << (eb * 8)) - 1)).to_bytes(eb, 'little')

def set_string(fields, path, s, enc='shift_jis'):
    """write a NUL-terminated string into a char-array field, e.g. set_string(f,'head.username','ゴウエンジ')"""
    raw = s.encode(enc) if isinstance(s, str) else s
    for i, c in enumerate(raw + b'\0'):
        fields['%s[%d]' % (path, i)] = c - 256 if c > 127 else c

def get_string(fields, path, enc='shift_jis'):
    out = bytearray(); i = 0
    while ('%s[%d]' % (path, i)) in fields and fields['%s[%d]' % (path, i)] != 0:
        out.append(fields['%s[%d]' % (path, i)] & 0xff); i += 1
    return out.decode(enc, 'replace')

# ---------------------------------------------------------------- build / parse
def build_structs(fields, sch=None):
    sch = sch or schema(); idx = _index(sch)
    mem = {'info': bytearray(INFO_SIZE), 'work': bytearray(HEAD_SIZE), 'pass': bytearray(PASS_SIZE)}
    for p, v in fields.items():
        if p not in idx: raise KeyError('unknown field ' + p)
        sec, off, e, bf = idx[p]
        if bf:
            if v: raise ValueError('bitfield %s cannot survive a reload; must be 0' % p)
            continue
        _set(mem[sec], off, e, v)
    return mem

def finalize(mem, sch=None, cnt=0):
    """apply what CRecordManager's save path (FUN_02061e30 + FUN_02061c68) does before packing"""
    sch = sch or schema()
    info, work, pas = mem['info'], mem['work'], mem['pass']
    struct.pack_into('<I', info, 0x14, cnt & 0xffffffff)       # cnt
    struct.pack_into('<I', info, 0x18, sch.version)            # version (36)
    info[0x24] = 1                                             # slot/status: 1 = valid
    info[0x25] = 1                                             # passDataErase
    struct.pack_into('<I', pas, 0, 2)                          # savePassData.version
    sch.normalize('SRecordInfo', info); sch.normalize('st_data', work); sch.normalize('SRecordPass', pas)
    info[4:0x14] = MAGIC; struct.pack_into('<I', info, 0x1c, INFO_SIZE)
    struct.pack_into('<III', work, 8, HEAD_VERSION, HEAD_SIZE, struct.unpack_from('<I', work, 0x10)[0])
    struct.pack_into('<I', work, 0x50, PASS_SIZE)
    struct.pack_into('<I', work, 4, zlib.crc32(bytes(work[0x80:HEAD_SIZE])))
    struct.pack_into('<I', work, 0x4c, zlib.crc32(bytes(pas)))
    struct.pack_into('<I', work, 0, zlib.crc32(bytes(work[4:0x80])))
    struct.pack_into('<I', info, 0, zlib.crc32(bytes(info[4:INFO_SIZE])))
    return mem

def build_copy(mem, sch=None, key=None):
    sch = sch or schema()
    stream = sch.pack('SRecordInfo', mem['info']) + sch.pack('st_data', mem['work']) + sch.pack('SRecordPass', mem['pass'])
    if len(stream) > ENC_SIZE - 12: raise ValueError('packed save too large')
    assert stream[4:0x14] == MAGIC
    return encrypt(stream + bytes(ENC_SIZE - len(stream)), key)

def build(fields, sch=None, cnt=0, both_copies=True, key=None):
    sch = sch or schema()
    mem = finalize(build_structs(fields, sch), sch, cnt)
    enc = build_copy(mem, sch, key)
    img = bytearray(b'\xff' * 0x10000)
    slot = cnt & 1
    img[slot * COPY_SIZE: slot * COPY_SIZE + ENC_SIZE] = enc
    if both_copies:  # older copy (cnt-1) in the other slot, also valid
        mem2 = finalize(build_structs(fields, sch), sch, cnt - 1)
        o = (slot ^ 1) * COPY_SIZE
        img[o:o + ENC_SIZE] = build_copy(mem2, sch, key)
    return bytes(img)

def parse_copy(raw, sch=None):
    """decode one 0x8000 copy like verifySave; returns (mem dict, problems list)"""
    sch = sch or schema(); probs = []
    if raw[4:0x14] != MAGIC: return None, ['magic']
    n = 0x80 if not any(raw[0x80:0x100]) else ENC_SIZE
    dec, key = decrypt(raw[:n])
    if n == 0x80: dec = dec + bytes(ENC_SIZE - 0x80)
    info, a = sch.unpack('SRecordInfo', dec)
    work, b = sch.unpack('st_data', dec[a:])
    pas, c = sch.unpack('SRecordPass', dec[a + b:])
    u = lambda m, o: struct.unpack_from('<I', m, o)[0]
    if u(info, 0x18) != sch.version: probs.append('info.version %d != %d' % (u(info, 0x18), sch.version))
    if u(info, 0x1c) != INFO_SIZE: probs.append('info.size')
    if u(info, 0) != zlib.crc32(bytes(info[4:INFO_SIZE])): probs.append('info.crc')
    if n == ENC_SIZE:
        if u(work, 8) != HEAD_VERSION: probs.append('head.version')
        if u(work, 0xc) != HEAD_SIZE: probs.append('head.size')
        if u(work, 0x50) != PASS_SIZE: probs.append('head.passSize')
        if u(work, 0) != zlib.crc32(bytes(work[4:0x80])): probs.append('head.headCrc')
        if u(work, 4) != zlib.crc32(bytes(work[0x80:HEAD_SIZE])): probs.append('head.dataCrc')
        if info[0x25] and u(work, 0x4c) != zlib.crc32(bytes(pas)): probs.append('head.passCRC')
    return {'info': info, 'work': work, 'pass': pas, 'key': key}, probs

def mem_to_fields(mem, sch=None, nonzero_only=False):
    sch = sch or schema(); out = {}
    for p, (sec, off, e, bf) in _index(sch).items():
        if bf or e['dummy']: continue
        v = _get(mem[sec], off, e)
        if v or not nonzero_only: out[p] = v
    return out

def parse(image, sch=None, nonzero_only=False):
    """pick the copy the game would pick; returns fields dict (+ '_copy', '_problems')"""
    sch = sch or schema(); best = None; report = {}
    for i in range(2):
        mem, probs = parse_copy(image[i * COPY_SIZE:(i + 1) * COPY_SIZE], sch)
        report[i] = probs
        if mem is None or probs: continue
        cnt = struct.unpack_from('<I', mem['info'], 0x14)[0]
        if best is None or ((best[1] | 0x8000) - cnt) & 0x80: best = (i, cnt, mem)
    if best is None: return {'_copy': None, '_problems': report}
    f = mem_to_fields(best[2], sch, nonzero_only)
    f['_copy'] = best[0]; f['_problems'] = report
    return f


# ---------------------------------------------------------------- experimental "after the prologue" candidate (UNTESTED in game)
# Inazuma Japan lineup that the debug "chapter N start data" script function (eve31xx0000.ssd fn 55) builds for chapter 1,
# in roster slots 1..16; unitNo 10 = 豪炎寺 修也 (Gouenji).
CH1_LINEUP = [1, 2, 3, 2404, 2352, 2472, 3002, 30, 3004, 3001, 10, 2381, 3005, 2338, 3006, 5]

def chapter1_candidate(name='えんどう', level=10, money=1000, lineup=CH1_LINEUP, st_tp=None):
    """Fields for a save resuming into the chapter 1 script (eve31010000) with globals cleared, whose auto
    trigger runs the chapter-1 init; team and roster are written directly."""
    import json
    team = json.load(open(REPO + '/files/data_iz/logic/team.json'))['entries'][1]   # teamNo 1 = イナズマジャパン
    ub = {e['unitNo']: e for e in json.load(open(REPO + '/files/data_iz/logic/unitbase.json'))['entries']}
    f = {}
    set_string(f, 'head.username', name); set_string(f, 'data.saveGameData.userData.userName', name)
    set_string(f, 'head.teamname', team['name']); set_string(f, 'data.TeamData.team_info.tir.nameWC', team['name'])
    f.update({'head.chapterNo': 1, 'head.Lv': level, 'head.teamMems': len(lineup), 'head.money': money,
              'head.PartyUnitNo[0]': lineup[0],
              'data.saveGameData.userData.chapterNo': 1, 'data.saveGameData.userData.money_': money,
              'data.saveGameData.userData.unitMemberCount': len(lineup),
              'data.EventData.script.file[2].type': 1, 'data.EventData.script.file[2].code': 31010000,
              'info.wifiSeed': random.getrandbits(32)})
    tir = 'data.TeamData.team_info.tir.'
    for k_save, k_json in (('teamNo', 'teamNo'), ('fmtNormal', 'fmtNormal'), ('fmtMini', 'fmtMini'), ('wearNo_', 'wearNo'),
                           ('wearNoNext_', 'wearNoNext'), ('teamNameNoNext_', 'teamNameNoNext'), ('homeUniformFlg', 'homeUniformFlg'),
                           ('emblemNo', 'emblemNo'), ('unitno_captain', 'captainUnitNo'), ('defaultShoes', 'defaultShoes'),
                           ('defaultShoes_GK', 'defaultShoesGK'), ('defaultGlove', 'defaultGlove'),
                           ('shoot_rate_correct', 'shootRateCorrect'), ('pass_rate_correct', 'passRateCorrect'),
                           ('skill_rate_correct', 'skillRateCorrect'), ('move_rate_correct', 'moveRateCorrect')):
        f[tir + k_save] = team[k_json]
    for i, u in enumerate(lineup):
        us = 'data.UnitData.unit_save[%d].' % i
        f.update({us + 'unitNo': u, us + 'lv': level, us + 'schoolNo': ub[u]['schoolNo'], us + 'wearNo': ub[u]['defaultWearNo'],
                  us + 'teamIdx_': 0, us + 'positionIdx_': i, us + 'uniformno': i + 1})
        if st_tp: f.update({us + 'st_current_': st_tp[0], us + 'tp_current_': st_tp[1]})
        f['data.TeamData.team_member[0].unitno_[%d]' % i] = u
    f['data.TeamData.party_member.unitno_[0]'] = lineup[0]
    return f

def _selftest():
    sch = schema()
    for n, sz in (('SRecordInfo', INFO_SIZE), ('st_data', HEAD_SIZE), ('SRecordPass', PASS_SIZE)):
        assert sch.layout(n)[0] == sz, (n, hex(sch.layout(n)[0]))
    b = bytes(random.getrandbits(8) for _ in range(ENC_SIZE))
    assert decrypt(encrypt(b))[0][:ENC_SIZE - 12] == b[:ENC_SIZE - 12]
    f = {'head.playTime': 12345, 'head.chapterNo': 1, 'head.Lv': 5, 'head.teamMems': 11, 'head.money': 999,
         'data.UnitData.unitData[0].unitNo' if 'data.UnitData.unitData[0].unitNo' in _index(sch) else 'head.winNum': 10,
         'info.wifiSeed': 0x12345678}
    set_string(f, 'head.username', 'エンドウ')
    img = build(f, cnt=4)
    g = parse(img, nonzero_only=True)
    assert g['_problems'] == {0: [], 1: []}, g['_problems']
    for k, v in f.items():
        assert g.get(k, 0) == v, (k, v, g.get(k))
    assert g['_copy'] == 0 and g['info.cnt'] == 4
    # random full round trip of every normalisable field
    idx = _index(sch); r = {}
    for p, (sec, off, e, bf) in idx.items():
        if bf or e['dummy'] or not e['L'] or p in ('info.crc',) or p.startswith('info.magic'): continue
        r[p] = random.getrandbits(e['L']) - ((1 << e['L']) >> 1 if e['signed'] else 0)
    img = build(r, cnt=7); g = parse(img)
    assert all(not v for v in g['_problems'].values()), g['_problems']
    fixed = {'info.cnt', 'info.version', 'info.size', 'info.slot', 'info.passDataErase', 'head.headCrc', 'head.dataCrc',
             'head.version', 'head.size', 'head.passCRC', 'head.passSize', 'pass.version'}
    bad = [k for k, v in r.items() if k not in fixed and g[k] != v]
    assert not bad, bad[:5]
    print('selftest ok: %d fields round-trip; packed bytes %d' % (len(r), len(sch.pack('SRecordInfo', bytearray(64))) +
          len(sch.pack('st_data', bytearray(HEAD_SIZE))) + len(sch.pack('SRecordPass', bytearray(PASS_SIZE)))))

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == '--candidate':
        open(sys.argv[2], 'wb').write(build(chapter1_candidate()))
        print('wrote', sys.argv[2]); g = parse(open(sys.argv[2], 'rb').read()); print('problems', g['_problems'])
    elif len(sys.argv) > 1:
        g = parse(open(sys.argv[1], 'rb').read(), nonzero_only=True)
        for k, v in g.items(): print(k, v)
    else:
        _selftest()
