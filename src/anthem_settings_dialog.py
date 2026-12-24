#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFileDialog,
    QComboBox, QSpinBox
)
from src.config_manager import ConfigManager
from src.config import WEEK_DAYS_RU, WEEK_DAYS
from src.volume_control import VolumeControl
from src.gui.localization import LOCALIZATION


class AnthemSettingsDialog(QDialog):
    def __init__(self, parent, config_manager: ConfigManager):
        super().__init__(parent)
        self.current_locale = getattr(parent, "current_locale", None) or (
            config_manager.get_locale() if hasattr(config_manager, "get_locale") else "ru"
        )
        if self.current_locale not in ("ru", "en"):
            self.current_locale = "ru"
        self.setWindowTitle(self.l10n("anthem_dialog_title", "🎼 Гимн"))
        self.resize(500, 350)
        self.config = config_manager
        
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        info = QLabel(self.l10n("anthem_info"))
        info.setWordWrap(True)
        layout.addWidget(info)
        
        # Выбор файла
        file_layout = QHBoxLayout()
        self.file_label = QLabel(self.l10n("anthem_file_not_selected", "Файл: не выбран"))
        self.file_label.setObjectName("dialogPathLabel")
        file_layout.addWidget(self.file_label)
        
        self.select_file_btn = QPushButton(self.l10n("anthem_btn_select_file", "📁 Выбрать файл"))
        self.select_file_btn.clicked.connect(self.select_file)
        file_layout.addWidget(self.select_file_btn)
        
        layout.addLayout(file_layout)
        
        # Выбор дня недели
        day_layout = QHBoxLayout()
        day_label = QLabel(self.l10n("anthem_day_label", "День недели:"))
        day_layout.addWidget(day_label)
        
        self.day_combo = QComboBox()
        day_names_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        day_names = WEEK_DAYS_RU if self.current_locale == "ru" else day_names_en
        for i, day_name in enumerate(day_names):
            self.day_combo.addItem(day_name, WEEK_DAYS[i])
        day_layout.addWidget(self.day_combo)
        day_layout.addStretch()
        layout.addLayout(day_layout)
        
        # Выбор времени
        time_layout = QHBoxLayout()
        time_label = QLabel(self.l10n("anthem_time_label", "Время:"))
        time_layout.addWidget(time_label)
        
        self.hour_spin = QSpinBox()
        self.hour_spin.setRange(0, 23)
        self.hour_spin.setValue(8)
        self.minute_spin = QSpinBox()
        self.minute_spin.setRange(0, 59)
        self.minute_spin.setValue(30)
        time_layout.addWidget(self.hour_spin)
        time_layout.addWidget(QLabel(":"))
        time_layout.addWidget(self.minute_spin)
        time_layout.addStretch()
        layout.addLayout(time_layout)

        self.volume_control = VolumeControl(self.l10n("anthem_volume_label", "Громкость гимна:"), self.config.get_volume("anthem"), self)
        self.volume_control.value_changed.connect(lambda v: self.config.set_volume("anthem", v))
        layout.addWidget(self.volume_control)
        
        # Кнопки
        btn_layout = QHBoxLayout()
        btn_layout.addStretch()
        
        self.clear_btn = QPushButton(self.l10n("anthem_btn_clear", "❌ Очистить"))
        self.clear_btn.clicked.connect(self.clear_settings)
        btn_layout.addWidget(self.clear_btn)
        
        self.ok_btn = QPushButton("OK")
        self.ok_btn.clicked.connect(self.accept)
        btn_layout.addWidget(self.ok_btn)
        
        layout.addLayout(btn_layout)
        
        self.load_current_settings()
    
    def l10n(self, key, default=None):
        return LOCALIZATION.get(self.current_locale, {}).get(
            key, default if default is not None else key
        )

    def load_current_settings(self):
        anthem = self.config.get_anthem_settings()
        
        file_path = anthem.get("file", "")
        if file_path:
            self.file_label.setText(self.l10n("anthem_file_prefix", "Файл: {0}").format(file_path))
        
        day = anthem.get("day", "monday")
        for i in range(self.day_combo.count()):
            if self.day_combo.itemData(i) == day:
                self.day_combo.setCurrentIndex(i)
                break
        
        time_str = anthem.get("time", "08:30")
        try:
            h, m = map(int, time_str.split(":"))
            self.hour_spin.setValue(h)
            self.minute_spin.setValue(m)
        except (ValueError, TypeError):
            pass
    
    def select_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            self.l10n("anthem_select_file_title", "Выберите файл гимна"),
            "",
            "Audio (*.wav *.mp3)",
        )
        if path:
            self.config.set_anthem_file(path)
            self.file_label.setText(self.l10n("anthem_file_prefix", "Файл: {0}").format(path))
    
    def clear_settings(self):
        self.config.set_anthem_file("")
        self.file_label.setText(self.l10n("anthem_file_not_selected", "Файл: не выбран"))
    
    def accept(self):
        # Сохраняем настройки
        day = self.day_combo.currentData()
        self.config.set_anthem_day(day)
        
        time_str = f"{self.hour_spin.value():02d}:{self.minute_spin.value():02d}"
        self.config.set_anthem_time(time_str)
        self.config.set_volume("anthem", self.volume_control.value())
        
        super().accept()
