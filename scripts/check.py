# SPDX-License-Identifier: GPL-3.0-or-later
"""Checks the manager's zip before it is published: check.py <zip> <version>"""
import sys
import zipfile

MARK = b"activation.extra_buttons"
z = zipfile.ZipFile(sys.argv[1])
names = set(z.namelist())
listed = z.read("payload/files.txt").decode().split("\n")
missing = [f for f in listed if f and "payload/" + f not in names]
if missing:
    sys.exit(f"missing: {missing}")
for arch in ("x64", "x86"):
    for f in ("winmm.dll", "Gyro4All/gyrolib.dll", "Gyro4All/gyro4all.dll"):
        if MARK not in z.read(f"payload/{arch}/{f}"):
            sys.exit(f"{arch}/{f} has no multi-button activation")
    if f"Gyro4All {sys.argv[2]} in ".encode() not in z.read(f"payload/{arch}/winmm.dll"):
        sys.exit(f"{arch}/winmm.dll is not version {sys.argv[2]}")
print(f"ok: {len(names)} files, x64 and x86 with multi-button")
