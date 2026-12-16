archives = [
    'bal_pac',
    'cmr',
    'gol_pac',
    'mo_pac',
    'mr_pac',
    'mv_pac',
]

foreach name : archives
    nitrofs_files += custom_target(name + '_pack',
        input: name / 'pack.json',
        output: [name + '.pkb', name + '.pkh'],
        depfile: name + '.pkb.d',
        command: [pack_exe, 'archive', '@INPUT@', '@OUTPUT0@', '@OUTPUT1@', '--depfile', '@DEPFILE@'],
    )
endforeach
