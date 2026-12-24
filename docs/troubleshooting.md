<p align="center"><a href="../README.md">← README</a> · <b>English</b> · <a href="ru/troubleshooting.md">Русский</a></p>

**On this page:** [Install](install.md) · [Usage](usage.md) · [Building](building.md)

# Troubleshooting

- **`ModuleNotFoundError: No module named 'PySide6'` or `'yaml'`.** Install dependencies: `python3 -m pip install PySide6 PyYAML` in a virtual environment, or the system packages from [docs/install.md](install.md#requirements).
- **The application does not start without a graphical session.** The PySide6 interface requires a graphical session (X11 or Wayland); running from a console without a display is not supported.
- **No sound.** Check the files selected in settings, volume levels and the presence of Qt Multimedia plugins and media libraries on the system (GStreamer/FFmpeg). For AppImage, verify playback on the target system.
- **The schedule fails to load or is displayed incorrectly.** Check the `schedule.yml` syntax. On a load error the application uses default values and prints a warning; restore valid YAML from a backup or through the editor.
- **Settings are corrupted.** The application tries to restore them from `preferences.yml.bak`. If no backup exists, rename or remove the corrupted `preferences.yml` (keep a copy first); the application will create default settings.
- **Settings or the log are not saved.** Check permissions on the data directory (`~/.local/share/school-bell/` or `$XDG_DATA_HOME/school-bell/`) and free disk space.
- **The window closed but the process is still running.** The “Stay in tray” option was chosen when closing the window; open the system tray icon menu and select “Show” or “Exit”.
- **Autostart does not work.** Use an absolute path to `python3` and `school_bell.py` (or the installed `school-bell`) in the `.desktop` file and increase `X-GNOME-Autostart-Delay`; verify the command runs manually. See [docs/install.md](install.md#autostart).
- **AppImage does not start.** Check that FUSE is available or run with `APPIMAGE_EXTRACT_AND_RUN=1`; on older distributions a glibc error is possible — rebuild the AppImage in an environment with an older glibc.
- **The RPM does not install with apt-get.** Make sure the package path is absolute and goes after `--`, and that the build finished without errors (`dist/SchoolBell_<version>_noarch.rpm` exists). If apt reports a downgrade, confirm that an older version is intended before adding `-o APT::Get::allow-downgrade=true`. See [docs/install.md](install.md#alt-linux-rpm).
- **Windows is not supported.** The project targets Linux only; Windows build scripts have been removed.

Related: [install](install.md) · [usage](usage.md) · [building](building.md) · [README](../README.md)
