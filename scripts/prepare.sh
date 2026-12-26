#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Turns a checkout of an official Gyro4All release into the multi-button build:  prepare.sh <Gyro4All folder>
# Fails when a change no longer fits. A change that the official release already has is skipped.
set -euo pipefail
HERE="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$(cd "$1" && pwd)"
MARK=activation.extra_buttons

if grep -q "$MARK" "$SRC/src/core/longpress.cpp"; then echo "Gyro4All already has the long-press change"
else git -C "$SRC" apply --3way "$HERE/patches/gyro4all.patch"; fi

# GyroLib's source at the commit this release pins; its build scripts then use this copy as it is.
source "$SRC/tools/gyrolib-sdk.sh"
fetch_gyrolib_src
if grep -q "$MARK" "$GYROLIB_SRC/src/detail/settings.def"; then echo "GyroLib already has multi-button activation"
else
    # The commit the patch was made on: lets git merge it into a later GyroLib.
    git -C "$GYROLIB_SRC" fetch -q --depth 1 https://github.com/lud-berthe/GyroLib 4ab558723b359bc5b3e1a2cdae1a44c5b811d7b5
    git -C "$GYROLIB_SRC" apply --3way "$HERE/patches/gyrolib.patch"
fi

python -I "$HERE/scripts/manager.py" "$SRC"
