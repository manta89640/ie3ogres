"""NitroSystem G3D binary building blocks: file header, blocks and the resource dictionary."""

import struct


def u16(data, off):
    return struct.unpack_from("<H", data, off)[0]


def s16(data, off):
    return struct.unpack_from("<h", data, off)[0]


def u32(data, off):
    return struct.unpack_from("<I", data, off)[0]


def s32(data, off):
    return struct.unpack_from("<i", data, off)[0]


def align(value, n=4):
    return (value + n - 1) & ~(n - 1)


def read_file_header(data, magic):
    if data[:4] != magic:
        raise ValueError(f"not a {magic.decode()} file")
    bom, version, size, header_size, block_count = struct.unpack_from("<HHIHH", data, 4)
    if bom != 0xFEFF or header_size != 0x10:
        raise ValueError("bad G3D file header")
    blocks = [u32(data, 0x10 + 4 * i) for i in range(block_count)]
    return version, size, blocks


def write_file(magic, version, blocks):
    """blocks: list of complete block byte strings (each with its own 8-byte header)."""
    header_size = 0x10 + 4 * len(blocks)
    offsets, pos = [], header_size
    for block in blocks:
        offsets.append(pos)
        pos += len(block)
    out = bytearray(struct.pack("<4sHHIHH", magic, 0xFEFF, version, pos, 0x10, len(blocks)))
    for off in offsets:
        out += struct.pack("<I", off)
    for block in blocks:
        out += block
    return bytes(out)


def block(magic, body):
    return struct.pack("<4sI", magic, 8 + len(body)) + body


def name_bytes(name):
    raw = name.encode("latin-1")
    if len(raw) > 16:
        raise ValueError(f"name {name!r} is longer than 16 bytes")
    return raw.ljust(16, b"\0")


def decode_name(raw):
    return raw.split(b"\0", 1)[0].decode("latin-1")


def read_dict(data, off):
    """Returns [(name, entry_bytes)] of a resource dictionary at off and its total size."""
    revision, count, size, tree_off, entry_off = struct.unpack_from("<BBHHH", data, off)
    if revision != 0 or tree_off != 8:
        raise ValueError(f"bad dictionary at 0x{off:x}")
    unit, names_off = struct.unpack_from("<HH", data, off + entry_off)
    base = off + entry_off + 4
    names = off + entry_off + names_off
    entries = []
    for i in range(count):
        entries.append((decode_name(data[names + 16 * i : names + 16 * i + 16]), bytes(data[base + unit * i : base + unit * (i + 1)])))
    expected = dict_size(count, unit)
    if size != expected:
        raise ValueError(f"dictionary at 0x{off:x} has size {size}, expected {expected}")
    return entries, unit


def dict_size(count, unit):
    return 8 + 4 * (count + 1) + 4 + unit * count + 16 * count


def _bit(name, index):
    return (name[index >> 3] >> (index & 7)) & 1


def patricia_tree(names):
    """Nodes (ref bit, left, right, entry index) in the order NitroSystem's converter builds them."""
    nodes = [[127, 0, 0, 0]]
    keys = [bytes(16)]
    for index, name in enumerate(names):
        key = name_bytes(name)
        prev, cur = 0, nodes[0][1]
        while nodes[cur][0] < nodes[prev][0]:
            prev = cur
            cur = nodes[cur][2] if _bit(key, nodes[cur][0]) else nodes[cur][1]
        found = keys[cur]
        bit = 127
        while bit >= 0 and _bit(key, bit) == _bit(found, bit):
            bit -= 1
        if bit < 0:
            raise ValueError(f"duplicate name {name!r}")
        prev, cur = 0, nodes[0][1]
        while nodes[cur][0] < nodes[prev][0] and nodes[cur][0] > bit:
            prev = cur
            cur = nodes[cur][2] if _bit(key, nodes[cur][0]) else nodes[cur][1]
        new = len(nodes)
        node = [bit, 0, 0, index]
        if _bit(key, bit):
            node[1], node[2] = cur, new
        else:
            node[1], node[2] = new, cur
        nodes.append(node)
        keys.append(key)
        if prev == 0:
            nodes[0][1] = new
        elif _bit(key, nodes[prev][0]):
            nodes[prev][2] = new
        else:
            nodes[prev][1] = new
    return _preorder(nodes)


def _preorder(nodes):
    order = [0]

    def visit(index):
        for child in nodes[index][1:3]:
            if child and nodes[child][0] < nodes[index][0]:
                order.append(child)
                visit(child)

    if len(nodes) > 1:
        order.append(nodes[0][1])
        visit(nodes[0][1])
    number = {old: new for new, old in enumerate(order)}
    return [[nodes[old][0], number[nodes[old][1]], number[nodes[old][2]], nodes[old][3]] for old in order]


def write_dict(names, entries, unit):
    """Serializes a resource dictionary; entries are byte strings of length unit."""
    count = len(names)
    out = bytearray(struct.pack("<BBHHH", 0, count, dict_size(count, unit), 8, 8 + 4 * (count + 1)))
    for node in patricia_tree(names):
        out += bytes(node)
    out += struct.pack("<HH", unit, 4 + unit * count)
    for entry in entries:
        if len(entry) != unit:
            raise ValueError("dictionary entry has the wrong size")
        out += entry
    for name in names:
        out += name_bytes(name)
    return bytes(out)
