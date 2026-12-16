SPSPIn_files = []

SPSPIn_files += custom_target('SPSPIn_PO_B00.PAC',
    input: files('PO_B00.png'),
    output: 'PO_B00.PAC',
    command: [image_exe, '-c', '@INPUT@', '@OUTPUT@', '--type', 'PSC', '--opt', 'true'],
)
SPSPIn_files += custom_target('SPSPIn_PO_I00.PAC',
    input: files('PO_I00.png'),
    output: 'PO_I00.PAC',
    command: [image_exe, '-c', '@INPUT@', '@OUTPUT@', '--type', 'PSC', '--opt', 'true'],
)
SPSPIn_files += custom_target('SPSPIn_WC_LEVEL.PAC',
    input: files('WC_LEVEL.png'),
    output: 'WC_LEVEL.PAC',
    command: [image_exe, '-c', '@INPUT@', '@OUTPUT@', '--type', 'PSC', '--opt', 'true'],
)
