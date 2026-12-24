#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Единая тема приложения для диалогов, меню и системных подсказок."""

from string import Template

from PySide6.QtGui import QColor, QPalette


APP_QSS_TEMPLATE = Template("""
QDialog {
    background-color: $window;
    color: $text;
}
QDialog QLabel {
    background: transparent;
    color: $text;
}
QDialog QLabel#dialogSectionTitle {
    font-weight: 600;
    color: $text;
    padding: 6px 0;
}
QDialog QLabel#dialogPathLabel {
    font-weight: 600;
    color: $text;
    padding: 8px 0;
}
QDialog QLabel#dialogAccentLabel {
    font-weight: 600;
    color: $accent;
}
QDialog QLabel#dialogWarningLabel {
    color: $danger;
    font-size: 11px;
}
QDialog QGroupBox {
    background-color: $surface;
    border: 1px solid $border_soft;
    border-radius: 9px;
    margin-top: 14px;
    padding: 14px 10px 8px 10px;
    color: $text;
    font-size: 12px;
    font-weight: 600;
}
QDialog QGroupBox::title {
    subcontrol-origin: padding;
    subcontrol-position: top left;
    left: 10px;
    top: 2px;
    padding: 0 4px;
    color: $text;
    background-color: $window;
}
QDialog QPushButton {
    background-color: $surface_alt;
    color: $text;
    border: 1px solid $border;
    border-radius: 6px;
    padding: 5px 12px;
    min-height: 18px;
    font-size: 12px;
}
QDialog QPushButton:hover { background-color: $border_soft; }
QDialog QPushButton:pressed { background-color: $border; }
QDialog QPushButton:disabled {
    color: $disabled;
    background-color: $surface;
    border-color: $border_soft;
}
QDialog QPushButton:focus {
    outline: none;
}
QDialog QLineEdit,
QDialog QSpinBox,
QDialog QDoubleSpinBox,
QDialog QComboBox,
QDialog QDateEdit,
QDialog QTimeEdit,
QDialog QDateTimeEdit,
QDialog QTextEdit,
QDialog QPlainTextEdit {
    background-color: $surface;
    color: $text;
    border: 1px solid $border;
    border-radius: 5px;
    padding: 3px 6px;
    selection-background-color: $accent_soft;
    selection-color: $text;
}
QDialog QSpinBox[invalid="true"] {
    border: 2px solid $danger;
    background-color: $danger_soft;
}
QDialog QComboBox::drop-down,
QDialog QDateEdit::drop-down {
    border: none;
    width: 18px;
}
QDialog QAbstractItemView {
    background-color: $surface;
    alternate-background-color: $surface_alt;
    color: $text;
    border: 1px solid $border_soft;
    border-radius: 7px;
    selection-background-color: $accent_soft;
    selection-color: $text;
    outline: 0;
}
QDialog QListWidget::item,
QDialog QTreeWidget::item,
QDialog QTableWidget::item {
    padding: 3px 4px;
}
QDialog QHeaderView::section {
    background-color: $surface_alt;
    color: $muted;
    border: none;
    border-bottom: 1px solid $border_soft;
    padding: 5px 8px;
    font-size: 11.5px;
    font-weight: 600;
}
QDialog QTableCornerButton::section {
    background-color: $surface_alt;
    border: none;
}
QDialog QCheckBox,
QDialog QRadioButton {
    color: $text;
    font-size: 12px;
    spacing: 5px;
}
QDialog QTabWidget::pane {
    border: 1px solid $border_soft;
    border-radius: 8px;
    background-color: $surface;
    top: -1px;
}
QDialog QTabBar::tab {
    background-color: transparent;
    color: $muted;
    padding: 6px 12px;
    border: 1px solid transparent;
    border-bottom: none;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
}
QDialog QTabBar::tab:selected {
    background-color: $surface;
    color: $text;
    border-color: $border_soft;
}
QDialog QTabBar::tab:hover { color: $text; }
QDialog QSlider::groove:horizontal {
    height: 4px;
    background-color: $border_soft;
    border-radius: 2px;
}
QDialog QSlider::sub-page:horizontal {
    background-color: $accent;
    border-radius: 2px;
}
QDialog QSlider::add-page:horizontal {
    background-color: $border_soft;
    border-radius: 2px;
}
QDialog QSlider::handle:horizontal {
    width: 12px;
    margin: -5px 0;
    border-radius: 6px;
    background-color: $accent;
    border: 1px solid $accent;
}
QCalendarWidget QWidget {
    background-color: $surface;
    color: $text;
}
QCalendarWidget QToolButton {
    background-color: transparent;
    color: $text;
    border: none;
    border-radius: 4px;
    padding: 3px 6px;
    font-weight: 600;
}
QCalendarWidget QToolButton:hover {
    background-color: $border_soft;
}
QCalendarWidget QAbstractItemView:enabled {
    background-color: $surface;
    color: $text;
    selection-background-color: $accent;
    selection-color: $accent_text;
    outline: 0;
}
QCalendarWidget QSpinBox {
    background-color: $surface;
    color: $text;
    border: 1px solid $border;
    border-radius: 4px;
    selection-background-color: $accent_soft;
    selection-color: $text;
}
QMenu {
    background-color: $menu_bg;
    color: $text;
    border: 1px solid $border;
    padding: 4px;
}
QMenu::item {
    padding: 5px 18px 5px 10px;
    border-radius: 4px;
}
QMenu::item:selected { background-color: $accent_soft; }
QMenu::separator {
    height: 1px;
    background-color: $border_soft;
    margin: 4px 6px;
}
QToolTip {
    background-color: $tooltip_bg;
    color: $tooltip_text;
    border: 1px solid $border;
    padding: 4px 6px;
}
""")


def build_app_stylesheet(colors):
    """Собирает QSS для диалогов, меню и подсказок из токенов темы."""
    return APP_QSS_TEMPLATE.substitute(colors)


def apply_application_theme(app, colors):
    """Применяет палитру и QSS приложения для единого стиля всех диалогов."""
    if app is None:
        return

    palette = app.palette()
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
    palette.setColor(QPalette.Disabled, QPalette.Text, QColor(colors["disabled"]))
    palette.setColor(QPalette.Disabled, QPalette.WindowText, QColor(colors["disabled"]))
    palette.setColor(QPalette.Disabled, QPalette.ButtonText, QColor(colors["disabled"]))
    app.setPalette(palette)
    app.setStyleSheet(build_app_stylesheet(colors))
