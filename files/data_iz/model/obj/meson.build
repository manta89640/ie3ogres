archives = [
    'ball_nsbmd',
    'gol_nsbmd',
    'mf_nsbmd',
    'mo_nsbmd',
    'mr_bcd',
    'mr_nsbmd',
    'mr_nsbtx',
    'mv_nsbmd',
    'mv_nsbtx',
]

foreach name : archives
    nitrofs_files += custom_target(name + '_pack',
        input: name / 'pack.json',
        output: [name + '.pkb', name + '.pkh'],
        depfile: name + '.pkb.d',
        command: [pack_exe, 'archive', '@INPUT@', '@OUTPUT0@', '@OUTPUT1@', '--depfile', '@DEPFILE@'],
    )
endforeach

nitrofs_files += custom_target('ball0010_pack',
    input: 'ball0010.nsbmd',
    output: 'ball0010.nsbmd_',
    command: [pack_exe, 'file', '@INPUT@', '@OUTPUT@', '--compress'],
)
