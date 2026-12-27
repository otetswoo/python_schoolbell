<p align="center">
  <img src="https://raw.githubusercontent.com/otetswoo/python_schoolbell/main/src/school_bell.png" width="128" height="128" alt="School Bell">
</p>

<h1 align="center">School Bell</h1>

<p align="center">
  <b>Звонки вовремя каждый день.</b><br>
  Автоматизация школьных звонков для Linux: расписание, музыка на переменах, гимн и объявления.
</p>

<p align="center"><a href="README.md">English</a> · <b>Русский</b></p>

<p align="center">
  <a href="https://github.com/otetswoo/python_schoolbell/releases/latest"><img src="https://img.shields.io/github/v/release/otetswoo/python_schoolbell?style=flat-square&label=release" alt="Последний релиз"></a>
  <a href="https://github.com/otetswoo/python_schoolbell/releases"><img src="https://img.shields.io/github/downloads/otetswoo/python_schoolbell/total?style=flat-square&label=downloads" alt="Скачивания"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="Лицензия: MIT"></a>
  <a href="https://github.com/otetswoo/python_schoolbell/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/otetswoo/python_schoolbell/tests.yml?branch=main&style=flat-square&label=CI" alt="Статус CI"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Linux-555?style=flat-square&logo=linux&logoColor=white" alt="Linux">
  <a href="docs/ru/building.md"><img src="https://img.shields.io/badge/DEB%20%7C%20RPM%20%7C%20AppImage-555?style=flat-square" alt="DEB, RPM и AppImage"></a>
  <a href="docs/ru/install.md"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.10+"></a>
</p>

## Скачать

<p align="center">
  <a href="https://github.com/otetswoo/python_schoolbell/releases"><img src="https://img.shields.io/badge/%D0%A1%D0%BA%D0%B0%D1%87%D0%B0%D1%82%D1%8C%20%D0%B4%D0%BB%D1%8F%20Linux-ff9a3c?style=for-the-badge&logo=linux&logoColor=white" alt="Скачать для Linux"></a>
</p>

Пакеты DEB и RPM для каждого релиза публикуются на вкладке [releases](https://github.com/otetswoo/python_schoolbell/releases).

Установка или обновление через `install.sh` — скрипт сам определит дистрибутив и менеджер пакетов, скачает подходящий пакет последнего релиза и обновит кеши иконок:

```sh
curl -fsSL https://raw.githubusercontent.com/otetswoo/python_schoolbell/main/install.sh -o /tmp/school-bell-install.sh
bash /tmp/school-bell-install.sh
```

Запускайте скрипт обычным пользователем: права администратора запрашиваются только для установки пакета и системных команд. Ключ `--dry-run` покажет, какой пакет будет установлен, не изменяя систему; `--help` выводит справку.

Для ручной установки скачайте нужный пакет со вкладки [releases](https://github.com/otetswoo/python_schoolbell/releases):

- в Debian и Ubuntu (файл `SchoolBell_<версия>_all.deb`): `sudo apt install ./SchoolBell_<версия>_all.deb`;
- в ALT Linux (файл `SchoolBell_<версия>_noarch.rpm`): `sudo apt-get install -y -- "$(realpath SchoolBell_<версия>_noarch.rpm)"`.

Пакет RPM можно также собрать из исходников командой `bash build_scripts/build_rpm.sh`; AppImage в релиз не входит и собирается из исходников. Требования, удаление и подробности — в [docs/ru/install.md](docs/ru/install.md).

> **AppImage не входит в релиз, его сборка в среде подготовки не выполнялась, и переносимость не гарантируется.** Он собирается через PyInstaller; совместимость зависит от glibc среды сборки, FUSE может быть недоступен, а воспроизведение звука нужно проверять на целевой системе. См. [docs/ru/install.md](docs/ru/install.md#appimage) и [docs/ru/building.md](docs/ru/building.md#3-appimage).

## Что умеет

**🗓️ Расписание**
- Два шаблона — обычный и сокращённый; для каждого дня недели выбирается шаблон или «нет занятий».
- Время начала и окончания уроков и длительность перемен; текущий урок и ближайший звонок подсвечиваются.
- Обратный отсчёт до ближайшего звонка или урока в нижней панели и подсказке трея.

**🔔 Автоматические звонки**
- Звонок на урок и с урока по расписанию выбранного дня.
- Отдельные звуковые файлы и громкость; ручной запуск с главного окна.
- Защита от повторного срабатывания одного и того же события.

**🎵 Музыка на переменах**
- Несколько музыкальных папок одновременно, включая вложенные; папки можно добавлять и удалять; случайный выбор треков и исключения.
- Задержка запуска после звонка от 0 до 10 минут.
- Треки не повторяются в течение дня, пока не использованы все доступные.

**🎺 Гимн и объявления**
- Гимн с выбором дня недели, времени и громкости; ручной запуск.
- Одноразовые объявления по дате и повторяющиеся по дням недели.
- Включение и отключение каждого объявления, статусы и громкость; ручной выбор.

**🏖️ Каникулы**
- Периоды каникул с включением обеих граничных дат; режимы «автоматически», «включить принудительно» и «выключить принудительно».
- Даты каникул выбираются в календаре или вводятся вручную: день, номер месяца и год.
- На каникулах автоматические звонки, гимн, объявления и музыка не запускаются, а уже играющая автоматически запущенная музыка останавливается.
- Пропущенные на каникулах события после их окончания не запускаются.

**🎚️ Управление воспроизведением**
- Общая полоса прогресса для звонков, музыки, гимна и объявлений.
- Четыре независимых регулятора громкости и кнопки ручного запуска.
- Общая кнопка остановки.

**🛠️ Сервис**
- Системный трей («Показать», «Сегодня», «Выход») и журнал событий с фильтром ошибок.
- Экспорт и импорт всех настроек в YAML; резервная копия `preferences.yml.bak` перед сохранением.
- Светлая и тёмная темы и автозапуск при входе в систему.
- Встроенная справка **«Справка → Руководство пользователя»** с пояснениями по настройке и логике работы.
- Полная русская и английская локализация интерфейса, включая диалоги настроек и справку.
- Таблица переключается на текущий день при смене даты, в том числе после выхода из сна.

**💻 Платформа**
- Только Linux (сессия X11 или Wayland); Python 3.10+, PySide6 (Qt 6), PyYAML.
- DEB и RPM используют системные Python и PySide6; сборочные скрипты лежат в `build_scripts/`.
- DEB и RPM устанавливают launcher, desktop-файл и иконки в стандартных размерах hicolor для меню приложений и Dock.
- У приложения нет флагов командной строки: запуск через `school-bell` или `python3 school_bell.py`.

## Скриншоты

<p align="center">
  <img src="docs/images/main-window.png" width="360" alt="Главное окно School Bell: таблица расписания, кнопки дней недели, регуляторы громкости и кнопки воспроизведения">
</p>

## Документация

- [Установка и удаление](docs/ru/install.md) · [English](docs/install.md)
- [Использование, горячие клавиши и данные](docs/ru/usage.md) · [English](docs/usage.md)
- [Сборка DEB, RPM и AppImage](docs/ru/building.md) · [English](docs/building.md)
- [Решение проблем](docs/ru/troubleshooting.md) · [English](docs/troubleshooting.md)
- [README на английском](README.md)
- [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [AUTHORS.md](AUTHORS.md) · [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) · [BUILDING.md](BUILDING.md)

## Участие и благодарности

Ошибки и предложения: [issues](https://github.com/otetswoo/python_schoolbell/issues). Правила участия — в [CONTRIBUTING.md](CONTRIBUTING.md). Автор и сопровождающий — Владимир Калюжин ([otetswoo](https://github.com/otetswoo)); история авторства коммитов — в [AUTHORS.md](AUTHORS.md). Сторонние компоненты и ресурсы с неподтверждённым происхождением перечислены в [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Лицензия

[MIT](LICENSE).
