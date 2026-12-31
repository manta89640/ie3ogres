"""Check the restored player learnsets in the built player table."""
import struct

from great_valley import ROOT, ieutil

# Command, unlock level (100 for story events), starting grade.
LEARNSETS = {
    2: ((102, 1, 2), (350, 15, 0), (236, 100, 0), (248, 45, 0)),
    3: ((120, 1, 2), (117, 12, 0), (390, 23, 0), (392, 35, 0)),
    5: ((321, 1, 0), (153, 7, 2), (54, 20, 0), (364, 42, 0)),
    10: ((143, 1, 2), (262, 1, 0), (254, 100, 0), (259, 100, 0)),
    30: ((104, 1, 2), (142, 1, 0), (241, 100, 0), (344, 50, 0)),
    190: ((70, 1, 0), (203, 1, 0), (303, 50, 0), (348, 66, 0)),
    3001: ((326, 1, 0), (240, 100, 0), (160, 100, 0), (238, 100, 0)),
    3004: ((306, 1, 2), (246, 35, 0), (367, 5, 0), (462, 40, 0)),
    3005: ((122, 1, 2), (241, 50, 0), (331, 1, 0), (344, 100, 0)),
    3946: ((72, 1, 0), (344, 1, 3), (62, 1, 0), (241, 1, 5)),
}


def test_inazuma_japan():
    logic = ROOT / 'build/files/data_iz/logic'
    units = struct.iter_unpack('<H', (logic / 'unitno.dat').read_bytes())
    records = struct.iter_unpack('72s', (logic / 'unitstat.dat').read_bytes())
    found = {}
    for (unit,), (record,) in zip(units, records, strict=True):
        if unit in LEARNSETS:
            decoded = ieutil.decrypt_dat(record, len(record))
            found[unit] = tuple(struct.iter_unpack('<HBB', decoded[44:60]))
    assert found == LEARNSETS, found


if __name__ == '__main__':
    test_inazuma_japan()
