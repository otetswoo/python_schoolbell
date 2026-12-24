#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QListWidget,
    QListWidgetItem, QDialogButtonBox, QTabWidget, QWidget, QLabel,
    QMessageBox
)

from src.lesson_dialog import LessonDialog
from src.config import WEEK_DAYS
from src.gui.localization import LOCALIZATION


class TemplatesEditorDialog(QDialog):
    """Диалог редактирования шаблонов расписания (обычное и сокращённое)"""
    
    def __init__(self, parent, schedule_variants, config):
        super().__init__(parent)
        self.current_locale = getattr(parent, "current_locale", None) or (
            config.get_locale() if hasattr(config, "get_locale") else "ru"
        )
        if self.current_locale not in ("ru", "en"):
            self.current_locale = "ru"
        self.setWindowTitle(self.l10n("templates_dialog_title", "📚 Редактирование шаблонов расписания"))
        self.resize(600, 500)
        
        self.schedule_variants = schedule_variants
        self.config = config
        self.lessons_data = {}  # Инициализация один раз в __init__
        
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        info = QLabel(self.l10n("templates_info", "Редактирование шаблонов расписания.\nИзменения применятся ко всем дням недели."))
        info.setWordWrap(True)
        layout.addWidget(info)
        
        # Вкладки для разных типов расписания
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        # Создаем вкладки для обычного и сокращённого расписания
        self.usual_widget = self.create_template_tab("usual", self.l10n("templates_usual_title", "Обычное расписание"))
        self.short_widget = self.create_template_tab("short", self.l10n("templates_short_title", "Сокращённое расписание"))
        
        self.tabs.addTab(self.usual_widget, self.l10n("templates_tab_usual", "📅 Обычное"))
        self.tabs.addTab(self.short_widget, self.l10n("templates_tab_short", "⏱️ Сокращённое"))
        
        bb = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        bb.button(QDialogButtonBox.Ok).setText("OK")
        bb.button(QDialogButtonBox.Cancel).setText(self.l10n("btn_cancel", "Отмена"))
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        layout.addWidget(bb)
    
    def l10n(self, key, default=None):
        return LOCALIZATION.get(self.current_locale, {}).get(
            key, default if default is not None else key
        )

    def create_template_tab(self, template_type, title):
        """Создает вкладку для редактирования шаблона"""
        widget = QWidget()
        layout = QVBoxLayout()
        widget.setLayout(layout)
        
        list_widget = QListWidget()
        layout.addWidget(list_widget)
        
        # Загружаем текущий шаблон
        lessons = []
        for key in WEEK_DAYS:
            if key in self.schedule_variants and template_type in self.schedule_variants[key]:
                lessons = self.schedule_variants[key][template_type]
                break
        
        # Добавляем в уже существующий словарь (не перезаписываем весь dict)
        self.lessons_data[template_type] = [dict(l) for l in lessons]
        self.refresh_list(template_type, list_widget)
        
        btn_layout = QHBoxLayout()
        
        add_btn = QPushButton(self.l10n("templates_btn_add", "➕ Добавить урок"))
        add_btn.clicked.connect(lambda checked=False, t=template_type, lw=list_widget: self.add_lesson(t, lw))
        btn_layout.addWidget(add_btn)
        
        edit_btn = QPushButton(self.l10n("templates_btn_edit", "✏️ Изменить"))
        edit_btn.clicked.connect(lambda checked=False, t=template_type, lw=list_widget: self.edit_lesson(t, lw))
        btn_layout.addWidget(edit_btn)
        
        del_btn = QPushButton(self.l10n("templates_btn_delete", "🗑️ Удалить"))
        del_btn.clicked.connect(lambda checked=False, t=template_type, lw=list_widget: self.delete_lesson(t, lw))
        btn_layout.addWidget(del_btn)
        
        clear_btn = QPushButton(self.l10n("templates_btn_clear", "🧹 Очистить шаблон"))
        clear_btn.clicked.connect(lambda checked=False, t=template_type: self.clear_template(t))
        btn_layout.addWidget(clear_btn)
        
        btn_layout.addStretch()
        layout.addLayout(btn_layout)
        
        # Сохраняем виджет списка в атрибуте для доступа из других методов
        setattr(self, f"list_widget_{template_type}", list_widget)
        
        return widget
    
    def refresh_list(self, template_type, list_widget=None):
        """Обновляет список уроков для шаблона"""
        if list_widget is None:
            list_widget = getattr(self, f"list_widget_{template_type}", None)
        if list_widget is None:
            return
        
        list_widget.clear()
        
        lessons = self.lessons_data.get(template_type, [])
        for i, l in enumerate(lessons):
            item = QListWidgetItem(f"{l.get('num', i+1):>2d} — {l.get('start','--:--')} → {l.get('end','--:--')}")
            list_widget.addItem(item)
    
    def add_lesson(self, template_type, list_widget=None):
        dlg = LessonDialog(self, locale=self.current_locale)
        if dlg.exec() == QDialog.Accepted:
            if template_type not in self.lessons_data:
                self.lessons_data[template_type] = []
            self.lessons_data[template_type].append(dlg.get_data())
            self.renumber(template_type)
            self.refresh_list(template_type, list_widget)
    
    def edit_lesson(self, template_type, list_widget=None):
        if list_widget is None:
            list_widget = getattr(self, f"list_widget_{template_type}", None)
        if list_widget is None:
            return
        
        idx = list_widget.currentRow()
        if idx < 0 or template_type not in self.lessons_data:
            return
        
        lessons = self.lessons_data[template_type]
        if idx >= len(lessons):
            return
        
        dlg = LessonDialog(self, lessons[idx], locale=self.current_locale)
        if dlg.exec() == QDialog.Accepted:
            lessons[idx] = dlg.get_data()
            self.renumber(template_type)
            self.refresh_list(template_type, list_widget)
    
    def delete_lesson(self, template_type, list_widget=None):
        if list_widget is None:
            list_widget = getattr(self, f"list_widget_{template_type}", None)
        if list_widget is None:
            return
        
        idx = list_widget.currentRow()
        if idx < 0 or template_type not in self.lessons_data:
            return
        
        lessons = self.lessons_data[template_type]
        if idx >= len(lessons):
            return
        
        lessons.pop(idx)
        self.renumber(template_type)
        self.refresh_list(template_type, list_widget)
    
    def clear_template(self, template_type):
        template_name = (
            self.l10n("templates_usual_title", "Обычное расписание")
            if template_type == "usual"
            else self.l10n("templates_short_title", "Сокращённое расписание")
        )
        reply = QMessageBox.question(
            self,
            self.l10n("templates_confirm_clear_title", "Подтверждение"),
            self.l10n(
                "templates_confirm_clear_text",
                "Вы уверены, что хотите очистить шаблон «{0}»?",
            ).format(template_name),
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self.lessons_data[template_type] = []
            self.refresh_list(template_type)
    
    def renumber(self, template_type):
        lessons = self.lessons_data.get(template_type, [])
        for i, l in enumerate(lessons):
            l["num"] = i + 1
    
    def get_templates(self):
        """Возвращает словрь с шаблонами"""
        return self.lessons_data
