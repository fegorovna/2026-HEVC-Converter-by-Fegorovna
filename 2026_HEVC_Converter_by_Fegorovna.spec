# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['2026.11.30_HEVC_CONVERTER_GUI.py'],
    pathex=['D:\\2026.09.06_ALL_PHYTON\\2026.12.02_HEVC_Converter_FIN'],
    binaries=[
        ('bin\\ffmpeg.exe', 'bin'),
        ('bin\\ffprobe.exe', 'bin'),
    ],
    datas=[('app.ico', '.'), ('logo_gui.png', '.')],
    hiddenimports=['locales'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='2026_HEVC_Converter_by_Fegorovna',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='app.ico',
)

