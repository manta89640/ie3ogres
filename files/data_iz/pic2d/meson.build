subdir('cmd')
subdir('ending')
subdir('field')
subdir('menu')
subdir('team')
subdir('title')

match_spf_names = [
    'MMSWic',
    'MPSAct',
    'MPSActPk',
    'MPSActSPow',
    'MPSBgn',
    'MPSClrM',
    'MPSDrw',
    'MPSFld',
    'MPSFrm',
    'MPSPIn',
    'MPSPk',
    'MPSPrd',
    'MPSWic',
    'MPSWip',
    'MTSPi',
    'MTSSrd',
    'MTSWfDL',
    'MTSWic',
    'MTSWiM',
    'MTSWip',
    'MTSWis',
    'SPSAct',
    'SPSActM',
    'SPSClrM',
    'SPSEnc',
    'SPSPi',
    'SPSPIn',
    'SPSPk',
    'SPSPrd',
    'SPSPu',
    'SRSCmd',
    'SRSSru',
    'STSWic',
]

foreach spf_name : match_spf_names
    subdir(spf_name)
endforeach

match_spf_archives = {
    'MMSWic': MMSWic_files,
    'MPSAct': MPSAct_files,
    'MPSActPk': MPSActPk_files,
    'MPSActSPow': MPSActSPow_files,
    'MPSBgn': MPSBgn_files,
    'MPSClrM': MPSClrM_files,
    'MPSDrw': MPSDrw_files,
    'MPSFld': MPSFld_files,
    'MPSFrm': MPSFrm_files,
    'MPSPIn': MPSPIn_files,
    'MPSPk': MPSPk_files,
    'MPSPrd': MPSPrd_files,
    'MPSWic': MPSWic_files,
    'MPSWip': MPSWip_files,
    'MTSPi': MTSPi_files,
    'MTSSrd': MTSSrd_files,
    'MTSWfDL': MTSWfDL_files,
    'MTSWic': MTSWic_files,
    'MTSWiM': MTSWiM_files,
    'MTSWip': MTSWip_files,
    'MTSWis': MTSWis_files,
    'SPSAct': SPSAct_files,
    'SPSActM': SPSActM_files,
    'SPSClrM': SPSClrM_files,
    'SPSEnc': SPSEnc_files,
    'SPSPi': SPSPi_files,
    'SPSPIn': SPSPIn_files,
    'SPSPk': SPSPk_files,
    'SPSPrd': SPSPrd_files,
    'SPSPu': SPSPu_files,
    'SRSCmd': SRSCmd_files,
    'SRSSru': SRSSru_files,
    'STSWic': STSWic_files,
}

spf_entry_names = {
    'MTSSrd': MTSSrd_entry_names,
}

foreach spf_name, spf_entries : match_spf_archives
    spf_filenames = []
    foreach spf_entry : spf_entries
        spf_filenames += fs.name(spf_entry.full_path())
    endforeach
    spf_filenames = spf_entry_names.get(spf_name, spf_filenames)

    spf = custom_target(spf_name + '.SPF',
        input: spf_entries,
        output: spf_name + '.SPF',
        command: [
            archive_py,
            '-t', 'SPF',
            '-c',
            meson.current_build_dir() / spf_name,
            '@OUTPUT@',
            '-f', spf_filenames,
        ],
    )

    spf_comp = custom_target(spf_name + '.SPF_',
        input: spf,
        output: '@PLAINNAME@' + '_',
        command: [
            compression_exe,
            '-c',
            '@INPUT@',
            '@OUTPUT@',
        ],
    )

    nitrofs_files += spf_comp
endforeach

pic2d_png_files = files(
    'csup_w00.png',
    'gmdn_c00.png',
    'gmdn_c01.png',
    'gmdn_c02.png',
    'mbd_bu01.png',
    'mbd_bu02.png',
    'mbd_bu03.png',
    'mbd_bu04.png',
    'mbd_c04.png',
    'mbd_c10.png',
    'mbd_c11.png',
    'mbd_c19.png',
    'mbd_c21.png',
    'mbd_c23.png',
    'mbd_z01.png',
    'mbd_z02.png',
    'mbd_z03.png',
    'mbd_z04.png',
    'mbd_z05.png',
    'mbup_u01.png',
    'po_w04.png',
    'sb_g01.png',
    'sb_g02.png',
    'sb_n01.png',
    'wc_level.png',
)

foreach pic2d_png : pic2d_png_files
    pac = custom_target('pic2d_' + fs.name(pic2d_png).replace('.png', '.pac'),
        input: pic2d_png,
        output: '@BASENAME@.pac',
        command: [
            image_exe,
            '-c',
            '@INPUT@',
            '@OUTPUT@',
            '--type', 'PSC',
            '--opt', 'true',
        ],
    )
    comp = custom_target('pic2d_' + fs.name(pic2d_png).replace('.png', '.pac_'),
        input: pac,
        output: '@PLAINNAME@' + '_',
        command: [
            compression_exe,
            '-c',
            '@INPUT@',
            '@OUTPUT@',
        ],
    )
    nitrofs_files += comp
endforeach

prebuilt_files = [
    'debfont8.pac',
]

foreach f : prebuilt_files
    nitrofs_files += fs.copyfile(f)
endforeach