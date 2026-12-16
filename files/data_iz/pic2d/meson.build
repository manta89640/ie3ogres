subdir('cmd')
subdir('ending')
subdir('field')
subdir('menu')
subdir('team')
subdir('title')

match_spf_names = [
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
    'SPSAct',
    'SPSActM',
    'SPSClrM',
    'SPSEnc',
    'SPSPi',
    'SPSPIn',
    'SPSPk',
    'SPSPrd',
    'SPSPu',
]

foreach spf_name : match_spf_names
    subdir(spf_name)
endforeach

match_spf_archives = {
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
    'SPSAct': SPSAct_files,
    'SPSActM': SPSActM_files,
    'SPSClrM': SPSClrM_files,
    'SPSEnc': SPSEnc_files,
    'SPSPi': SPSPi_files,
    'SPSPIn': SPSPIn_files,
    'SPSPk': SPSPk_files,
    'SPSPrd': SPSPrd_files,
    'SPSPu': SPSPu_files,
}

foreach spf_name, spf_entries : match_spf_archives
    spf_filenames = []
    foreach spf_entry : spf_entries
        spf_filenames += fs.name(spf_entry.full_path())
    endforeach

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

prebuilt_files = [
    'csup_w00.pac_',
    'debfont8.pac',
    'gmdn_c00.pac_',
    'gmdn_c01.pac_',
    'gmdn_c02.pac_',
    'mbd_bu01.pac_',
    'mbd_bu02.pac_',
    'mbd_bu03.pac_',
    'mbd_bu04.pac_',
    'mbd_c04.pac_',
    'mbd_c10.pac_',
    'mbd_c11.pac_',
    'mbd_c19.pac_',
    'mbd_c21.pac_',
    'mbd_c23.pac_',
    'mbd_z01.pac_',
    'mbd_z02.pac_',
    'mbd_z03.pac_',
    'mbd_z04.pac_',
    'mbd_z05.pac_',
    'mbup_u01.pac_',
    'MMSWic.SPF_',
    'MTSPi.SPF_',
    'MTSSrd.SPF_',
    'MTSWfDL.SPF_',
    'MTSWic.SPF_',
    'MTSWiM.SPF_',
    'MTSWip.SPF_',
    'MTSWis.SPF_',
    'po_w04.pac_',
    'sb_g01.pac_',
    'sb_g02.pac_',
    'sb_n01.pac_',
    'SRSCmd.SPF_',
    'SRSSru.SPF_',
    'STSWic.SPF_',
    'wc_level.pac_'
]

foreach f : prebuilt_files
    nitrofs_files += fs.copyfile(f)
endforeach