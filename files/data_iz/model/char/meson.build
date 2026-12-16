archives = [
    'pbb',
    'pbf',
    'pbh',
    'pbs',
    'pcm',
    'psb',
    'psf',
    'psh',
    'pss',
    'ptb',
]

foreach name : archives
    nitrofs_files += custom_target(name + '_pack',
        input: name / 'pack.json',
        output: [name + '.pkb', name + '.pkh'],
        depfile: name + '.pkb.d',
        command: [pack_exe, 'archive', '@INPUT@', '@OUTPUT0@', '@OUTPUT1@', '--depfile', '@DEPFILE@'],
    )
endforeach

nitrofs_files += custom_target('body_no_pack',
    output: 'body_no.pac_',
    depfile: 'body_no.pac_.d',
    command: [pack_exe, 'file', meson.current_source_dir() / 'body_no.pac', '@OUTPUT@', '--compress', '--depfile', '@DEPFILE@'],
)
