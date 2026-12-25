<p align="center"><a href="../README.md">← README</a> · <b>English</b> · <a href="ru/usage.md">Русский</a></p>

**On this page:** [Install](install.md) · [Building](building.md) · [Troubleshooting](troubleshooting.md)

# Usage

The installed package is started from the application menu or with the `school-bell` command. Running from the source tree uses `python3 school_bell.py`. The application has no command-line flags.

<p align="center">
  <img src="images/main-window.png" width="360" alt="School Bell main window: schedule table, weekday buttons, volume controls and playback buttons">
</p>

## First launch

After the first launch, open the “Settings” menu and configure the required parameters:

1. **Bell melodies** — select the start-of-lesson and end-of-lesson sound files.
2. **Break music** — add one or more folders, uncheck unwanted tracks if necessary and configure the delay and volume.
3. **Anthem** — select the file, weekday, time and volume.
4. **Announcements** — add a one-time announcement by date or a recurring one by weekday.
5. **Holiday schedule** — add periods and choose the mode: automatic, force on or force off.
6. **Edit day** — change the selected day's schedule.
7. **Template editor** — configure the shared regular and shortened schedules.
8. Save the schedule with “File → Save schedule” or `Ctrl+S`.

## Main window

- **Weekday buttons** at the top. A left click selects the day; a right click cycles the variant: regular schedule → shortened → no classes.
- **Left panel:** “Today” and the “Holidays” status button.
- **Schedule table:** lesson start, lesson end and break duration; the current lesson and next bell are highlighted.
- **Volume panel:** separate sliders and automatic playback switches for bells, music, anthem and announcements.
- **Bottom buttons:** manual bell, music, anthem, announcement and shared stop.
- **Current track line** and **progress bar** for any playing sound.
- **Status bar:** current date, lesson or break, service messages.

Typical actions:

- to edit the schedule, select a day and open “Settings → Edit day”;
- to change a shared template, use “Settings → Template editor”;
- to test sound, press the corresponding button in the bottom part of the window;
- to stop any sound, press “Stop”;
- to minimize the application to the tray, close the window and choose “Stay in tray”.

## Keyboard shortcuts

| Key | Action |
|---|---|
| `Ctrl+O` | Load schedule |
| `Ctrl+S` | Save schedule |
| `Ctrl+E` | Export all settings |
| `Ctrl+I` | Import all settings |
| `Ctrl+T` | Go to the current day |
| `Ctrl+Q` | Exit |

## Schedule and templates

- Two templates — regular and shortened; each weekday uses a template or the “no classes” option.
- The day editor adds, edits, deletes and sorts lessons, moves them up and down, and copies the schedule from a template or another day.
- The template editor has separate tabs for the regular and shortened variants.
- The schedule table shows lesson start and end times and break duration. The current lesson and the next bell are highlighted, and a countdown is shown in the window title and tray tooltip.
- The table switches to the current day when the calendar date changes, including after the computer wakes from sleep.

## Playback

- **Automatic bells:** start-of-lesson and end-of-lesson bells according to the current day's schedule, separate sound files and volume, manual launch from the main window, and protection against repeated triggering of the same event.
- **Break music:** several music folders at once, including nested folders; random track selection; excluding individual tracks and folders; start delay after the bell from 0 to 10 minutes; tracks are not repeated during the day until all available tracks are used; separate volume and manual launch.
- **Anthem:** a separate audio file, weekday and time selection for automatic playback, separate volume and manual launch.
- **Announcements:** a list of announcements with individual enable/disable switches; one-time announcements by date and recurring announcements by weekday; statuses “pending”, “played”, “disabled”, “recurring”, “date passed”; separate volume and manual selection.
- **Holiday mode:** a list of periods with start and end dates (both boundary dates are included); modes “Automatic”, “Force on” and “Force off”; a “Holidays” status button on the main screen; during holidays automatic bells, anthem, announcements and music do not start, automatically started music stops; events missed during holidays do not start after they end.
- **Playback control:** a shared progress bar for bells, music, anthem and announcements; four independent volume controls; manual launch buttons and a shared stop button.

## Settings, export and import

Settings and schedules are stored in YAML. Full export and import of all settings are available from the menu and via `Ctrl+E` and `Ctrl+I`. When settings are saved, a `preferences.yml.bak` backup is created next to `preferences.yml`; if reading `preferences.yml` fails, the application tries to restore settings from the backup.

- Running from the project directory: `preferences.yml`, `schedule.yml`, `music/` and `logs/` are next to `school_bell.py`.
- Installed version: `$XDG_DATA_HOME/school-bell/` or, by default, `~/.local/share/school-bell/`.

`preferences.yml` and `preferences.yml.bak` are local files and are not tracked by Git.

## Service features

- System tray menu: “Show”, “Today”, “Exit”.
- Event log for recent days with an error filter.
- Interface language: Russian and English for the main interface; some service dialogs still contain Russian-only labels.
- No command-line options are implemented.

## Language and authoring notes

The project license is MIT; see [LICENSE](../LICENSE). Author and maintainer: Vladimir Kalyuzhin ([otetswoo](https://github.com/otetswoo)). The Git history contains 64 commits authored and committed by `qwen.ai[bot] <qwenlm-intl@service.alibaba.com>` on branches `main`, `beta` and tags `1.0.4`, `1.0.5`; see [AUTHORS.md](../AUTHORS.md) for details. Third-party components and resources with unverified origin are listed in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).
