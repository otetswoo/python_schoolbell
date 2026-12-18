# Сторонние компоненты и уведомления

Справочные сведения о зависимостях, ресурсах и истории авторства School Bell. Полная юридическая экспертиза не проводилась; документ не заменяет полные тексты лицензий upstream.

## Лицензия проекта

Проект распространяется под **MIT License**; полный текст находится в [LICENSE](LICENSE). Уведомления MIT сохранены в исходных файлах:

- `src/gui/localization.py`, строка 100: `<p><b>Лицензия:</b> MIT</p>`;
- `src/gui/localization.py`, строка 238: `<p><b>License:</b> MIT</p>`;
- `build_scripts/school-bell.spec`, строка 13: `License: MIT`.

## A. Зависимости

Версии в таблице — проверенные в среде подготовки; в исходниках проекта версии зависимостей не закреплены. Сведения о лицензиях взяты из метаданных установленных пакетов и файлов лицензий, указанных в последнем столбце.

| Компонент | Назначение в проекте | Версия | Лицензия | Источник сведений о лицензии |
|---|---|---|---|---|
| Python и стандартная библиотека | Среда выполнения; модули `datetime`, `pathlib`, `random`, `time`, `tempfile`, `copy`, `platform`, `sys`, `os`; `unittest` в тестах | 3.12.13 (`python3-3.12.13-alt1.x86_64`) | Python License (PSF License) | `/usr/bin/rpm -q --qf '%{LICENSE}' python3-3.12.13-alt1.x86_64` → `Python`; файл `/usr/share/doc/python3-3.12.13/LICENSE` |
| PySide6 | Привязки Qt 6 для интерфейса и мультимедиа: `QtCore`, `QtGui`, `QtWidgets`, `QtMultimedia` | 6.11.2 (`python3-module-pyside6-6.11.2-alt2.x86_64`) | Метаданные Python-пакета: `LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only`; метаданные ALT-пакета: `BSD-3-Clause and GPL-2.0 and GPL-3.0 and LGPL-3.0 GFDL-1.3-no-invariants-only` | `/usr/lib64/python3/site-packages/PySide6-6.11.2-py3.12.egg-info/PKG-INFO`; `/usr/bin/rpm -q --qf '%{LICENSE}' python3-module-pyside6-6.11.2-alt2.x86_64` |
| shiboken6 | Связующий слой и обязательная зависимость PySide6 | 6.11.2 (`python3-module-shiboken6-6.11.2-alt2.x86_64`) | Метаданные Python-пакета: `LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only`; метаданные ALT-пакета: `BSD-3-Clause and GPL-2.0 and GPL-3.0 and LGPL-3.0 GFDL-1.3-no-invariants-only` | `/usr/lib64/python3/site-packages/shiboken6-6.11.2-py3.12.egg-info/PKG-INFO`; `/usr/bin/rpm -q --qf '%{LICENSE}' python3-module-shiboken6` |
| PyYAML | Чтение и запись `schedule.yml` и `preferences.yml` | 6.0.2 (`python3-module-yaml-6.0.2-alt1.1.x86_64`, а также локальный pip-пакет) | MIT | `PyYAML-6.0.2.dist-info/METADATA` и `LICENSE` (установленный pip-пакет); `/usr/bin/rpm -q --qf '%{LICENSE}' python3-module-yaml-6.0.2-alt1.1.x86_64` → `MIT` |
| Qt 6: QtCore, QtMultimedia | Системные библиотеки Qt, используемые PySide6 для цикла событий и воспроизведения звука | 6.11.3 (`libQt6Core.so.6.11.3`, `libQt6Multimedia.so.6.11.3`) | `libqt6-core`: `LGPL-2.1 with Qt-LGPL-exception-1.1 or LGPL-3.0-only`; `libqt6-multimedia`: `GPL-3.0-only or LGPL-3.0-only` | `/usr/bin/rpm -q --qf '%{LICENSE}' libqt6-core-6.11.3-alt1.x86_64 libqt6-multimedia-6.11.3-alt1.x86_64`; владельцы файлов определены через `rpm -qf` |
| PyInstaller | Сборка AppImage; в поставку приложения как библиотека не входит | 6.20.0 (локальный pip-пакет) | `GPLv2-or-later with a special exception which allows to use PyInstaller to build and distribute non-free programs (including commercial ones)` | `pyinstaller-6.20.0.dist-info/METADATA`; `licenses/COPYING.txt` (установленный pip-пакет) |
| altgraph | Зависимость PyInstaller; инструмент сборки | 0.17.5 (локальный pip-пакет) | MIT | `altgraph-0.17.5.dist-info/METADATA` и `LICENSE` (установленный pip-пакет) |
| packaging | Зависимость PyInstaller; инструмент сборки | 25.0 (локальный pip-пакет) | Apache-2.0 и BSD (файлы лицензий; поле `License` в `METADATA` пустое, классификаторы указывают Apache и BSD) | `packaging-25.0.dist-info/licenses/LICENSE.APACHE`, `LICENSE.BSD` (установленный pip-пакет) |

### Инструменты и системные компоненты вне репозитория

Эти компоненты не входят в исходный репозиторий и не проверялись в среде подготовки; их лицензии определяются дистрибутивом или установщиком:

- **`dpkg-deb`, `fakeroot`, `rpmbuild`, `appimagetool`** — системные утилиты сборки DEB, RPM и AppImage; не проверялись.
- **FFmpeg, GStreamer, плагины Qt Multimedia** — системные медиа-библиотеки и плагины; в репозиторий не входят, их лицензии определяются соответствующими пакетами.

## B. Ресурсы с неподтверждённым происхождением

Для перечисленных файлов в репозитории нет подтверждённых авторских или лицензионных уведомлений. Их происхождение и условия распространения **не подтверждены**. Они не объявляются автоматически собственностью автора и не могут считаться частью MIT-лицензии проекта. Файлы не удалялись и не заменялись.

| Файл | Параметры | Коммит добавления | Статус |
|---|---|---|---|
| `sounds/Ringin.wav` | RIFF WAVE, PCM, 16 bit, mono, 44100 Hz, 8.07 с | `c13b46f` (2026-05-08, `otetswoo <sch_root@mail.ru>`) | Происхождение, автор и условия распространения не подтверждены |
| `sounds/Ringinout.wav` | RIFF WAVE, PCM, 16 bit, mono, 44100 Hz, 12.03 с | `c13b46f` (2026-05-08, `otetswoo <sch_root@mail.ru>`) | Происхождение, автор и условия распространения не подтверждены |
| `src/school_bell.png` | PNG RGBA, 431×400 | `80e87d6` (2026-05-13, `otetswoo <sch_root@mail.ru>`) | Происхождение, автор и условия распространения не подтверждены |
| `docs/images/preview.png` | PNG RGBA, 524×667 | `4163348` (2026-11-17, `otetswoo <sch_root@mail.ru>`) | Скриншот интерфейса; документально подтверждённые условия распространения отсутствуют |

В файлах нет текстовых метаданных авторства или лицензии (в PNG только служебные чанки `pHYs`/`sRGB`, в WAV — стандартные RIFF-заголовки).

## C. История авторства

В ветках `main` и `beta`, а также в тегах `1.0.4` и `1.0.5` присутствуют 64 коммита с автором и коммиттером `qwen.ai[bot] <qwenlm-intl@service.alibaba.com>` (с 2026-05-08 по 2026-05-26). По данным `git log --all --author='qwen' --name-only` они затрагивают 80 путей в истории, включая 27 путей, отслеживаемых в текущем дереве.

Авторство отдельных изменений сохранено в Git history: история не переписывалась, авторы существующих коммитов не менялись. Права на содержимое этих коммитов требуют отдельного подтверждения; принадлежность всего проекта одному автору не утверждается. См. [AUTHORS.md](AUTHORS.md).

## Оговорка

Сведения в этом файле носят справочный характер и не являются юридическим заключением. Для публикации рекомендуется подтвердить происхождение ресурсов из раздела B и сверить условия сторонних компонентов с их актуальными лицензиями.
