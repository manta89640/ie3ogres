# Abbey Road pose cue

`pose.wav` contains the opening chord of the Beatles’ “A Hard Day’s Night” from the [BBC Top Gear recording hosted at Dalhousie](https://mathstat.dal.ca/~brown/sound/beatles/AHDN-BBC-Top-Gear.wav). The local edit starts at 0.106 s, lasts 1.52 s and fades over the final 0.54 s. It ends before the vocals. Redistribution rights have not been verified.

To change the cue, use a 22,050 Hz mono 16-bit PCM WAV and run `.venv/bin/python tools/mods/abbey_road.py --refresh`. The recipe builds the other sounds from IE3’s sound archive.
