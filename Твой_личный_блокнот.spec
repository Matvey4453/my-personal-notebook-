# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['c:/Users/Computer/Desktop/программа заметки на питоне/versio_programm_two.py'],
    pathex=[],
    binaries=[],
    datas=[('notebook.sqlite3', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='Твой_личный_блокнот',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['c:\\Users\\Computer\\Desktop\\программа заметки на питоне\\icon.ico'],
)
