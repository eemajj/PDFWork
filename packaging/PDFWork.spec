# Build with: pyinstaller --clean --noconfirm packaging/PDFWork.spec

from pathlib import Path

from PyInstaller.utils.hooks import collect_data_files

project_root = Path.cwd()

block_cipher = None

a = Analysis(
    [str(project_root / "src" / "pdfwork" / "desktop.py")],
    pathex=[str(project_root / "src")],
    binaries=[],
    datas=collect_data_files("pdfwork", includes=["templates/*.html", "static/*.css"]),
    hiddenimports=[],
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
    name="PDFWork",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
