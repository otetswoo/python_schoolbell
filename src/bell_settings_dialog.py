#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFileDialog
from src.gui.localization import LOCALIZATION


class BellSettingsDialog(QDialog):
    def __init__(self, parent, sounds: dict, locale: str = "ru"):
        super().__init__(parent)
        self.sounds = sounds
        self.locale = locale if locale in ("ru", "en") else "ru"

        self.setWindowTitle(self.l10n("bell_dialog_title", "🔔 Настройки звонков"))
        self.resize(620, 220)

        layout = QVBoxLayout(self)
        info = QLabel(self.l10n("bell_info", "Выберите файлы для звонка на урок и звонка с урока."))
        info.setWordWrap(True)
        layout.addWidget(info)

        self.start_label = QLabel()
        self.end_label = QLabel()

        self._build_row(layout, "start")
        self._build_row(layout, "end")

        btns = QHBoxLayout()
        btns.addStretch()
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        btns.addWidget(ok_btn)
        layout.addLayout(btns)

        self._refresh_labels()

    def _build_row(self, layout, bell_type: str):
        row = QHBoxLayout()
        label = self.start_label if bell_type == "start" else self.end_label
        row.addWidget(label, 1)

        choose_text = self.l10n("bell_btn_choose", "📁 Выбрать")
        clear_text = self.l10n("bell_btn_clear", "❌ Очистить")

        choose_btn = QPushButton(choose_text)
        choose_btn.clicked.connect(lambda: self.select_sound(bell_type))
        row.addWidget(choose_btn)

        clear_btn = QPushButton(clear_text)
        clear_btn.clicked.connect(lambda: self.clear_sound(bell_type))
        row.addWidget(clear_btn)

        layout.addLayout(row)

    def l10n(self, key, default=None):
        return LOCALIZATION.get(self.locale, {}).get(
            key, default if default is not None else key
        )

    def _refresh_labels(self):
        start = self.sounds.get("start", "")
        end = self.sounds.get("end", "")
        not_selected = self.l10n("bell_not_selected", "не выбрано")
        self.start_label.setText(
            self.l10n("bell_start_label", "На урок: {0}").format(start or not_selected)
        )
        self.end_label.setText(
            self.l10n("bell_end_label", "С урока: {0}").format(end or not_selected)
        )

    def select_sound(self, bell_type):
        if bell_type == "start":
            title = self.l10n("bell_start_title", "Звонок на урок")
        else:
            title = self.l10n("bell_end_title", "Звонок с урока")

        path, _ = QFileDialog.getOpenFileName(self, title, "", "Audio (*.wav *.mp3 *.ogg *.flac *.m4a)")
        if path:
            self.sounds[bell_type] = path
            self._refresh_labels()

    def clear_sound(self, bell_type):
        self.sounds[bell_type] = ""
        self._refresh_labels()
