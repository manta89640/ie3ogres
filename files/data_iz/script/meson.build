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

script_build = files('../../../tools/editor/actscript/build.py')

foreach name : ['act', 'help']
    nitrofs_files += custom_target(name + '_pack',
        input: name / 'pack.json',
        output: [name + '.pkb', name + '.pkh'],
        depfile: name + '.pkb.d',
        command: [python3, script_build, 'compile', '@INPUT@', '@OUTPUT0@', '@OUTPUT1@',
                  '--pack', pack_exe, '--depfile', '@DEPFILE@'],
    )
endforeach

# Event and match scripts also build their message banks (evet, mcht).
foreach pair : [['mch', 'mcht']]
    nitrofs_files += custom_target(pair[0] + '_pack',
        input: pair[0] / 'pack.json',
        output: [pair[0] + '.pkb', pair[0] + '.pkh', pair[1] + '.pkb', pair[1] + '.pkh'],
        depfile: pair[0] + '.pkb.d',
        command: [python3, script_build, 'compile', '@INPUT@', '@OUTPUT0@', '@OUTPUT1@',
                  '--text-pkb', '@OUTPUT2@', '--text-pkh', '@OUTPUT3@', '--pack', pack_exe, '--depfile', '@DEPFILE@'],
    )
endforeach
