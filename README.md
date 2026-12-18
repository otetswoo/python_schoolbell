# School Bell

[Русский](#русская-версия) · [English](#english-version)

---

## Русская версия

### 1. Название и краткое описание

**School Bell** — настольное приложение для автоматизации школьных звонков.

Текущая версия исходников — **1.0.5** (значение `VERSION` в `src/config.py`). Репозиторий проекта: <https://github.com/otetswoo/python_schoolbell>.

School Bell написано на Python 3 с PySide6 (Qt 6) и PyYAML. Приложение показывает расписание уроков, автоматически подаёт звонки на урок и с урока, включает музыку на переменах, гимн и объявления, помогает редактировать расписание и шаблоны, учитывать каникулы, вести журнал событий и управлять громкостью. Программа рассчитана на один школьный компьютер, который отвечает за звонки: рабочее место дежурного, кабинет администратора или отдельный компьютер у ресепшн.

Лицензия проекта — MIT (см. раздел 13). История версий — в [CHANGELOG.md](CHANGELOG.md).

### 2. Основные возможности

- **Расписание:** два шаблона — обычное и сокращённое; для каждого дня недели выбирается шаблон или вариант «нет занятий». Таблица показывает время начала и окончания уроков и длительность перемен. Текущий урок и ближайший звонок подсвечиваются, в заголовке окна и подсказке трея отображается обратный отсчёт.
- **Редактирование расписания:** редактор дня позволяет добавлять, изменять, удалять и сортировать уроки, перемещать их вверх/вниз и копировать расписание из шаблона или другого дня. Редактор шаблонов содержит отдельные вкладки для обычного и сокращённого вариантов.
- **Автоматическая подача звонков:** звонок на урок и с урока по расписанию текущего дня, отдельные звуковые файлы и отдельная громкость, ручной запуск с главного экрана и защита от повторного срабатывания одного и того же события.
- **Музыка на переменах:** несколько музыкальных папок одновременно, включая вложенные; случайный выбор трека; исключение отдельных треков и папок; задержка запуска после звонка от 0 до 10 минут; отсутствие повторов в течение дня, пока не использованы все доступные треки; отдельная громкость и ручной запуск.
- **Гимн:** отдельный аудиофайл, выбор дня недели и времени автоматического воспроизведения, отдельная громкость и ручной запуск.
- **Объявления:** список объявлений с включением и отключением каждого пункта; одноразовые объявления по дате и повторяющиеся по дням недели; статусы «ожидает», «сыграно», «отключено», «повторяется», «дата прошла»; отдельная громкость и ручной выбор объявления.
- **Режим каникул:** список периодов с датой начала и окончания (обе граничные даты включаются); режимы «Автоматически», «Включить принудительно» и «Выключить принудительно»; кнопка-индикатор «Каникулы» на главном экране; на каникулах автоматические звонки, гимн, объявления и музыка не запускаются, уже играющая автоматически запущенная музыка останавливается; пропущенные события после окончания каникул не запускаются.
- **Управление воспроизведением:** общая полоса прогресса для звонков, музыки, гимна и объявлений; четыре независимых регулятора громкости; кнопки ручного запуска и общая кнопка остановки.
- **Сервис:** системный трей («Показать», «Сегодня», «Выход»), журнал событий за последние дни с фильтром ошибок, экспорт и импорт всех настроек в YAML, автоматическая резервная копия `preferences.yml.bak` перед сохранением настроек.
- **Язык интерфейса:** русский и английский для основного интерфейса; часть служебных диалогов пока содержит только русские подписи.
- **Автопереключение дня:** таблица переключается на текущий день при смене календарной даты, в том числе после выхода компьютера из сна.

### 3. Скриншоты программы

В репозитории есть реальный скриншот главного окна:

![Интерфейс School Bell](docs/images/preview.png)

### 4. Системные требования

- Python 3.10 или новее (проверено с Python 3.12.13).
- PySide6 6 с модулями QtCore, QtGui, QtWidgets и QtMultimedia (в среде подготовки — 6.11.2).
- PyYAML (в среде подготовки — 6.0.2).
- PyInstaller (в среде подготовки — 6.20.0) — только для сборки AppImage; для обычного запуска не требуется.
- Для сборки Linux-пакетов: `dpkg-deb` и `fakeroot` (DEB), `rpmbuild` (RPM), `appimagetool` в `PATH` или в переменной `APPIMAGETOOL` (AppImage).
- Системные пакеты Linux:
  - ALT Linux: `python3-module-pyside6`, `python3-module-yaml`;
  - Debian/Ubuntu: `python3-pyside6.qtcore`, `python3-pyside6.qtgui`, `python3-pyside6.qtwidgets`, `python3-pyside6.qtmultimedia`, `python3-yaml`.

### 5. Поддерживаемые платформы

Проект поддерживает только Linux. Поддерживаемые форматы пакетов: DEB, RPM и AppImage. Ниже приведён фактический статус проверки в доступной среде подготовки.

| Платформа или область | Статус проверки |
|---|---|
| ALT Linux, Python 3.12.13: компиляция и unit-тесты | Проверено; 10 тестов проходят |
| Графический интерфейс и воспроизведение звука | Полноценно не проверялись; выполнялись offscreen smoke-тест и короткая проверка звука |
| Сборка DEB | Проверено: пакет собирается, состав и desktop-файл проверены |
| Сборка RPM | Проверено: пакет собирается, состав проверен |
| Сборка AppImage | Не выполнялась: в среде подготовки отсутствует appimagetool |
| Установка пакетов в ALT Linux и Debian/Ubuntu | Не проверялась; команды приведены по сборочным скриптам |
| Автозапуск средствами ОС | Программой не реализован; приведена ручная настройка `.desktop` |

Другие дистрибутивы Linux и окружения рабочего стола в рамках подготовки не проверялись. Графический интерфейс использует PySide6 (Qt 6) и рассчитан на графическую сессию X11 или Wayland, но фактическая работа в каждом окружении не тестировалась.

### 6. Установка в Linux

#### Запуск из исходников

```bash
git clone https://github.com/otetswoo/python_schoolbell.git
cd python_schoolbell

python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install PySide6 PyYAML

python school_bell.py
```

После установки системных пакетов из раздела 4 виртуальное окружение не обязательно.

#### Сборка и установка пакетов

Подробные требования и проверки приведены в [BUILDING.md](BUILDING.md). Кратко:

```bash
# DEB (Debian/Ubuntu): нужны dpkg-deb и fakeroot
bash build_scripts/build_deb.sh

# RPM (ALT Linux): нужен rpmbuild
bash build_scripts/build_rpm.sh

# AppImage: нужны PyInstaller и appimagetool
bash build_scripts/build_appimage.sh
```

Результаты складываются в `dist/`:

- `SchoolBell_<version>_all.deb`;
- `SchoolBell_<version>_noarch.rpm`;
- `SchoolBell_<version>_x86_64.AppImage`.

Установка собранного пакета:

```bash
sudo dpkg -i dist/SchoolBell_<version>_all.deb
sudo rpm -i dist/SchoolBell_<version>_noarch.rpm
chmod +x dist/SchoolBell_<version>_x86_64.AppImage
./dist/SchoolBell_<version>_x86_64.AppImage
```

DEB и RPM используют системные Python и PySide6 и не включают собственный Python runtime. AppImage собирается через PyInstaller в режиме `onedir` и включает Python, PySide6, Qt-плагины и ресурсы приложения; для совместимости со старыми дистрибутивами его следует собирать в среде с достаточно старой glibc.

В [GitHub Releases](https://github.com/otetswoo/python_schoolbell/releases) опубликованы только DEB-пакеты: [SchoolBell_1.0.5_all.deb](https://github.com/otetswoo/python_schoolbell/releases/tag/1.0.5) для версии 1.0.5 и `school-bell_1.0.4_all.deb` для версии 1.0.4. RPM и AppImage в релизах отсутствуют; их можно собрать из исходников.

### 7. Настройка программы

После первого запуска откройте меню «Настройки» и последовательно задайте нужные параметры:

1. **Мелодии звонков** — выберите файлы звонка на урок и с урока.
2. **Музыка на переменах** — добавьте одну или несколько папок, при необходимости снимите галочки с лишних треков и настройте задержку и громкость.
3. **Гимн** — выберите файл, день недели, время и громкость.
4. **Объявления** — добавьте одноразовое объявление по дате или повторяющееся по дням недели.
5. **График каникул** — добавьте периоды и выберите режим: автоматический, принудительно включённый или принудительно выключенный.
6. **Редактировать день** — измените расписание выбранного дня.
7. **Редактор шаблонов** — настройте общие обычное и сокращённое расписания.
8. Не забудьте сохранить расписание через «Файл → Сохранить расписание» или `Ctrl+S`.

#### Где хранятся настройки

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

Настройки и расписание хранятся в YAML. Полный экспорт и импорт всех настроек доступны через меню и клавиши `Ctrl+E` и `Ctrl+I`. Файлы `preferences.yml` и `preferences.yml.bak` являются локальными и не отслеживаются Git.

### 8. Использование и горячие клавиши

Установленный пакет запускается из меню приложений или командой `school-bell`. Запуск из дерева исходников — `python3 school_bell.py`.

Главное окно состоит из нескольких частей:

- **Кнопки дней недели** сверху. Левый клик выбирает день, правый клик переключает вариант: обычное расписание → сокращённое → без занятий.
- **Левая панель:** «Сегодня» и кнопка-индикатор «Каникулы».
- **Таблица расписания:** начало урока, конец урока и длительность перемены; текущий урок и ближайший звонок подсвечиваются.
- **Блок громкости:** отдельные ползунки и переключатели автоматического воспроизведения для звонков, музыки, гимна и объявлений.
- **Нижние кнопки:** ручной звонок, музыка, гимн, объявление и общая остановка.
- **Строка текущего трека** и **полоса прогресса** для любого воспроизводимого звука.
- **Строка состояния:** текущая дата, урок или перемена, служебные сообщения.

Типовые действия:

- чтобы изменить расписание, выберите день и откройте «Настройки → Редактировать день»;
- чтобы поменять общий шаблон, используйте «Настройки → Редактор шаблонов»;
- чтобы проверить звук, нажмите соответствующую кнопку в нижней части окна;
- чтобы остановить любой звук, нажмите «Стоп»;
- чтобы свернуть программу в трей, закройте окно и выберите «Остаться в трее».

Горячие клавиши:

| Клавиша | Действие |
|---|---|
| `Ctrl+O` | Загрузить расписание |
| `Ctrl+S` | Сохранить расписание |
| `Ctrl+E` | Экспорт всех настроек |
| `Ctrl+I` | Импорт всех настроек |
| `Ctrl+T` | Перейти к текущему дню |
| `Ctrl+Q` | Выход |

### 9. Автозапуск

Программа не устанавливает автозапуск автоматически. Для школьного компьютера можно добавить её в автозапуск сеанса средствами рабочего стола. Например, в XFCE4: «Параметры → Сеанс и запуск → Автозапуск приложений». Команда запуска зависит от способа установки:

- установленный пакет: `school-bell`;
- запуск из исходников: `python3 /путь/к/python_schoolbell/school_bell.py`.

Пример `~/.config/autostart/school-bell.desktop`:

```ini
[Desktop Entry]
Type=Application
Name=School Bell
Exec=school-bell
Hidden=false
X-GNOME-Autostart-enabled=true
X-GNOME-Autostart-Delay=5
```

Задержка 5 секунд даёт звуковой системе время инициализироваться. Если компьютер стоит в доступном месте, дополнительно настройте блокировку экрана средствами рабочего стола и отдельную учётную запись для работы звонков.

### 10. Разработка и сборка

Требования для запуска из исходников: Python 3.10+ и пакеты `PySide6`, `PyYAML`.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install PySide6 PyYAML
python school_bell.py
```

Проверка кода и тестов:

```bash
python3 -m compileall -q school_bell.py src tests
python3 -m unittest discover -s tests -v
```

Сборка Linux-пакетов описана в [BUILDING.md](BUILDING.md). Скрипты используют общие функции из `build_scripts/build_common.sh`, читают версию из `src/config.py` и не включают пользовательские настройки в пакеты. Правила участия — в [CONTRIBUTING.md](CONTRIBUTING.md).

### 11. Структура проекта

```text
school_bell.py                 главное окно и логика приложения
src/
  config.py                    версия, пути, значения по умолчанию
  config_manager.py            чтение и запись preferences.yml/schedule.yml
  sound_player.py              общий QMediaPlayer для всех звуков
  music_player.py              выбор треков и музыка на переменах
  volume_control.py            ползунок громкости
  event_logger.py              журнал событий
  gui/localization.py          русские и английские строки интерфейса
  *_dialog.py                  диалоги расписания, музыки, гимна,
                               объявлений и каникул
schedule.yml                   расписание по умолчанию
preferences.yml                локальные настройки (создаются при запуске,
                               в репозиторий не входят)
sounds/                        звуки звонков
tests/                         точечные тесты логики
build_scripts/                 сборка DEB, RPM и AppImage
docs/images/preview.png        скриншот интерфейса
README.md                      описание проекта (русский и английский)
LICENSE                        полный текст MIT License
BUILDING.md                    инструкции по сборке пакетов
CHANGELOG.md                   история изменений
CONTRIBUTING.md                правила участия в разработке
AUTHORS.md                     сведения об авторах и истории авторства
THIRD_PARTY_NOTICES.md         сторонние компоненты и ресурсы
```

### 12. Решение проблем

- **`ModuleNotFoundError: No module named 'PySide6'` или `'yaml'`.** Установите зависимости: `python3 -m pip install PySide6 PyYAML` в виртуальном окружении либо системные пакеты из раздела 4.
- **Программа не запускается без графической сессии.** Для интерфейса PySide6 нужна графическая сессия (X11 или Wayland); запуск только с консоли без дисплея не подходит.
- **Не воспроизводится звук.** Проверьте выбранные файлы в настройках, уровень громкости и наличие Qt Multimedia-плагинов и медиа-библиотек в системе (GStreamer/FFmpeg). Для AppImage проверьте воспроизведение на целевой системе.
- **Расписание не загружается или отображается неверно.** Проверьте синтаксис `schedule.yml`. При ошибке загрузки программа использует значения по умолчанию и выводит предупреждение; восстановите корректный YAML из копии или через редактор.
- **Настройки повреждены.** Программа пытается восстановить их из `preferences.yml.bak`. Если резервной копии нет, переименуйте или удалите повреждённый `preferences.yml` (предварительно сохранив копию) — программа создаст настройки по умолчанию.
- **Не сохраняются настройки или журнал.** Проверьте права на каталог данных (`~/.local/share/school-bell/` или `$XDG_DATA_HOME/school-bell/`) и свободное место.
- **Окно закрылось, но процесс остался.** При закрытии окна выбран вариант «Остаться в трее»; откройте меню значка в системном трее и выберите «Показать» или «Выход».
- **Автозапуск не срабатывает.** Укажите в `.desktop` абсолютный путь к `python3` и `school_bell.py` (или установленный `school-bell`) и увеличьте `X-GNOME-Autostart-Delay`; проверьте, что команда запускается вручную.
- **AppImage не запускается.** Проверьте наличие FUSE или запустите с `APPIMAGE_EXTRACT_AND_RUN=1`; на старых дистрибутивах возможна ошибка glibc — пересоберите AppImage в среде с более старой glibc.
- **Windows не поддерживается.** Проект поддерживает только Linux; Windows-сборочные сценарии удалены.

### 13. Авторство и лицензия

Автор и сопровождающий проекта: **Владимир Калюжин** (GitHub: <https://github.com/otetswoo>). Repository: <https://github.com/otetswoo/python_schoolbell>.

**Лицензия проекта — MIT License.** Полный текст лицензии находится в [LICENSE](LICENSE). Уведомления MIT также сохранены в исходных файлах: `src/gui/localization.py` и `build_scripts/school-bell.spec`.

**История авторства.** В истории Git остаются 64 коммита с автором и коммиттером `qwen.ai[bot] <qwenlm-intl@service.alibaba.com>` в ветках `main`, `beta` и тегах `1.0.4`, `1.0.5`. История не переписывалась, авторы существующих коммитов не менялись; принадлежность прав на содержимое этих коммитов не установлена. Подробнее — в [AUTHORS.md](AUTHORS.md).

Файл `LICENSE` относится к программному обеспечению проекта. Сведения о сторонних компонентах и ресурсах с неподтверждённым происхождением (звуковые файлы и изображения) приведены в [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); такие ресурсы не объявляются автоматически собственностью автора или частью MIT-лицензии. Уведомления не заменяют полные тексты лицензий upstream.

- [AUTHORS.md](AUTHORS.md) — автор и история авторства
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) — сторонние компоненты и ресурсы
- [CONTRIBUTING.md](CONTRIBUTING.md) — правила участия в разработке
- [CHANGELOG.md](CHANGELOG.md) — история изменений
- [BUILDING.md](BUILDING.md) — сборка пакетов
- [GitHub Issues](https://github.com/otetswoo/python_schoolbell/issues) — сообщения об ошибках и предложения
- [GitHub Releases](https://github.com/otetswoo/python_schoolbell/releases) — опубликованные версии

---

## English version

### 1. Project name and short description

**School Bell** — a desktop application for automating school bells.

The current source version is **1.0.5** (`VERSION` in `src/config.py`). Project repository: <https://github.com/otetswoo/python_schoolbell>.

School Bell is written in Python 3 with PySide6 (Qt 6) and PyYAML. The application shows the lesson schedule, automatically rings bells at the start and end of lessons, plays music during breaks, the anthem and announcements, helps edit schedules and templates, handle holidays, keep an event log and control volume. The application is intended for one school computer responsible for bells: a duty workstation, an administrator's office or a dedicated reception computer.

The project license is MIT (see section 13). The version history is in [CHANGELOG.md](CHANGELOG.md).

### 2. Key features

- **Schedule:** two templates — regular and shortened; each weekday uses a template or the “no classes” option. The table shows lesson start and end times and break duration. The current lesson and the next bell are highlighted, and a countdown is shown in the window title and tray tooltip.
- **Schedule editing:** the day editor adds, edits, deletes and sorts lessons, moves them up and down, and copies the schedule from a template or another day. The template editor has separate tabs for the regular and shortened variants.
- **Automatic bells:** start-of-lesson and end-of-lesson bells according to the current day's schedule, separate sound files and volume, manual launch from the main window and protection against repeated triggering of the same event.
- **Music during breaks:** several music folders at once, including nested folders; random track selection; excluding individual tracks and folders; start delay after the bell from 0 to 10 minutes; tracks are not repeated during the day until all available tracks are used; separate volume and manual launch.
- **Anthem:** a separate audio file, weekday and time selection for automatic playback, separate volume and manual launch.
- **Announcements:** a list of announcements with individual enable/disable switches; one-time announcements by date and recurring announcements by weekday; statuses “pending”, “played”, “disabled”, “recurring”, “date passed”; separate volume and manual selection.
- **Holiday mode:** a list of periods with start and end dates (both boundary dates are included); modes “Automatic”, “Force on” and “Force off”; a “Holidays” status button on the main screen; during holidays automatic bells, anthem, announcements and music do not start, automatically started music stops; events missed during holidays do not start after they end.
- **Playback control:** a shared progress bar for bells, music, anthem and announcements; four independent volume controls; manual launch buttons and a shared stop button.
- **Service features:** system tray (“Show”, “Today”, “Exit”), an event log for recent days with an error filter, export and import of all settings to YAML, and an automatic `preferences.yml.bak` backup before saving settings.
- **Interface language:** Russian and English for the main interface; some service dialogs still contain Russian-only labels.
- **Automatic day switching:** the table switches to the current day when the calendar date changes, including after the computer wakes from sleep.

### 3. Screenshots

The repository contains a real screenshot of the main window:

![School Bell interface](docs/images/preview.png)

### 4. System requirements

- Python 3.10 or newer (verified with Python 3.12.13).
- PySide6 6 with QtCore, QtGui, QtWidgets and QtMultimedia modules (6.11.2 in the preparation environment).
- PyYAML (6.0.2 in the preparation environment).
- PyInstaller (6.20.0 in the preparation environment) — only for building AppImage; not required for normal running.
- Linux build tools: `dpkg-deb` and `fakeroot` (DEB), `rpmbuild` (RPM), `appimagetool` in `PATH` or in the `APPIMAGETOOL` variable (AppImage).
- Linux system packages:
  - ALT Linux: `python3-module-pyside6`, `python3-module-yaml`;
  - Debian/Ubuntu: `python3-pyside6.qtcore`, `python3-pyside6.qtgui`, `python3-pyside6.qtwidgets`, `python3-pyside6.qtmultimedia`, `python3-yaml`.

### 5. Supported platforms

The project supports Linux only. Supported package formats: DEB, RPM and AppImage. The actual verification status in the available preparation environment is shown below.

| Platform or area | Verification status |
|---|---|
| ALT Linux, Python 3.12.13: compilation and unit tests | Verified; 10 tests pass |
| Graphical interface and sound playback | Not fully verified; offscreen smoke test and short audio check were performed |
| DEB build | Verified: package builds; contents and desktop file checked |
| RPM build | Verified: package builds; contents checked |
| AppImage build | Not performed: appimagetool is unavailable in the preparation environment |
| Package installation on ALT Linux and Debian/Ubuntu | Not verified; commands follow the build scripts |
| OS-level autostart | Not implemented by the application; manual `.desktop` setup is documented |

Other Linux distributions and desktop environments were not verified during preparation. The graphical interface uses PySide6 (Qt 6) and is intended for a graphical X11 or Wayland session, but actual operation in each environment has not been tested.

### 6. Installation on Linux

#### Running from source

```bash
git clone https://github.com/otetswoo/python_schoolbell.git
cd python_schoolbell

python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install PySide6 PyYAML

python school_bell.py
```

After installing the system packages from section 4, a virtual environment is optional.

#### Building and installing packages

Detailed requirements and checks are in [BUILDING.md](BUILDING.md). In brief:

```bash
# DEB (Debian/Ubuntu): requires dpkg-deb and fakeroot
bash build_scripts/build_deb.sh

# RPM (ALT Linux): requires rpmbuild
bash build_scripts/build_rpm.sh

# AppImage: requires PyInstaller and appimagetool
bash build_scripts/build_appimage.sh
```

The results are placed in `dist/`:

- `SchoolBell_<version>_all.deb`;
- `SchoolBell_<version>_noarch.rpm`;
- `SchoolBell_<version>_x86_64.AppImage`.

Installing a built package:

```bash
sudo dpkg -i dist/SchoolBell_<version>_all.deb
sudo rpm -i dist/SchoolBell_<version>_noarch.rpm
chmod +x dist/SchoolBell_<version>_x86_64.AppImage
./dist/SchoolBell_<version>_x86_64.AppImage
```

DEB and RPM use the system Python and PySide6 and do not bundle a Python runtime. AppImage is built with PyInstaller in `onedir` mode and bundles Python, PySide6, Qt plugins and application resources; build it in an environment with a sufficiently old glibc if compatibility with older distributions is required.

[GitHub Releases](https://github.com/otetswoo/python_schoolbell/releases) contain DEB packages only: [SchoolBell_1.0.5_all.deb](https://github.com/otetswoo/python_schoolbell/releases/tag/1.0.5) for version 1.0.5 and `school-bell_1.0.4_all.deb` for version 1.0.4. RPM and AppImage are not published in releases; they can be built from source.

### 7. Program setup

After the first launch, open the “Settings” menu and configure the required parameters:

1. **Bell melodies** — select the start-of-lesson and end-of-lesson sound files.
2. **Break music** — add one or more folders, uncheck unwanted tracks if necessary and configure the delay and volume.
3. **Anthem** — select the file, weekday, time and volume.
4. **Announcements** — add a one-time announcement by date or a recurring one by weekday.
5. **Holiday schedule** — add periods and choose the mode: automatic, force on or force off.
6. **Edit day** — change the selected day's schedule.
7. **Template editor** — configure the shared regular and shortened schedules.
8. Save the schedule with “File → Save schedule” or `Ctrl+S`.

#### Where settings are stored

When running from the project directory, settings and working files are next to `school_bell.py`:

- `preferences.yml` — user settings;
- `schedule.yml` — schedule;
- `music/` — default music;
- `logs/` — event log.

In an installed version (DEB, RPM or AppImage), user data is stored separately from the application:

```text
$XDG_DATA_HOME/school-bell/       # if XDG_DATA_HOME is set
~/.local/share/school-bell/       # by default
```

This directory contains `preferences.yml`, `schedule.yml`, `music/` and `logs/`. Default sounds and the schedule are bundled with the package and do not require writing to system directories. When settings are saved, a `preferences.yml.bak` backup is created next to `preferences.yml`; if reading `preferences.yml` fails, the application tries to restore settings from the backup.

Settings and schedules are stored in YAML. Full export and import of all settings are available from the menu and via `Ctrl+E` and `Ctrl+I`. `preferences.yml` and `preferences.yml.bak` are local files and are not tracked by Git.

### 8. Usage and keyboard shortcuts

The installed package is started from the application menu or with the `school-bell` command. Running from the source tree uses `python3 school_bell.py`.

The main window consists of several parts:

- **Weekday buttons** at the top. A left click selects the day; a right click cycles the variant: regular schedule → shortened → no classes.
- **Left panel:** “Today” and the “Holidays” status button.
- **Schedule table:** lesson start, lesson end and break duration; the current lesson and next bell are highlighted.
- **Volume panel:** separate sliders and automatic playback switches for bells, music, anthem and announcements.
- **Bottom buttons:** manual bell, music, anthem, announcement and shared stop.
- **Current track line** and **progress bar** for any playing sound.
- **Status bar:** current date, lesson or break, service messages.

Typical actions:

- to edit the schedule, select a day and open “Settings → Edit day”;
- to change a shared template, use “Settings → Template editor”;
- to test sound, press the corresponding button in the bottom part of the window;
- to stop any sound, press “Stop”;
- to minimize the application to the tray, close the window and choose “Stay in tray”.

Keyboard shortcuts:

| Key | Action |
|---|---|
| `Ctrl+O` | Load schedule |
| `Ctrl+S` | Save schedule |
| `Ctrl+E` | Export all settings |
| `Ctrl+I` | Import all settings |
| `Ctrl+T` | Go to the current day |
| `Ctrl+Q` | Exit |

### 9. Autostart

The application does not configure autostart automatically. For a school computer, add it to session autostart using desktop tools. For example, in XFCE4: “Settings → Session and Startup → Application Autostart”. The launch command depends on the installation method:

- installed package: `school-bell`;
- running from source: `python3 /path/to/python_schoolbell/school_bell.py`.

Example `~/.config/autostart/school-bell.desktop`:

```ini
[Desktop Entry]
Type=Application
Name=School Bell
Exec=school-bell
Hidden=false
X-GNOME-Autostart-enabled=true
X-GNOME-Autostart-Delay=5
```

The 5-second delay gives the sound system time to initialize. If the computer is in an accessible place, also configure screen locking with desktop tools and a separate account for bell operation.

### 10. Development and building

Requirements for running from source: Python 3.10+ and the `PySide6`, `PyYAML` packages.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install PySide6 PyYAML
python school_bell.py
```

Code and test checks:

```bash
python3 -m compileall -q school_bell.py src tests
python3 -m unittest discover -s tests -v
```

Linux package builds are described in [BUILDING.md](BUILDING.md). The scripts use shared functions from `build_scripts/build_common.sh`, read the version from `src/config.py` and do not include user settings in packages. Contribution guidelines are in [CONTRIBUTING.md](CONTRIBUTING.md).

### 11. Project structure

```text
school_bell.py                 main window and application logic
src/
  config.py                    version, paths, default values
  config_manager.py            reading and writing preferences.yml/schedule.yml
  sound_player.py              shared QMediaPlayer for all sounds
  music_player.py              track selection and break music
  volume_control.py            volume slider
  event_logger.py              event log
  gui/localization.py          Russian and English interface strings
  *_dialog.py                  schedule, music, anthem, announcement
                               and holiday dialogs
schedule.yml                   default schedule
preferences.yml                local settings (created on launch,
                               not tracked by Git)
sounds/                        bell sounds
tests/                         focused logic unit tests
build_scripts/                 DEB, RPM and AppImage build scripts
docs/images/preview.png        interface screenshot
README.md                      project description (Russian and English)
LICENSE                        full MIT License text
BUILDING.md                    package build instructions
CHANGELOG.md                   change history
CONTRIBUTING.md                contribution guidelines
AUTHORS.md                     author and commit-authorship information
THIRD_PARTY_NOTICES.md         third-party components and resources
```

### 12. Troubleshooting

- **`ModuleNotFoundError: No module named 'PySide6'` or `'yaml'`.** Install dependencies: `python3 -m pip install PySide6 PyYAML` in a virtual environment, or the system packages from section 4.
- **The application does not start without a graphical session.** The PySide6 interface requires a graphical session (X11 or Wayland); running from a console without a display is not supported.
- **No sound.** Check the files selected in settings, volume levels and the presence of Qt Multimedia plugins and media libraries on the system (GStreamer/FFmpeg). For AppImage, verify playback on the target system.
- **The schedule fails to load or is displayed incorrectly.** Check the `schedule.yml` syntax. On a load error the application uses default values and prints a warning; restore valid YAML from a backup or through the editor.
- **Settings are corrupted.** The application tries to restore them from `preferences.yml.bak`. If no backup exists, rename or remove the corrupted `preferences.yml` (keep a copy first); the application will create default settings.
- **Settings or the log are not saved.** Check permissions on the data directory (`~/.local/share/school-bell/` or `$XDG_DATA_HOME/school-bell/`) and free disk space.
- **The window closed but the process is still running.** The “Stay in tray” option was chosen when closing the window; open the system tray icon menu and select “Show” or “Exit”.
- **Autostart does not work.** Use an absolute path to `python3` and `school_bell.py` (or the installed `school-bell`) in the `.desktop` file and increase `X-GNOME-Autostart-Delay`; verify the command runs manually.
- **AppImage does not start.** Check that FUSE is available or run with `APPIMAGE_EXTRACT_AND_RUN=1`; on older distributions a glibc error is possible — rebuild the AppImage in an environment with an older glibc.
- **Windows is not supported.** The project targets Linux only; Windows build scripts have been removed.

### 13. Authorship and license

Project author and maintainer: **Vladimir Kalyuzhin** (GitHub: <https://github.com/otetswoo>). Repository: <https://github.com/otetswoo/python_schoolbell>.

**The project license is MIT License.** The full license text is in [LICENSE](LICENSE). MIT notices are also preserved in the source files: `src/gui/localization.py` and `build_scripts/school-bell.spec`.

**Authorship history.** The Git history contains 64 commits authored and committed by `qwen.ai[bot] <qwenlm-intl@service.alibaba.com>` on branches `main`, `beta` and tags `1.0.4`, `1.0.5`. The history has not been rewritten and the authors of existing commits have not been changed; ownership of rights to the contents of those commits has not been established. See [AUTHORS.md](AUTHORS.md) for details.

The `LICENSE` file covers the project software. Information about third-party components and resources of unverified origin (sound files and images) is in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md); such resources are not automatically declared the author's property or part of the MIT license. Notices do not replace the full upstream license texts.

- [AUTHORS.md](AUTHORS.md) — author and commit-authorship history
- [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) — third-party components and resources
- [CONTRIBUTING.md](CONTRIBUTING.md) — contribution guidelines
- [CHANGELOG.md](CHANGELOG.md) — change history
- [BUILDING.md](BUILDING.md) — package builds
- [GitHub Issues](https://github.com/otetswoo/python_schoolbell/issues) — bug reports and suggestions
- [GitHub Releases](https://github.com/otetswoo/python_schoolbell/releases) — published versions
