# Gyro4All multi-button (unofficial)

[Gyro4All](https://github.com/gfgerard/Gyro4All) with **several gyro activation buttons**: tick as many as you like in the
Buttons list of the in-game panel, and any of them controls the gyro. Everything else is the official Gyro4All.

This is not an official Gyro4All release. All credit goes to [gfgerard/Gyro4All](https://github.com/gfgerard/Gyro4All) and
[lud-berthe/GyroLib](https://github.com/lud-berthe/GyroLib). The change is proposed to both
([GyroLib#9](https://github.com/lud-berthe/GyroLib/pull/9), [Gyro4All#196](https://github.com/gfgerard/Gyro4All/pull/196));
this repository is for using it until then.

## Use it

Download `Gyro4All-v<version>-manager.zip` from the [latest release](../../releases/latest), extract it anywhere but a game's
folder and start `Gyro4AllManager.exe`. It updates itself from this repository. The manager isn't signed, so Windows may warn
about it.

If something doesn't work, try the official Gyro4All before reporting it there: the problem may come from this build.

## How it works

Every three hours [a workflow](.github/workflows/build.yml) looks for a new official release. It takes that release's source, adds
the changes in [`patches`](patches) and [`scripts`](scripts), builds it, runs the unit tests and publishes the result under the
same version. When a change no longer fits or a test fails, nothing is published.

## License

GPL-3.0-or-later like Gyro4All ([LICENSE.txt](LICENSE.txt)), with its additional permissions (`COPYING.md` in each release).
`patches/gyrolib.patch` changes GyroLib, which is under the MIT license.
