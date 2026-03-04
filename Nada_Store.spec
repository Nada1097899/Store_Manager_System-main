# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['store_manager.py'],
    pathex=[],
    binaries=[],
    datas=[('generate_disclosure_record.py', '.'), ('arabic_receipt_generator_new.py', '.'), ('arabic_font_receipt.py', '.'), ('direct_print.py', '.'), ('items.csv', '.'), ('suppliers.csv', '.'), ('imports.csv', '.'), ('imports_history.csv', '.'), ('history.csv', '.')],
    hiddenimports=['PyQt6', 'PyQt6.QtWidgets', 'PyQt6.QtCore', 'PyQt6.QtGui', 'pandas', 'reportlab', 'PIL', 'arabic_reshaper', 'bidi.algorithm'],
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
    [],
    exclude_binaries=True,
    name='Nada_Store',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['weel.ico'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Nada_Store',
)
