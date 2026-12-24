#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import datetime
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import yaml
from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import QApplication

import school_bell
import src.config_manager as config_manager_module
import src.event_logger as event_logger_module
from src.config import WEEK_DAYS_RU, WEEK_DAYS_SHORT, WEEK_DAYS_SHORT_EN


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class MainWindowRedesignTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])
        cls.app.setStyle("Fusion")

    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.schedule_path = self.root / "schedule.yml"
        shutil.copyfile(PROJECT_ROOT / "schedule.yml", self.schedule_path)
        self.logs_dir = self.root / "logs"
        self.prefs_path = self.root / "preferences.yml"
        preferences = {
            "bells": {"enabled": True},
            "music": {"enabled": True, "folders": []},
            "anthem": {"enabled": True},
            "announcements_enabled": True,
            "volumes": {
                "start": 30,
                "end": 30,
                "music": 20,
                "anthem": 50,
                "announcement": 50,
            },
        }
        self.prefs_path.write_text(
            yaml.safe_dump(preferences, allow_unicode=True), encoding="utf-8"
        )

        self.patches = [
            mock.patch.object(school_bell, "ensure_dirs", lambda: None),
            mock.patch.object(config_manager_module, "PREFERENCES_FILE", self.prefs_path),
            mock.patch.object(config_manager_module, "SCHEDULE_PATH", self.schedule_path),
            mock.patch.object(
                config_manager_module, "DEFAULT_SCHEDULE_PATH", self.schedule_path
            ),
            mock.patch.object(school_bell, "SCHEDULE_PATH", self.schedule_path),
            mock.patch.object(event_logger_module, "LOGS_DIR", self.logs_dir),
            mock.patch.object(
                school_bell.QSystemTrayIcon, "isSystemTrayAvailable", return_value=False
            ),
            mock.patch.dict(os.environ, {"SCHOOLBELL_THEME": "light"}),
        ]
        for patcher in self.patches:
            patcher.start()

        self.win = school_bell.SchoolBell()
        self.win.show()
        self.app.processEvents()

    def tearDown(self):
        try:
            self.win.force_quit = True
            self.win._cleanup_resources()
            self.win.close()
            self.win.deleteLater()
            self.app.processEvents()
        except Exception:
            pass
        for patcher in reversed(self.patches):
            patcher.stop()
        self.tempdir.cleanup()

    def _rect_in_window(self, widget):
        point = widget.mapTo(self.win, QPoint(0, 0))
        return QRect(point.x(), point.y(), widget.width(), widget.height())

    def test_51_registry_elements_and_shortcuts_preserved(self):
        win = self.win

        self.assertTrue(win.windowTitle())
        self.assertTrue(win.menuFile.title())
        self.assertTrue(win.menuSettings.title())
        self.assertTrue(win.menuHelp.title())

        file_actions = [
            win.actionLoad,
            win.actionSave,
            win.actionImportSettings,
            win.actionExportSettings,
            win.actionExit,
        ]
        settings_actions = [
            win.actionSounds,
            win.actionMusic,
            win.actionAnthem,
            win.actionAnnouncement,
            win.actionHolidays,
            win.actionEditDay,
            win.actionTemplates,
            win.actionLog,
        ]
        for action in file_actions:
            self.assertIn(action, win.menuFile.actions())
        for action in settings_actions:
            self.assertIn(action, win.menuSettings.actions())
        self.assertIn(win.actionLocaleRu, win.menuLanguage.actions())
        self.assertIn(win.actionLocaleEn, win.menuLanguage.actions())
        self.assertIn(win.actionAbout, win.menuHelp.actions())

        shortcuts = {
            win.actionLoad: "Ctrl+O",
            win.actionSave: "Ctrl+S",
            win.actionImportSettings: "Ctrl+I",
            win.actionExportSettings: "Ctrl+E",
            win.actionExit: "Ctrl+Q",
            win.actionToday: "Ctrl+T",
        }
        for action, shortcut in shortcuts.items():
            self.assertEqual(action.shortcut(), QKeySequence(shortcut))
        self.assertIn(win.actionToday, win.actions())

        self.assertEqual(set(win.day_buttons), set(WEEK_DAYS_RU))
        self.assertEqual(len(win.day_buttons), 7)
        for button in win.day_buttons.values():
            self.assertTrue(button.isCheckable())
            self.assertTrue(button.isVisible())

        self.assertTrue(win.today_btn.text())
        self.assertTrue(win.holidayIndicator.text())
        self.assertTrue(win.today_btn.isVisible())
        self.assertTrue(win.holidayIndicator.isVisible())

        self.assertEqual(win.scheduleTable.columnCount(), 3)
        self.assertEqual(win.scheduleTable.rowCount(), 10)
        self.assertEqual(
            [win.scheduleTable.horizontalHeaderItem(i).text() for i in range(3)],
            ["Начало", "Конец", "Перемена"],
        )

        checkbox_attrs = (
            "bells_checkbox",
            "music_checkbox",
            "anthem_checkbox",
            "announcement_checkbox",
        )
        for attr in checkbox_attrs:
            checkbox = getattr(win, attr)
            self.assertTrue(checkbox.isChecked())
            self.assertTrue(checkbox.isVisible())

        expected_volumes = {
            "bell": 30,
            "music": 20,
            "anthem": 50,
            "announcement": 50,
        }
        for volume_type, value in expected_volumes.items():
            control = win.volume_controls[volume_type]
            self.assertEqual(control.slider.orientation(), Qt.Horizontal)
            self.assertEqual(control.slider.value(), value)
            self.assertEqual(control.value_label.text(), f"{value}%")
            self.assertTrue(control.isVisible())

        self.assertIn("Звонок", win.bell_btn.text())
        self.assertIn("Музыка", win.music_btn.text())
        self.assertIn("Гимн", win.anthem_btn.text())
        self.assertIn("Объявление", win.announcement_btn.text())
        self.assertIn("Стоп", win.stop_btn.text())
        for button in (
            win.bell_btn,
            win.music_btn,
            win.anthem_btn,
            win.announcement_btn,
            win.stop_btn,
        ):
            self.assertTrue(button.isVisible())

        self.assertEqual(win.trackLabel.text(), "")
        self.assertFalse(win.trackLabel.isVisible())
        self.assertEqual(win.musicTimeLabel.text(), "0:00 / 0:00")
        self.assertTrue(win.musicProgress.isVisible())
        self.assertTrue(win.statusLabel.isVisible())
        self.assertIn("Сегодня", win.statusLabel.text())

        # Все уровни 2–3 нижних элементов доступны без вкладок и скрытых групп.
        for widget in (
            win.today_btn,
            win.holidayIndicator,
            win.scheduleTable,
            win.volumeGroup,
            win.bell_btn,
            win.music_btn,
            win.anthem_btn,
            win.announcement_btn,
            win.stop_btn,
            win.musicProgress,
            win.musicTimeLabel,
            win.statusLabel,
        ):
            self.assertTrue(widget.isVisible())

    def test_theme_switch_and_contrast_tokens(self):
        win = self.win
        self.assertEqual(win.current_theme, "light")
        self.assertTrue(win.actionThemeLight.isChecked())
        self.assertTrue(win.actionThemeDark.isCheckable())
        self.assertTrue(win.menuTheme.actions())
        self.assertIn(win.menuTheme.menuAction(), win.menuSettings.actions())

        light_bg = win.scheduleTable.item(0, 0).background().color().name()
        light_fg = win.scheduleTable.item(0, 0).foreground().color().name()

        win.actionThemeDark.trigger()
        self.app.processEvents()
        self.assertEqual(win.current_theme, "dark")
        self.assertTrue(win.actionThemeDark.isChecked())
        self.assertFalse(win.actionThemeLight.isChecked())
        self.assertEqual(
            win.centralWidget().palette().window().color().name(), "#161a20"
        )
        self.assertIn("#161a20", win.centralWidget().styleSheet())
        self.assertIn("#1e242c", win.centralWidget().styleSheet())
        self.assertEqual(win.scheduleTable.item(0, 0).foreground().color().name(), "#e8edf4")
        self.assertNotEqual(win.scheduleTable.item(0, 0).background().color().name(), light_bg)
        self.assertNotEqual(win.scheduleTable.item(0, 0).foreground().color().name(), light_fg)

        win.actionThemeLight.trigger()
        self.app.processEvents()
        self.assertEqual(win.current_theme, "light")
        self.assertTrue(win.actionThemeLight.isChecked())
        self.assertEqual(win.scheduleTable.item(0, 0).foreground().color().name(), light_fg)
        self.assertEqual(win.scheduleTable.item(0, 0).background().color().name(), light_bg)

        win.set_theme("unknown")
        self.assertEqual(win.current_theme, "light")

    def test_day_navigation_today_and_variant_switch(self):
        win = self.win
        today_index = datetime.date.today().weekday()
        win.today_btn.click()
        self.app.processEvents()
        self.assertEqual(win.current_day, WEEK_DAYS_RU[today_index])
        self.assertTrue(win.day_buttons[win.current_day].isChecked())

        win.day_buttons["Среда"].click()
        self.app.processEvents()
        self.assertEqual(win.current_day, "Среда")
        self.assertTrue(win.day_buttons["Среда"].isChecked())
        self.assertEqual(
            win.scheduleTable.rowCount(),
            len(win.schedule_variants["wednesday"]["usual"]),
        )

        before_variant = win.day_variants["Среда"]
        win.on_day_clicked("Среда")
        self.app.processEvents()
        self.assertNotEqual(win.day_variants["Среда"], before_variant)
        self.assertTrue(self.prefs_path.exists())
        saved = yaml.safe_load(self.prefs_path.read_text(encoding="utf-8"))
        self.assertIn("variants", saved)

        win._holidays_active = True
        win._update_holiday_indicator()
        self.assertEqual(win.holidayIndicator.property("active"), "true")
        self.assertTrue(win.holidayIndicator.toolTip())
        win._holidays_active = False
        win._update_holiday_indicator()
        self.assertEqual(win.holidayIndicator.property("active"), "false")

    def test_volume_channels_and_signals(self):
        win = self.win
        channels = (
            ("bell", "bells_checkbox", "bells_enabled", "start", "end"),
            ("music", "music_checkbox", "music_enabled", "music", None),
            ("anthem", "anthem_checkbox", "anthem_enabled", "anthem", None),
            ("announcement", "announcement_checkbox", "announcement_enabled", "announcement", None),
        )
        for volume_type, checkbox_attr, flag_attr, config_key, extra_key in channels:
            checkbox = getattr(win, checkbox_attr)
            control = win.volume_controls[volume_type]

            control.set_value(65)
            self.app.processEvents()
            self.assertEqual(control.slider.value(), 65)
            self.assertEqual(control.value_label.text(), "65%")
            self.assertEqual(win.config.get_volume(config_key), 65)
            if extra_key:
                self.assertEqual(win.config.get_volume(extra_key), 65)

            checkbox.setChecked(False)
            self.app.processEvents()
            self.assertFalse(getattr(win, flag_attr))
            self.assertEqual(control.property("active"), "false")

            checkbox.setChecked(True)
            self.app.processEvents()
            self.assertTrue(getattr(win, flag_attr))
            self.assertEqual(control.property("active"), "true")

    def test_manual_launch_progress_track_and_stop(self):
        win = self.win
        sound_path = str(self.root / "sound.wav")
        Path(sound_path).write_bytes(b"")
        audio_path = self.root / "track.mp3"
        audio_path.write_bytes(b"")

        with mock.patch.object(win.sound_player, "stop_all") as stop_all, \
                mock.patch.object(win.sound_player, "play", return_value=True) as play, \
                mock.patch.object(win.sound_player, "play_music", return_value=True) as play_music, \
                mock.patch.object(win.sound_player, "is_playing", return_value=False):
            win._get_sound_path = lambda kind: sound_path
            win.bell_btn.click()
            self.assertTrue(play.called)
            self.assertIn("Звонок", win.statusLabel.text())

            win.config.preferences.setdefault("music", {})["folders"] = [str(self.root)]
            win.music_player.set_music_folders = lambda folders: True
            win.music_player.set_selected_tracks = lambda tracks: None
            win.music_player.can_play = lambda: True
            win.music_player.get_next_track = lambda: audio_path
            win.music_player.mark_played = lambda: None
            win.music_btn.click()
            self.assertTrue(play_music.called)
            self.assertEqual(win.current_playing_track, str(audio_path))
            win.update_ui()
            self.assertTrue(win.trackLabel.isVisible())
            self.assertIn("track.mp3", win.trackLabel.text())

            anthem_path = self.root / "anthem.mp3"
            anthem_path.write_bytes(b"")
            win.config.preferences.setdefault("anthem", {})["file"] = str(anthem_path)
            play.reset_mock()
            win.anthem_btn.click()
            self.assertTrue(play.called)
            self.assertIn("Гимн", win.statusLabel.text())

            announcement_path = self.root / "announcement.mp3"
            announcement_path.write_bytes(b"")
            win.config.preferences["announcements"] = [{
                "file": str(announcement_path),
                "enabled": True,
                "played": False,
                "time": "09:00",
            }]
            play.reset_mock()
            win.announcement_btn.click()
            self.assertTrue(play.called)
            self.assertIn("Объявление", win.statusLabel.text())
            self.assertTrue(stop_all.called)

        with mock.patch.object(win.sound_player, "is_playing", return_value=True), \
                mock.patch.object(win.sound_player, "position_ms", return_value=5000), \
                mock.patch.object(win.sound_player, "duration_ms", return_value=10000):
            win._update_playback_progress()
            self.assertEqual(win.musicTimeLabel.text(), "0:05 / 0:10")
            self.assertEqual(win.musicProgress.value(), 5000)

        win.current_playing_track = str(audio_path)
        with mock.patch.object(win.sound_player, "stop_all") as stop_all:
            win.stop_btn.click()
            self.assertTrue(stop_all.called)
            self.assertIsNone(win.current_playing_track)
            self.assertIn("Стоп", win.statusLabel.text())

    def test_countdown_uses_existing_update_mechanism_and_localization(self):
        win = self.win
        win.update_ui()
        self.assertTrue(win.countdown_label.text())
        self.assertTrue(win.countdown_label.text() in win.windowTitle())
        self.assertEqual(win.ui_timer.interval(), 1000)

        win.set_locale("en")
        self.app.processEvents()
        self.assertEqual(win.header_title.text(), "School Bell")
        self.assertEqual(win.schedule_card_title.text(), "Bell schedule")
        self.assertEqual(win.playback_card_title.text(), "Manual launch")
        self.assertEqual(win.menuTheme.title(), "Theme")
        self.assertEqual(win.actionThemeDark.text(), "Dark")
        self.assertEqual(win.music_checkbox.toolTip(), "Break Music")

        win.set_locale("ru")
        self.app.processEvents()
        self.assertEqual(win.header_title.text(), "Школьные звонки")
        self.assertEqual(win.schedule_card_title.text(), "Расписание звонков")
        self.assertEqual(win.playback_card_title.text(), "Ручной запуск")
        self.assertEqual(win.menuTheme.title(), "Тема")

    def test_required_sizes_in_both_themes(self):
        win = self.win
        sizes = [(640, 600), (800, 600), (1280, 720), (1440, 900)]
        key_widgets = (
            "header_title",
            "countdown_label",
            "days_container",
            "today_btn",
            "holidayIndicator",
            "schedule_card_title",
            "scheduleTable",
            "volumeGroup",
            "playback_card_title",
            "bell_btn",
            "music_btn",
            "anthem_btn",
            "announcement_btn",
            "stop_btn",
            "musicProgress",
            "musicTimeLabel",
            "statusLabel",
        )
        cards = ("schedule_card", "volumeGroup", "playback_card", "status_bar")

        for theme in ("light", "dark"):
            win.set_theme(theme)
            for width, height in sizes:
                win.resize(width, height)
                self.app.processEvents()
                self.assertEqual(win.minimumWidth(), 640)
                self.assertEqual(win.minimumHeight(), 600)
                window_rect = QRect(0, 0, win.width(), win.height())

                for name in key_widgets:
                    widget = getattr(win, name)
                    self.assertTrue(widget.isVisible(), f"{theme} {width}x{height}: {name}")
                    rect = self._rect_in_window(widget)
                    self.assertTrue(
                        window_rect.contains(rect),
                        f"{theme} {width}x{height}: {name} вне окна {rect}",
                    )
                    hint = widget.sizeHint()
                    self.assertGreaterEqual(
                        rect.width() + 1,
                        min(hint.width(), widget.minimumWidth()),
                        f"{theme} {width}x{height}: {name} обрезан по ширине",
                    )

                card_rects = {
                    name: self._rect_in_window(getattr(win, name)) for name in cards
                }
                for index, first in enumerate(cards):
                    for second in cards[index + 1:]:
                        self.assertFalse(
                            card_rects[first].intersects(card_rects[second]),
                            f"{theme} {width}x{height}: пересечение {first} и {second}",
                        )

                visible_rows = (
                    win.scheduleTable.viewport().height()
                    // max(1, win.scheduleTable.verticalHeader().defaultSectionSize())
                )
                self.assertGreaterEqual(visible_rows, 5)
                self.assertGreaterEqual(win.scheduleTable.viewport().height(), 120)


if __name__ == "__main__":
    unittest.main()
