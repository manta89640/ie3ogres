prebuilt_files = [
    'blogpost.dat',
    'blogres.dat',
    'dgncrs.dat',
    'dgnmatch.dat',
    'dgntreasure.dat',
    'eve.pkb',
    'eve.pkh',
    'evet.pkb',
    'evet.pkh',
    'help.pkb',
    'help.pkh',
    'mch.pkb',
    'mch.pkh',
    'mcht.pkb',
    'mcht.pkh',
    'mr.pkb',
    'mr.pkh',
    'mrobj.pkb',
    'mrobj.pkh',
    'rpgencountf.dat',
    'treasurebox.dat'
]

foreach f : prebuilt_files
    nitrofs_files += fs.copyfile(f)
endforeach

nitrofs_files += custom_target('act_pack',
    input: 'act' / 'pack.json',
    output: ['act.pkb', 'act.pkh'],
    depfile: 'act.pkb.d',
    command: [python3, files('../../../tools/editor/actscript/build.py'), 'compile', '@INPUT@', '@OUTPUT0@', '@OUTPUT1@',
              '--pack', pack_exe, '--depfile', '@DEPFILE@'],
)
