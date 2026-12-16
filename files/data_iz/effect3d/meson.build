nitrofs_files += custom_target('eff_pack',
    input: 'eff' / 'pack.json',
    output: ['eff.pkb', 'eff.pkh'],
    depfile: 'eff.pkb.d',
    command: [pack_exe, 'archive', '@INPUT@', '@OUTPUT0@', '@OUTPUT1@', '--depfile', '@DEPFILE@'],
)
