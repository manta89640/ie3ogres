MPSBgn_files = []

MPSBgn_files += custom_target('MPSBgn_WC_I00.PAC',
    input: files('WC_I00.png'),
    output: 'WC_I00.PAC',
    command: [image_exe, '-c', '@INPUT@', '@OUTPUT@', '--type', 'PSC', '--opt', 'true'],
)
MPSBgn_files += custom_target('MPSBgn_WC_LEVEL.PAC',
    input: files('WC_LEVEL.png'),
    output: 'WC_LEVEL.PAC',
    command: [image_exe, '-c', '@INPUT@', '@OUTPUT@', '--type', 'PSC', '--opt', 'true'],
)
MPSBgn_files += custom_target('MPSBgn_WC_MSG.PAC',
    input: files('WC_MSG.png'),
    output: 'WC_MSG.PAC',
    command: [image_exe, '-c', '@INPUT@', '@OUTPUT@', '--type', 'PSC', '--opt', 'true'],
)
