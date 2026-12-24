#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PySide6.QtWidgets import (
    QDialog, QHBoxLayout, QPushButton, QTextBrowser, QVBoxLayout,
)


class HelpDialog(QDialog):
    """Окно справки по настройке и логике работы программы."""

    def __init__(self, parent=None, tr=None, locale="ru"):
        super().__init__(parent)
        if tr is None and parent is not None and hasattr(parent, "tr"):
            tr = parent.tr
        if tr is None:
            from src.gui.localization import LOCALIZATION
            def tr(key, fallback=None):
                return LOCALIZATION.get(locale, {}).get(
                    key, fallback if fallback is not None else key
                )
        self.tr = tr
        self.locale = locale

        self.setWindowTitle(self.tr("help_title", "Справка"))
        self.resize(680, 620)

        layout = QVBoxLayout(self)
        self.browser = QTextBrowser()
        self.browser.setObjectName("helpBrowser")
        self.browser.setOpenExternalLinks(False)
        self.browser.setHtml(self.tr("help_html", ""))
        layout.addWidget(self.browser)

        buttons = QHBoxLayout()
        buttons.addStretch()
        close_btn = QPushButton(self.tr("btn_close", "Закрыть"))
        close_btn.clicked.connect(self.accept)
        buttons.addWidget(close_btn)
        layout.addLayout(buttons)
