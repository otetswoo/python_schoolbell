#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""Управление автозапуском School Bell через XDG autostart."""

import os
import shlex
import sys
from pathlib import Path

from src.config import INSTALLED, VERSION


AUTOSTART_FILENAME = "school-bell.desktop"
APP_NAME = "School Bell"
APP_NAME_RU = "Школьные звонки"


def _autostart_dir():
    config_home = os.environ.get("XDG_CONFIG_HOME", "").strip()
    if config_home and os.path.isabs(config_home):
        base = Path(config_home)
    else:
        base = Path.home() / ".config"
    return base / "autostart"


def autostart_file_path():
    return _autostart_dir() / AUTOSTART_FILENAME


def _escape_exec_arg(value):
    value = str(value).replace("%", "%%")
    if any(ch.isspace() for ch in value) or any(
        ch in value for ch in '"\'\\><~|&;$*?#()`'
    ):
        value = (
            value.replace("\\", "\\\\")
            .replace('"', '\\"')
            .replace("`", "\\`")
            .replace("$", "\\$")
        )
        return f'"{value}"'
    return value


def build_launch_command():
    """Возвращает команду запуска для установленной/исходной/AppImage версии."""
    appimage = os.environ.get("APPIMAGE", "").strip()
    if appimage:
        args = [appimage]
    elif getattr(sys, "frozen", False):
        args = [sys.executable]
    elif INSTALLED and Path("/usr/bin/school-bell").exists():
        args = ["/usr/bin/school-bell"]
    else:
        script = Path(__file__).resolve().parent.parent / "school_bell.py"
        args = [sys.executable, str(script)]
    return " ".join(_escape_exec_arg(arg) for arg in args)


def build_desktop_entry():
    command = build_launch_command()
    return (
        "[Desktop Entry]\n"
        "Type=Application\n"
        f"Name={APP_NAME}\n"
        f"Name[ru]={APP_NAME_RU}\n"
        "Comment=School bell automation with schedule, break music, anthem and announcements\n"
        "Comment[ru]=Автоматизация школьных звонков: расписание, музыка на переменах, гимн и объявления\n"
        f"Exec={command}\n"
        "Icon=school-bell\n"
        "Terminal=false\n"
        "Categories=Education;\n"
        "Keywords=school;bell;schedule;automation;\n"
        "Keywords[ru]=школа;звонок;расписание;автоматизация;\n"
        "StartupWMClass=school-bell\n"
        "StartupNotify=true\n"
        "Hidden=false\n"
        "X-GNOME-Autostart-enabled=true\n"
        "X-GNOME-Autostart-Delay=10\n"
        f"X-SchoolBell-Version={VERSION}\n"
    )


def is_autostart_enabled():
    path = autostart_file_path()
    if not path.exists():
        return False
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("Hidden="):
            if stripped.split("=", 1)[1].strip().lower() == "true":
                return False
        if stripped.startswith("X-GNOME-Autostart-enabled="):
            if stripped.split("=", 1)[1].strip().lower() == "false":
                return False
    return True


def set_autostart(enabled):
    """Включает или выключает автозапуск; возвращает путь к .desktop-файлу."""
    path = autostart_file_path()
    if enabled:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(build_desktop_entry(), encoding="utf-8")
        try:
            path.chmod(0o644)
        except OSError:
            pass
        return path
    if path.exists():
        path.unlink()
    return path
