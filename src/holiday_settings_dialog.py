#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PySide6.QtCore import QDate, QLocale, QPoint, Qt
from PySide6.QtWidgets import (
    QAbstractItemView, QCalendarWidget, QComboBox, QDialog, QFormLayout,
    QFrame, QGroupBox, QHBoxLayout, QLabel, QListWidget, QListWidgetItem,
    QMessageBox, QPushButton, QSpinBox, QVBoxLayout, QWidget,
)

from src.config_manager import ConfigManager


class HolidayDateInput(QWidget):
    """Выбор даты: календарь по нажатию на дату и ручной ввод день/месяц/год."""

    def __init__(self, parent=None, locale="ru", tr=None):
        super().__init__(parent)
        self.locale = locale if locale in ("ru", "en") else "ru"
        self.tr = tr or (lambda key, fallback=None: fallback or key)
        self._date = QDate.currentDate()
        self._min_date = QDate(2000, 1, 1)
        self._max_date = QDate(2100, 12, 31)
        self._updating = False
        self._popup = None

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)

        self.date_button = QPushButton()
        self.date_button.setObjectName("datePickerButton")
        self.date_button.setToolTip(
            self.tr(
                "holidays_calendar_tooltip",
                "Нажмите, чтобы выбрать дату в календаре",
            )
        )
        self.date_button.clicked.connect(self._show_calendar)
        layout.addWidget(self.date_button)

        self.day_spin = QSpinBox()
        self.day_spin.setRange(1, 31)
        self.day_spin.setFixedWidth(50)
        self.day_spin.setToolTip(self.tr("holidays_day_tooltip", "День"))
        self.day_spin.setAccessibleName(self.tr("holidays_day_tooltip", "День"))
        layout.addWidget(self.day_spin)

        self.month_spin = QSpinBox()
        self.month_spin.setRange(1, 12)
        self.month_spin.setFixedWidth(50)
        self.month_spin.setToolTip(self.tr("holidays_month_tooltip", "Номер месяца"))
        self.month_spin.setAccessibleName(
            self.tr("holidays_month_tooltip", "Номер месяца")
        )
        layout.addWidget(self.month_spin)

        self.year_spin = QSpinBox()
        self.year_spin.setRange(2000, 2100)
        self.year_spin.setFixedWidth(70)
        self.year_spin.setToolTip(self.tr("holidays_year_tooltip", "Год"))
        self.year_spin.setAccessibleName(self.tr("holidays_year_tooltip", "Год"))
        layout.addWidget(self.year_spin)

        for spin in (self.day_spin, self.month_spin, self.year_spin):
            spin.setKeyboardTracking(False)
            spin.valueChanged.connect(self._on_manual_changed)

        self.setDate(QDate.currentDate())

    def date(self):
        return QDate(self._date)

    def setDate(self, date):
        if not isinstance(date, QDate) or not date.isValid():
            return
        if date < self._min_date:
            date = self._min_date
        elif date > self._max_date:
            date = self._max_date
        self._date = QDate(date)
        self._sync_widgets()

    def setDateRange(self, min_date, max_date):
        if min_date.isValid():
            self._min_date = QDate(min_date)
        if max_date.isValid():
            self._max_date = QDate(max_date)
        self._updating = True
        self.year_spin.setRange(self._min_date.year(), self._max_date.year())
        self._updating = False
        self.setDate(self._date)

    def _sync_widgets(self):
        self._updating = True
        try:
            self.day_spin.setMaximum(self._date.daysInMonth())
            self.day_spin.setValue(self._date.day())
            self.month_spin.setValue(self._date.month())
            self.year_spin.setValue(self._date.year())
            self.date_button.setText(self._date.toString("dd.MM.yyyy"))
            self.date_button.setToolTip(
                self.tr(
                    "holidays_calendar_tooltip",
                    "Нажмите, чтобы выбрать дату в календаре",
                )
            )
        finally:
            self._updating = False

    def _on_manual_changed(self, _value=None):
        if self._updating:
            return
        year = self.year_spin.value()
        month = self.month_spin.value()
        day = self.day_spin.value()
        max_day = QDate(year, month, 1).daysInMonth()
        if day > max_day:
            day = max_day
        candidate = QDate(year, month, day)
        if not candidate.isValid():
            self._sync_widgets()
            return
        if candidate < self._min_date:
            candidate = QDate(self._min_date)
        elif candidate > self._max_date:
            candidate = QDate(self._max_date)
        self._date = candidate
        self._updating = True
        try:
            self.day_spin.setMaximum(self._date.daysInMonth())
            self.day_spin.setValue(self._date.day())
            self.month_spin.setValue(self._date.month())
            self.year_spin.setValue(self._date.year())
            self.date_button.setText(self._date.toString("dd.MM.yyyy"))
        finally:
            self._updating = False

    def _show_calendar(self):
        if self._popup is not None:
            try:
                self._popup.close()
            except RuntimeError:
                pass
        popup = QFrame(self, Qt.Popup | Qt.FramelessWindowHint)
        popup.setObjectName("calendarPopup")
        popup_layout = QVBoxLayout(popup)
        popup_layout.setContentsMargins(2, 2, 2, 2)
        calendar = QCalendarWidget(popup)
        calendar.setGridVisible(False)
        calendar.setVerticalHeaderFormat(QCalendarWidget.NoVerticalHeader)
        calendar.setDateRange(self._min_date, self._max_date)
        calendar.setSelectedDate(self._date)
        popup_layout.addWidget(calendar)

        def choose(date):
            self.setDate(date)
            popup.close()

        calendar.clicked.connect(choose)
        calendar.activated.connect(choose)
        popup.adjustSize()
        target = self.date_button.mapToGlobal(
            QPoint(0, self.date_button.height())
        )
        popup.move(target)
        self._popup = popup
        popup.show()
        calendar.setFocus()


class HolidaySettingsDialog(QDialog):
    """Настройка графика каникул и ручного режима."""

    def __init__(self, parent, config_manager: ConfigManager, tr=None, locale="ru"):
        super().__init__(parent)
        self.config = config_manager
        self.tr = tr or (lambda key, fallback=None: fallback or key)
        self.locale = locale if locale in ("ru", "en") else "ru"
        self.qt_locale = QLocale(self.locale)
        self.date_format = (
            "d MMMM yyyy" if self.locale == "ru" else "MMMM d, yyyy"
        )
        self.periods = list(config_manager.get_holidays()["periods"])

        self.setWindowTitle(self.tr("holidays_dialog_title", "🏖 График каникул"))
        self.resize(620, 500)

        layout = QVBoxLayout(self)

        info = QLabel(self.tr(
            "holidays_info",
            "Периоды каникул включают обе граничные даты. "
            "В автоматическом режиме состояние определяется текущей датой.",
        ))
        info.setWordWrap(True)
        layout.addWidget(info)

        mode_layout = QHBoxLayout()
        mode_layout.addWidget(QLabel(self.tr("holidays_mode_label", "Режим:")))
        self.mode_combo = QComboBox()
        self.mode_combo.addItem(self.tr("holidays_mode_auto", "Автоматически"), "auto")
        self.mode_combo.addItem(self.tr("holidays_mode_on", "Включить принудительно"), "on")
        self.mode_combo.addItem(self.tr("holidays_mode_off", "Выключить принудительно"), "off")
        current_mode = config_manager.get_holiday_mode()
        index = self.mode_combo.findData(current_mode)
        self.mode_combo.setCurrentIndex(index if index >= 0 else 0)
        mode_layout.addWidget(self.mode_combo, stretch=1)
        layout.addLayout(mode_layout)

        periods_group = QGroupBox(self.tr("holidays_periods_group", "Периоды каникул"))
        periods_layout = QVBoxLayout(periods_group)
        self.periods_list = QListWidget()
        self.periods_list.setSelectionMode(QAbstractItemView.SingleSelection)
        self.periods_list.itemSelectionChanged.connect(self.on_selection_changed)
        periods_layout.addWidget(self.periods_list)

        dates_layout = QFormLayout()
        self.start_edit = HolidayDateInput(
            self, locale=self.locale, tr=self.tr
        )
        self.end_edit = HolidayDateInput(
            self, locale=self.locale, tr=self.tr
        )
        for date_edit in (self.start_edit, self.end_edit):
            date_edit.setDateRange(QDate(2000, 1, 1), QDate(2100, 12, 31))
            date_edit.setDate(QDate.currentDate())
        dates_layout.addRow(
            self.tr("holidays_start", "Начало:"), self.start_edit
        )
        dates_layout.addRow(
            self.tr("holidays_end", "Окончание:"), self.end_edit
        )
        periods_layout.addLayout(dates_layout)

        date_hint = QLabel(self.tr(
            "holidays_date_hint",
            "Нажмите на дату, чтобы открыть календарь, или задайте её вручную: день, номер месяца и год.",
        ))
        date_hint.setWordWrap(True)
        date_hint.setObjectName("dialogHintLabel")
        periods_layout.addWidget(date_hint)

        buttons_layout = QHBoxLayout()
        self.add_btn = QPushButton(self.tr("btn_add_holiday", "➕ Добавить"))
        self.add_btn.clicked.connect(self.add_period)
        buttons_layout.addWidget(self.add_btn)

        self.edit_btn = QPushButton(self.tr("btn_edit_holiday", "✏️ Изменить"))
        self.edit_btn.clicked.connect(self.update_period)
        buttons_layout.addWidget(self.edit_btn)

        self.delete_btn = QPushButton(self.tr("btn_delete_holiday", "🗑️ Удалить"))
        self.delete_btn.clicked.connect(self.delete_period)
        buttons_layout.addWidget(self.delete_btn)
        buttons_layout.addStretch()
        periods_layout.addLayout(buttons_layout)

        layout.addWidget(periods_group, stretch=1)

        dialog_buttons = QHBoxLayout()
        dialog_buttons.addStretch()
        cancel_btn = QPushButton(self.tr("btn_cancel", "Отмена"))
        cancel_btn.clicked.connect(self.reject)
        dialog_buttons.addWidget(cancel_btn)
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        dialog_buttons.addWidget(ok_btn)
        layout.addLayout(dialog_buttons)

        self.reload_list()

    def _format_date(self, iso_date):
        date = QDate.fromString(iso_date, "yyyy-MM-dd")
        if not date.isValid():
            return iso_date
        return self.qt_locale.toString(date, self.date_format)

    def _period_text(self, period):
        return (
            f"{self._format_date(period['start'])} — "
            f"{self._format_date(period['end'])}"
        )

    def reload_list(self, select_index=None):
        self.periods_list.blockSignals(True)
        self.periods_list.clear()
        for period in self.periods:
            item = QListWidgetItem(self._period_text(period))
            item.setData(Qt.UserRole, period)
            self.periods_list.addItem(item)
        self.periods_list.blockSignals(False)

        if select_index is not None and 0 <= select_index < self.periods_list.count():
            self.periods_list.setCurrentRow(select_index)

    def on_selection_changed(self):
        item = self.periods_list.currentItem()
        if not item:
            return
        period = item.data(Qt.UserRole)
        start = QDate.fromString(period.get("start", ""), "yyyy-MM-dd")
        end = QDate.fromString(period.get("end", ""), "yyyy-MM-dd")
        if start.isValid():
            self.start_edit.setDate(start)
        if end.isValid():
            self.end_edit.setDate(end)

    def _read_dates(self):
        start = self.start_edit.date().toString("yyyy-MM-dd")
        end = self.end_edit.date().toString("yyyy-MM-dd")
        if start > end:
            QMessageBox.warning(
                self,
                self.tr("error_title", "Ошибка"),
                self.tr(
                    "holidays_error_order",
                    "Дата начала не может быть позже даты окончания.",
                ),
            )
            return None
        return {"start": start, "end": end}

    def add_period(self):
        period = self._read_dates()
        if period is None:
            return
        self.periods.append(period)
        self.periods.sort(key=lambda item: item["start"])
        self.reload_list(select_index=self.periods.index(period))

    def update_period(self):
        row = self.periods_list.currentRow()
        if row < 0:
            return
        period = self._read_dates()
        if period is None:
            return
        self.periods[row] = period
        self.periods.sort(key=lambda item: item["start"])
        self.reload_list(select_index=self.periods.index(period))

    def delete_period(self):
        row = self.periods_list.currentRow()
        if row < 0:
            return
        self.periods.pop(row)
        self.reload_list(select_index=max(0, min(row, len(self.periods) - 1)))

    def accept(self):
        self.config.set_holiday_mode(self.mode_combo.currentData())
        self.config.set_holiday_periods(self.periods)
        self.config.save_preferences(self.config.preferences)
        super().accept()
