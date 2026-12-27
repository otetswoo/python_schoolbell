<p align="center">
  <img src="https://raw.githubusercontent.com/otetswoo/python_schoolbell/main/src/school_bell.png" width="128" height="128" alt="School Bell">
</p>

<h1 align="center">School Bell</h1>

<p align="center">
  <b>Bells on time, every day.</b><br>
  Desktop school bell automation for Linux: schedule, break music, anthem and announcements.
</p>

<p align="center"><b>English</b> · <a href="README.ru.md">Русский</a></p>

<p align="center">
  <a href="https://github.com/otetswoo/python_schoolbell/releases/latest"><img src="https://img.shields.io/github/v/release/otetswoo/python_schoolbell?style=flat-square&label=release" alt="Latest release"></a>
  <a href="https://github.com/otetswoo/python_schoolbell/releases"><img src="https://img.shields.io/github/downloads/otetswoo/python_schoolbell/total?style=flat-square&label=downloads" alt="Downloads"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/otetswoo/python_schoolbell/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/otetswoo/python_schoolbell/tests.yml?branch=main&style=flat-square&label=CI" alt="CI status"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Linux-555?style=flat-square&logo=linux&logoColor=white" alt="Linux">
  <a href="docs/building.md"><img src="https://img.shields.io/badge/DEB%20%7C%20RPM%20%7C%20AppImage-555?style=flat-square" alt="DEB, RPM and AppImage"></a>
  <a href="docs/install.md"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+"></a>
</p>

## Download

<p align="center">
  <a href="https://github.com/otetswoo/python_schoolbell/releases"><img src="https://img.shields.io/badge/Download%20for%20Linux-ff9a3c?style=for-the-badge&logo=linux&logoColor=white" alt="Download for Linux"></a>
</p>

DEB and RPM packages for each release are published on the [releases](https://github.com/otetswoo/python_schoolbell/releases) page.

To install or update with `install.sh`, run the script — it detects the distribution and package manager, downloads the matching package from the latest release and refreshes the application icon caches:

```sh
curl -fsSL https://raw.githubusercontent.com/otetswoo/python_schoolbell/main/install.sh -o /tmp/school-bell-install.sh
bash /tmp/school-bell-install.sh
```

Run the script as a regular user: it requests administrator rights only for installing the package and for system commands. `--dry-run` shows which package would be installed without changing the system; `--help` prints usage.

To install manually, download the package from the [releases](https://github.com/otetswoo/python_schoolbell/releases) page:

- on Debian and Ubuntu (`SchoolBell_<version>_all.deb`): `sudo apt install ./SchoolBell_<version>_all.deb`;
- on ALT Linux (`SchoolBell_<version>_noarch.rpm`): `sudo apt-get install -y -- "$(realpath SchoolBell_<version>_noarch.rpm)"`.

The RPM package can also be built from source with `bash build_scripts/build_rpm.sh`; the AppImage is not included in the release and can be built from source. Requirements, removal and other details are in [docs/install.md](docs/install.md).

> **AppImage is not in the release, its build was not performed in the preparation environment, and its portability is not guaranteed.** It is built with PyInstaller; compatibility depends on the glibc of the build environment, FUSE may be unavailable, and sound playback must be verified on the target system. See [docs/install.md](docs/install.md#appimage) and [docs/building.md](docs/building.md#3-appimage).

## What it can do

**🗓️ Schedule**
- Two templates — regular and shortened — with a weekday assignment that can be set to “no classes”.
- Lesson start and end times and break duration; the current lesson and next bell are highlighted.
- Countdown to the next bell or lesson in the bottom bar and tray tooltip.

**🔔 Automatic bells**
- Start-of-lesson and end-of-lesson bells follow the selected day's schedule.
- Separate sound files and volume; manual launch from the main window.
- Protection against triggering the same event twice.

**🎵 Break music**
- Several music folders at once, including nested folders; folders can be added and removed; random track choice and exclusions.
- Start delay from 0 to 10 minutes after the bell.
- Tracks are not repeated during the day until all available tracks are used.

**🎺 Anthem and announcements**
- Anthem with a weekday, time and volume; manual launch.
- One-time announcements by date and recurring announcements by weekday.
- Individual enable/disable switches, statuses and volume; manual selection.

**🏖️ Holidays**
- Holiday periods with inclusive start and end dates; automatic, forced-on and forced-off modes.
- Holiday dates can be chosen in a calendar or entered manually as day, month and year.
- On holidays automatic bells, anthem, announcements and music do not start, and automatically started music stops.
- Events missed during holidays do not start after the holidays end.

**🎚️ Playback control**
- Shared progress bar for bells, music, anthem and announcements.
- Four independent volume controls and manual launch buttons.
- Shared stop button.

**🛠️ Service**
- System tray (“Show”, “Today”, “Exit”) and an event log with an error filter.
- Export and import of all settings as YAML; `preferences.yml.bak` backup before saving.
- Light and dark themes and automatic startup at login.
- Built-in **Help → User Guide** with setup and workflow explanations.
- Full Russian and English interface, including settings dialogs and the user guide.
- The table switches to the current day when the date changes, including after sleep.

**💻 Platform**
- Linux only (X11 or Wayland session); Python 3.10+, PySide6 (Qt 6), PyYAML.
- DEB and RPM use the system Python and PySide6; build scripts are in `build_scripts/`.
- DEB and RPM install the launcher, desktop entry and icons in standard hicolor sizes for the application menu and dock.
- The application has no command-line flags: start it as `school-bell` or `python3 school_bell.py`.

## Screenshots

<p align="center">
  <img src="docs/images/main-window.png" width="360" alt="School Bell main window: schedule table, weekday buttons, volume controls and playback buttons">
</p>

## Documentation

- [Install and remove](docs/install.md) · [Русский](docs/ru/install.md)
- [Usage, shortcuts and data](docs/usage.md) · [Русский](docs/ru/usage.md)
- [Building DEB, RPM and AppImage](docs/building.md) · [Русский](docs/ru/building.md)
- [Troubleshooting](docs/troubleshooting.md) · [Русский](docs/ru/troubleshooting.md)
- [Russian README](README.ru.md)
- [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [AUTHORS.md](AUTHORS.md) · [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) · [BUILDING.md](BUILDING.md)

## Contributing & thanks

Bugs and ideas: [issues](https://github.com/otetswoo/python_schoolbell/issues). Contribution rules are in [CONTRIBUTING.md](CONTRIBUTING.md). Author and maintainer: Vladimir Kalyuzhin ([otetswoo](https://github.com/otetswoo)); commit-authorship history is in [AUTHORS.md](AUTHORS.md). Third-party components and resources with unverified origin are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## License

[MIT](LICENSE).
