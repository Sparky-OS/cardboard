#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Render the program's icon from Resources/AppIcon.svg (opaque, 1024 by 1024). Needs rsvg-convert and Pillow.

With --check it fails when the committed picture differs from a fresh rendering.
"""
import io
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'Resources/AppIcon.svg'
ICON = ROOT / 'Resources/Assets.xcassets/AppIcon.appiconset/icon-1024.png'

png = subprocess.run(['rsvg-convert', '-w', '1024', '-h', '1024', SOURCE], stdout=subprocess.PIPE, check=True).stdout
fresh = Image.open(io.BytesIO(png)).convert('RGB')  # An iPhone icon has no transparency.
if sys.argv[1:] == ['--check']:
    if not ICON.is_file() or ImageChops.difference(fresh, Image.open(ICON).convert('RGB')).getbbox():
        raise SystemExit('FAIL: the icon is not a rendering of Resources/AppIcon.svg; run Tools/make_app_icon.py')
    print('PASS: the icon is a rendering of Resources/AppIcon.svg.')
else:
    fresh.save(ICON, optimize=True)
    print('wrote', ICON.relative_to(ROOT))
