#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import datetime
from copy import deepcopy
from pathlib import Path
import platform
from string import Template

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QLabel, QMenu, QFileDialog, QMessageBox,
    QHeaderView, QDialog, QListWidget, QListWidgetItem, QCheckBox,
    QGroupBox, QSystemTrayIcon,
    QFrame, QProgressBar, QSizePolicy,
)
from PySide6.QtGui import (
    QColor, QFont, QKeySequence, QIcon, QAction, QActionGroup,
    QPixmap, QPalette, QPainter,
)
from PySide6.QtCore import Qt, QTimer

from src.config import (
    WEEK_DAYS, WEEK_DAYS_RU, WEEK_DAYS_SHORT, WEEK_DAYS_SHORT_EN, VERSION,
    DEFAULT_SCHEDULE, SCHEDULE_PATH, ensure_dirs
)
from src.config_manager import ConfigManager
from src.sound_player import SoundPlayer
from src.music_player import MusicPlayer
from src.music_settings_dialog import MusicSettingsDialog
from src.bell_settings_dialog import BellSettingsDialog
from src.schedule_editor_dialog import ScheduleEditorDialog
from src.gui.localization import LOCALIZATION
from src.gui.theme import apply_application_theme
from src import autostart
from src.event_logger import EventLogger
from src.volume_control import VolumeControl

# Version of the application
APP_VERSION = VERSION

COLOR_CURRENT_LIGHT = QColor("#c8e6c9")
COLOR_SOON_LIGHT = QColor("#fff9c4")
COLOR_NORMAL_LIGHT = QColor("#ffffff")
PLAYBACK_TRIGGER_WINDOW_SECONDS = 60
APP_ID = "school-bell"
APP_ICON_NAME = APP_ID
APP_ICON_PATH = Path(__file__).resolve().parent / "src" / "school_bell.png"
FALLBACK_ICON_SIZES = (16, 24, 32, 48, 64, 128)


def _make_scaled_icon(source, sizes=FALLBACK_ICON_SIZES):
    """Собирает квадратную многомасштабную иконку из исходного PNG без изменения дизайна."""
    icon = QIcon()
    for size in sizes:
        scaled = source.scaled(
            size, size, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        canvas = QPixmap(size, size)
        canvas.fill(Qt.transparent)
        painter = QPainter(canvas)
        painter.drawPixmap(
            (size - scaled.width()) // 2,
            (size - scaled.height()) // 2,
            scaled,
        )
        painter.end()
        icon.addPixmap(canvas)
    return icon


def load_app_icon():
    """Возвращает установленную системную иконку, а для запуска из исходников — fallback."""
    theme_icon = QIcon.fromTheme(APP_ICON_NAME)
    if not theme_icon.isNull():
        return theme_icon
    if APP_ICON_PATH.exists():
        source = QPixmap(str(APP_ICON_PATH))
        if not source.isNull():
            return _make_scaled_icon(source)
    return QIcon()

THEME_LIGHT = "light"
THEME_DARK = "dark"

THEMES = {
    THEME_LIGHT: {
        "window": "#f3f5f8",
        "surface": "#ffffff",
        "surface_alt": "#f7f9fb",
        "border": "#cfd6df",
        "border_soft": "#e4e9ef",
        "text": "#1b2531",
        "muted": "#5d6a7a",
        "disabled": "#9aa5b4",
        "accent": "#2563eb",
        "accent_hover": "#1d4fc4",
        "accent_text": "#ffffff",
        "accent_soft": "#e8f0fe",
        "accent_line": "#9dbaf5",
        "danger": "#dc3f3f",
        "danger_hover": "#c73333",
        "danger_text": "#ffffff",
        "danger_soft": "#fff3f3",
        "table_current": "#e8f0fe",
        "table_soon": "#fff7d6",
        "table_normal": "#ffffff",
        "menu_bg": "#ffffff",
        "tooltip_bg": "#1b2531",
        "tooltip_text": "#ffffff",
    },
    THEME_DARK: {
        "window": "#161a20",
        "surface": "#1e242c",
        "surface_alt": "#252c35",
        "border": "#3a4350",
        "border_soft": "#2e3641",
        "text": "#e8edf4",
        "muted": "#9aa7b8",
        "disabled": "#66717f",
        "accent": "#6ea8ff",
        "accent_hover": "#8ab9ff",
        "accent_text": "#10213d",
        "accent_soft": "#1d3557",
        "accent_line": "#4a77c2",
        "danger": "#e05252",
        "danger_hover": "#f06464",
        "danger_text": "#ffffff",
        "danger_soft": "#4a2020",
        "table_current": "#1d3557",
        "table_soon": "#3a3320",
        "table_normal": "#1e242c",
        "menu_bg": "#1e242c",
        "tooltip_bg": "#e8edf4",
        "tooltip_text": "#161a20",
    },
}

CENTRAL_QSS_TEMPLATE = Template("""
QWidget#centralWidget {
    background-color: $window;
    color: $text;
}
QFrame#headerBar { background: transparent; border: none; }
QLabel#appLogo { background: transparent; }
QLabel#headerTitle { color: $text; font-size: 14px; font-weight: 600; }
QLabel#countdownLabel {
    background-color: $accent_soft;
    color: $accent;
    border-radius: 10px;
    padding: 3px 10px;
    font-size: 12.5px;
    font-weight: 600;
}
QFrame#navRow { background: transparent; }
QWidget#daysContainer {
    background-color: $surface_alt;
    border: 1px solid $border_soft;
    border-radius: 8px;
}
QPushButton#dayButton {
    background: transparent;
    border: none;
    border-radius: 5px;
    padding: 2px 8px;
    color: $text;
    font-size: 12px;
}
QPushButton#dayButton:hover { background-color: $border_soft; }
QPushButton#dayButton:checked {
    background-color: $accent;
    color: $accent_text;
    font-weight: 600;
}
QPushButton#dayButton[weekend="true"] { color: $muted; }
QPushButton#dayButton[weekend="true"]:checked { color: $accent_text; }
QPushButton#todayButton, QPushButton#holidayButton {
    background-color: $surface;
    color: $text;
    border: 1px solid $border_soft;
    border-radius: 7px;
    padding: 0 10px;
    font-size: 12px;
}
QPushButton#todayButton:hover, QPushButton#holidayButton:hover {
    background-color: $surface_alt;
}
QPushButton#holidayButton[active="true"] {
    background-color: $danger;
    color: $danger_text;
    border-color: $danger;
}
QPushButton#holidayButton[active="true"]:hover { background-color: $danger_hover; }
QPushButton#holidayButton[active="false"] { color: $muted; }
QFrame#cardSchedule, QFrame#cardPlayback {
    background-color: $surface;
    border: 1px solid $border_soft;
    border-radius: 9px;
}
QGroupBox#volumeGroup {
    background-color: $surface;
    border: 1px solid $border_soft;
    border-radius: 9px;
    margin-top: 0px;
    padding: 18px 8px 6px 8px;
    color: $text;
    font-size: 12px;
    font-weight: 600;
}
QGroupBox#volumeGroup::title {
    subcontrol-origin: padding;
    subcontrol-position: top left;
    left: 10px;
    top: 5px;
    padding: 0 2px;
    color: $text;
    background: transparent;
}
QLabel#cardTitle { color: $text; font-size: 12px; font-weight: 600; }
QTableWidget#scheduleTable {
    background-color: $surface;
    alternate-background-color: $surface_alt;
    color: $text;
    border: 1px solid $border_soft;
    border-radius: 7px;
    gridline-color: $border_soft;
    font-size: 13px;
    selection-background-color: $accent_soft;
    selection-color: $text;
}
QTableWidget#scheduleTable::item { padding: 4px 8px; }
QWidget#centralWidget QHeaderView::section {
    background-color: $surface_alt;
    color: $muted;
    border: none;
    border-bottom: 1px solid $border_soft;
    padding: 5px 8px;
    font-size: 11.5px;
    font-weight: 600;
}
QWidget#centralWidget QHeaderView::section:vertical { padding: 2px 4px; }
QWidget#centralWidget QTableCornerButton::section {
    background-color: $surface_alt;
    border: none;
}
QWidget#centralWidget QCheckBox {
    color: $text;
    font-size: 11px;
    spacing: 4px;
}
QWidget#centralWidget #volumeControl { background: transparent; }
QWidget#centralWidget #volumeControl QLabel { color: $muted; font-size: 11px; }
QWidget#centralWidget #volumeControl[active="false"] QLabel { color: $disabled; }
QWidget#centralWidget QSlider { height: 16px; }
QWidget#centralWidget QSlider::groove:horizontal {
    height: 4px;
    background-color: $border_soft;
    border-radius: 2px;
}
QWidget#centralWidget QSlider::sub-page:horizontal {
    background-color: $accent;
    border-radius: 2px;
}
QWidget#centralWidget QSlider::add-page:horizontal {
    background-color: $border_soft;
    border-radius: 2px;
}
QWidget#centralWidget QSlider::handle:horizontal {
    width: 12px;
    margin: -5px 0;
    border-radius: 6px;
    background-color: $accent;
    border: 1px solid $accent;
}
QWidget#centralWidget #volumeControl[active="false"] QSlider::sub-page:horizontal {
    background-color: $disabled;
}
QWidget#centralWidget #volumeControl[active="false"] QSlider::handle:horizontal {
    background-color: $disabled;
    border-color: $disabled;
}
QPushButton#bellButton, QPushButton#musicButton, QPushButton#anthemButton, QPushButton#announcementButton {
    background-color: $surface_alt;
    color: $text;
    border: 1px solid $border;
    border-radius: 6px;
    padding: 0 8px;
    font-size: 12px;
}
QPushButton#bellButton:hover, QPushButton#musicButton:hover, QPushButton#anthemButton:hover, QPushButton#announcementButton:hover {
    background-color: $border_soft;
}
QPushButton#bellButton[playing="true"],
QPushButton#musicButton[playing="true"],
QPushButton#anthemButton[playing="true"],
QPushButton#announcementButton[playing="true"] {
    background-color: $accent;
    color: $accent_text;
    border-color: $accent;
}
QPushButton#bellButton[playing="true"]:hover,
QPushButton#musicButton[playing="true"]:hover,
QPushButton#anthemButton[playing="true"]:hover,
QPushButton#announcementButton[playing="true"]:hover {
    background-color: $accent_hover;
}
QPushButton#stopButton {
    background-color: $danger;
    color: $danger_text;
    border: 1px solid $danger;
    border-radius: 6px;
    padding: 0 10px;
    font-size: 12px;
    font-weight: 600;
}
QPushButton#stopButton:hover { background-color: $danger_hover; }
QLabel#trackLabel { color: $accent; font-size: 11px; padding: 0 2px; }
QLabel#timeLabel { color: $muted; font-size: 11px; }
QWidget#centralWidget QProgressBar {
    background-color: $border_soft;
    border: none;
    border-radius: 2px;
}
QWidget#centralWidget QProgressBar::chunk {
    background-color: $accent;
    border-radius: 2px;
}
QFrame#statusBar {
    background-color: $surface_alt;
    border: none;
    border-top: 1px solid $border_soft;
    border-radius: 0px;
}
QLabel#statusLabel {
    background: transparent;
    color: $muted;
    font-size: 11.5px;
    padding: 2px 0px;
}
""")

MENU_QSS_TEMPLATE = Template("""
QMenuBar#mainMenuBar {
    background-color: $surface;
    color: $text;
    border-bottom: 1px solid $border_soft;
    padding: 2px 4px;
}
QMenuBar#mainMenuBar::item {
    background: transparent;
    color: $text;
    padding: 4px 8px;
    border-radius: 4px;
}
QMenuBar#mainMenuBar::item:selected { background-color: $accent_soft; }
QMenu {
    background-color: $menu_bg;
    color: $text;
    border: 1px solid $border;
    padding: 4px;
}
QMenu::item { padding: 5px 18px 5px 10px; border-radius: 4px; }
QMenu::item:selected { background-color: $accent_soft; }
QMenu::separator { height: 1px; background-color: $border_soft; margin: 4px 6px; }
QMenu::indicator { width: 12px; height: 12px; }
""")



class AnnouncementSelectDialog(QDialog):
    """Диалог выбора объявления для экстренного запуска."""

    def __init__(self, parent, active_announcements):
        super().__init__(parent)
        self.locale = getattr(parent, "current_locale", "ru")
        self.tr_fn = parent.tr if parent is not None and hasattr(parent, "tr") else (
            lambda key, fallback=None: fallback if fallback is not None else key
        )
        self.setWindowTitle(self.tr_fn("select_announcement_title", "📢 Выберите объявление"))
        self.resize(500, 350)
        self.selected_index = None

        layout = QVBoxLayout()
        self.setLayout(layout)

        info = QLabel(self.tr_fn("select_announcement_info", "Выберите объявление для воспроизведения:"))
        info.setWordWrap(True)
        layout.addWidget(info)

        self.list_widget = QListWidget()
        self.list_widget.setSelectionMode(QListWidget.SingleSelection)

        day_names_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        day_names_all = WEEK_DAYS_RU if self.locale == "ru" else day_names_en
        for idx, ann in active_announcements:
            file_path = ann.get("file", "")
            file_name = file_path.split("/")[-1] if file_path else self.tr_fn("ann_not_selected", "(не выбран)")

            repeat_days = ann.get("repeat_days", [])
            date_str = ann.get("date", "")
            time_str = ann.get("time", "")

            if repeat_days:
                day_names = [
                    day_names_all[WEEK_DAYS.index(day)]
                    for day in repeat_days
                    if day in WEEK_DAYS
                ]
                type_text = self.tr_fn("ann_recurring_days", "🔄 Повторяется: {0}").format(", ".join(day_names))
            elif date_str:
                type_text = self.tr_fn("ann_one_time_date", "📅 Одноразовое ({0})").format(date_str)
            else:
                type_text = self.tr_fn("ann_unknown_type", "❓ Неизвестный тип")

            item_text = f"{file_name}\n   {type_text}, {self.tr_fn('ann_time_suffix', 'время: {0}').format(time_str)}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, idx)
            self.list_widget.addItem(item)

        self.list_widget.itemDoubleClicked.connect(self.on_item_double_clicked)
        layout.addWidget(self.list_widget)

        btn_layout = QHBoxLayout()
        btn_layout.addStretch()

        cancel_btn = QPushButton(self.tr_fn("btn_cancel", "Отмена"))
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addWidget(cancel_btn)

        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        btn_layout.addWidget(ok_btn)

        layout.addLayout(btn_layout)

        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)
    
    def on_item_double_clicked(self, item):
        """Обработчик двойного клика по элементу списка."""
        self.selected_index = item.data(Qt.UserRole)
        self.accept()
    
    def get_selected_index(self):
        """Возвращает индекс выбранного объявления."""
        if self.selected_index is not None:
            return self.selected_index
        
        # Если не было двойного клика, берем выделенный элемент
        current_item = self.list_widget.currentItem()
        if current_item:
            return current_item.data(Qt.UserRole)
        
        return None


class SchoolBell(QMainWindow):
    _BUTTON_CONFIG = {
        "bell":         ("btn_bell",         "🔔", "bells_enabled"),
        "music":        ("btn_music",        "🎵", "music_enabled"),
        "anthem":       ("btn_anthem",       "🎼", "anthem_enabled"),
        "announcement": ("btn_announcement", "📢", "announcement_enabled"),
    }

    def __init__(self):
        super().__init__()

        ensure_dirs()

        self.config = ConfigManager()
        self.config.load_schedule()
        self.config.load_preferences()

        self.current_locale = self.config.get_locale()
        theme_env = os.environ.get("SCHOOLBELL_THEME", THEME_LIGHT).strip().lower()
        self.current_theme = theme_env if theme_env in THEMES else THEME_LIGHT

        # Инициализация логгера (после ensure_dirs)
        self.logger = EventLogger()
        self.logger.log_event("info", "Application started")

        self.sound_player = SoundPlayer(logger=self.logger)
        self.music_player = MusicPlayer(sound_player=self.sound_player, logger=self.logger)
        # Устанавливаем callback для уведомления об окончании музыки
        self.music_player.is_music_playing_callback = self._on_music_finished

        self.schedule_variants = {}
        self.day_variants = {d: "usual" for d in WEEK_DAYS_RU}
        self.current_day = None
        self.current_variant = "usual"
        self.last_day = None  # Для отслеживания смены дня

        self.played_events = {}
        # Загружаем состояние звонков из настроек, по умолчанию True
        bells_prefs = self.config.preferences.get("bells", {})
        self.bells_enabled = bells_prefs.get("enabled", True)
        self.current_playing_track = None
        self.main_window_message = None
        self._music_auto_started = False
        self._holidays_active = None
        self._holidays_resume_time = None
        self._last_date = datetime.date.today()

        music_settings = self.config.get_music_settings()
        self.music_enabled = music_settings.get("enabled", False)

        anthem_settings = self.config.get_anthem_settings()
        self.anthem_enabled = anthem_settings.get("enabled", False)

        # Глобальный переключатель автозапуска объявлений работает независимо
        # от чекбоксов отдельных объявлений в настройках.
        self.announcement_enabled = self.config.preferences.get(
            "announcements_enabled",
            len(self.config.get_active_announcements()) > 0,
        )

        # Настройки системного трея
        self.tray_icon = None
        self.force_quit = False
        self.setup_tray_icon()

        self.init_ui()
        self.load_data()
        self.set_today_schedule()
        self.update_ui()

        self.ui_timer = QTimer()
        self.ui_timer.timeout.connect(self.update_ui)
        self.ui_timer.start(1000)

        self.bell_timer = QTimer()
        self.bell_timer.timeout.connect(self.check_bells)
        self.bell_timer.start(500)
        
        # Таймер для проверки окончания музыки
        self.music_check_timer = QTimer()
        self.music_check_timer.timeout.connect(self._check_music_status)
        self.music_check_timer.start(1000)

    def _check_music_status(self):
        """Проверяет, закончилась ли музыка на перемене."""
        self.music_player.check_music_finished()

    def _format_ms(self, milliseconds):
        """Форматирует миллисекунды в MM:SS."""
        total_seconds = max(0, int(milliseconds) // 1000)
        return f"{total_seconds // 60}:{total_seconds % 60:02d}"

    def _update_playback_progress(self):
        """Обновляет прогресс-бар для любого воспроизводимого звука."""
        if not hasattr(self, "musicProgress"):
            return

        if not self.sound_player.is_playing():
            self.musicProgress.setRange(0, 1)
            self.musicProgress.setValue(0)
            self.musicTimeLabel.setText("0:00 / 0:00")
            return

        position = self.sound_player.position_ms()
        duration = self.sound_player.duration_ms()
        if duration > 0:
            self.musicProgress.setRange(0, duration)
            self.musicProgress.setValue(min(position, duration))
            self.musicTimeLabel.setText(
                f"{self._format_ms(position)} / {self._format_ms(duration)}"
            )
        else:
            # Длительность ещё не известна или трек без корректной длительности.
            self.musicProgress.setRange(0, 1)
            self.musicProgress.setValue(0)
            self.musicTimeLabel.setText(f"{self._format_ms(position)} / --:--")

    def _update_playing_buttons(self):
        """Подсвечивает кнопку ручного запуска, пока звучит её уведомление."""
        if not hasattr(self, "bell_btn"):
            return
        sound_type = getattr(self.sound_player, "current_type", None)
        active_map = {
            self.bell_btn: sound_type in ("start", "end"),
            self.music_btn: sound_type == "music",
            self.anthem_btn: sound_type == "anthem",
            self.announcement_btn: sound_type == "announcement",
        }
        for button, is_active in active_map.items():
            value = "true" if is_active else "false"
            if button.property("playing") != value:
                button.setProperty("playing", value)
                button.style().unpolish(button)
                button.style().polish(button)
                button.update()

    def _refresh_holidays_state(self, force=False):
        """Пересчитывает фактическое состояние каникул по текущей дате."""
        previous = self._holidays_active
        active = self.config.is_holidays_active(datetime.date.today())
        changed = active != previous
        if force or changed:
            self._holidays_active = active
            self._update_holiday_indicator()
            if active:
                self._stop_auto_music_for_holidays()
        if changed:
            if previous and not active:
                # Не даём сработать событиям, пропущенным во время каникул.
                self._holidays_resume_time = datetime.datetime.now()
            self.logger.log_event(
                "info", f"Holidays mode: {'active' if active else 'inactive'}"
            )
        return active

    def _update_holiday_indicator(self):
        """Обновляет состояние индикатора каникул на главном экране."""
        if not hasattr(self, "holidayIndicator"):
            return
        active = bool(self._holidays_active)
        self.holidayIndicator.setText(self.tr("holidays_indicator", "🏖 Каникулы"))
        self.holidayIndicator.setProperty("active", "true" if active else "false")
        self.holidayIndicator.style().unpolish(self.holidayIndicator)
        self.holidayIndicator.style().polish(self.holidayIndicator)
        self.holidayIndicator.update()
        if active:
            self.holidayIndicator.setToolTip(
                self.tr("holidays_indicator_active", "Каникулы активны")
            )
        else:
            self.holidayIndicator.setToolTip(
                self.tr("holidays_indicator_inactive", "Каникулы неактивны")
            )

    def _stop_auto_music_for_holidays(self):
        """Останавливает только автоматически запущенную музыку."""
        if self._music_auto_started and self.sound_player.is_playing("music"):
            self.sound_player.stop_all()
            self.current_playing_track = None
            self._music_auto_started = False
            self.statusLabel.setText(
                self.tr("holidays_auto_music_stopped", "Каникулы: музыка остановлена")
            )
            self.logger.log_event("music", "Auto music stopped: holidays active")

    def _texts(self, locale=None):
        """Возвращает локализацию с fallback на русский.
        Результат кэшируется по ключу локали."""
        target = locale or self.current_locale
        if getattr(self, '_texts_cache_locale', None) != target:
            merged = LOCALIZATION.get("ru", {}).copy()
            merged.update(LOCALIZATION.get(target, {}))
            self._texts_cache = merged
            self._texts_cache_locale = target
        return self._texts_cache

    def tr(self, key, fallback=None):
        """Безопасно возвращает строку интерфейса без KeyError при старых настройках локализации."""
        return self._texts().get(key, fallback if fallback is not None else key)

    def init_ui(self):
        # Создаем интерфейс программно, сохраняя существующие виджеты и обработчики.
        self.setWindowTitle(self.tr("app_title"))
        self.setWindowIcon(load_app_icon())
        self.setObjectName("schoolBellMain")
        self.setMinimumSize(640, 600)
        self.resize(660, 660)

        central_widget = QWidget()
        central_widget.setObjectName("centralWidget")
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(10, 8, 10, 8)
        main_layout.setSpacing(8)
        self.main_layout = main_layout

        # === ВЕРХНЯЯ ОБЛАСТЬ: логотип, название, обратный отсчёт ===
        header_bar = QFrame()
        header_bar.setObjectName("headerBar")
        header_layout = QHBoxLayout(header_bar)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(8)

        logo_label = QLabel()
        logo_label.setObjectName("appLogo")
        logo_label.setFixedSize(22, 22)
        logo_label.setAlignment(Qt.AlignCenter)
        logo_pixmap = QPixmap(str(APP_ICON_PATH)) if APP_ICON_PATH.exists() else QPixmap()
        if not logo_pixmap.isNull():
            logo_label.setPixmap(
                logo_pixmap.scaled(22, 22, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            )
        else:
            logo_label.setText("🔔")
        header_layout.addWidget(logo_label)

        self.header_title = QLabel(self.tr("app_title"))
        self.header_title.setObjectName("headerTitle")
        header_layout.addWidget(self.header_title)
        header_layout.addStretch(1)
        main_layout.addWidget(header_bar)

        # === ВЫБОР ДНЯ И НАВИГАЦИЯ ===
        nav_row = QFrame()
        nav_row.setObjectName("navRow")
        nav_layout = QHBoxLayout(nav_row)
        nav_layout.setContentsMargins(0, 0, 0, 0)
        nav_layout.setSpacing(6)

        self.days_container = QWidget()
        self.days_container.setObjectName("daysContainer")
        self.days_layout = QHBoxLayout(self.days_container)
        self.days_layout.setContentsMargins(3, 2, 3, 2)
        self.days_layout.setSpacing(2)

        self.day_buttons = {}
        day_names_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        for i, (short_ru, short_en) in enumerate(
            zip(WEEK_DAYS_SHORT, WEEK_DAYS_SHORT_EN)
        ):
            short = short_ru if self.current_locale == "ru" else short_en
            full = WEEK_DAYS_RU[i]
            full_display = full if self.current_locale == "ru" else day_names_en[i]

            btn = QPushButton(short)
            btn.setObjectName("dayButton")
            btn.setCheckable(True)
            btn.setFixedHeight(26)
            btn.setProperty("weekend", "true" if i >= 5 else "false")
            btn.setToolTip(
                self.tr(
                    "day_tooltip",
                    "{day}\nЛКМ - выбрать день\nПКМ - переключить вариант расписания",
                ).format(day=full_display)
            )
            btn.clicked.connect(lambda checked=False, d=full: self.select_day(d))
            btn.setContextMenuPolicy(Qt.CustomContextMenu)
            btn.customContextMenuRequested.connect(lambda pos, d=full: self.on_day_clicked(d))
            self.days_layout.addWidget(btn)
            self.day_buttons[full] = btn

        nav_layout.addWidget(self.days_container)
        nav_layout.addStretch(1)

        self.today_btn = QPushButton(self.tr('btn_today'))
        self.today_btn.setObjectName("todayButton")
        self.today_btn.setFixedHeight(28)
        self.today_btn.setToolTip(self.tr("navigate_to_current_day", "Navigate to current day"))
        nav_layout.addWidget(self.today_btn)

        self.holidayIndicator = QPushButton(self.tr("holidays_indicator", "🏖 Каникулы"))
        self.holidayIndicator.setObjectName("holidayButton")
        self.holidayIndicator.setFixedHeight(28)
        self.holidayIndicator.setProperty("active", "false")
        nav_layout.addWidget(self.holidayIndicator)
        main_layout.addWidget(nav_row)

        # === КАРТОЧКА «РАСПИСАНИЕ» ===
        schedule_card = QFrame()
        schedule_card.setObjectName("cardSchedule")
        self.schedule_card = schedule_card
        schedule_layout = QVBoxLayout(schedule_card)
        schedule_layout.setContentsMargins(10, 8, 10, 10)
        schedule_layout.setSpacing(6)

        self.schedule_card_title = QLabel(self.tr("card_schedule", "Расписание звонков"))
        self.schedule_card_title.setObjectName("cardTitle")
        schedule_layout.addWidget(self.schedule_card_title)

        self.scheduleTable = QTableWidget()
        self.scheduleTable.setObjectName("scheduleTable")
        self.scheduleTable.setMinimumWidth(300)
        self.scheduleTable.setColumnCount(3)
        self.scheduleTable.setHorizontalHeaderLabels([
            self.tr("col_start", "Start"),
            self.tr("col_end", "End"),
            self.tr("col_break", "Break")
        ])
        self.scheduleTable.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.scheduleTable.setEditTriggers(QTableWidget.NoEditTriggers)
        self.scheduleTable.setSelectionMode(QTableWidget.NoSelection)
        self.scheduleTable.verticalHeader().setDefaultSectionSize(27)
        self.scheduleTable.verticalHeader().setDefaultAlignment(Qt.AlignCenter)
        self.scheduleTable.setAlternatingRowColors(False)
        self.scheduleTable.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        schedule_layout.addWidget(self.scheduleTable, 1)
        main_layout.addWidget(schedule_card, 1)

        # === КАРТОЧКА «ГРОМКОСТЬ» ===
        self.volumeGroup = QGroupBox(self.tr("volume_group", "Volume"))
        self.volumeGroup.setObjectName("volumeGroup")
        self.volumeLayout = QHBoxLayout(self.volumeGroup)
        self.volumeLayout.setContentsMargins(10, 6, 10, 8)
        self.volumeLayout.setSpacing(10)
        main_layout.addWidget(self.volumeGroup)

        self.volume_controls = {}
        self.playback_checkboxes = {}
        self._create_playback_volume_control(
            self.volumeLayout,
            "bell",
            "start",
            self.bells_enabled,
            self.on_bells_toggled,
        )
        music_settings = self.config.get_music_settings()
        self._create_playback_volume_control(
            self.volumeLayout,
            "music",
            "music",
            music_settings.get("enabled", False),
            self.on_music_toggled,
        )
        anthem_settings = self.config.get_anthem_settings()
        self._create_playback_volume_control(
            self.volumeLayout,
            "anthem",
            "anthem",
            anthem_settings.get("enabled", False),
            self.on_anthem_toggled,
        )
        self._create_playback_volume_control(
            self.volumeLayout,
            "announcement",
            "announcement",
            self.announcement_enabled,
            self.on_announcement_toggled,
        )
        self.bells_checkbox = self.playback_checkboxes["bell"]
        self.music_checkbox = self.playback_checkboxes["music"]
        self.anthem_checkbox = self.playback_checkboxes["anthem"]
        self.announcement_checkbox = self.playback_checkboxes["announcement"]

        # === КАРТОЧКА «РУЧНОЙ ЗАПУСК» ===
        playback_card = QFrame()
        playback_card.setObjectName("cardPlayback")
        self.playback_card = playback_card
        playback_layout = QVBoxLayout(playback_card)
        playback_layout.setContentsMargins(10, 8, 10, 10)
        playback_layout.setSpacing(7)

        self.playback_card_title = QLabel(self.tr("card_playback", "Ручной запуск"))
        self.playback_card_title.setObjectName("cardTitle")
        playback_layout.addWidget(self.playback_card_title)

        playback_buttons_layout = QHBoxLayout()
        playback_buttons_layout.setSpacing(6)

        self.bell_btn = QPushButton()
        self.bell_btn.setObjectName("bellButton")
        self.bell_btn.setFixedHeight(30)
        self.bell_btn.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.bell_btn.setMinimumWidth(96)
        playback_buttons_layout.addWidget(self.bell_btn)

        self.music_btn = QPushButton()
        self.music_btn.setObjectName("musicButton")
        self.music_btn.setFixedHeight(30)
        self.music_btn.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.music_btn.setMinimumWidth(96)
        playback_buttons_layout.addWidget(self.music_btn)

        self.anthem_btn = QPushButton()
        self.anthem_btn.setObjectName("anthemButton")
        self.anthem_btn.setFixedHeight(30)
        self.anthem_btn.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.anthem_btn.setMinimumWidth(84)
        playback_buttons_layout.addWidget(self.anthem_btn)

        self.announcement_btn = QPushButton()
        self.announcement_btn.setObjectName("announcementButton")
        self.announcement_btn.setFixedHeight(30)
        self.announcement_btn.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.announcement_btn.setMinimumWidth(116)
        playback_buttons_layout.addWidget(self.announcement_btn)
        playback_buttons_layout.addStretch(1)

        self.stop_btn = QPushButton(self.tr("btn_stop", "Stop"))
        self.stop_btn.setObjectName("stopButton")
        self.stop_btn.setFixedHeight(30)
        self.stop_btn.setMinimumWidth(84)
        playback_buttons_layout.addWidget(self.stop_btn)
        playback_layout.addLayout(playback_buttons_layout)

        transport_layout = QHBoxLayout()
        transport_layout.setSpacing(8)
        self.trackLabel = QLabel("")
        self.trackLabel.setObjectName("trackLabel")
        self.trackLabel.setMinimumHeight(18)
        self.trackLabel.setVisible(False)
        transport_layout.addWidget(self.trackLabel)

        self.musicProgress = QProgressBar()
        self.musicProgress.setObjectName("musicProgress")
        self.musicProgress.setRange(0, 1)
        self.musicProgress.setValue(0)
        self.musicProgress.setTextVisible(False)
        self.musicProgress.setFixedHeight(4)
        transport_layout.addWidget(self.musicProgress, stretch=1)

        self.musicTimeLabel = QLabel("0:00 / 0:00")
        self.musicTimeLabel.setObjectName("timeLabel")
        self.musicTimeLabel.setMinimumWidth(72)
        self.musicTimeLabel.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        transport_layout.addWidget(self.musicTimeLabel)
        playback_layout.addLayout(transport_layout)
        main_layout.addWidget(playback_card)

        # === НИЖНЯЯ СТРОКА СОСТОЯНИЯ ===
        status_bar = QFrame()
        status_bar.setObjectName("statusBar")
        self.status_bar = status_bar
        status_layout = QHBoxLayout(status_bar)
        status_layout.setContentsMargins(10, 3, 10, 3)
        status_layout.setSpacing(8)
        self.statusLabel = QLabel(self.tr("status_ready", "Ready"))
        self.statusLabel.setObjectName("statusLabel")
        self.statusLabel.setMinimumHeight(24)
        self.statusLabel.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.statusLabel.setWordWrap(True)
        status_layout.addWidget(self.statusLabel, 1)
        self.countdown_label = QLabel("")
        self.countdown_label.setObjectName("countdownLabel")
        self.countdown_label.setAlignment(Qt.AlignCenter)
        self.countdown_label.setMinimumWidth(110)
        status_layout.addWidget(self.countdown_label)
        main_layout.addWidget(status_bar)

        # Создаем меню вручную
        self._create_menu()

        # Подключаем кнопки (обработчики не меняются)
        self.today_btn.clicked.connect(self.set_today_schedule)
        self.holidayIndicator.clicked.connect(self.show_holiday_settings)
        self.bell_btn.clicked.connect(self.manual_bell)
        self.music_btn.clicked.connect(self.manual_music)
        self.anthem_btn.clicked.connect(self.manual_anthem)
        self.announcement_btn.clicked.connect(self.manual_announcement)
        self.stop_btn.clicked.connect(self.manual_stop)

        # Обновляем текст кнопок
        self.bell_btn.setText(self._get_button_text("bell"))
        self.music_btn.setText(self._get_button_text("music"))
        self.anthem_btn.setText(self._get_button_text("anthem"))
        self.announcement_btn.setText(self._get_button_text("announcement"))

        # Обновляем статус
        self.statusLabel.setText(self.tr("status_ready"))

        # Настраиваем меню и тему
        self.setup_menu()
        self._update_autostart_action()
        self.set_theme(getattr(self, "current_theme", THEME_LIGHT))

    def _update_autostart_action(self):
        """Синхронизирует галочку автозапуска с XDG autostart."""
        if not hasattr(self, "actionAutostart") or self.actionAutostart is None:
            return
        self.actionAutostart.blockSignals(True)
        try:
            enabled = autostart.is_autostart_enabled()
        except Exception:
            enabled = False
        self.actionAutostart.setChecked(enabled)
        self.actionAutostart.blockSignals(False)

    def _on_autostart_toggled(self, checked):
        try:
            autostart.set_autostart(bool(checked))
        except Exception as exc:
            QMessageBox.warning(
                self,
                self.tr("error_title", "Ошибка"),
                self.tr("autostart_error", "Не удалось изменить автозапуск: {0}").format(exc),
            )
            self._update_autostart_action()
            return
        self.logger.log_event(
            "info", f"Autostart {'enabled' if checked else 'disabled'}"
        )
        self.statusLabel.setText(
            self.tr(
                "autostart_enabled" if checked else "autostart_disabled",
                "Автозапуск включён" if checked else "Автозапуск выключен",
            )
        )

    def _volume_checkbox_display_text(self, checkbox_key, full_text):
        """Короткая подпись для узкой карточки громкости, полный текст — в tooltip."""
        if checkbox_key == "chk_music":
            return self.tr(
                "chk_music_short",
                "Музыка на перем." if self.current_locale == "ru" else "Break music",
            )
        return full_text

    def _create_playback_volume_control(self, parent_layout, volume_type, config_key, enabled, toggled_handler):
        """Создает объединенный чекбокс автозапуска и горизонтальный ползунок громкости."""
        container = QWidget(self.volumeGroup)
        container.setObjectName("volumeItem")
        container.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(3)

        checkbox_key = "chk_bells" if volume_type == "bell" else f"chk_{volume_type}"
        full_text = self.tr(checkbox_key)
        checkbox = QCheckBox(self._volume_checkbox_display_text(checkbox_key, full_text))
        checkbox.setObjectName("volumeCheck")
        checkbox.setToolTip(full_text)
        checkbox.setChecked(enabled)
        checkbox.stateChanged.connect(toggled_handler)
        layout.addWidget(checkbox, alignment=Qt.AlignLeft)

        control = VolumeControl(
            self.tr(f"volume_{volume_type}"),
            self.config.get_volume(config_key),
            self,
            Qt.Horizontal,
            show_title=False,
        )
        control.setObjectName("volumeControl")
        control.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        control.value_label.setMinimumWidth(34)
        control.value_changed.connect(
            lambda new_value, vt=volume_type: self.on_volume_changed(vt, new_value)
        )
        control.set_active(enabled)
        layout.addWidget(control)

        parent_layout.addWidget(container, 1)
        self.playback_checkboxes[volume_type] = checkbox
        self.volume_controls[volume_type] = control

    def _set_playback_control_active(self, volume_type, active):
        """Обновляет визуальное состояние ползунка без блокировки изменения громкости."""
        control = getattr(self, "volume_controls", {}).get(volume_type)
        if control:
            control.set_active(active)

    def _sync_playback_state_from_config(self):
        """Синхронизирует чекбоксы и серое состояние ползунков с настройками."""
        self.bells_enabled = self.config.preferences.get("bells", {}).get("enabled", True)
        self.music_enabled = self.config.get_music_settings().get("enabled", False)
        self.anthem_enabled = self.config.get_anthem_settings().get("enabled", False)
        self.announcement_enabled = self.config.preferences.get(
            "announcements_enabled",
            self.announcement_enabled,
        )

        states = {
            "bell": self.bells_enabled,
            "music": self.music_enabled,
            "anthem": self.anthem_enabled,
            "announcement": self.announcement_enabled,
        }
        for volume_type, enabled in states.items():
            checkbox = getattr(self, "playback_checkboxes", {}).get(volume_type)
            if checkbox and checkbox.isChecked() != enabled:
                checkbox.blockSignals(True)
                checkbox.setChecked(enabled)
                checkbox.blockSignals(False)
            self._set_playback_control_active(volume_type, enabled)

        self.bell_btn.setText(self._get_button_text("bell"))
        self.music_btn.setText(self._get_button_text("music"))
        self.anthem_btn.setText(self._get_button_text("anthem"))
        self.announcement_btn.setText(self._get_button_text("announcement"))

    def _apply_theme_palette(self, widget, colors):
        """Задает палитру виджетам главного окна для нативных элементов Qt."""
        palette = widget.palette()
        palette.setColor(QPalette.Window, QColor(colors["window"]))
        palette.setColor(QPalette.Base, QColor(colors["surface"]))
        palette.setColor(QPalette.AlternateBase, QColor(colors["surface_alt"]))
        palette.setColor(QPalette.Text, QColor(colors["text"]))
        palette.setColor(QPalette.WindowText, QColor(colors["text"]))
        palette.setColor(QPalette.Button, QColor(colors["surface_alt"]))
        palette.setColor(QPalette.ButtonText, QColor(colors["text"]))
        palette.setColor(QPalette.Highlight, QColor(colors["accent"]))
        palette.setColor(QPalette.HighlightedText, QColor(colors["accent_text"]))
        palette.setColor(QPalette.ToolTipBase, QColor(colors["tooltip_bg"]))
        palette.setColor(QPalette.ToolTipText, QColor(colors["tooltip_text"]))
        palette.setColor(QPalette.PlaceholderText, QColor(colors["muted"]))
        widget.setPalette(palette)

    def _apply_theme(self):
        """Применяет QSS и палитру выбранной темы к главному окну и диалогам."""
        colors = THEMES.get(getattr(self, "current_theme", THEME_LIGHT), THEMES[THEME_LIGHT])
        app = QApplication.instance()
        if app is not None:
            apply_application_theme(app, colors)
        central = self.centralWidget()
        if central is None:
            return
        self._apply_theme_palette(central, colors)
        central.setStyleSheet(CENTRAL_QSS_TEMPLATE.substitute(colors))

        menu_qss = MENU_QSS_TEMPLATE.substitute(colors)
        menu_bar = self.menuBar()
        if menu_bar is not None:
            menu_bar.setObjectName("mainMenuBar")
            menu_bar.setStyleSheet(menu_qss)
        for attr in ("menuFile", "menuSettings", "menuLanguage", "menuHelp", "menuTheme"):
            menu = getattr(self, attr, None)
            if menu is not None:
                menu.setStyleSheet(menu_qss)

    def set_theme(self, theme):
        """Переключает светлую или тёмную тему главного окна без изменения настроек."""
        if theme not in THEMES:
            theme = THEME_LIGHT
        self.current_theme = theme
        if hasattr(self, "actionThemeLight") and self.actionThemeLight is not None:
            self.actionThemeLight.setChecked(theme == THEME_LIGHT)
        if hasattr(self, "actionThemeDark") and self.actionThemeDark is not None:
            self.actionThemeDark.setChecked(theme == THEME_DARK)

        if self.centralWidget() is None:
            return
        self._apply_theme()

        if hasattr(self, "scheduleTable"):
            now = datetime.datetime.now()
            try:
                _cur, _seconds_left, _next_seconds, is_break = self.get_current_lesson(now)
            except Exception:
                is_break = False
            self.highlight_table(now, is_break=is_break)

    def _apply_compact_style(self):
        """Совместимый вход для применения темы главного окна."""
        self._apply_theme()

    def _build_export_data(self):
        """Формирует полный снимок настроек, включая действующие значения по умолчанию."""
        preferences = deepcopy(self.config.preferences or {})

        sounds = getattr(self, "sounds", None)
        if isinstance(sounds, dict):
            preferences["sounds"] = dict(sounds)
        preferences["volumes"] = self.config.get_volumes()
        bells = preferences.get("bells")
        if not isinstance(bells, dict):
            bells = {}
        bells["enabled"] = self.bells_enabled
        preferences["bells"] = bells
        preferences["music"] = self.config.get_music_settings()
        preferences["anthem"] = self.config.get_anthem_settings()
        preferences["announcements_enabled"] = self.announcement_enabled
        preferences["holidays"] = self.config.get_holidays()
        preferences["announcements"] = deepcopy(self.config.get_announcements())
        preferences["locale"] = self.current_locale
        preferences["variants"] = {
            WEEK_DAYS[i]: self.day_variants.get(day_ru, "usual")
            for i, day_ru in enumerate(WEEK_DAYS_RU)
        }

        schedule = deepcopy(self.config.schedule_data or {})
        schedule["days"] = {
            WEEK_DAYS[i]: self.day_variants.get(day_ru, "usual")
            for i, day_ru in enumerate(WEEK_DAYS_RU)
        }

        return {
            "meta": {
                "app": "school_bell",
                "version": "2",
                "exported_at": datetime.datetime.now().isoformat(),
            },
            "schedule": schedule,
            "preferences": preferences,
            "runtime": {
                "day_variants": dict(self.day_variants),
                "current_locale": self.current_locale,
                "current_theme": getattr(self, "current_theme", THEME_LIGHT),
                # В расписании интерфейса есть редактируемые по дням варианты,
                # которые могут отличаться от общего шаблона schedule["schedules"].
                "schedule_variants": deepcopy(self.schedule_variants),
            },
        }

    def export_all_settings(self):
        """Экспортирует все настройки приложения в один YAML-файл."""
        fname, _ = QFileDialog.getSaveFileName(
            self,
            self.tr("export_settings_title", "Export all settings"),
            str(SCHEDULE_PATH.parent / "school_bell_export.yml"),
            "YAML (*.yml *.yaml)",
        )
        if not fname:
            return

        try:
            import yaml

            export_data = self._build_export_data()
            with open(fname, "w", encoding="utf-8") as f:
                yaml.dump(export_data, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

            QMessageBox.information(self, "OK", self.tr("export_settings_done", "Settings exported successfully"))
        except Exception as e:
            QMessageBox.critical(self, self.tr("error_title", "Error"), str(e))

    def import_all_settings(self):
        """Импортирует все настройки приложения из YAML-файла экспорта."""
        fname, _ = QFileDialog.getOpenFileName(
            self,
            self.tr("action_import_settings", "Import all settings..."),
            str(SCHEDULE_PATH.parent),
            "YAML (*.yml *.yaml)",
        )
        if not fname:
            return
        try:
            import yaml
            with open(fname, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f) or {}
            if not isinstance(data, dict):
                raise ValueError(self.tr("import_invalid_format", "Некорректный формат файла настроек"))

            schedule_data = data.get("schedule")
            if not isinstance(schedule_data, dict):
                schedule_data = {}
            preferences = data.get("preferences")
            if not isinstance(preferences, dict):
                preferences = {}
            runtime = data.get("runtime")
            if not isinstance(runtime, dict):
                runtime = {}

            self.config.schedule_data = deepcopy(schedule_data)
            self.config.preferences = deepcopy(preferences)

            runtime_locale = runtime.get("current_locale")
            if runtime_locale in ("ru", "en"):
                self.current_locale = runtime_locale
            else:
                self.current_locale = self.config.get_locale()
            self.config.set_locale(self.current_locale)
            self.load_data()

            runtime_day_variants = runtime.get("day_variants")
            if isinstance(runtime_day_variants, dict):
                for i, day_ru in enumerate(WEEK_DAYS_RU):
                    variant = runtime_day_variants.get(day_ru)
                    if variant is None:
                        variant = runtime_day_variants.get(WEEK_DAYS[i])
                    if variant in ("usual", "short", "none"):
                        self.day_variants[day_ru] = variant

            runtime_schedule_variants = runtime.get("schedule_variants")
            if isinstance(runtime_schedule_variants, dict):
                for key in WEEK_DAYS:
                    source = runtime_schedule_variants.get(key)
                    if not isinstance(source, dict):
                        continue
                    for variant in ("usual", "short"):
                        lessons = source.get(variant)
                        if isinstance(lessons, list):
                            self.schedule_variants[key][variant] = [
                                deepcopy(lesson)
                                for lesson in lessons
                                if isinstance(lesson, dict)
                            ]
                    self.schedule_variants[key]["none"] = []

            for day_ru in WEEK_DAYS_RU:
                self.config.set_day_variant(day_ru, self.day_variants.get(day_ru, "usual"))

            self.config.save_schedule(self.config.schedule_data)
            self.config.save_preferences(self.config.preferences)
            self._sync_volume_controls_from_config()
            self._sync_playback_state_from_config()
            self._retranslate_ui()
            if runtime.get("current_theme") in THEMES:
                self.set_theme(runtime["current_theme"])
            if self.current_day in WEEK_DAYS_RU:
                self.select_day(self.current_day)
            else:
                self.set_today_schedule()
            self._refresh_holidays_state(force=True)
            self.update_ui()
            QMessageBox.information(self, "OK", self.tr("import_settings_done", "Settings imported successfully"))
        except Exception as e:
            QMessageBox.critical(self, self.tr("error_title", "Error"), str(e))

    def on_volume_changed(self, volume_type, value):
        """Сохраняет изменения громкости из ползунков главного окна."""
        if volume_type == "bell":
            self.config.set_volume("start", value)
            self.config.set_volume("end", value)
            if self.sound_player.is_playing("start") or self.sound_player.is_playing("end"):
                self.sound_player.set_volume(value)
        else:
            self.config.set_volume(volume_type, value)
            if self.sound_player.is_playing(volume_type):
                self.sound_player.set_volume(value)
        self.config.save_preferences(self.config.preferences)

    def _sync_volume_controls_from_config(self):
        """Синхронизирует ползунки главного окна с сохранёнными настройками громкости."""
        if not hasattr(self, "volume_controls"):
            return

        for volume_type, config_key in (
            ("bell", "start"),
            ("music", "music"),
            ("anthem", "anthem"),
            ("announcement", "announcement"),
        ):
            control = self.volume_controls.get(volume_type)
            if control:
                control.set_value(self.config.get_volume(config_key))

    def _create_menu(self):
        """Создает меню программно"""
        menubar = self.menuBar()
        
        # Меню File
        self.menuFile = QMenu(self.tr("menu_file", "File"), menubar)
        self.actionLoad = QAction(self.tr("action_load", "Load..."), self)
        self.actionLoad.setShortcut(QKeySequence("Ctrl+O"))
        self.actionSave = QAction(self.tr("action_save", "Save"), self)
        self.actionSave.setShortcut(QKeySequence("Ctrl+S"))
        self.actionExportSettings = QAction(self.tr("action_export_settings", "Export all settings..."), self)
        self.actionExportSettings.setShortcut(QKeySequence("Ctrl+E"))
        self.actionImportSettings = QAction(self.tr("action_import_settings", "Import all settings..."), self)
        self.actionImportSettings.setShortcut(QKeySequence("Ctrl+I"))
        self.actionExit = QAction(self.tr("action_exit", "Exit"), self)
        self.actionExit.setShortcut(QKeySequence("Ctrl+Q"))
        
        self.menuFile.addAction(self.actionLoad)
        self.menuFile.addAction(self.actionSave)
        self.menuFile.addAction(self.actionImportSettings)
        self.menuFile.addAction(self.actionExportSettings)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionExit)
        menubar.addMenu(self.menuFile)
        
        # Меню Settings
        self.menuSettings = QMenu(self.tr("menu_settings", "Settings"), menubar)
        
        self.actionSounds = QAction(self.tr("action_sounds", "Bell melodies..."), self.menuSettings)
        
        self.actionMusic = QAction(self.tr("action_music", "Music Break..."), self)
        self.actionAnthem = QAction(self.tr("action_anthem", "Anthem..."), self)
        self.actionAnnouncement = QAction(self.tr("action_announcement", "Announcement..."), self)
        self.actionHolidays = QAction(self.tr("action_holidays", "Holiday Schedule"), self)
        self.actionTemplates = QAction(self.tr("action_templates", "Edit Templates"), self)
        self.actionEditDay = QAction(self.tr("action_edit_day", "Edit Day"), self)
        
        # Подменю Language
        self.menuLanguage = QMenu(self.tr("menu_language", "Language"), self.menuSettings)
        self.actionLocaleRu = QAction(self.tr("action_locale_ru", "Russian"), self.menuLanguage)
        self.actionLocaleEn = QAction(self.tr("action_locale_en", "English"), self.menuLanguage)
        self.menuLanguage.addAction(self.actionLocaleRu)
        self.menuLanguage.addAction(self.actionLocaleEn)

        # Подменю темы оформления (без изменения формата настроек)
        self.menuTheme = QMenu(self.tr("menu_theme", "Theme"), self.menuSettings)
        self.actionThemeLight = QAction(self.tr("action_theme_light", "Light"), self.menuTheme)
        self.actionThemeDark = QAction(self.tr("action_theme_dark", "Dark"), self.menuTheme)
        self.theme_group = QActionGroup(self)
        self.theme_group.setExclusive(True)
        for theme_action in (self.actionThemeLight, self.actionThemeDark):
            theme_action.setCheckable(True)
            self.theme_group.addAction(theme_action)
        self.menuTheme.addAction(self.actionThemeLight)
        self.menuTheme.addAction(self.actionThemeDark)
        
        self.menuSettings.addAction(self.actionSounds)
        self.menuSettings.addAction(self.actionMusic)
        self.menuSettings.addAction(self.actionAnthem)
        self.menuSettings.addAction(self.actionAnnouncement)
        self.menuSettings.addAction(self.actionHolidays)
        self.menuSettings.addAction(self.actionEditDay)
        self.menuSettings.addAction(self.actionTemplates)
        self.menuSettings.addSeparator()
        self.actionLog = QAction(
            self.tr("action_log", "Журнал событий..."), self)
        self.menuSettings.addAction(self.actionLog)
        self.menuSettings.addMenu(self.menuTheme)
        self.actionAutostart = QAction(
            self.tr("action_autostart", "Start automatically at login"),
            self.menuSettings,
        )
        self.actionAutostart.setCheckable(True)
        self.menuSettings.addAction(self.actionAutostart)
        self.menuSettings.addMenu(self.menuLanguage)
        menubar.addMenu(self.menuSettings)
        
        # Меню Help
        self.menuHelp = QMenu(self.tr("menu_help", "Help"), menubar)
        self.actionHelp = QAction(self.tr("action_help", "Руководство пользователя"), self)
        self.actionAbout = QAction(self.tr("action_about", "About"), self)
        self.menuHelp.addAction(self.actionHelp)
        self.menuHelp.addSeparator()
        self.menuHelp.addAction(self.actionAbout)
        menubar.addMenu(self.menuHelp)
        
        # Действие Today (доступно через Ctrl+T)
        self.actionToday = QAction(self.tr("action_today", "Today"), self)
        self.actionToday.setShortcut(QKeySequence("Ctrl+T"))
        self.addAction(self.actionToday)
    
    def setup_menu(self):
        # Подключаем действия меню
        self.actionLoad.triggered.connect(self.load_schedule)
        self.actionSave.triggered.connect(self.save_schedule)
        self.actionExportSettings.triggered.connect(self.export_all_settings)
        self.actionImportSettings.triggered.connect(self.import_all_settings)
        self.actionExit.triggered.connect(self.close)
        self.actionSounds.triggered.connect(self.show_bell_settings)
        self.actionMusic.triggered.connect(self.show_music_settings)
        self.actionAnthem.triggered.connect(self.show_anthem_settings)
        self.actionAnnouncement.triggered.connect(self.show_announcement_settings)
        self.actionHolidays.triggered.connect(self.show_holiday_settings)
        self.actionEditDay.triggered.connect(self.edit_schedule)
        self.actionTemplates.triggered.connect(self.show_templates_editor)
        self.actionLog.triggered.connect(self.show_log_viewer)
        self.actionLocaleRu.triggered.connect(lambda: self.set_locale("ru"))
        self.actionLocaleEn.triggered.connect(lambda: self.set_locale("en"))
        self.actionHelp.triggered.connect(self.show_help)
        self.actionAbout.triggered.connect(self.show_about)
        self.actionToday.triggered.connect(self.set_today_schedule)
        self.actionThemeLight.triggered.connect(lambda checked=False: self.set_theme(THEME_LIGHT))
        self.actionThemeDark.triggered.connect(lambda checked=False: self.set_theme(THEME_DARK))
        self.actionAutostart.toggled.connect(self._on_autostart_toggled)

    def show_help(self):
        """Показать окно справки по настройке и работе программы."""
        from src.help_dialog import HelpDialog
        dlg = HelpDialog(self, self.tr, self.current_locale)
        dlg.exec()

    def show_about(self):
        """Показать диалог 'О программе'"""
        about_text = self.tr("about_text").format(version=APP_VERSION)
        QMessageBox.about(self, self.tr("about_title"), about_text)

    def show_templates_editor(self):
        """Открыть диалог редактирования шаблонов расписания"""
        from src.templates_dialog import TemplatesEditorDialog
        dlg = TemplatesEditorDialog(self, self.schedule_variants, self.config)
        if dlg.exec() == QDialog.Accepted:
            new_templates = dlg.get_templates()
            # Обновляем шаблоны для всех дней
            for key in WEEK_DAYS:
                for variant in ["usual", "short"]:
                    if variant in new_templates:
                        self.schedule_variants[key][variant] = list(new_templates[variant])
            # Сохраняем изменения в schedule.yml
            schedules_to_save = {v: list(new_templates.get(v, [])) for v in ["usual", "short"]}
            if self.config.schedule_data:
                self.config.schedule_data["schedules"] = schedules_to_save
                self.config.save_schedule(self.config.schedule_data)
            self.select_day(self.current_day)  # обновить таблицу
            QMessageBox.information(self, "OK", self.tr("templates_saved", "Шаблоны обновлены и сохранены"))

    def load_data(self):
        prefs = self.config.preferences

        variants = prefs.get("variants", {})
        schedule_days = self.config.schedule_data.get("days", {}) if self.config.schedule_data else {}
        for i, day_ru in enumerate(WEEK_DAYS_RU):
            day_key = WEEK_DAYS[i]
            self.day_variants[day_ru] = (
                variants.get(day_ru)
                or variants.get(day_key)
                or schedule_days.get(day_key)
                or self.day_variants.get(day_ru, "usual")
            )

        sounds = DEFAULT_SCHEDULE["sounds"].copy()
        sounds.update(prefs.get("sounds", {}))
        self.sounds = sounds

        music = self.config.get_music_settings()
        folders = music.get("folders", [])
        if music.get("enabled") and folders:
            self.music_player.set_music_folders(folders)
        selected_tracks = (
            music.get("selected_tracks") if "selected_tracks" in music else None
        )
        self.music_player.set_selected_tracks(selected_tracks)

        # Загружаем единые шаблоны расписания.
        templates = self.config.schedule_data.get("schedules", DEFAULT_SCHEDULE["schedules"])

        for key in WEEK_DAYS:
            self.schedule_variants[key] = {
                "usual": list(templates.get("usual", [])),
                "short": list(templates.get("short", [])),
                "none": []
            }

    def select_day(self, day_ru):
        self.current_day = day_ru
        variant = self.day_variants.get(day_ru, "usual")
        self.current_variant = variant

        idx = WEEK_DAYS_RU.index(day_ru)
        key = WEEK_DAYS[idx]

        lessons = self.schedule_variants.get(key, {}).get(variant, [])

        self.scheduleTable.setRowCount(0)
        for lesson in lessons:
            row = self.scheduleTable.rowCount()
            self.scheduleTable.insertRow(row)
            self.scheduleTable.setItem(row, 0, QTableWidgetItem(lesson.get("start", "")))
            self.scheduleTable.setItem(row, 1, QTableWidgetItem(lesson.get("end", "")))
            # Третий столбец - длительность перемены (время от конца текущего до начала следующего)
            break_duration = self._calculate_break_duration(lesson, lessons)
            self.scheduleTable.setItem(row, 2, QTableWidgetItem(break_duration))

        self._update_day_buttons_style()

    def _calculate_break_duration(self, lesson, all_lessons):
        """Вычисляет длительность перемены после данного урока.
        
        Args:
            lesson: текущий урок со временем end
            all_lessons: список всех уроков
            
        Returns:
            строка с длительностью перемены в формате "X мин" или пустая строка
        """
        try:
            current_end = lesson.get("end", "")
            if not current_end:
                return ""
            
            # Находим следующий урок
            current_idx = all_lessons.index(lesson)
            if current_idx >= len(all_lessons) - 1:
                # Это последний урок, перемены нет
                return ""
            
            next_lesson = all_lessons[current_idx + 1]
            next_start = next_lesson.get("start", "")
            if not next_start:
                return ""
            
            # Парсим время
            end_time = self._parse_time(current_end)
            start_time = self._parse_time(next_start)
            
            # Вычисляем разницу в минутах
            today = datetime.datetime.now().date()
            end_dt = datetime.datetime.combine(today, end_time)
            start_dt = datetime.datetime.combine(today, start_time)
            
            diff_seconds = (start_dt - end_dt).total_seconds()
            if diff_seconds < 0:
                return ""
            
            diff_minutes = int(diff_seconds / 60)
            return f"{diff_minutes} {self.tr('min', 'мин')}"
        except Exception:
            return ""

    def _update_day_buttons_style(self):
        """Обновляет стиль кнопок дней недели: выделяет текущий день и показывает варианты"""
        for day_ru, btn in self.day_buttons.items():
            variant = self.day_variants.get(day_ru, "usual")

            if day_ru == self.current_day:
                btn.setChecked(True)
            else:
                btn.setChecked(False)

            # Меняем текст кнопки в зависимости от варианта
            idx = WEEK_DAYS_RU.index(day_ru)
            short = WEEK_DAYS_SHORT[idx] if self.current_locale == "ru" else WEEK_DAYS_SHORT_EN[idx]
            day_names_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            full_display = day_ru if self.current_locale == "ru" else day_names_en[idx]
            btn.setToolTip(
                self.tr(
                    "day_tooltip",
                    "{day}\nЛКМ - выбрать день\nПКМ - переключить вариант расписания",
                ).format(day=full_display)
            )

            if variant == "short":
                suffix = "(К)" if self.current_locale == "ru" else "(S)"
                btn.setText(short + f" {suffix}")
            elif variant == "none":
                suffix = self.tr("no_schedule", "Нет") if self.current_locale == "ru" else self.tr("no_schedule", "No")
                btn.setText(short + f" ({suffix})")
            else:
                btn.setText(short)

    def on_day_clicked(self, day_ru):
        """Обработчик клика на день недели - переключает вариант расписания"""
        current_variant = self.day_variants.get(day_ru, "usual")
        # Циклическое переключение: usual -> short -> none -> usual
        next_variant = {"usual": "short", "short": "none", "none": "usual"}[current_variant]
        self.day_variants[day_ru] = next_variant
        self.config.set_day_variant(day_ru, next_variant)
        self.config.save_preferences(self.config.preferences)

        self._update_day_buttons_style()

        # Если клик был на текущем дне, обновляем таблицу
        if day_ru == self.current_day:
            self.select_day(day_ru)

    def set_today_schedule(self):
        today = datetime.datetime.today()
        idx = today.weekday()
        day_ru = WEEK_DAYS_RU[idx]
        # Обновляем текст кнопки Сегодня (только надпись, без даты)
        self.today_btn.setText(self.tr('btn_today'))

        # Сбрасываем кэш при смене дня
        self._reset_daily_state(WEEK_DAYS[idx])

        self.select_day(day_ru)

    def edit_schedule(self):
        if not self.current_day:
            QMessageBox.warning(self, self.tr("error_title", "Ошибка"), self.tr("select_day_warning", "Выберите день"))
            return

        idx = WEEK_DAYS_RU.index(self.current_day)
        key = WEEK_DAYS[idx]
        lessons = self.schedule_variants.get(key, {}).get(self.current_variant, [])

        dlg = ScheduleEditorDialog(self, self.current_day, self.current_variant, lessons, self.schedule_variants)
        if dlg.exec() == QDialog.Accepted:
            new_lessons = dlg.get_lessons()
            self.schedule_variants[key][self.current_variant] = new_lessons
            self.select_day(self.current_day)
            QMessageBox.information(self, "OK", self.tr("schedule_updated", "Расписание обновлено"))

    def update_ui(self):
        now = datetime.datetime.now()

        # При смене календарной даты (в том числе после выхода из сна)
        # автоматически показываем расписание текущего дня.
        today_date = now.date()
        if today_date != self._last_date:
            self._last_date = today_date
            # Сбрасываем дневное состояние даже если после сна прошла
            # ровно неделя и день недели совпал.
            self.last_day = None
            self.set_today_schedule()

        self._refresh_holidays_state()

        day_names_ru = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
        day_names_en = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        day_name = day_names_ru[now.weekday()] if self.current_locale == "ru" else day_names_en[now.weekday()]

        month_names_ru = ["янв", "фев", "мар", "апр", "мая", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"]
        month_names_en = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        month_name = month_names_ru[now.month - 1] if self.current_locale == "ru" else month_names_en[now.month - 1]

        time_str = now.strftime("%H:%M")
        # Форматируем дату с жирным выделением для лучшей читаемости
        if self.current_locale == "ru":
            date_html = f"<b>{day_name}, {now.day} {month_name}</b> {time_str}"
        else:
            date_html = f"<b>{day_name}, {month_name} {now.day}</b> {time_str}"
        status = f"{self.tr('btn_today').replace('📅', '').strip()} {date_html}"

        cur, seconds_left, next_seconds, is_break = self.get_current_lesson(now)

        if cur:
            lesson_num = self._get_lesson_number(cur)
            lesson_text = f"Урок {lesson_num}" if self.current_locale == "ru" else f"Lesson {lesson_num}"
            status += f"   |   {lesson_text}"
        elif is_break:
            break_text = "Перемена" if self.current_locale == "ru" else "Break"
            status += f"   |   {break_text}"
        elif next_seconds is None or next_seconds <= 0:
            status += f"   |   {self.tr('status_lessons_finished', 'Lessons are finished')}"

        # Обновляем метку текущего трека отдельно
        if self.current_playing_track:
            track_name = Path(self.current_playing_track).name
            self.trackLabel.setText(f"▶️ {track_name}")
            self.trackLabel.setVisible(True)
        else:
            self.trackLabel.setText("")
            self.trackLabel.setVisible(False)

        self._update_playback_progress()
        self._update_playing_buttons()

        # Формируем вторую строку статуса (только сообщения, без трека)
        second_line_parts = []
        if self.main_window_message:
            second_line_parts.append(f"⚠️ {self.main_window_message}")

        if second_line_parts:
            status += "<br><span style='color:#555; font-size:11px;'>" + "   |   ".join(second_line_parts) + "</span>"

        self.statusLabel.setTextFormat(Qt.RichText)
        self.statusLabel.setText(status)
        
        # === ОБНОВЛЕНИЕ ОБРАТНОГО ОТСЧЁТА (в нижней строке) ===
        base_title = self.tr("app_title")
        tray_title = base_title
        if cur and seconds_left is not None:
            mins = seconds_left // 60
            secs = seconds_left % 60
            bell_label = "до звонка" if self.current_locale == "ru" else "to bell"
            countdown_text = f"{mins}:{secs:02d} {bell_label}"
            tray_title = f"{base_title} — {countdown_text}"
        elif next_seconds is not None and next_seconds > 0:
            mins = next_seconds // 60
            secs = next_seconds % 60
            next_label = "до урока" if self.current_locale == "ru" else "to lesson"
            countdown_text = f"{mins}:{secs:02d} {next_label}"
            tray_title = f"{base_title} — {countdown_text}"
        else:
            countdown_text = self.tr("countdown_none", "Звонков нет")

        # В рамке окна оставляем только название приложения.
        self.setWindowTitle(base_title)
        if hasattr(self, "countdown_label"):
            self.countdown_label.setText(countdown_text)

        # Обновляем tooltip трея с countdown и ближайшими звонками
        if self.tray_icon:
            tray_lines = [tray_title]
            # Добавляем ближайшие звонки из расписания текущего дня
            if self.current_day:
                idx = WEEK_DAYS_RU.index(self.current_day)
                key = WEEK_DAYS[idx]
                lessons = self.schedule_variants.get(key, {}).get(self.current_variant, [])
                now_time = now.time()
                upcoming = []
                for lesson in lessons:
                    try:
                        start_t = self._parse_time(lesson.get("start", ""))
                        end_t = self._parse_time(lesson.get("end", ""))
                        num = self._get_lesson_number(lesson, lessons)
                        if start_t > now_time:
                            label = "▶"
                            upcoming.append(f"  {label} Урок {num}: {lesson['start']}" if self.current_locale == "ru"
                                           else f"  {label} Lesson {num}: {lesson['start']}")
                        elif end_t > now_time:
                            label = "📖"
                            upcoming.append(f"  {label} Урок {num} до {lesson['end']}" if self.current_locale == "ru"
                                           else f"  {label} Lesson {num} until {lesson['end']}")
                        if len(upcoming) >= 3:
                            break
                    except Exception:
                        continue
                if upcoming:
                    tray_lines.extend(upcoming)
            self.tray_icon.setToolTip("\n".join(tray_lines))
        
        self.highlight_table(now, is_break=is_break)

    def _get_lesson_number(self, lesson, lessons=None):
        """Возвращает номер урока, подставляя номер по порядку, если он не задан."""
        number = lesson.get("num")
        if number is not None and number != "":
            return number
        if lessons is None and self.current_day:
            try:
                day_index = WEEK_DAYS_RU.index(self.current_day)
                lessons = self.schedule_variants.get(WEEK_DAYS[day_index], {}).get(
                    self.current_variant, []
                )
            except (ValueError, KeyError):
                lessons = []
        if lessons:
            try:
                return lessons.index(lesson) + 1
            except ValueError:
                pass
        return "?"

    def get_current_lesson(self, now):
        """Возвращает текущий урок и информацию о следующем звонке

        Returns:
            tuple: (текущий_урок, секунд_осталось, секунд_до_следующего, является_ли_переменой)
        """
        if not self.current_day:
            return None, None, None, False

        idx = WEEK_DAYS_RU.index(self.current_day)
        key = WEEK_DAYS[idx]
        lessons = self.schedule_variants.get(key, {}).get(self.current_variant, [])

        today = now.date()
        parsed = []
        for lesson in lessons:
            try:
                s = self._lesson_datetime(lesson, "start", today)
                e = self._lesson_datetime(lesson, "end", today)
                parsed.append((s, e, lesson))
            except Exception:
                continue

        # Проверяем, на уроке ли мы сейчас
        for s, e, lesson in parsed:
            if s <= now <= e:
                return lesson, int((e - now).total_seconds()), None, False

        # Проверяем, на перемене ли мы сейчас (между уроками)
        for i in range(len(parsed) - 1):
            s_curr, e_curr, l_curr = parsed[i]
            s_next, e_next, l_next = parsed[i + 1]
            
            if e_curr < now < s_next:
                # Сейчас перемена между уроками
                return None, None, int((s_next - now).total_seconds()), True
        
        # Ищем следующий звонок (первый урок дня)
        for s, e, lesson in parsed:
            if now < s:
                return None, None, int((s - now).total_seconds()), False

        return None, None, None, False

    def highlight_table(self, now, is_break=False):
        """Подсвечивает текущий урок или перемену в таблице.
        
        Args:
            now: текущее время
            is_break: True если сейчас перемена (для явного выделения)
        """
        rows = self.scheduleTable.rowCount()
        today = now.date()

        # Используем цвета активной темы главного окна.
        theme_colors = THEMES.get(
            getattr(self, "current_theme", THEME_LIGHT), THEMES[THEME_LIGHT]
        )
        color_current = QColor(theme_colors["table_current"])
        color_soon = QColor(theme_colors["table_soon"])
        color_normal = QColor(theme_colors["table_normal"])
        text_color = QColor(theme_colors["text"])
        
        # Найти индекс последнего завершившегося урока
        last_ended_row = None
        for r in range(rows):
            try:
                end_str = self.scheduleTable.item(r, 1).text()
                end = datetime.datetime.combine(today, self._parse_time(end_str))
                if end < now:
                    last_ended_row = r
            except Exception:
                continue

        for r in range(rows):
            try:
                start_str = self.scheduleTable.item(r, 0).text()
                end_str = self.scheduleTable.item(r, 1).text()
                start = datetime.datetime.combine(today, self._parse_time(start_str))
                end = datetime.datetime.combine(today, self._parse_time(end_str))

                if start <= now <= end:
                    bg = color_current
                elif is_break and r == last_ended_row:
                    bg = color_soon  # только последний завершившийся
                elif 0 <= (start - now).total_seconds() <= 120:
                    bg = color_soon
                else:
                    bg = color_normal

                # Применяем цвет ко всем ячейкам строки (включая столбец с переменой)
                for c in range(3):
                    item = self.scheduleTable.item(r, c)
                    if item:
                        item.setBackground(bg)
                        item.setForeground(text_color)

            except Exception:
                # Игнорируем ошибки парсинга времени для пустых или некорректных строк
                continue

    def _parse_time(self, time_str):
        """Преобразует строку HH:MM или HH:MM:SS в объект time."""
        if not time_str:
            raise ValueError("empty time")

        parts = str(time_str).strip().split(":")
        if len(parts) == 2:
            hour, minute = map(int, parts)
            return datetime.time(hour=hour, minute=minute)
        if len(parts) == 3:
            hour, minute, second = map(int, parts)
            return datetime.time(hour=hour, minute=minute, second=second)
        return datetime.time.fromisoformat(str(time_str).strip())

    def _lesson_datetime(self, lesson, field, date_obj):
        return datetime.datetime.combine(date_obj, self._parse_time(lesson[field]))

    def _event_cache_key(self, event_type, event_time):
        return f"{event_type}_{event_time.strftime('%Y%m%d_%H%M')}"

    def _is_time_to_play(self, now, scheduled_time):
        resume_time = getattr(self, "_holidays_resume_time", None)
        if resume_time and scheduled_time < resume_time:
            # Событие относится ко времени каникул и уже пропущено.
            return False
        diff = (now - scheduled_time).total_seconds()
        return 0 <= diff < PLAYBACK_TRIGGER_WINDOW_SECONDS

    def _set_main_window_message(self, message_key, fallback):
        message = self.tr(message_key, fallback)
        message_changed = self.main_window_message != message
        self.main_window_message = message
        if message_changed:
            self.logger.log_event("warning", message)

    def _clear_main_window_message(self):
        self.main_window_message = None

    def _get_variant_for_day_key(self, day_key):
        """Возвращает вариант расписания для дня, поддерживая старые и новые настройки."""
        day_ru = WEEK_DAYS_RU[WEEK_DAYS.index(day_key)]
        variants = self.config.preferences.get("variants", {})

        variant = variants.get(day_ru) or variants.get(day_key)
        if not variant and self.config.schedule_data:
            variant = self.config.schedule_data.get("days", {}).get(day_key)
        return variant or self.day_variants.get(day_ru, "usual")

    def _get_lessons_for_day_key(self, day_key):
        variant = self._get_variant_for_day_key(day_key)
        return self.schedule_variants.get(day_key, {}).get(variant, [])

    def _resolve_existing_file(self, path):
        """Возвращает абсолютный Path для существующего файла или None."""
        if not path:
            return None

        resolved_path = Path(path)
        if not resolved_path.is_absolute():
            resolved_path = SCHEDULE_PATH.parent / resolved_path
        return resolved_path if resolved_path.exists() else None

    def _get_sound_path(self, sound_type):
        """Возвращает существующий путь к звуку с fallback на настройки по умолчанию."""
        candidates = [self.sounds.get(sound_type), DEFAULT_SCHEDULE["sounds"].get(sound_type)]
        for candidate in candidates:
            path = self._resolve_existing_file(candidate)
            if path:
                return str(path)
        
        # Дополнительный fallback: искать файл по имени в SOUNDS_DIR
        from src.config import SOUNDS_DIR
        for candidate in candidates:
            if candidate:
                filename = Path(candidate).name
                fallback = SOUNDS_DIR / filename
                if fallback.exists():
                    return str(fallback)
        return ""

    def _reset_daily_state(self, day_key):
        """Сбрасывает кэш событий и состояние музыки при смене календарного дня."""
        if self.last_day == day_key:
            return

        self.logger.log_event("info", f"New day: {WEEK_DAYS_RU[WEEK_DAYS.index(day_key)]}")
        self.played_events.clear()
        self.music_player.reset_daily()
        self.current_playing_track = None
        self.last_day = day_key
        
        # Сбрасываем played для повторяющихся объявлений
        changed = False
        for ann in self.config.get_announcements():
            if ann.get("repeat_days") and ann.get("played", False):
                ann["played"] = False
                ann["enabled"] = True
                changed = True
        if changed:
            self.config.save_preferences(self.config.preferences)

    def _play_cached_audio(self, event_type, event_time, path, volume, status_text=None, log_message=None):
        """Проигрывает событие один раз в минутном окне и помечает его в кэше.
        
        Приоритет событий: anthem > announcement > start/end > music
        """
        cache_key = self._event_cache_key(event_type, event_time)
        if cache_key in self.played_events:
            return False

        # Проверяем приоритет: не перебиваем более важное событие
        priority_order = {"anthem": 0, "announcement": 1, "start": 2, "end": 2, "music": 3}
        new_priority = priority_order.get(event_type, 99)
        
        if self.sound_player.is_playing():
            current_type = self.sound_player.current_type
            current_priority = priority_order.get(current_type, 99)
            if new_priority >= current_priority:
                self.played_events[cache_key] = True  # пометить как пропущенное
                return False

        if self.sound_player.play(str(path), event_type, volume=volume):
            self._clear_main_window_message()
            self.played_events[cache_key] = True
            if status_text:
                self.statusLabel.setText(status_text)
            if log_message:
                category = "bell" if event_type in {"start", "end"} else event_type
                self.logger.log_event(category, log_message)
            return True
        return False

    def play_break_music(self, event_time=None):
        """Воспроизведение музыки на перемене."""
        if event_time:
            cache_key = self._event_cache_key("music", event_time)
            if cache_key in self.played_events:
                return

        music_settings = self.config.get_music_settings()
        folders = music_settings.get("folders", [])
        if folders and not self.music_player.music_folders:
            self.music_player.set_music_folders(folders)
        selected_tracks = (
            music_settings.get("selected_tracks")
            if "selected_tracks" in music_settings
            else None
        )
        self.music_player.set_selected_tracks(selected_tracks)

        if not self.music_player.music_folders:
            self._set_main_window_message(
                "missing_music_folder",
                "Папка с музыкой не выбрана. Выберите папку в настройках.",
            )
            return

        if self.sound_player.is_playing("announcement"):
            if event_time:
                self.played_events[cache_key] = True
            return

        volumes = self.config.get_volumes()
        music_volume = volumes.get("music", 50)

        if not self.music_player.can_play():
            self.current_playing_track = None
            return

        track = self.music_player.get_next_track()
        if track:
            self.sound_player.play_music(str(track), volume=music_volume)
            self._clear_main_window_message()
            self.music_player.mark_played()
            self.current_playing_track = str(track)
            self._music_auto_started = True
            if event_time:
                self.played_events[cache_key] = True
            self.logger.log_event("music", f"Break music: {Path(track).name}")
        else:
            self.current_playing_track = None
            self._set_main_window_message(
                "missing_music_tracks",
                "В выбранной папке нет аудиофайлов.",
            )

    def check_bells(self):
        now = datetime.datetime.now()
        # На каникулах автоматические события не запускаются. Ручные
        # кнопки и меню продолжают работать.
        if self._refresh_holidays_state():
            return
        today_key = WEEK_DAYS[now.weekday()]
        self._reset_daily_state(today_key)
        self.check_anthem(now)
        self.check_announcement(now)
        self.check_schedule_bells(now)

    def check_schedule_bells(self, now):
        """Проверка звонков и музыки по расписанию реального текущего дня."""
        today_key = WEEK_DAYS[now.weekday()]
        lessons = self._get_lessons_for_day_key(today_key)
        if not lessons:
            return

        music_settings = self.config.get_music_settings()
        music_delay = music_settings.get("delay_minutes", 2)
        try:
            music_delay = int(music_delay)
        except (TypeError, ValueError):
            music_delay = 2

        for lesson in lessons:
            try:
                start = self._lesson_datetime(lesson, "start", now.date())
                end = self._lesson_datetime(lesson, "end", now.date())

                if self.bells_enabled:
                    lesson_num = self._get_lesson_number(lesson, lessons)
                    bell_events = (
                        ("start", start, f"Start bell: lesson {lesson_num}"),
                        ("end", end, f"End bell: lesson {lesson_num}"),
                    )
                    for bell_type, bell_time, log_message in bell_events:
                        if not self._is_time_to_play(now, bell_time):
                            continue

                        path = self._get_sound_path(bell_type)
                        if path:
                            self._play_cached_audio(
                                bell_type,
                                bell_time,
                                path,
                                self.config.get_volume(bell_type),
                                log_message=log_message,
                            )
                        else:
                            self._set_main_window_message(
                                "missing_bell_sound",
                                "Мелодия звонка не выбрана. Выберите звук в настройках.",
                            )

                if self.music_enabled:
                    music_time = end + datetime.timedelta(minutes=music_delay)
                    if self._is_time_to_play(now, music_time):
                        self.play_break_music(event_time=music_time)
            except Exception as e:
                self.logger.log_event("error", f"Error checking schedule events: {e}")
                continue

    def load_schedule(self):
        fname, _ = QFileDialog.getOpenFileName(self, self.tr("load_schedule_title", "Загрузить расписание"), "", "YAML (*.yml *.yaml)")
        if fname:
            try:
                import yaml
                with open(fname, "r", encoding="utf-8") as f:
                    data = yaml.safe_load(f)
                self.config.schedule_data = data
                self.load_data()
                self.set_today_schedule()
            except Exception as e:
                QMessageBox.critical(self, self.tr("error_title", "Ошибка"), str(e))

    def save_schedule(self):
        fname, _ = QFileDialog.getSaveFileName(self, self.tr("save_schedule_title", "Сохранить расписание"), str(SCHEDULE_PATH), "YAML (*.yml *.yaml)")
        if fname:
            try:
                import yaml
                days_out = {}
                for i, key in enumerate(WEEK_DAYS):
                    days_out[key] = self.day_variants.get(WEEK_DAYS_RU[i], "usual")

                # Сохраняем шаблоны (берём из первого дня как базовые)
                templates = {}
                first_key = WEEK_DAYS[0]
                for var in ["usual", "short"]:
                    templates[var] = list(self.schedule_variants.get(first_key, {}).get(var, []))

                data = {"days": days_out, "schedules": templates, "sounds": self.sounds}
                with open(fname, "w", encoding="utf-8") as f:
                    yaml.dump(data, f, allow_unicode=True, default_flow_style=False)
            except Exception as e:
                QMessageBox.critical(self, self.tr("error_title", "Ошибка"), str(e))

    def show_bell_settings(self):
        dlg = BellSettingsDialog(self, self.sounds, self.current_locale)
        if dlg.exec() == QDialog.Accepted:
            for bell_type in ("start", "end"):
                self.config.set_sound(bell_type, self.sounds.get(bell_type, ""))
            self.config.save_preferences(self.config.preferences)
            self._sync_volume_controls_from_config()
            self._sync_playback_state_from_config()
            self.statusLabel.setText(self.tr("bell_settings_saved", "Bell melodies updated"))

    def show_music_settings(self):
        dlg = MusicSettingsDialog(self, self.config)
        if dlg.exec() == QDialog.Accepted:
            music = self.config.get_music_settings()
            folders = music.get("folders", [])
            self.music_player.set_music_folders(folders)
            selected_tracks = (
                music.get("selected_tracks") if "selected_tracks" in music else None
            )
            self.music_player.set_selected_tracks(selected_tracks)
            if not folders:
                self.music_player.stop()
                self.current_playing_track = None
                self._music_auto_started = False
            self.config.save_preferences(self.config.preferences)
            self._sync_volume_controls_from_config()
            self._sync_playback_state_from_config()

    def show_anthem_settings(self):
        """Открыть диалог настройки гимна"""
        from src.anthem_settings_dialog import AnthemSettingsDialog
        dlg = AnthemSettingsDialog(self, self.config)
        if dlg.exec() == QDialog.Accepted:
            self.config.save_preferences(self.config.preferences)
            self._sync_volume_controls_from_config()
            self._sync_playback_state_from_config()

    def show_announcement_settings(self):
        """Открыть диалог настройки объявлений"""
        from src.announcement_settings_dialog import AnnouncementSettingsDialog
        dlg = AnnouncementSettingsDialog(self, self.config)
        if dlg.exec() == QDialog.Accepted:
            self.config.save_preferences(self.config.preferences)
            self._sync_volume_controls_from_config()
            self._sync_playback_state_from_config()
            self._update_announcement_ui_state()

    def show_holiday_settings(self):
        """Открыть диалог графика каникул."""
        from src.holiday_settings_dialog import HolidaySettingsDialog
        dlg = HolidaySettingsDialog(
            self, self.config, self.tr, self.current_locale
        )
        if dlg.exec() == QDialog.Accepted:
            self._refresh_holidays_state(force=True)
            self.statusLabel.setText(self.tr("holidays_settings_saved", "Каникулы обновлены"))

    def show_log_viewer(self):
        """Открыть диалог просмотра журнала событий"""
        from src.log_viewer_dialog import LogViewerDialog
        dlg = LogViewerDialog(self, self.logger)
        dlg.exec()

    def set_locale(self, locale):
        self.current_locale = locale
        self._texts_cache_locale = None  # сброс кэша при смене языка
        self.config.set_locale(locale)
        self.config.save_preferences(self.config.preferences)

        self._retranslate_ui()

    def _retranslate_ui(self):
        texts = self._texts(self.current_locale)
        self.setWindowTitle(texts["app_title"])
        if hasattr(self, "header_title"):
            self.header_title.setText(texts["app_title"])
        if hasattr(self, "schedule_card_title"):
            self.schedule_card_title.setText(texts.get("card_schedule", "Расписание звонков"))
        if hasattr(self, "playback_card_title"):
            self.playback_card_title.setText(texts.get("card_playback", "Ручной запуск"))

        self._update_day_buttons_style()

        self.statusLabel.setText(texts["status_ready"])
        for checkbox_key, checkbox in (
            ("chk_bells", self.bells_checkbox),
            ("chk_music", self.music_checkbox),
            ("chk_anthem", self.anthem_checkbox),
            ("chk_announcement", self.announcement_checkbox),
        ):
            full_text = texts[checkbox_key]
            checkbox.setText(self._volume_checkbox_display_text(checkbox_key, full_text))
            checkbox.setToolTip(full_text)
        self.volumeGroup.setTitle(texts["volume_group"])
        for volume_type, control in self.volume_controls.items():
            control.set_title(texts[f"volume_{volume_type}"])

        self.today_btn.setText(texts["btn_today"])
        self.bell_btn.setText(self._get_button_text("bell"))
        self.music_btn.setText(self._get_button_text("music"))
        self.anthem_btn.setText(self._get_button_text("anthem"))
        self.announcement_btn.setText(self._get_button_text("announcement"))
        self.stop_btn.setText(texts["btn_stop"])

        headers = [self.tr("col_start", "Start"), self.tr("col_end", "End"), self.tr("col_break", "Break")]
        self.scheduleTable.setHorizontalHeaderLabels(headers)

        self.menuFile.setTitle(texts["menu_file"])
        self.actionLoad.setText(texts["action_load"])
        self.actionSave.setText(texts["action_save"])
        self.actionExportSettings.setText(texts["action_export_settings"])
        self.actionImportSettings.setText(texts["action_import_settings"])
        self.actionExit.setText(texts["action_exit"])

        self.menuSettings.setTitle(texts["menu_settings"])
        self.actionSounds.setText(texts["action_sounds"])
        self.actionMusic.setText(texts["action_music"])
        self.actionAnthem.setText(texts["action_anthem"])
        self.actionAnnouncement.setText(texts["action_announcement"])
        self.actionHolidays.setText(texts["action_holidays"])
        self.actionEditDay.setText(texts["action_edit_day"])
        self.actionTemplates.setText(texts["action_templates"])
        self.actionLog.setText(texts["action_log"])
        self.menuLanguage.setTitle(texts["menu_language"])
        self.actionLocaleRu.setText(texts["action_locale_ru"])
        self.actionLocaleEn.setText(texts["action_locale_en"])
        if hasattr(self, "menuTheme"):
            self.menuTheme.setTitle(texts.get("menu_theme", "Тема"))
            self.actionThemeLight.setText(texts.get("action_theme_light", "Светлая"))
            self.actionThemeDark.setText(texts.get("action_theme_dark", "Тёмная"))
        if hasattr(self, "actionAutostart"):
            self.actionAutostart.setText(
                texts.get("action_autostart", "Автозапуск при входе в систему")
            )

        self.menuHelp.setTitle(texts["menu_help"])
        if hasattr(self, "actionHelp"):
            self.actionHelp.setText(texts["action_help"])
        self.actionAbout.setText(texts["action_about"])
        self.actionToday.setText(texts["action_today"])

        # Обновляем текст действий трея
        if hasattr(self, 'tray_action_show'):
            self.tray_action_show.setText(texts["tray_show"])
        if hasattr(self, 'tray_action_today'):
            self.tray_action_today.setText(texts["tray_today"])
        if hasattr(self, 'tray_action_exit'):
            self.tray_action_exit.setText(texts["tray_exit"])

        self._update_holiday_indicator()

    def on_bells_toggled(self, state):
        self.bells_enabled = (state != 0)
        # Сохраняем состояние в настройки
        if "bells" not in self.config.preferences:
            self.config.preferences["bells"] = {}
        self.config.preferences["bells"]["enabled"] = self.bells_enabled
        self.config.save_preferences(self.config.preferences)
        if self.bells_enabled and (not self._get_sound_path("start") or not self._get_sound_path("end")):
            self._set_main_window_message(
                "missing_bell_sound",
                "Мелодия звонка не выбрана. Выберите звук в настройках.",
            )
        self._set_playback_control_active("bell", self.bells_enabled)
        self.bell_btn.setText(self._get_button_text("bell"))

    def on_music_toggled(self, state):
        self.music_enabled = (state != 0)
        music_settings = self.config.get_music_settings()
        music_settings["enabled"] = self.music_enabled
        self.config.preferences["music"] = music_settings
        self.config.save_preferences(self.config.preferences)
        if self.music_enabled:
            folders = music_settings.get("folders", [])
            selected_tracks = (
                music_settings.get("selected_tracks")
                if "selected_tracks" in music_settings
                else None
            )
            self.music_player.set_selected_tracks(selected_tracks)
            if not folders or not self.music_player.set_music_folders(folders):
                self._set_main_window_message(
                    "missing_music_folder",
                    "Папка с музыкой не выбрана или не найдена.",
                )
            elif not self.music_player.get_audio_files():
                self._set_main_window_message(
                    "missing_music_tracks",
                    "В выбранной папке нет аудиофайлов.",
                )
            else:
                self._clear_main_window_message()
        self._set_playback_control_active("music", self.music_enabled)
        self.music_btn.setText(self._get_button_text("music"))

    def on_anthem_toggled(self, state):
        self.anthem_enabled = (state != 0)
        anthem_settings = self.config.get_anthem_settings()
        anthem_settings["enabled"] = self.anthem_enabled
        self.config.preferences["anthem"] = anthem_settings
        self.config.save_preferences(self.config.preferences)
        if self.anthem_enabled:
            anthem_path = self._resolve_existing_file(anthem_settings.get("file", ""))
            if not anthem_path:
                self._set_main_window_message(
                    "missing_anthem_file",
                    "Файл гимна не выбран или не найден. Выберите файл в настройках.",
                )
        self._set_playback_control_active("anthem", self.anthem_enabled)
        self.anthem_btn.setText(self._get_button_text("anthem"))

    def on_announcement_toggled(self, state):
        self.announcement_enabled = (state != 0)
        self.config.preferences["announcements_enabled"] = self.announcement_enabled
        self.config.save_preferences(self.config.preferences)

        if self.announcement_enabled and not self.config.get_active_announcements():
            self._set_main_window_message(
                "no_active_announcements",
                "Нет активных объявлений для запуска. Добавьте объявление в настройках.",
            )

        self._update_announcement_ui_state()

    def _update_announcement_ui_state(self):
        """Обновляет состояние глобального чекбокса и кнопки объявления."""
        if (
            hasattr(self, "announcement_checkbox")
            and self.announcement_checkbox.isChecked() != self.announcement_enabled
        ):
            self.announcement_checkbox.blockSignals(True)
            self.announcement_checkbox.setChecked(self.announcement_enabled)
            self.announcement_checkbox.blockSignals(False)
        self._set_playback_control_active("announcement", self.announcement_enabled)
        self.announcement_btn.setText(self._get_button_text("announcement"))

    def manual_bell(self):
        path = self._get_sound_path("start")
        if path:
            # Останавливаем предыдущее воспроизведение перед запуском нового
            self.sound_player.stop_all()
            volumes = self.config.get_volumes()
            start_volume = volumes.get("start", 100)
            if self.sound_player.play(path, "start", volume=start_volume):
                self._clear_main_window_message()
                self.statusLabel.setText(f"🔔 {self.tr('btn_bell').replace('🔔', '').strip()}!")
                self.logger.log_event("bell", f"Manual start bell: {Path(path).name}")
        else:
            self._set_main_window_message(
                "missing_bell_sound",
                "Мелодия звонка не выбрана. Выберите звук в настройках.",
            )
        self._update_playing_buttons()

    def manual_music(self):
        if self.sound_player.is_playing("announcement"):
            self._set_main_window_message(
                "announcement_playing",
                "Сейчас воспроизводится объявление. Музыка не будет запущена.",
            )
            return

        music_settings = self.config.get_music_settings()
        folders = music_settings.get("folders", [])
        if folders:
            if not self.music_player.set_music_folders(folders):
                self._set_main_window_message(
                    "missing_music_folder",
                    "Папка с музыкой не выбрана или не найдена.",
                )
                return
            selected_tracks = (
                music_settings.get("selected_tracks")
                if "selected_tracks" in music_settings
                else None
            )
            self.music_player.set_selected_tracks(selected_tracks)
            # Останавливаем предыдущее воспроизведение перед запуском нового
            self.sound_player.stop_all()
            volumes = self.config.get_volumes()
            music_volume = volumes.get("music", 50)
            track = self.music_player.get_next_track()
            if track:
                # Помечаем трек как сыгранный для кэша, чтобы избежать повторного запуска в окне PLAYBACK_TRIGGER_WINDOW_SECONDS
                now = datetime.datetime.now()
                cache_key = self._event_cache_key("music", now)
                self.played_events[cache_key] = True
                
                self.sound_player.play_music(str(track), volume=music_volume)
                self._clear_main_window_message()
                self.music_player.mark_played()
                self.current_playing_track = str(track)
                self._music_auto_started = False
                self.statusLabel.setText(f"🎵 {self.tr('btn_music').replace('🎵', '').strip()}!")
                self.logger.log_event("music", "Manual music playback")
                self._update_playing_buttons()
            else:
                self._set_main_window_message(
                    "missing_music_tracks",
                    "В выбранной папке нет аудиофайлов.",
                )
        else:
            self._set_main_window_message(
                "missing_music_folder",
                "Папка с музыкой не выбрана. Выберите папку в настройках.",
            )

    def manual_anthem(self):
        anthem_settings = self.config.get_anthem_settings()
        anthem_path = self._resolve_existing_file(anthem_settings.get("file", ""))
        if not anthem_path:
            self._set_main_window_message(
                "missing_anthem_file",
                "Файл гимна не выбран или не найден. Выберите файл в настройках.",
            )
            return

        self.sound_player.stop_all()
        anthem_volume = self.config.get_volume("anthem")
        if self.sound_player.play(str(anthem_path), "anthem", volume=anthem_volume):
            self._clear_main_window_message()
            self.statusLabel.setText(f"🎼 {self.tr('btn_anthem').replace('🎼', '').strip()}!")
            self.logger.log_event("anthem", f"Manual anthem: {anthem_path.name}")
        self._update_playing_buttons()

    def check_anthem(self, now):
        """Проверяет, нужно ли автоматически запустить гимн."""
        if not self.anthem_enabled:
            return

        anthem_settings = self.config.get_anthem_settings()
        anthem_path = self._resolve_existing_file(anthem_settings.get("file", ""))
        day = anthem_settings.get("day", "")
        time_str = anthem_settings.get("time", "")

        if not anthem_path:
            self._set_main_window_message(
                "missing_anthem_file",
                "Файл гимна не выбран или не найден. Выберите файл в настройках.",
            )
            return
        if not day or not time_str:
            self._set_main_window_message(
                "missing_anthem_schedule",
                "День или время гимна не заданы. Проверьте настройки гимна.",
            )
            return

        today_key = WEEK_DAYS[now.weekday()]
        if today_key != day:
            return

        try:
            anthem_clock = self._parse_time(time_str)
            anthem_time = now.replace(
                hour=anthem_clock.hour,
                minute=anthem_clock.minute,
                second=anthem_clock.second,
                microsecond=0,
            )

            # Проверяем запуск в течение минуты, чтобы таймер GUI не пропускал событие.
            if self._is_time_to_play(now, anthem_time):
                self._play_cached_audio(
                    "anthem",
                    anthem_time,
                    anthem_path,
                    self.config.get_volume("anthem"),
                    status_text=f"🎼 {self.tr('btn_anthem').replace('🎼', '').strip()}!",
                    log_message=f"Anthem played: {anthem_path.name}",
                )
        except Exception as e:
            self.logger.log_event("error", f"Error checking anthem: {e}")

    def manual_announcement(self):
        """Открывает диалог выбора объявления для экстренного запуска."""
        announcements = self.config.get_announcements()
        
        # Фильтруем только активные объявления (enabled=True, played=False)
        active_announcements = []
        for idx, ann in enumerate(announcements):
            if ann.get("enabled", True) and not ann.get("played", False):
                active_announcements.append((idx, ann))
        
        if not active_announcements:
            self._set_main_window_message(
                "no_active_announcements",
                "Нет активных объявлений для запуска. Добавьте объявление в настройках.",
            )
            return
        
        # Если только одно активное объявление - запускаем его сразу
        if len(active_announcements) == 1:
            idx, ann = active_announcements[0]
            self._play_single_announcement(idx, ann)
            return
        
        # Если несколько объявлений - показываем диалог выбора
        dialog = AnnouncementSelectDialog(self, active_announcements)
        if dialog.exec() == QDialog.Accepted:
            selected_idx = dialog.get_selected_index()
            if selected_idx is not None:
                # Находим объявление по индексу
                for idx, ann in active_announcements:
                    if idx == selected_idx:
                        self._play_single_announcement(idx, ann)
                        break
    
    def _play_single_announcement(self, index, ann):
        """Запускает воспроизведение одного объявления."""
        announcement_path = self._resolve_existing_file(ann.get("file", ""))
        if not announcement_path:
            self._set_main_window_message(
                "missing_announcement_file",
                "Файл объявления не выбран или не найден. Выберите файл в настройках.",
            )
            return
        
        self.sound_player.stop_all()
        if self.sound_player.play(
            str(announcement_path),
            "announcement",
            volume=self.config.get_volume("announcement"),
        ):
            self._clear_main_window_message()
            self.statusLabel.setText(
                f"📢 {self.tr('btn_announcement').replace('📢', '').strip()}!"
            )
            self.logger.log_event("announcement", f"Manual announcement: {announcement_path.name}")
        self._update_playing_buttons()

    def check_announcement(self, now):
        """Проверяет, нужно ли автоматически запустить объявления (одноразовые и повторяющиеся)."""
        if not self.announcement_enabled:
            return

        for index, ann in enumerate(self.config.get_announcements()):
            if not ann.get("enabled", True):
                continue
            if ann.get("played", False):
                continue

            announcement_path = self._resolve_existing_file(ann.get("file", ""))
            date_str = ann.get("date", "")
            time_str = ann.get("time", "")
            repeat_days = ann.get("repeat_days", [])

            if not announcement_path:
                self._set_main_window_message(
                    "missing_announcement_file",
                    "Файл объявления не выбран или не найден. Выберите файл в настройках.",
                )
                continue
            if not time_str:
                self._set_main_window_message(
                    "missing_announcement_schedule",
                    "Время объявления не задано. Проверьте настройки объявления.",
                )
                continue

            # Проверяем день недели для повторяющихся объявлений
            today_key = WEEK_DAYS[now.weekday()]
            
            if repeat_days:
                # Повторяющееся объявление - проверяем день недели
                if today_key not in repeat_days:
                    continue
            elif date_str:
                # Одноразовое объявление - проверяем дату
                try:
                    announcement_date = datetime.date.fromisoformat(date_str)
                    if now.date() != announcement_date:
                        continue
                except ValueError:
                    continue
            else:
                # Нет ни repeat_days, ни даты - пропускаем
                continue

            try:
                announcement_clock = self._parse_time(time_str)
                announcement_time = now.replace(
                    hour=announcement_clock.hour,
                    minute=announcement_clock.minute,
                    second=announcement_clock.second,
                    microsecond=0,
                )

                if self._is_time_to_play(now, announcement_time) and self._play_cached_audio(
                    "announcement",
                    announcement_time,
                    announcement_path,
                    self.config.get_volume("announcement"),
                    status_text=f"📢 {self.tr('btn_announcement').replace('📢', '').strip()}!",
                    log_message=f"Announcement played: {announcement_path.name}",
                ):
                    # Для одноразовых объявлений помечаем как сыгранное
                    if not repeat_days:
                        self.config.set_announcement_played_by_index(index, True)
                        self.config.save_preferences(self.config.preferences)
                    # Обновляем состояние чекбокса и кнопки
                    self._update_announcement_ui_state()
            except Exception as e:
                self.logger.log_event("error", f"Error checking announcement: {e}")

    def _get_button_text(self, kind: str) -> str:
        """Возвращает текст кнопки с учётом текущего состояния включения."""
        tr_key, emoji, flag_attr = self._BUTTON_CONFIG[kind]
        text = self.tr(tr_key).replace(emoji, "").strip()
        enabled = getattr(self, flag_attr, False)
        return ("▶️ " if enabled else "⏸️ ") + text

    def _on_music_finished(self):
        """Вызывается когда музыка закончилась - очищает статус трека."""
        self.current_playing_track = None
        self._music_auto_started = False
        self._update_playing_buttons()

    def manual_stop(self):
        """Остановка воспроизведения звонка, музыки, гимна и объявления"""
        self.sound_player.stop_all()
        self.current_playing_track = None
        self._music_auto_started = False
        self._update_playing_buttons()
        self.statusLabel.setText(f"🛑 {self.tr('btn_stop').replace('🛑', '').strip()}!")
        self.logger.log_event("stop", "Playback stopped by user")

    def setup_tray_icon(self):
        """Настройка иконки в системном трее"""
        if not QSystemTrayIcon.isSystemTrayAvailable():
            return

        # Создаем иконку (используем стандартную)
        self.tray_icon = QSystemTrayIcon(self)

        # Используем эмодзи колокольчика как единую иконку трея.
        from PySide6.QtGui import QPixmap, QPainter
        pixmap = QPixmap(64, 64)
        pixmap.fill(QColor(0, 0, 0, 0))
        painter = QPainter(pixmap)
        painter.setFont(QFont("Segoe UI Emoji" if platform.system() == "Windows" else "Noto Color Emoji", 42))
        painter.drawText(pixmap.rect(), Qt.AlignCenter, "🔔")
        painter.end()
        tray_icon = QIcon(pixmap)

        self.tray_icon.setIcon(tray_icon)
        self.tray_icon.setToolTip(self.tr("app_title"))

        # Создаем меню трея. Храним ссылку и задаём родителя, чтобы меню
        # не было собрано сборщиком мусора после выхода из метода.
        tray_menu = QMenu(self)
        self.tray_menu = tray_menu

        self.tray_action_show = QAction(self.tr("tray_show", "Показать"), self)
        self.tray_action_show.triggered.connect(self.show_window)
        tray_menu.addAction(self.tray_action_show)

        self.tray_action_today = QAction(self.tr("tray_today", "Сегодня"), self)
        self.tray_action_today.triggered.connect(self.set_today_schedule)
        tray_menu.addAction(self.tray_action_today)

        tray_menu.addSeparator()

        self.tray_action_exit = QAction(self.tr("tray_exit", "Выход"), self)
        self.tray_action_exit.triggered.connect(self.quit_application)
        tray_menu.addAction(self.tray_action_exit)

        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.activated.connect(self.on_tray_activated)
        self.tray_icon.show()

    def on_tray_activated(self, reason):
        """Обработчик активации иконки в трее"""
        if reason == QSystemTrayIcon.DoubleClick:
            self.show_window()

    def show_window(self):
        """Показать окно программы"""
        self.showNormal()
        self.activateWindow()
        self.raise_()

    def quit_application(self):
        """Корректный выход из приложения"""
        self.force_quit = True
        self.logger.log_event("info", "Application closed by user")
        self._cleanup_resources()
        QApplication.quit()

    def closeEvent(self, event):
        """При закрытии спрашиваем: оставить программу в трее или выйти."""
        if self.force_quit:
            self._cleanup_resources()
            event.accept()
            return

        if self.tray_icon and QSystemTrayIcon.isSystemTrayAvailable():
            title = self.tr("close_to_tray_title", "Закрыть программу?")
            text = self.tr("close_to_tray_text", "Оставить программу в трее, чтобы расписание продолжало работать?")
            stay_button_text = self.tr("close_to_tray_stay", "Остаться в трее")
            exit_button_text = self.tr("close_to_tray_exit", "Выйти")

            dialog = QMessageBox(self)
            dialog.setWindowTitle(title)
            dialog.setText(text)
            dialog.setIcon(QMessageBox.Question)
            stay_button = dialog.addButton(stay_button_text, QMessageBox.YesRole)
            exit_button = dialog.addButton(exit_button_text, QMessageBox.NoRole)
            cancel_button = dialog.addButton(self.tr("btn_cancel", "Отмена"), QMessageBox.RejectRole)
            dialog.setDefaultButton(stay_button)
            dialog.exec()

            clicked_button = dialog.clickedButton()
            if clicked_button == stay_button:
                event.ignore()
                self.hide()
                self.tray_icon.showMessage(
                    self.tr("app_title"),
                    self.tr("minimized_to_tray", "Приложение свернуто в трей"),
                    QSystemTrayIcon.Information,
                    2000
                )
                self.logger.log_event("info", "Window minimized to tray")
            elif clicked_button == exit_button:
                self.force_quit = True
                self._cleanup_resources()
                self.logger.log_event("info", "Application closed from close dialog")
                event.accept()
            elif clicked_button == cancel_button:
                event.ignore()
            else:
                event.ignore()
            return

        title = self.tr("confirm_exit_title", "Подтверждение выхода")
        text = self.tr("confirm_exit_text", "Вы уверены, что хотите выйти из программы?")
        if QMessageBox.question(self, title, text, QMessageBox.Yes | QMessageBox.No, QMessageBox.No) == QMessageBox.Yes:
            self.force_quit = True
            self._cleanup_resources()
            event.accept()
        else:
            event.ignore()

    def _cleanup_resources(self):
        """Корректно освобождает ресурсы Qt-объектов при закрытии приложения."""
        # Останавливаем все таймеры
        for attr in ('ui_timer', 'bell_timer', 'music_check_timer'):
            timer = getattr(self, attr, None)
            if timer:
                timer.stop()
        
        # Останавливаем воспроизведение и освобождаем ресурсы через cleanup()
        self.sound_player.cleanup()
        
        # Сохраняем настройки
        self.config.save_preferences(self.config.preferences)
        
        # Очищаем кэш событий
        self.played_events.clear()
        
        self.logger.log_event("info", "Resources cleaned up")


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setApplicationName(APP_ID)
    app.setOrganizationName("otetswoo")
    app.setApplicationVersion(APP_VERSION)
    if hasattr(app, "setDesktopFileName"):
        app.setDesktopFileName(APP_ID)
    app_icon = load_app_icon()
    if not app_icon.isNull():
        app.setWindowIcon(app_icon)
    win = SchoolBell()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
