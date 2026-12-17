"""Shared Nitro G3D container pieces: the file header and the Patricia-tree resource dictionary."""

import struct


def align(value, n):
    return (value + n - 1) & ~(n - 1)


def pad(data: bytes, n: int) -> bytes:
    return data + b"\0" * (align(len(data), n) - len(data))


def read_header(data: bytes, magic: bytes):
    if data[:4] != magic:
        raise ValueError(f"expected {magic!r}, got {data[:4]!r}")
    bom, version, size, header_size, count = struct.unpack_from("<HHIHH", data, 4)
    if bom != 0xFEFF or header_size != 0x10:
        raise ValueError("bad Nitro file header")
    if size != len(data):
        raise ValueError(f"header size {size} != file size {len(data)}")
    return {"version": version, "blocks": list(struct.unpack_from(f"<{count}I", data, 0x10))}


def write_file(magic: bytes, version: int, blocks) -> bytes:
    offset = 0x10 + 4 * len(blocks)
    offsets = []
    for block in blocks:
        offsets.append(offset)
        offset += len(block)
    head = magic + struct.pack("<HHIHH", 0xFEFF, version, offset, 0x10, len(blocks))
    return head + struct.pack(f"<{len(blocks)}I", *offsets) + b"".join(blocks)


def read_dict(data: bytes, pos: int):
    """Returns [(name, first u32 of the entry)] in index order."""
    _, count, _, _, data_off = struct.unpack_from("<BBHHH", data, pos)
    unit, names_off = struct.unpack_from("<HH", data, pos + data_off)
    entries = []
    for i in range(count):
        value = struct.unpack_from("<I", data, pos + data_off + 4 + unit * i)[0]
        raw = data[pos + data_off + names_off + 16 * i : pos + data_off + names_off + 16 * (i + 1)]
        entries.append((raw.rstrip(b"\0").decode("latin-1"), value))
    return entries


def read_dict_raw(data: bytes, pos: int):
    """Returns [(name, entry bytes)] in index order."""
    _, count, _, _, data_off = struct.unpack_from("<BBHHH", data, pos)
    unit, names_off = struct.unpack_from("<HH", data, pos + data_off)
    out = []
    for i in range(count):
        entry = data[pos + data_off + 4 + unit * i : pos + data_off + 4 + unit * (i + 1)]
        raw = data[pos + data_off + names_off + 16 * i : pos + data_off + names_off + 16 * (i + 1)]
        out.append((raw.rstrip(b"\0").decode("latin-1"), entry))
    return out


def _bit(name: bytes, bit: int) -> int:
    return (name[bit >> 3] >> (bit & 7)) & 1


def patricia_tree(names):
    """Nodes (refBit, left, right, entry) in the layout NNS_G3dGetResDictIdxByName walks."""
    keys = [n.encode("latin-1").ljust(16, b"\0")[:16] for n in names]
    nodes = [[0x7F, 0, 0, 0]]
    for index, key in enumerate(keys):
        prev, cur = 0, nodes[0][1]
        while nodes[cur][0] < nodes[prev][0]:
            prev = cur
            cur = nodes[cur][2] if _bit(key, nodes[cur][0]) else nodes[cur][1]
        other = keys[nodes[cur][3]] if cur else bytes(16)
        diff = max((b for b in range(128) if _bit(key, b) != _bit(other, b)), default=-1)
        if diff < 0:
            raise ValueError(f"duplicate dictionary name {names[index]!r}")
        prev, cur = 0, nodes[0][1]
        went_right = False
        while nodes[cur][0] < nodes[prev][0] and nodes[cur][0] > diff:
            prev = cur
            went_right = bool(_bit(key, nodes[cur][0]))
            cur = nodes[cur][2] if went_right else nodes[cur][1]
        new = len(nodes)
        node = [diff, cur, new, index] if _bit(key, diff) else [diff, new, cur, index]
        nodes.append(node)
        if prev == 0:
            nodes[0][1] = new
        elif went_right:
            nodes[prev][2] = new
        else:
            nodes[prev][1] = new
    order = [0]

    def visit(index, parent_bit):
        if index == 0 or nodes[index][0] >= parent_bit:
            return
        order.append(index)
        visit(nodes[index][1], nodes[index][0])
        visit(nodes[index][2], nodes[index][0])

    visit(nodes[0][1], nodes[0][0])
    renumber = {old: new for new, old in enumerate(order)}
    return [[nodes[old][0], renumber[nodes[old][1]], renumber[nodes[old][2]], nodes[old][3]] for old in order]


def build_dict(names, entries) -> bytes:
    entries = [e if isinstance(e, bytes) else b"" for e in entries]
    unit = max((len(e) for e in entries), default=4) or 4
    tree = patricia_tree(names)
    data_off = 8 + 4 * len(tree)
    body = struct.pack("<HH", unit, 4 + unit * len(names))
    body += b"".join(e.ljust(unit, b"\0") for e in entries)
    body += b"".join(n.encode("latin-1").ljust(16, b"\0") for n in names)
    size = data_off + len(body)
    head = struct.pack("<BBHHH", 0, len(names), size, 8, data_off)
    return head + b"".join(struct.pack("<4B", *n) for n in tree) + body
