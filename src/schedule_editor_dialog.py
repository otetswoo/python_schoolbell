#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QPushButton, QListWidget,
    QListWidgetItem, QDialogButtonBox, QMenu, QMessageBox
)

from src.lesson_dialog import LessonDialog
from src.config import WEEK_DAYS_RU, WEEK_DAYS
from src.gui.localization import LOCALIZATION


class ScheduleEditorDialog(QDialog):
    def __init__(self, parent, day_ru, variant, lessons, schedule_variants=None):
        super().__init__(parent)
        self.current_locale = getattr(parent, "current_locale", None) or "ru"
        if self.current_locale not in ("ru", "en"):
            self.current_locale = "ru"
        self.day_ru = day_ru
        self.variant = variant
        day_names_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        day_display = (
            day_ru if self.current_locale == "ru"
            else day_names_en[WEEK_DAYS_RU.index(day_ru)] if day_ru in WEEK_DAYS_RU else day_ru
        )
        variant_key = {
            "usual": "variant_usual",
            "short": "variant_short",
            "none": "variant_none",
        }.get(variant)
        variant_display = (
            self.l10n(variant_key, variant) if variant_key else variant
        )
        self.setWindowTitle(
            self.l10n("schedule_editor_title", "Редактор: {0} ({1})").format(
                day_display, variant_display
            )
        )
        self.resize(500, 400)
        
        self.parent_window = parent
        self.schedule_variants = schedule_variants or {}
        
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        self.list = QListWidget()
        layout.addWidget(self.list)
        
        self.lessons = [dict(l) for l in lessons]
        self.refresh()
        
        btn_layout = QHBoxLayout()
        
        add_btn = QPushButton(self.l10n("schedule_btn_add", "Добавить"))
        add_btn.clicked.connect(self.add_lesson)
        btn_layout.addWidget(add_btn)
        
        edit_btn = QPushButton(self.l10n("schedule_btn_edit", "Изменить"))
        edit_btn.clicked.connect(self.edit_lesson)
        btn_layout.addWidget(edit_btn)
        
        del_btn = QPushButton(self.l10n("schedule_btn_delete", "Удалить"))
        del_btn.clicked.connect(self.delete_lesson)
        btn_layout.addWidget(del_btn)
        
        clear_btn = QPushButton(self.l10n("schedule_btn_clear_day", "🗑️ Очистить день"))
        clear_btn.clicked.connect(self.clear_day)
        btn_layout.addWidget(clear_btn)
        
        btn_layout.addStretch()
        
        # Кнопки перемещения вверх/вниз
        up_btn = QPushButton(self.l10n("schedule_btn_up", "⬆️ Вверх"))
        up_btn.clicked.connect(self.move_up)
        btn_layout.addWidget(up_btn)
        
        down_btn = QPushButton(self.l10n("schedule_btn_down", "⬇️ Вниз"))
        down_btn.clicked.connect(self.move_down)
        btn_layout.addWidget(down_btn)
        
        btn_layout.addStretch()
        
        # Кнопка "Вставить из" с меню
        paste_btn = QPushButton(self.l10n("schedule_btn_paste_from", "📋 Вставить из"))
        paste_menu = QMenu(self)
        
        # Шаблоны
        templates_menu = paste_menu.addMenu(self.l10n("schedule_menu_templates", "📚 Шаблоны"))
        if "usual" in self.schedule_variants.get(WEEK_DAYS[0], {}):
            templates_menu.addAction(self.l10n("schedule_menu_usual", "Обычное расписание")).triggered.connect(lambda: self.paste_from_template("usual"))
        if "short" in self.schedule_variants.get(WEEK_DAYS[0], {}):
            templates_menu.addAction(self.l10n("schedule_menu_short", "Сокращённое расписание")).triggered.connect(lambda: self.paste_from_template("short"))
        
        paste_menu.addSeparator()
        
        # Дни недели
        days_menu = paste_menu.addMenu(self.l10n("schedule_menu_days", "📅 Дни недели"))
        day_names_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        day_names = WEEK_DAYS_RU if self.current_locale == "ru" else day_names_en
        for i, day in enumerate(day_names):
            day_key = WEEK_DAYS_RU[i]
            days_menu.addAction(day).triggered.connect(
                lambda checked=False, d=day_key: self.paste_from_day(d)
            )
        
        paste_btn.setMenu(paste_menu)
        btn_layout.addWidget(paste_btn)
        
        layout.addLayout(btn_layout)
        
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

    def refresh(self):
        self.list.clear()
        for i, l in enumerate(self.lessons):
            item = QListWidgetItem(f"{l.get('num', i+1):>2d} — {l.get('start','--:--')} → {l.get('end','--:--')}")
            self.list.addItem(item)
    
    def add_lesson(self):
        next_num = (max((l.get("num", 0) for l in self.lessons), default=0) + 1)
        dlg = LessonDialog(self, {"num": next_num, "start": "08:00", "end": "08:40"}, locale=self.current_locale)
        if dlg.exec() == QDialog.Accepted:
            new_lesson = dlg.get_data()
            existing = next((i for i, l in enumerate(self.lessons) if l.get("num") == new_lesson["num"]), None)
            if existing is not None:
                existing_start = self.lessons[existing].get("start", "00:00")
                if self.current_locale == "ru":
                    action = "ниже" if new_lesson["start"] >= existing_start else "выше"
                else:
                    action = "below" if new_lesson["start"] >= existing_start else "above"
                reply = QMessageBox.question(
                    self,
                    self.l10n("schedule_duplicate_title", "Номер уже существует"),
                    self.l10n("schedule_duplicate_text", "Урок №{0} уже задан.\nЗаменить существующий урок или вставить {1} него?").format(
                        new_lesson["num"], action
                    ),
                    QMessageBox.Yes | QMessageBox.No,
                )
                if reply == QMessageBox.Yes:
                    self.lessons[existing] = new_lesson
                else:
                    self.lessons.append(new_lesson)
            else:
                self.lessons.append(new_lesson)
            self.lessons.sort(key=lambda l: l.get("start", "99:99"))
            self.renumber()
            self.refresh()
    
    def edit_lesson(self):
        idx = self.list.currentRow()
        if idx < 0:
            return
        dlg = LessonDialog(self, self.lessons[idx], locale=self.current_locale)
        if dlg.exec() == QDialog.Accepted:
            self.lessons[idx] = dlg.get_data()
            self.renumber()
            self.refresh()
    
    def delete_lesson(self):
        idx = self.list.currentRow()
        if idx < 0:
            return
        self.lessons.pop(idx)
        self.renumber()
        self.refresh()
    
    def clear_day(self):
        reply = QMessageBox.question(
            self,
            self.l10n("schedule_confirm_clear_day_title", "Подтверждение"),
            self.l10n("schedule_confirm_clear_day_text", "Вы уверены, что хотите очистить расписание этого дня?"),
            QMessageBox.Yes | QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            self.lessons = []
            self.refresh()
    
    def paste_from_template(self, template_name):
        """Вставить расписание из шаблона"""
        # Берем шаблон из любого дня (они одинаковые)
        for key in WEEK_DAYS:
            if key in self.schedule_variants and template_name in self.schedule_variants[key]:
                template = self.schedule_variants[key][template_name]
                self.lessons = [dict(l) for l in template]
                self.renumber()
                self.refresh()
                return
        QMessageBox.warning(self, self.l10n("error_title", "Ошибка"), self.l10n("schedule_template_not_found", "Шаблон не найден"))
    
    def paste_from_day(self, day_ru):
        """Вставить расписание из другого дня"""
        if day_ru not in WEEK_DAYS_RU:
            return
        
        idx = WEEK_DAYS_RU.index(day_ru)
        key = WEEK_DAYS[idx]
        
        # Получаем вариант для этого дня из родительского окна
        if hasattr(self.parent_window, 'day_variants'):
            variant = self.parent_window.day_variants.get(day_ru, "usual")
        else:
            variant = "usual"
        
        source_lessons = self.schedule_variants.get(key, {}).get(variant, [])
        if not source_lessons:
            day_names_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            day_display = (
                day_ru if self.current_locale == "ru" else day_names_en[WEEK_DAYS_RU.index(day_ru)]
            )
            QMessageBox.information(
                self,
                self.l10n("warning_title", "Информация"),
                self.l10n("schedule_empty_day", "Расписание для {0} пустое").format(day_display),
            )
            return
        
        self.lessons = [dict(l) for l in source_lessons]
        self.renumber()
        self.refresh()
    
    def move_up(self):
        idx = self.list.currentRow()
        if idx > 0:
            self.lessons[idx-1], self.lessons[idx] = self.lessons[idx], self.lessons[idx-1]
            self.renumber()
            self.refresh()
            self.list.setCurrentRow(idx-1)
    
    def move_down(self):
        idx = self.list.currentRow()
        if 0 <= idx < len(self.lessons) - 1:
            self.lessons[idx+1], self.lessons[idx] = self.lessons[idx], self.lessons[idx+1]
            self.renumber()
            self.refresh()
            self.list.setCurrentRow(idx+1)
    
    def renumber(self):
        for i, l in enumerate(self.lessons):
            l["num"] = i + 1
    
    def get_lessons(self):
        return self.lessons
