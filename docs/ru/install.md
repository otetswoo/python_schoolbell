<p align="center"><a href="../../README.ru.md">← README</a> · <a href="../install.md">English</a> · <b>Русский</b></p>

**На этой странице:** [Использование](usage.md) · [Сборка](building.md) · [Решение проблем](troubleshooting.md)

# Установка и удаление

School Bell поддерживает только Linux. Текущая версия исходников — **1.2.1** (`VERSION` в `src/config.py`).

## Требования

- Python 3.10 или новее (проверено с Python 3.12.13).
- PySide6 6 с модулями `QtCore`, `QtGui`, `QtWidgets` и `QtMultimedia` (в среде подготовки — 6.11.2).
- PyYAML (в среде подготовки — 6.0.2).
- PyInstaller (в среде подготовки — 6.20.0) — только для сборки AppImage; для обычного запуска не требуется.
- Инструменты сборки: `dpkg-deb` и `fakeroot` (DEB), `rpmbuild` (RPM), `appimagetool` в `PATH` или в переменной `APPIMAGETOOL` (AppImage).
- Системные пакеты:
  - ALT Linux: `python3-module-pyside6`, `python3-module-yaml`;
  - Debian/Ubuntu: `python3-pyside6.qtcore`, `python3-pyside6.qtgui`, `python3-pyside6.qtwidgets`, `python3-pyside6.qtmultimedia`, `python3-yaml`.
- Графическая сессия (X11 или Wayland). Из консоли без дисплея приложение не работает.

## Пакеты в релизах

Пакеты DEB и RPM публикуются на вкладке [releases](https://github.com/otetswoo/python_schoolbell/releases); последний релиз доступен по адресу [releases/latest](https://github.com/otetswoo/python_schoolbell/releases/latest). Имена ассетов следуют шаблонам:

- `SchoolBell_<версия>_all.deb` — пакет DEB для Debian и Ubuntu;
- `SchoolBell_<версия>_noarch.rpm` — пакет RPM для ALT Linux и других RPM-дистрибутивов.

Рекомендуемый способ установки и обновления — скрипт `install.sh` из корня репозитория. Он определяет дистрибутив и менеджер пакетов, скачивает подходящий пакет последнего релиза и устанавливает его:

```sh
curl -fsSL https://raw.githubusercontent.com/otetswoo/python_schoolbell/main/install.sh -o /tmp/school-bell-install.sh
bash /tmp/school-bell-install.sh
```

Запускайте скрипт обычным пользователем: `sudo` запрашивается только для установки пакета и системных команд. Ключи: `--help` показывает справку, `--dry-run` скачивает пакет и показывает, что будет установлено, не изменяя систему. Временные файлы удаляются, а после установки скрипт обновляет кеши иконок приложений.

Если удобнее установить скачанный пакет вручную, используйте команды ниже. AppImage в релизы по-прежнему не входит.

## Debian и Ubuntu (DEB)

Скачайте `SchoolBell_<версия>_all.deb` со страницы [releases](https://github.com/otetswoo/python_schoolbell/releases) и выполните:

```sh
sudo apt install ./SchoolBell_<версия>_all.deb
```

Вариант с `dpkg`:

```sh
sudo dpkg -i SchoolBell_<версия>_all.deb
sudo apt-get install -f
```

Пакет устанавливает приложение в `/usr/share/school-bell`, launcher — в `/usr/bin/school-bell`, desktop-файл и значок — в стандартные каталоги `/usr/share`. Пакет зависит от системных Python и PySide6 и не включает собственный Python runtime.

Удаление (пользовательские данные в `~/.local/share/school-bell` сохраняются):

```sh
sudo apt remove school-bell
```

## ALT Linux (RPM)

Скачайте `SchoolBell_<версия>_noarch.rpm` со страницы [releases](https://github.com/otetswoo/python_schoolbell/releases) и установите его через `apt-get`:

```sh
sudo apt-get install -y -- "$(realpath SchoolBell_<версия>_noarch.rpm)"
```

`-y` отвечает «да» на запрос apt. `--` завершает разбор опций, чтобы путь считался файлом пакета, а не ключом. `$(realpath …)` даёт полный путь к локальному файлу; команда ставит этот файл с диска и ничего не скачивает. Если apt отказывается устанавливать более старую версию поверх новой, сначала убедитесь, что понижение действительно нужно, и только затем добавьте в ту же команду `-o APT::Get::allow-downgrade=true`. Не добавляйте эту опцию по умолчанию.

Пакет также можно собрать из исходников командой `bash build_scripts/build_rpm.sh` (см. [docs/ru/building.md](building.md)). В RPM-дистрибутивах с `dnf` или `zypper` тот же пакет устанавливается соответствующим менеджером пакетов.

Удаление:

```sh
sudo apt-get remove school-bell
```

Пользовательские настройки и журналы остаются в `~/.local/share/school-bell`.

## Запуск из исходников

```sh
git clone https://github.com/otetswoo/python_schoolbell.git
cd python_schoolbell

python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install PySide6 PyYAML

python school_bell.py
```

После установки системных пакетов из раздела требований виртуальное окружение не обязательно. У приложения нет флагов командной строки: аргументы не используются.

## AppImage

> AppImage не входит в релизы, его сборка в среде подготовки не выполнялась, и переносимость не гарантируется.

Сборка через PyInstaller и appimagetool:

```sh
python3 -m pip install --user pyinstaller
bash build_scripts/build_appimage.sh
chmod +x dist/SchoolBell_<версия>_x86_64.AppImage
./dist/SchoolBell_<версия>_x86_64.AppImage
```

AppImage включает Python, PySide6, Qt-плагины и ресурсы приложения, но совместимость по-прежнему зависит от glibc среды сборки. Для старых дистрибутивов собирайте его в среде с более старой glibc. FUSE может быть недоступен: используйте `APPIMAGE_EXTRACT_AND_RUN=1` или распакуйте образ. Воспроизведение звука проверяйте на целевой системе. Подробности — в [docs/ru/building.md](building.md#3-appimage).

## Где хранятся пользовательские данные

При запуске из каталога проекта настройки и рабочие файлы находятся рядом с `school_bell.py`:

- `preferences.yml` — пользовательские настройки;
- `schedule.yml` — расписание;
- `music/` — музыка по умолчанию;
- `logs/` — журнал событий.

В установленной версии (DEB, RPM или AppImage) пользовательские данные хранятся отдельно от программы:

```text
$XDG_DATA_HOME/school-bell/       # если XDG_DATA_HOME задан
~/.local/share/school-bell/       # по умолчанию
```

В этом каталоге создаются `preferences.yml`, `schedule.yml`, `music/` и `logs/`. Звуки и расписание по умолчанию входят в пакет и не требуют записи в системные каталоги. При сохранении настроек рядом с `preferences.yml` создаётся резервная копия `preferences.yml.bak`; при ошибке чтения `preferences.yml` программа пытается восстановить настройки из резервной копии.

Файлы `preferences.yml` и `preferences.yml.bak` являются локальными и не отслеживаются Git.

## Автозапуск

Автозапуск при входе в систему включается и выключается в главном окне: меню «Настройки → Автозапуск при входе в систему». Программа создаёт или удаляет файл `~/.config/autostart/school-bell.desktop` (или `$XDG_CONFIG_HOME/autostart/school-bell.desktop`, если переменная `XDG_CONFIG_HOME` задана). Команда запуска автоматически выбирается для установленного пакета, AppImage или запуска из исходников.

Файл автозапуска также совместим с инструментами рабочих столов (Gnome, XFCE4, KDE). При необходимости его можно создать вручную, например для XFCE4: «Параметры → Сеанс и запуск → Автозапуск приложений». Пример:

```ini
[Desktop Entry]
Type=Application
Name=School Bell
Exec=school-bell
Icon=school-bell
Hidden=false
X-GNOME-Autostart-enabled=true
X-GNOME-Autostart-Delay=10
```

Задержка 10 секунд даёт звуковой системе время инициализироваться. Если компьютер стоит в доступном месте, дополнительно настройте блокировку экрана средствами рабочего стола и отдельную учётную запись для работы звонков.
