#!/usr/bin/env python3
"""Refuse publishing an APK that does not use the configured project certificate."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

root = Path(__file__).resolve().parent.parent
expected = (root / 'store/signing-certificate.sha256').read_text().strip()
if not re.fullmatch(r'[0-9a-f]{64}', expected):
    raise SystemExit('Invalid expected signing-certificate fingerprint')
apk = Path(sys.argv[1]).resolve()
engine = os.environ.get('CONTAINER_ENGINE') or shutil.which('podman') or shutil.which('docker')
if not engine:
    raise SystemExit('Podman or Docker required')
mount = str(apk.parent) + ':/out:ro' + (',Z' if Path(engine).name == 'podman' else '')
result = subprocess.run([engine, 'run', '--rm', '-v', mount,
                         os.environ.get('IMAGE', 'codefile-builder'),
                         '/opt/android-sdk/build-tools/35.0.0/apksigner', 'verify', '--print-certs',
                         '/out/' + apk.name], text=True, capture_output=True)
if result.returncode:
    raise SystemExit('APK signature verification failed')
actual = re.findall(r'certificate SHA-256 digest: ([0-9a-f]+)', result.stdout)
if actual != [expected]:
    raise SystemExit('APK signing certificate does not match the configured project key; refusing release')
print('PASS: APK signed by expected certificate ' + expected)
