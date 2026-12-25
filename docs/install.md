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

DEB and RPM packages are published on the [releases](https://github.com/otetswoo/python_schoolbell/releases) page; the latest release is available at [releases/latest](https://github.com/otetswoo/python_schoolbell/releases/latest). Asset names follow these templates:

- `SchoolBell_<version>_all.deb` — DEB package for Debian and Ubuntu;
- `SchoolBell_<version>_noarch.rpm` — RPM package for ALT Linux and other RPM-based distributions.

The recommended way to install or update is the `install.sh` script from the repository root. It detects the distribution and package manager, downloads the matching package from the latest release and installs it:

```sh
curl -fsSL https://raw.githubusercontent.com/otetswoo/python_schoolbell/main/install.sh -o /tmp/school-bell-install.sh
bash /tmp/school-bell-install.sh
```

Run the script as a regular user: it requests `sudo` only for installing the package and for system commands. Options: `--help` shows usage, `--dry-run` downloads the package and shows what would be installed without changing the system. Temporary files are removed, and after installation the script refreshes the application icon caches.

If you prefer to install a downloaded package manually, use the commands below. The AppImage is still not included in releases.

## Debian and Ubuntu (DEB)

Download `SchoolBell_<version>_all.deb` from the [releases](https://github.com/otetswoo/python_schoolbell/releases) page and run:

```sh
sudo apt install ./SchoolBell_<version>_all.deb
```

Alternative with `dpkg`:

```sh
sudo dpkg -i SchoolBell_<version>_all.deb
sudo apt-get install -f
```

The package installs the application to `/usr/share/school-bell`, the launcher to `/usr/bin/school-bell`, and the desktop file and icon to the standard `/usr/share` locations. It depends on the system Python and PySide6 and does not bundle its own Python runtime.

Remove it with (user data in `~/.local/share/school-bell` is kept):

```sh
sudo apt remove school-bell
```

## ALT Linux (RPM)

Download `SchoolBell_<version>_noarch.rpm` from the [releases](https://github.com/otetswoo/python_schoolbell/releases) page and install it with `apt-get`:

```sh
sudo apt-get install -y -- "$(realpath SchoolBell_<version>_noarch.rpm)"
```

`-y` answers yes to the apt prompt. `--` ends option parsing, so the path is treated as a package file, not an option. `$(realpath …)` gives the full path to the local file; the command installs that file from disk and downloads nothing. If apt refuses to install an older package over a newer one, first confirm that a downgrade is intended, then add `-o APT::Get::allow-downgrade=true` to the same command. Do not add this option by default.

The package can also be built from source with `bash build_scripts/build_rpm.sh` (see [docs/building.md](building.md)). For RPM-based distributions with `dnf` or `zypper`, install the same package with the respective package manager.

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
chmod +x dist/SchoolBell_<version>_x86_64.AppImage
./dist/SchoolBell_<version>_x86_64.AppImage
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
