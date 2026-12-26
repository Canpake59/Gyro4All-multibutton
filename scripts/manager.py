# SPDX-License-Identifier: GPL-3.0-or-later
"""The manager of the multi-button build: takes its updates from this repository and says that it is unofficial.
Its notices, project page and bug reports stay the official project's. Every edit must match exactly once."""
import datetime
import pathlib
import sys

REPO = "Canpake59/Gyro4All-multibutton"
src = pathlib.Path(sys.argv[1])

EDITS = {
    "src/manager/Core/Online.cs": [
        ('    const string Repo = "gfgerard/Gyro4All";',
         '    const string Repo = "gfgerard/Gyro4All";\n'
         '    // The multi-button build updates from its own releases.\n'
         f'    const string UpdateRepo = "{REPO}";'),
        ('const string LatestUrl = $"https://api.github.com/repos/{Repo}/releases/latest";',
         'const string LatestUrl = $"https://api.github.com/repos/{UpdateRepo}/releases/latest";'),
        ('const string ManagerUrl = $"https://github.com/{Repo}/releases/latest";',
         'const string ManagerUrl = $"https://github.com/{UpdateRepo}/releases/latest";'),
        ('!url.StartsWith(ProjectUrl + "/")', '!url.StartsWith($"https://github.com/{UpdateRepo}/")'),
    ],
    "src/manager/MainWindow.axaml": [
        ('Title="Gyro4All Manager"', 'Title="Gyro4All Manager (unofficial multi-button build)"'),
    ],
    "src/manager/Core/Report.cs": [
        ('"not installed")}', '"not installed")} (unofficial multi-button build, github.com/' + REPO + ')'),
    ],
    "tests/manager/ManagerTests.cs": [
        ('string host = "github.com/gfgerard/Gyro4All"', f'string host = "github.com/{REPO}"'),
    ],
}

for name, edits in EDITS.items():
    path = src / name
    data = path.read_bytes().decode("utf-8")
    crlf = "\r\n" in data
    text = data.replace("\r\n", "\n")
    for old, new in edits:
        if text.count(old) != 1:
            sys.exit(f"{name}: expected once, found {text.count(old)} times: {old}")
        text = text.replace(old, new)
    path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))

copying = src / "COPYING.md"
with copying.open("a", encoding="utf-8", newline="\n") as f:
    f.write(f"""
## Modified version

This is an unofficial, modified build of Gyro4All, made on {datetime.date.today()} by {REPO.split('/')[0]}: GyroLib and
Gyro4All take several gyro activation buttons, and the manager updates from <https://github.com/{REPO}>.
That repository has the changes and the scripts that apply them to the official source.
""")
print("manager: updates from", REPO)
