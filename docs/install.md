<p align="center"><a href="../README.md">← README</a> · <b>English</b> · <a href="ru/install.md">Русский</a></p>

**On this page:** [Usage](usage.md) · [Building](building.md) · [Troubleshooting](troubleshooting.md)

# Install and remove

School Bell supports Linux only. The current source version is **1.2.1** (`VERSION` in `src/config.py`).

## Requirements

- Python 3.10 or newer (tested with Python 3.12.13).
- PySide6 6 with the `QtCore`, `QtGui`, `QtWidgets` and `QtMultimedia` modules (6.11.2 in the preparation environment).
- PyYAML (6.0.2 in the preparation environment).
- PyInstaller (6.20.0 in the preparation environment) — only for building AppImage; not required for normal running.
- Build tools: `dpkg-deb` and `fakeroot` (DEB), `rpmbuild` (RPM), `appimagetool` in `PATH` or in the `APPIMAGETOOL` variable (AppImage).
- System packages:
  - ALT Linux: `python3-module-pyside6`, `python3-module-yaml`;
  - Debian/Ubuntu: `python3-pyside6.qtcore`, `python3-pyside6.qtgui`, `python3-pyside6.qtwidgets`, `python3-pyside6.qtmultimedia`, `python3-yaml`.
- A graphical session (X11 or Wayland). The application does not work from a console without a display.

## Released packages

The latest release is **1.0.5** (tag `1.0.5`, published 2026-11-17). Its only asset is:

- [`SchoolBell_1.0.5_all.deb`](https://github.com/otetswoo/python_schoolbell/releases/download/1.0.5/SchoolBell_1.0.5_all.deb) — DEB package (Debian, Ubuntu).

The previous release, 1.0.4 (2026-06-09), contains `school-bell_1.0.4_all.deb`. RPM and AppImage packages are not published in releases; build them from source with [docs/building.md](building.md). There is no `install.sh` in the repository or in the release, so there is no one-line `curl … | bash` installer.

## Debian and Ubuntu (DEB)

Download `SchoolBell_1.0.5_all.deb` and run:

```sh
sudo apt install ./SchoolBell_1.0.5_all.deb
```

Alternative with `dpkg`:

```sh
sudo dpkg -i SchoolBell_1.0.5_all.deb
sudo apt-get install -f
```

The package installs the application to `/usr/share/school-bell`, the launcher to `/usr/bin/school-bell`, and the desktop file and icon to the standard `/usr/share` locations. It depends on the system Python and PySide6 and does not bundle its own Python runtime.

Remove it with (user data in `~/.local/share/school-bell` is kept):

```sh
sudo apt remove school-bell
```

## ALT Linux (RPM)

Install the build tool and build the package from source:

```sh
sudo apt-get install -y rpm-build
bash build_scripts/build_rpm.sh
```

Install the resulting RPM with `apt-get`:

```sh
sudo apt-get install -y -- "$(realpath dist/SchoolBell_1.2.1_noarch.rpm)"
```

`-y` answers yes to the apt prompt. `--` ends option parsing, so the path is treated as a package file, not an option. `$(realpath …)` gives the full path to the local file in `dist/`; the command installs that file from disk and downloads nothing. If apt refuses to install an older package over a newer one, first confirm that a downgrade is intended, then add `-o APT::Get::allow-downgrade=true` to the same command. Do not add this option by default.

Remove the package with:

```sh
sudo apt-get remove school-bell
```

User settings and logs are kept in `~/.local/share/school-bell`.

## Running from source

```sh
git clone https://github.com/otetswoo/python_schoolbell.git
cd python_schoolbell

python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install PySide6 PyYAML

python school_bell.py
```

After installing the system packages from the requirements section, a virtual environment is optional. The application has no command-line flags; it takes no arguments.

## AppImage

> AppImage is not published in releases, its build was not performed in the preparation environment, and its portability is not guaranteed.

Build it with PyInstaller and appimagetool:

```sh
python3 -m pip install --user pyinstaller
bash build_scripts/build_appimage.sh
chmod +x dist/SchoolBell_1.2.1_x86_64.AppImage
./dist/SchoolBell_1.2.1_x86_64.AppImage
```

The AppImage bundles Python, PySide6, Qt plugins and application resources, but compatibility still depends on the glibc of the build environment. Build it in an environment with an older glibc if older distributions are needed. FUSE may be unavailable: use `APPIMAGE_EXTRACT_AND_RUN=1` or extract the image. Verify sound playback on the target system. See [docs/building.md](building.md#3-appimage) for details.

## Where user data is stored

When running from the project directory, settings and working files are next to `school_bell.py`:

- `preferences.yml` — user settings;
- `schedule.yml` — schedule;
- `music/` — default music;
- `logs/` — event log.

In an installed version (DEB, RPM or AppImage), user data is stored separately from the application:

```text
$XDG_DATA_HOME/school-bell/       # if XDG_DATA_HOME is set
~/.local/share/school-bell/       # by default
```

This directory contains `preferences.yml`, `schedule.yml`, `music/` and `logs/`. Default sounds and the schedule are bundled with the package and do not require writing to system directories. When settings are saved, a `preferences.yml.bak` backup is created next to `preferences.yml`; if reading `preferences.yml` fails, the application tries to restore settings from the backup.

`preferences.yml` and `preferences.yml.bak` are local files and are not tracked by Git.

## Autostart

Autostart at login can be enabled or disabled in the main window: “Settings → Autostart at login”. The application creates or removes `~/.config/autostart/school-bell.desktop` (or `$XDG_CONFIG_HOME/autostart/school-bell.desktop` when `XDG_CONFIG_HOME` is set). The launch command is selected automatically for an installed package, an AppImage, or running from source.

The autostart file is also compatible with desktop tools (GNOME, XFCE4, KDE). You can create it manually if needed, for example in XFCE4: “Settings → Session and Startup → Application Autostart”. Example:

```ini
[Desktop Entry]
Type=Application
Name=School Bell
Exec=school-bell
Icon=school-bell
Hidden=false
X-GNOME-Autostart-enabled=true
X-GNOME-Autostart-Delay=10
```

The 10-second delay gives the sound system time to initialize. If the computer is in an accessible place, also configure screen locking with desktop tools and a separate account for bell operation.
