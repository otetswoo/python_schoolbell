<p align="center"><a href="../README.md">← README</a> · <b>English</b> · <a href="ru/building.md">Русский</a></p>

**On this page:** [Install](install.md) · [Usage](usage.md) · [Troubleshooting](troubleshooting.md)

# Building packages for Linux

Only Linux is supported: DEB, RPM and AppImage. Windows build scripts have been removed.

Project features and installation are described in the [README](../README.md). Overview of third-party components and resources is in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md). The project license is MIT; the full text is in [LICENSE](../LICENSE). Build scripts include the root `LICENSE` in DEB, RPM and AppImage.

The application version is read from `src/config.py` (`VERSION`). All Linux packages are built into `dist/` and contain no user settings, logs, music or other local files.

```
dist/
├── SchoolBell_<version>_all.deb
├── SchoolBell_<version>_noarch.rpm
└── SchoolBell_<version>_x86_64.AppImage
```

Shared functions are in `build_scripts/build_common.sh`: version detection, copying only application resources, creating the `.desktop` file and installing the icon. Scripts can be started from any directory; they find the project root themselves.

## User data

Packages do not contain `preferences.yml`, `logs/`, `music/` and do not change user settings during installation or upgrade. The installed application stores data in:

```
$XDG_DATA_HOME/school-bell/   (if XDG_DATA_HOME is set)
~/.local/share/school-bell/  (by default)
```

Inside, `preferences.yml`, `schedule.yml`, `music/` and `logs/` are created. Default sounds and the schedule remain in the application's read-only directory.

## 1. DEB (Debian/Ubuntu)

### Build tools

```bash
sudo apt-get update
sudo apt-get install -y dpkg-dev fakeroot desktop-file-utils
```

For checking the package, `lintian` and a clean Debian/Ubuntu virtual machine are useful.

### Build

```bash
cd /path/to/python_schoolbell
bash build_scripts/build_deb.sh
```

Result: `dist/SchoolBell_<version>_all.deb`.

The package installs to `/usr/share/school-bell`, the launcher to `/usr/bin/school-bell`, and the desktop file and icon to the standard `/usr/share` directories.

### Debian dependencies

`python3`, `python3-pyside6.qtcore`, `python3-pyside6.qtgui`, `python3-pyside6.qtwidgets`, `python3-pyside6.qtmultimedia`, `python3-yaml`.

### Check

```bash
dpkg-deb -I dist/SchoolBell_<version>_all.deb
dpkg-deb -c dist/SchoolBell_<version>_all.deb
sudo dpkg -i dist/SchoolBell_<version>_all.deb
sudo apt-get install -f
school-bell
```

Removal: `sudo apt remove school-bell`. User data in `~/.local/share/school-bell` is not deleted on removal.

## 2. RPM (ALT Linux)

### Build tools

On ALT Linux:

```bash
sudo apt-get install -y rpm-build
```

`rpmbuild` must be available in `PATH`. The build is performed by a regular user; root is not required.

### Build

```bash
cd /path/to/python_schoolbell
bash build_scripts/build_rpm.sh
```

The script creates a clean tar archive without `preferences.yml`, `logs/`, `music/`, `build/` and `.git`, then runs `rpmbuild`. Result: `dist/SchoolBell_<version>_noarch.rpm`.

### ALT Linux dependencies

- `python3`
- `python3-module-pyside6` — includes the Qt Multimedia Python module and pulls in the Qt 6 system libraries.
- `python3-module-yaml`

For Fedora/RHEL builds, the spec automatically selects other names: `python3-pyside6` and `python3-pyyaml`. This does not guarantee an identical set of Qt plugins; a Fedora package must be checked separately.

### Check and install

```bash
rpm -qip dist/SchoolBell_<version>_noarch.rpm
rpm -qlp dist/SchoolBell_<version>_noarch.rpm
sudo apt-get install -y -- "$(realpath dist/SchoolBell_<version>_noarch.rpm)"
school-bell
```

`-y` answers yes to apt's prompt; `--` ends option parsing so the package path is treated as a file; `$(realpath …)` gives the full path to the local RPM. If the package is older than the installed version and a downgrade is intended, first confirm it, then add `-o APT::Get::allow-downgrade=true`. Do not add this option by default.

Removal: `sudo apt-get remove school-bell`. User settings are not part of the RPM and are not affected when the package is removed.

## 3. AppImage

AppImage is built with PyInstaller in `onedir` mode. It bundles the Python runtime, PySide6, Qt libraries, Qt plugins (including `plugins/multimedia` and `plugins/platforms`), sounds, the schedule and the icon.

### Build tools

```bash
python3 -m pip install --user pyinstaller
```

`appimagetool` must also be in `PATH` or set in the `APPIMAGETOOL` variable. `desktop-file-validate` and ImageMagick are desirable but optional.

### Build

```bash
cd /path/to/python_schoolbell
bash build_scripts/build_appimage.sh
```

Result: `dist/SchoolBell_<version>_x86_64.AppImage`.

If `appimagetool` is not found, the script stops with an error but leaves a prepared AppDir in `build/appimage/AppDir`. This allows checking the packaging before installing an additional tool.

### Check

```bash
chmod +x dist/SchoolBell_<version>_x86_64.AppImage
./dist/SchoolBell_<version>_x86_64.AppImage
```

Launch must work from any directory, without installation and without root. AppImage uses the user data directory and does not write settings inside the mounted image.

### AppImage limitations

- AppImage is not universally compatible with any glibc. Build it in an environment with a sufficiently old glibc (for example, in a container with an old Debian/Ubuntu), otherwise an error loading on older distributions is possible.
- FUSE is not always available. To check without FUSE, extract the image (`--appimage-extract`) or use `APPIMAGE_EXTRACT_AND_RUN=1`.
- Qt Multimedia uses system FFmpeg/GStreamer libraries bundled by PyInstaller. Verify playback on the target system.
- Wayland/X11 plugins and themes depend on the environment; basic `platforms/libqxcb.so` and `libqwayland.so` are included.

## General checks

```bash
python3 -m compileall -q school_bell.py src tests
python3 -m unittest discover -s tests -v
desktop-file-validate build/appimage/AppDir/school-bell.desktop
```

Check that packages contain no user files:

```bash
dpkg-deb -c dist/SchoolBell_<version>_all.deb | grep -E 'preferences|logs|/music/'
rpm -qlp dist/SchoolBell_<version>_noarch.rpm | grep -E 'preferences|logs|/music/'
```

Both commands must find no matches.

General contribution and check rules are in [CONTRIBUTING.md](../CONTRIBUTING.md).
