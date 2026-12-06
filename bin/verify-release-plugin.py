#!/usr/bin/env python3
"""Verify the exact public ZIP intended for a GitHub release."""
import re
import sys
import zipfile
from pathlib import Path

if len(sys.argv) != 3:
    raise SystemExit('Usage: verify-release-plugin.py <version> <public-plugin.zip>')

version, zip_path = sys.argv[1:]
archive_path = Path(zip_path)
expected_name = f'ramsey-labels-{version}.zip'
if archive_path.name != expected_name:
    raise SystemExit(f'Unexpected public ZIP name: {archive_path.name}; expected {expected_name}')

with zipfile.ZipFile(archive_path) as archive:
    bad = archive.testzip()
    if bad:
        raise SystemExit(f'Corrupt member in release ZIP: {bad}')
    names = archive.namelist()
    if not names or any(not name.startswith('ramsey-labels/') for name in names):
        raise SystemExit('Release ZIP must contain exactly one ramsey-labels/ install directory')
    if 'ramsey-labels/ramsey-labels.php' not in names:
        raise SystemExit('Release ZIP has no ramsey-labels/ramsey-labels.php bootstrap')
    if 'ramsey-labels/ramsey-labels-independent.php' in names:
        raise SystemExit('Legacy bootstrap must not be present in the public install ZIP')
    bootstrap = archive.read('ramsey-labels/ramsey-labels.php').decode('utf-8')
    match = re.search(r'^ \* Version:\s*(\S+)$', bootstrap, re.MULTILINE)
    if not match or match.group(1) != version:
        raise SystemExit('Public bootstrap version does not match requested release version')
    if not re.search(r'^ \* Text Domain:\s*ramsey-labels\s*$', bootstrap, re.MULTILINE):
        raise SystemExit('Public bootstrap text domain is not ramsey-labels')

print(f'PASS: {archive_path} is installable as ramsey-labels/ and declares version {version}.')
