#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QFileDialog,
    QTreeWidget, QTreeWidgetItem, QSpinBox
)

from src.config_manager import ConfigManager
from src.gui.localization import LOCALIZATION


class MusicSettingsDialog(QDialog):
    def __init__(self, parent, config_manager: ConfigManager):
        super().__init__(parent)
        self.current_locale = getattr(parent, "current_locale", None) or (
            config_manager.get_locale() if hasattr(config_manager, "get_locale") else "ru"
        )
        if self.current_locale not in ("ru", "en"):
            self.current_locale = "ru"
        self.setWindowTitle(self.l10n("music_dialog_title", "🎵 Музыка на переменах"))
        self.resize(620, 500)
        self.config = config_manager

        self.music_folders = []
        self.track_items = []
        self.folder_items = []

        layout = QVBoxLayout(self)

        info = QLabel(self.l10n("music_info"))
        info.setWordWrap(True)
        layout.addWidget(info)

        # Поле задержки музыки
        delay_layout = QHBoxLayout()
        delay_label = QLabel(self.l10n("music_delay_label", "Задержка музыки после звонка:"))
        delay_layout.addWidget(delay_label)
        self.delay_spinbox = QSpinBox()
        self.delay_spinbox.setRange(0, 10)
        self.delay_spinbox.setSuffix(self.l10n("music_min_suffix", " мин"))
        self.delay_spinbox.setValue(2)
        delay_layout.addWidget(self.delay_spinbox)
        delay_layout.addStretch()
        layout.addLayout(delay_layout)

        self.folder_label = QLabel(self.l10n("music_folders_none", "Папки: не выбраны"))
        self.folder_label.setObjectName("dialogSectionTitle")
        layout.addWidget(self.folder_label)

        self.file_list = QTreeWidget()
        self.file_list.setHeaderHidden(True)
        self.file_list.setSelectionMode(QTreeWidget.SingleSelection)
        self.file_list.itemChanged.connect(self.on_item_changed)
        self.file_list.itemSelectionChanged.connect(self._update_remove_button_state)
        layout.addWidget(self.file_list)

        controls = QHBoxLayout()
        self.select_btn = QPushButton(self.l10n("music_btn_select_folders", "📁 Выбрать папки"))
        self.select_btn.clicked.connect(self.select_folders)
        controls.addWidget(self.select_btn)

        self.remove_folder_btn = QPushButton(self.l10n("music_btn_remove_folder", "🗑 Удалить папку"))
        self.remove_folder_btn.setObjectName("removeFolderButton")
        self.remove_folder_btn.setEnabled(False)
        self.remove_folder_btn.clicked.connect(self.remove_selected_folder)
        controls.addWidget(self.remove_folder_btn)

        self.select_all_btn = QPushButton(self.l10n("music_btn_select_all", "✅ Выбрать все"))
        self.select_all_btn.clicked.connect(self.select_all_tracks)
        controls.addWidget(self.select_all_btn)

        self.unselect_all_btn = QPushButton(self.l10n("music_btn_unselect_all", "⬜ Снять все"))
        self.unselect_all_btn.clicked.connect(self.unselect_all_tracks)
        controls.addWidget(self.unselect_all_btn)

        self.clear_btn = QPushButton(self.l10n("music_btn_clear", "❌ Очистить"))
        self.clear_btn.clicked.connect(self.clear_folders)
        controls.addWidget(self.clear_btn)

        controls.addStretch()
        self.ok_btn = QPushButton("OK")
        self.ok_btn.clicked.connect(self.accept)
        controls.addWidget(self.ok_btn)
        layout.addLayout(controls)

        self.load_current_settings()

    def l10n(self, key, default=None):
        return LOCALIZATION.get(self.current_locale, {}).get(
            key, default if default is not None else key
        )

    def _audio_files(self):
        extensions = {".mp3", ".wav", ".ogg", ".flac", ".m4a", ".wma"}
        files = []
        for folder in self.music_folders:
            p = Path(folder)
            if not p.exists():
                continue
            for f in p.rglob("*"):
                if f.is_file() and f.suffix.lower() in extensions:
                    files.append(f)
        return sorted(files, key=lambda x: (str(x.parent), x.name.lower()))

    def load_current_settings(self):
        music = self.config.get_music_settings()
        self.music_folders = music.get("folders", [])
        if not self.music_folders and music.get("folder"):
            self.music_folders = [music.get("folder")]
        # Загружаем значение задержки
        delay = music.get("delay_minutes", 2)
        try:
            delay = int(delay)
        except (TypeError, ValueError):
            delay = 2
        self.delay_spinbox.setValue(delay)
        self._update_folder_label()
        selected_tracks = music.get("selected_tracks") if "selected_tracks" in music else None
        self.update_file_list(selected_tracks)

    def _update_folder_label(self):
        if not self.music_folders:
            self.folder_label.setText(self.l10n("music_folders_none", "Папки: не выбраны"))
        elif len(self.music_folders) == 1:
            self.folder_label.setText(
                self.l10n("music_folder_one", "Папка: {0}").format(self.music_folders[0])
            )
        else:
            self.folder_label.setText(
                self.l10n("music_folders_many", "Папок выбрано: {0}").format(len(self.music_folders))
            )

    def update_file_list(self, selected_tracks=None):
        self._updating_checks = True
        self.file_list.clear()
        self.track_items = []
        self.folder_items = []
        # None — настройки ещё нет (старый конфиг): отмечаем всё.
        # Пустой список — пользователь явно снял все галочки.
        has_selection = selected_tracks is not None
        selected = {str(Path(track).resolve()) for track in (selected_tracks or [])}
        files = self._audio_files()

        if not files:
            item = QTreeWidgetItem([self.l10n("music_no_files", "📭 В выбранных папках нет аудиофайлов")])
            item.setForeground(0, Qt.gray)
            self.file_list.addTopLevelItem(item)
            self._updating_checks = False
            return

        folders = {}
        for track in files:
            folder = str(track.parent)
            folders.setdefault(folder, []).append(track)

        for folder_path in sorted(folders.keys()):
            folder_name = Path(folder_path).name or folder_path
            folder_item = QTreeWidgetItem([f"📁 {folder_name}"])
            folder_item.setData(0, Qt.UserRole, folder_path)
            tristate_flag = getattr(Qt, "ItemIsAutoTristate", None)
            if tristate_flag is None and hasattr(Qt, "ItemFlag"):
                tristate_flag = getattr(Qt.ItemFlag, "ItemIsAutoTristate", None)
            if tristate_flag is None:
                tristate_flag = 0
            folder_item.setFlags(folder_item.flags() | Qt.ItemIsUserCheckable | tristate_flag)
            self.file_list.addTopLevelItem(folder_item)
            self.folder_items.append(folder_item)

            checked_count = 0
            tracks = sorted(folders[folder_path], key=lambda x: x.name.lower())
            for track in tracks:
                child = QTreeWidgetItem([f"   🎵 {track.name}"])
                child.setFlags(child.flags() | Qt.ItemIsUserCheckable)
                child.setData(0, Qt.UserRole, str(track))
                is_checked = (not has_selection) or (str(track.resolve()) in selected)
                child.setCheckState(0, Qt.Checked if is_checked else Qt.Unchecked)
                if is_checked:
                    checked_count += 1
                folder_item.addChild(child)
                self.track_items.append(child)

            if checked_count == 0:
                folder_item.setCheckState(0, Qt.Unchecked)
            elif checked_count == len(tracks):
                folder_item.setCheckState(0, Qt.Checked)
            else:
                folder_item.setCheckState(0, Qt.PartiallyChecked)

        self.file_list.expandAll()
        self._updating_checks = False
        self._update_remove_button_state()

    def _save_music_state(self):
        selected_tracks = [
            item.data(0, Qt.UserRole)
            for item in self.track_items
            if item.checkState(0) == Qt.Checked
        ]
        self.config.set_music_folders(self.music_folders)
        music = self.config.get_music_settings()
        music["selected_tracks"] = selected_tracks
        # Сохраняем задержку музыки
        music["delay_minutes"] = self.delay_spinbox.value()
        self.config.preferences["music"] = music

    def select_folders(self):
        # Запоминаем текущее состояние до добавления папок: ранее снятые
        # галочки у существующих треков не должны сбрасываться.
        known_tracks = {
            str(Path(item.data(0, Qt.UserRole)).resolve())
            for item in self.track_items
            if item.data(0, Qt.UserRole)
        }
        checked_tracks = {
            str(Path(item.data(0, Qt.UserRole)).resolve())
            for item in self.track_items
            if item.data(0, Qt.UserRole) and item.checkState(0) == Qt.Checked
        }

        folder = QFileDialog.getExistingDirectory(self, self.l10n("music_select_folder_title", "Выберите папку с музыкой"))
        added = False
        while folder:
            if folder not in self.music_folders:
                self.music_folders.append(folder)
                added = True
            folder = QFileDialog.getExistingDirectory(
                self,
                self.l10n(
                    "music_select_next_folder_title",
                    "Выберите следующую папку с музыкой (Отмена — завершить выбор)",
                ),
            )
        if not added:
            return

        # Новые треки из добавленных папок включаем по умолчанию,
        # а состояние галочек у уже известных треков сохраняем.
        current_tracks = {
            str(Path(f).resolve()) for f in self._audio_files()
        }
        new_tracks = current_tracks - known_tracks
        selected_tracks = sorted(checked_tracks | new_tracks)
        self._update_folder_label()
        self.update_file_list(selected_tracks)
        self._save_music_state()

    def _selected_folder_path(self):
        item = self.file_list.currentItem()
        if item is None:
            return None
        while item.parent() is not None:
            item = item.parent()
        folder_path = item.data(0, Qt.UserRole)
        if folder_path and folder_path in self.music_folders:
            return folder_path
        return None

    def _update_remove_button_state(self):
        if hasattr(self, "remove_folder_btn"):
            self.remove_folder_btn.setEnabled(self._selected_folder_path() is not None)

    def remove_selected_folder(self):
        folder_path = self._selected_folder_path()
        if not folder_path:
            return
        checked_tracks = {
            str(Path(item.data(0, Qt.UserRole)).resolve())
            for item in self.track_items
            if item.data(0, Qt.UserRole) and item.checkState(0) == Qt.Checked
        }
        self.music_folders = [
            folder for folder in self.music_folders if folder != folder_path
        ]
        self._update_folder_label()
        self.update_file_list(sorted(checked_tracks))
        self._save_music_state()

    def select_all_tracks(self):
        for item in self.track_items:
            item.setCheckState(0, Qt.Checked)
        for item in self.folder_items:
            item.setCheckState(0, Qt.Checked)
        self._save_music_state()

    def unselect_all_tracks(self):
        for item in self.track_items:
            item.setCheckState(0, Qt.Unchecked)
        for item in self.folder_items:
            item.setCheckState(0, Qt.Unchecked)
        self._save_music_state()

    def clear_folders(self):
        self.music_folders = []
        self.config.set_music_folders([])
        music = self.config.get_music_settings()
        music["selected_tracks"] = []
        self.config.preferences["music"] = music
        self._update_folder_label()
        self.file_list.clear()
        item = QTreeWidgetItem([self.l10n("music_disabled_item", "✅ Музыка отключена")])
        item.setForeground(0, Qt.green)
        self.file_list.addTopLevelItem(item)
        self._update_remove_button_state()


    def on_item_changed(self, item, _column):
        if getattr(self, "_updating_checks", False):
            return
        if item.childCount() > 0:
            # Снимая/ставя галочку папки, применяем состояние ко всем
            # вложенным трекам. PartiallyChecked не меняет детей.
            if item.checkState(0) == Qt.PartiallyChecked:
                return
            checked = item.checkState(0) == Qt.Checked
            self._updating_checks = True
            try:
                for index in range(item.childCount()):
                    item.child(index).setCheckState(
                        0, Qt.Checked if checked else Qt.Unchecked
                    )
            finally:
                self._updating_checks = False
        self._save_music_state()

    def accept(self):
        self._save_music_state()
        super().accept()
