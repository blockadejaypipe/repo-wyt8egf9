# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller spec file for Campus AI Agent."""

import os
import sys

block_cipher = None

# Paths
BASE_DIR = os.path.abspath('.')
FRONTEND_DIST = os.path.join(BASE_DIR, 'frontend', 'dist')

a = Analysis(
    ['backend/main.py'],
    pathex=[BASE_DIR],
    binaries=[],
    datas=[
        (FRONTEND_DIST, 'frontend/dist'),
    ],
    hiddenimports=[
        'backend',
        'backend.api',
        'backend.agent',
        'backend.config',
        'backend.knowledge',
        'backend.knowledge.university',
        'backend.knowledge.trading',
        'flask',
        'flask_cors',
        'webview',
        'dotenv',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'tkinter',
        'matplotlib',
        'numpy',
        'scipy',
        'pandas',
        'PIL',
        'pytest',
    ],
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
    name='CampusAI',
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
    icon=None,
)
