# -*- coding: utf-8 -*-
"""Модуль локализации для приложения School Bell"""

LOCALIZATION = {
    "ru": {
        "app_title": "Школьные звонки",
        "menu_file": "Файл",
        "menu_settings": "Настройки",
        "menu_edit": "Редактировать",
        "menu_help": "Справка",
        "action_load": "Загрузить расписание",
        "action_save": "Сохранить расписание",
        "action_export_settings": "Экспорт всех настроек...",
        "action_import_settings": "Импорт всех настроек...",
        "action_exit": "Выход",
        "action_sounds": "Мелодии звонков...",
        "menu_sounds": "Мелодии звонков",
        "action_music": "Музыка на переменах",
        "action_anthem": "Гимн",
        "action_announcement": "Объявления",
        "action_holidays": "График каникул",
        "action_edit_day": "Редактировать день",
        "action_templates": "Редактор шаблонов",
        "menu_language": "Язык",
        "action_today": "Сегодня",
        "action_locale_ru": "Русский",
        "action_locale_en": "English",
        "action_about": "О программе",
        "btn_edit": "Ред. день",
        "status_ready": "Готов к работе",
        "status_lessons_finished": "Уроки закончились",
        "bell_settings_saved": "Мелодии звонков обновлены",
        "chk_bells": "Звонки",
        "chk_music": "Музыка на переменах",
        "chk_anthem": "Гимн",
        "chk_announcement": "Объявления",
        "volume_group": "Громкость",
        "chk_music_short": "Музыка на перем.",
        "card_schedule": "Расписание звонков",
        "card_playback": "Ручной запуск",
        "countdown_none": "Звонков нет",
        "menu_theme": "Тема",
        "action_theme_light": "Светлая",
        "action_theme_dark": "Тёмная",
        "action_autostart": "Автозапуск при входе в систему",
        "autostart_error": "Не удалось изменить автозапуск: {0}",
        "autostart_enabled": "Автозапуск включён",
        "autostart_disabled": "Автозапуск выключен",
        "volume_bell": "Звонок",
        "volume_music": "Музыка",
        "volume_anthem": "Гимн",
        "volume_announcement": "Объявления",
        "btn_today": "📅 Сегодня",
        "btn_bell": "🔔 Звонок",
        "btn_music": "🎵 Музыка",
        "btn_anthem": "🎼 Гимн",
        "btn_announcement": "📢 Объявление",
        "btn_stop": "🛑 Стоп",
        "btn_yes": "Да",
        "btn_no": "Нет",
        "btn_cancel": "Отмена",
        "no_schedule": "Нет",
        "col_start": "Начало",
        "col_end": "Конец",
        "col_break": "Перемена",
        "min": "мин",
        "error_title": "Ошибка",
        "warning_title": "Предупреждение",
        "export_settings_title": "Экспорт всех настроек",
        "export_settings_done": "Настройки успешно экспортированы",
        "import_settings_done": "Настройки успешно импортированы",
        "confirm_exit_title": "Подтверждение выхода",
        "confirm_exit_text": "Вы уверены, что хотите выйти из программы?",
        "close_to_tray_title": "Закрыть программу?",
        "close_to_tray_text": "Оставить программу в трее, чтобы расписание продолжало работать?",
        "close_to_tray_stay": "Остаться в трее",
        "close_to_tray_exit": "Выйти",
        "minimized_to_tray": "Приложение свернуто в трей",
        "missing_bell_sound": "Мелодия звонка не выбрана или не найдена. Выберите звук в настройках.",
        "missing_music_folder": "Папка с музыкой не выбрана или не найдена. Выберите папку в настройках.",
        "missing_music_tracks": "В выбранной папке нет аудиофайлов.",
        "missing_anthem_file": "Файл гимна не выбран или не найден. Выберите файл в настройках.",
        "missing_anthem_schedule": "День или время гимна не заданы. Проверьте настройки гимна.",
        "missing_announcement_file": "Файл объявления не выбран или не найден. Выберите файл в настройках.",
        "missing_announcement_schedule": "Дата или время объявления не заданы. Проверьте настройки объявления.",
        "announcement_playing": "Сейчас воспроизводится объявление. Музыка не будет запущена.",
        "holidays_indicator": "🏖 Каникулы",
        "holidays_indicator_active": "Каникулы активны",
        "holidays_indicator_inactive": "Каникулы неактивны",
        "holidays_dialog_title": "🏖 График каникул",
        "holidays_info": "Периоды каникул включают обе граничные даты. "
                          "В автоматическом режиме состояние определяется текущей датой.",
        "holidays_mode_label": "Режим:",
        "holidays_mode_auto": "Автоматически",
        "holidays_mode_on": "Включить принудительно",
        "holidays_mode_off": "Выключить принудительно",
        "holidays_periods_group": "Периоды каникул",
        "holidays_start": "Начало:",
        "holidays_end": "Окончание:",
        "btn_add_holiday": "➕ Добавить",
        "btn_edit_holiday": "✏️ Изменить",
        "btn_delete_holiday": "🗑️ Удалить",
        "holidays_error_order": "Дата начала не может быть позже даты окончания.",
        "holidays_settings_saved": "Каникулы обновлены",
        "holidays_auto_music_stopped": "Каникулы: музыка остановлена",
        "about_title": "О программе",
        "about_text": "<h2>Школьные звонки</h2>"
                        "<p>Автоматизация школьных звонков с гибким расписанием, музыкой на переменах и гимном и объявлениями.</p>"
                        "<p><b>Версия:</b> {version}</p>"
                        "<p><b>Репозиторий GitHub:</b> <a href='https://github.com/otetswoo/python_schoolbell'>github.com/otetswoo/python_schoolbell</a></p>"
                        "<p><b>Лицензия:</b> MIT</p>",
        "confirm_delete_title": "Подтверждение удаления",
        "confirm_delete_text": "Вы уверены, что хотите удалить '{0}'?",
        "action_log": "Журнал событий...",
        "log_dialog_title": "Журнал событий",
        "btn_today_log": "Сегодня",
        "btn_errors_log": "Ошибки",
        "no_events": "Нет событий для отображения",
        "announcements_dialog_title": "📢 Объявления",
        "btn_add_announcement": "➕ Добавить",
        "btn_edit_announcement": "✏️ Изменить",
        "btn_delete_announcement": "🗑️ Удалить",
        "ann_col_file": "Файл",
        "ann_col_date": "Дата",
        "ann_col_time": "Время",
        "ann_col_status": "Статус",
        "ann_status_played": "✅ Сыграно",
        "ann_status_pending": "⏳ Ожидает",
        "ann_status_disabled": "⏸ Выкл",
        "ann_status_recurring": "⏳ Повторяется",
        "ann_status_past": "⏳ Дата прошла",
        "ann_edit_title": "✏️ Редактирование объявления",
        "ann_add_title": "➕ Добавление объявления",
        "ann_active": "Активно",
        "ann_file_group": "Аудиофайл",
        "ann_file_not_selected": "Файл: не выбран",
        "ann_file_required": "Необходимо выбрать аудиофайл для объявления.",
        "btn_select_file": "📁 Выбрать файл",
        "ann_mode_group": "Режим повторения",
        "ann_one_time": "Одноразовое (по дате)",
        "ann_repeat": "Повторяющееся (по дням недели)",
        "ann_date_label": "Дата:",
        "ann_days_label": "Дни:",
        "ann_time_group": "Время",
        "ann_volume": "Громкость объявлений:",
        "ann_col_days": "Дни",
        "announcements_info": "Настройка объявлений.\nВыберите аудиофайл, дату/дни недели и время воспроизведения.\nОбъявления могут быть одноразовыми или повторяющимися.",
        "ann_select_file_title": "Выберите файл объявления",
        "no_active_announcements": "Нет активных объявлений",
        "tray_show": "Показать",
        "tray_today": "Сегодня",
        "tray_exit": "Выход",
    },
    "en": {
        "app_title": "School Bell",
        "menu_file": "File",
        "menu_settings": "Settings",
        "menu_edit": "Edit",
        "menu_help": "Help",
        "action_load": "Load Schedule",
        "action_save": "Save Schedule",
        "action_export_settings": "Export all settings...",
        "action_import_settings": "Import all settings...",
        "action_exit": "Exit",
        "action_sounds": "Bell melodies...",
        "menu_sounds": "Bell Melodies",
        "action_music": "Break Music",
        "action_anthem": "Anthem",
        "action_announcement": "Announcements",
        "action_holidays": "Holiday Schedule",
        "action_edit_day": "Edit Day",
        "action_templates": "Templates Editor",
        "menu_language": "Language",
        "action_today": "Today",
        "action_locale_ru": "Russian",
        "action_locale_en": "English",
        "action_about": "About",
        "btn_edit": "Edit Day",
        "status_ready": "Ready",
        "status_lessons_finished": "Lessons are finished",
        "bell_settings_saved": "Bell melodies updated",
        "chk_bells": "Bells",
        "chk_music": "Break Music",
        "chk_anthem": "Anthem",
        "chk_announcement": "Announcements",
        "volume_group": "Volume",
        "chk_music_short": "Break music",
        "card_schedule": "Bell schedule",
        "card_playback": "Manual launch",
        "countdown_none": "No bells",
        "menu_theme": "Theme",
        "action_theme_light": "Light",
        "action_theme_dark": "Dark",
        "action_autostart": "Start automatically at login",
        "autostart_error": "Could not change autostart: {0}",
        "autostart_enabled": "Autostart enabled",
        "autostart_disabled": "Autostart disabled",
        "volume_bell": "Bell",
        "volume_music": "Music",
        "volume_anthem": "Anthem",
        "volume_announcement": "Announcement",
        "btn_today": "📅 Today",
        "btn_bell": "🔔 Bell",
        "btn_music": "🎵 Music",
        "btn_anthem": "🎼 Anthem",
        "btn_announcement": "📢 Announcement",
        "btn_stop": "🛑 Stop",
        "btn_yes": "Yes",
        "btn_no": "No",
        "btn_cancel": "Cancel",
        "no_schedule": "No",
        "col_start": "Start",
        "col_end": "End",
        "col_break": "Break",
        "min": "min",
        "error_title": "Error",
        "warning_title": "Warning",
        "export_settings_title": "Export all settings",
        "export_settings_done": "Settings exported successfully",
        "import_settings_done": "Settings imported successfully",
        "confirm_exit_title": "Confirm Exit",
        "confirm_exit_text": "Are you sure you want to exit the program?",
        "close_to_tray_title": "Close the program?",
        "close_to_tray_text": "Keep the program in the tray so the schedule continues to work?",
        "close_to_tray_stay": "Stay in tray",
        "close_to_tray_exit": "Exit",
        "minimized_to_tray": "Application minimized to tray",
        "missing_bell_sound": "Bell melody is not selected or was not found. Choose a sound in settings.",
        "missing_music_folder": "Music folder is not selected or was not found. Choose a folder in settings.",
        "missing_music_tracks": "The selected music folder has no audio files.",
        "missing_anthem_file": "Anthem file is not selected or was not found. Choose a file in settings.",
        "missing_anthem_schedule": "Anthem day or time is not set. Check anthem settings.",
        "missing_announcement_file": "Announcement file is not selected or was not found. Choose a file in settings.",
        "missing_announcement_schedule": "Announcement date or time is not set. Check announcement settings.",
        "announcement_playing": "An announcement is playing now. Music will not start.",
        "holidays_indicator": "🏖 Holidays",
        "holidays_indicator_active": "Holidays are active",
        "holidays_indicator_inactive": "Holidays are inactive",
        "holidays_dialog_title": "🏖 Holiday Schedule",
        "holidays_info": "Holiday periods include both boundary dates. "
                         "In automatic mode the state is determined by the current date.",
        "holidays_mode_label": "Mode:",
        "holidays_mode_auto": "Automatic",
        "holidays_mode_on": "Force on",
        "holidays_mode_off": "Force off",
        "holidays_periods_group": "Holiday periods",
        "holidays_start": "Start:",
        "holidays_end": "End:",
        "btn_add_holiday": "➕ Add",
        "btn_edit_holiday": "✏️ Edit",
        "btn_delete_holiday": "🗑️ Delete",
        "holidays_error_order": "The start date cannot be later than the end date.",
        "holidays_settings_saved": "Holidays updated",
        "holidays_auto_music_stopped": "Holidays: music stopped",
        "about_title": "About",
        "about_text": "<h2>School Bell</h2>"
                        "<p>School bell automation with flexible schedule, break music anthem and announcements.</p>"
                        "<p><b>Version:</b> {version}</p>"
                        "<p><b>GitHub Repository:</b> <a href='https://github.com/otetswoo/python_schoolbell'>github.com/otetswoo/python_schoolbell</a></p>"
                        "<p><b>License:</b> MIT</p>",
        "confirm_delete_title": "Confirm Delete",
        "confirm_delete_text": "Are you sure you want to delete '{0}'?",
        "action_log": "Event Log...",
        "log_dialog_title": "Event Log",
        "btn_today_log": "Today",
        "btn_errors_log": "Errors",
        "no_events": "No events to display",
        "announcements_dialog_title": "📢 Announcements",
        "btn_add_announcement": "➕ Add",
        "btn_edit_announcement": "✏️ Edit",
        "btn_delete_announcement": "🗑️ Delete",
        "ann_col_file": "File",
        "ann_col_date": "Date",
        "ann_col_time": "Time",
        "ann_col_status": "Status",
        "ann_status_played": "✅ Played",
        "ann_status_pending": "⏳ Pending",
        "ann_status_disabled": "⏸ Disabled",
        "ann_status_recurring": "⏳ Recurring",
        "ann_status_past": "⏳ Date passed",
        "ann_edit_title": "✏️ Edit Announcement",
        "ann_add_title": "➕ Add Announcement",
        "ann_active": "Active",
        "ann_file_group": "Audio File",
        "ann_file_not_selected": "File: not selected",
        "ann_file_required": "An audio file must be selected for the announcement.",
        "btn_select_file": "📁 Select File",
        "ann_mode_group": "Repeat Mode",
        "ann_one_time": "One-time (by date)",
        "ann_repeat": "Recurring (by weekdays)",
        "ann_date_label": "Date:",
        "ann_days_label": "Days:",
        "ann_time_group": "Time",
        "ann_volume": "Announcements volume:",
        "ann_col_days": "Days",
        "announcements_info": "Announcement settings.\nSelect audio file, date/weekdays and time for playback.\nAnnouncements can be one-time or recurring.",
        "ann_select_file_title": "Select announcement file",
        "no_active_announcements": "No active announcements",
        "tray_show": "Show",
        "tray_today": "Today",
        "tray_exit": "Exit",
    }
}

# Дополнения локализации для диалогов, справки и сообщений (1.2.1)
_HELP_RU = """<h2>Школьные звонки</h2>
<p>Программа автоматически подаёт звонки, включает музыку на переменах, гимн и объявления по расписанию.</p>
<h3>Главное окно</h3>
<ul>
<li><b>Дни недели</b> — нажмите на день, чтобы переключить вариант: обычное → сокращённое → без занятий. Активный день подсвечен.</li>
<li><b>Сегодня</b> — открыть расписание текущего дня. <b>Каникулы</b> — индикатор режима каникул и быстрый переход к графику.</li>
<li><b>Расписание звонков</b> — время начала, конца и длительность перемены.</li>
<li><b>Громкость</b> — включение и уровень звонков, музыки, гимна и объявлений.</li>
<li><b>Ручной запуск</b> — кнопки «Звонок», «Музыка», «Гимн», «Объявление» и «Стоп». Кнопка подсвечивается, пока звучит соответствующий звук.</li>
<li>Внизу слева — текущая дата, время и статус урока; справа — обратный отсчёт до звонка или урока.</li>
</ul>
<h3>Настройка</h3>
<ul>
<li><b>Настройки → Мелодии звонков</b> — выберите звуки звонка на урок и с урока.</li>
<li><b>Музыка на переменах</b> — добавьте папки, отметьте треки, задайте задержку после звонка на перемену. Удалить папку можно кнопкой «Удалить папку».</li>
<li><b>Гимн</b> — выберите файл, день недели и время; гимн звучит в указанный день и время.</li>
<li><b>Объявления</b> — одноразовые по дате или повторяющиеся по дням недели; у каждого объявления можно задать громкость и включение.</li>
<li><b>График каникул</b> — периоды включают обе граничные даты. Режим «Автоматически» определяет каникулы по дате, «Включить принудительно»/«Выключить принудительно» действует независимо от периода. На каникулах автоматические звонки, музыка, гимн и объявления отключаются; ручной запуск остаётся доступен.</li>
</ul>
<h3>Расписание и файлы</h3>
<ul>
<li><b>Файл → Загрузить/Сохранить расписание</b> — работа с YAML-файлом расписания.</li>
<li><b>Настройки → Редактировать день</b> — изменить уроки выбранного дня.</li>
<li><b>Редактор шаблонов</b> — задать обычное и сокращённое расписание для всех дней.</li>
<li><b>Файл → Экспорт/Импорт всех настроек</b> — сохранить или восстановить полный набор настроек.</li>
</ul>
<h3>Логика работы</h3>
<ul>
<li>В выбранный день звонки запускаются по времени из расписания выбранного варианта: обычного, сокращённого или «без занятий».</li>
<li>Музыка на переменах запускается после окончания урока с заданной задержкой (по умолчанию 2 минуты) и играет случайный отмеченный трек.</li>
<li>Гимн запускается в выбранный день недели в заданное время; объявление — по дате или в выбранные дни недели в указанное время.</li>
<li>Сработавшие автоматические события не повторяются в тот же день.</li>
</ul>
<h3>Интерфейс</h3>
<ul>
<li><b>Настройки → Тема</b> — светлая или тёмная тема.</li>
<li><b>Настройки → Язык</b> — русский или английский.</li>
<li><b>Настройки → Автозапуск при входе в систему</b> — включить или выключить автоматический запуск при входе в систему.</li>
<li><b>Настройки → Журнал событий</b> — просмотр событий и ошибок.</li>
</ul>"""

_HELP_EN = """<h2>School Bell</h2>
<p>The application automatically rings bells, plays break music, the anthem and announcements according to the schedule.</p>
<h3>Main window</h3>
<ul>
<li><b>Weekdays</b> — click a day to switch the variant: usual → short → no lessons. The active day is highlighted.</li>
<li><b>Today</b> — open the current day's schedule. <b>Holidays</b> — holiday mode indicator and quick access to the holiday schedule.</li>
<li><b>Bell schedule</b> — lesson start, end and break duration.</li>
<li><b>Volume</b> — enable and adjust bells, break music, anthem and announcements.</li>
<li><b>Manual launch</b> — “Bell”, “Music”, “Anthem”, “Announcement” and “Stop” buttons. A button is highlighted while the corresponding sound is playing.</li>
<li>Bottom left — current date, time and lesson status; bottom right — countdown to the next bell or lesson.</li>
</ul>
<h3>Settings</h3>
<ul>
<li><b>Settings → Bell melodies</b> — choose start-of-lesson and end-of-lesson bell sounds.</li>
<li><b>Break Music</b> — add folders, select tracks and set the delay after the break bell. Use “Remove folder” to delete a folder.</li>
<li><b>Anthem</b> — choose a file, weekday and time; the anthem plays on the selected weekday at the specified time.</li>
<li><b>Announcements</b> — one-time by date or recurring by weekday; each announcement can have its own volume and enabled state.</li>
<li><b>Holiday Schedule</b> — periods include both boundary dates. “Automatic” determines holidays by the current date; “Force on”/“Force off” overrides the schedule. During holidays automatic bells, music, anthem and announcements are disabled; manual launch remains available.</li>
</ul>
<h3>Schedule and files</h3>
<ul>
<li><b>File → Load/Save Schedule</b> — work with the YAML schedule file.</li>
<li><b>Settings → Edit Day</b> — edit lessons for the selected day.</li>
<li><b>Templates Editor</b> — set usual and short schedules for all weekdays.</li>
<li><b>File → Export/Import all settings</b> — save or restore the complete settings set.</li>
</ul>
<h3>How it works</h3>
<ul>
<li>On the selected day, bells run according to the selected schedule variant: usual, short or no lessons.</li>
<li>Break music starts after the lesson ends with the configured delay (2 minutes by default) and plays a random selected track.</li>
<li>The anthem starts on the selected weekday at the specified time; an announcement starts on its date or selected weekdays at the specified time.</li>
<li>Automatic events that have already fired are not repeated during the same day.</li>
</ul>
<h3>Interface</h3>
<ul>
<li><b>Settings → Theme</b> — light or dark theme.</li>
<li><b>Settings → Language</b> — Russian or English.</li>
<li><b>Settings → Start automatically at login</b> — enable or disable automatic startup at login.</li>
<li><b>Settings → Event Log</b> — view events and errors.</li>
</ul>"""

_RU_ADD = {
    "action_help": "Руководство пользователя",
    "help_title": "Справка по работе с программой",
    "help_html": _HELP_RU,
    "btn_close": "Закрыть",
    "holidays_date_hint": "Нажмите на дату, чтобы открыть календарь, или задайте её вручную: день, номер месяца и год.",
    "holidays_calendar_tooltip": "Нажмите, чтобы выбрать дату в календаре",
    "holidays_day_tooltip": "День",
    "holidays_month_tooltip": "Номер месяца",
    "holidays_year_tooltip": "Год",
    "music_dialog_title": "🎵 Музыка на переменах",
    "music_info": "Выберите одну или несколько папок с музыкой для воспроизведения на переменах.\nЧерез заданное время после звонка на перемену будет играть случайный трек.\nМожно исключить композиции из воспроизведения, сняв галочку.",
    "music_delay_label": "Задержка музыки после звонка:",
    "music_min_suffix": " мин",
    "music_folders_none": "Папки: не выбраны",
    "music_folder_one": "Папка: {0}",
    "music_folders_many": "Папок выбрано: {0}",
    "music_no_files": "📭 В выбранных папках нет аудиофайлов",
    "music_btn_select_folders": "📁 Выбрать папки",
    "music_btn_remove_folder": "🗑 Удалить папку",
    "music_btn_select_all": "✅ Выбрать все",
    "music_btn_unselect_all": "⬜ Снять все",
    "music_btn_clear": "❌ Очистить",
    "music_disabled_item": "✅ Музыка отключена",
    "music_select_folder_title": "Выберите папку с музыкой",
    "music_select_next_folder_title": "Выберите следующую папку с музыкой (Отмена — завершить выбор)",
    "anthem_dialog_title": "🎼 Гимн",
    "anthem_info": "Настройка воспроизведения гимна.\nВыберите файл, день недели и время для автоматического воспроизведения.\nГимн будет звучать в указанное время в выбранный день недели.",
    "anthem_file_not_selected": "Файл: не выбран",
    "anthem_file_prefix": "Файл: {0}",
    "anthem_btn_select_file": "📁 Выбрать файл",
    "anthem_day_label": "День недели:",
    "anthem_time_label": "Время:",
    "anthem_volume_label": "Громкость гимна:",
    "anthem_btn_clear": "❌ Очистить",
    "anthem_select_file_title": "Выберите файл гимна",
    "bell_dialog_title": "🔔 Настройки звонков",
    "bell_info": "Выберите файлы для звонка на урок и звонка с урока.",
    "bell_start_label": "На урок: {0}",
    "bell_end_label": "С урока: {0}",
    "bell_not_selected": "не выбрано",
    "bell_start_title": "Звонок на урок",
    "bell_end_title": "Звонок с урока",
    "bell_btn_choose": "📁 Выбрать",
    "bell_btn_clear": "❌ Очистить",
    "ann_hours_label": "Часы:",
    "ann_time_warning": "⚠️ Это время уже прошло",
    "ann_status_not_today": "⏳ Ожидает (не сегодня)",
    "ann_status_recurring": "🔄 Повтор",
    "ann_status_date_passed": "⏳ Ожидает (дата прошла)",
    "ann_tooltip_recurring": "Повторяется",
    "ann_tooltip_one_time": "Одноразовое",
    "ann_not_selected": "(не выбран)",
    "ann_file_prefix": "Файл: {0}",
    "ann_select_file_dialog_title": "Выберите файл объявления",
    "select_announcement_title": "📢 Выберите объявление",
    "select_announcement_info": "Выберите объявление для воспроизведения:",
    "ann_unknown_type": "❓ Неизвестный тип",
    "ann_one_time_date": "📅 Одноразовое ({0})",
    "ann_recurring_days": "🔄 Повторяется: {0}",
    "ann_time_suffix": "время: {0}",
    "lesson_dialog_title": "Урок",
    "lesson_num_label": "Номер урока:",
    "lesson_start_label": "Время начала:",
    "lesson_duration_label": "Длительность урока:",
    "lesson_break_after_label": "Перемена после урока:",
    "lesson_end_label": "Окончание урока:",
    "lesson_min_suffix": " мин",
    "lesson_break_item": "{0} мин",
    "schedule_editor_title": "Редактор: {0} ({1})",
    "variant_usual": "обычное",
    "variant_short": "сокращённое",
    "variant_none": "нет занятий",
    "schedule_btn_add": "Добавить",
    "schedule_btn_edit": "Изменить",
    "schedule_btn_delete": "Удалить",
    "schedule_btn_clear_day": "🗑️ Очистить день",
    "schedule_btn_up": "⬆️ Вверх",
    "schedule_btn_down": "⬇️ Вниз",
    "schedule_btn_paste_from": "📋 Вставить из",
    "schedule_menu_templates": "📚 Шаблоны",
    "schedule_menu_usual": "Обычное расписание",
    "schedule_menu_short": "Сокращённое расписание",
    "schedule_menu_days": "📅 Дни недели",
    "schedule_duplicate_title": "Номер уже существует",
    "schedule_duplicate_text": "Урок №{0} уже задан.\nЗаменить существующий урок или вставить {1} него?",
    "schedule_confirm_clear_day_title": "Подтверждение",
    "schedule_confirm_clear_day_text": "Вы уверены, что хотите очистить расписание этого дня?",
    "schedule_template_not_found": "Шаблон не найден",
    "schedule_empty_day": "Расписание для {0} пустое",
    "templates_dialog_title": "📚 Редактирование шаблонов расписания",
    "templates_info": "Редактирование шаблонов расписания.\nИзменения применятся ко всем дням недели.",
    "templates_tab_usual": "📅 Обычное",
    "templates_tab_short": "⏱️ Сокращённое",
    "templates_usual_title": "Обычное расписание",
    "templates_short_title": "Сокращённое расписание",
    "templates_btn_add": "➕ Добавить урок",
    "templates_btn_edit": "✏️ Изменить",
    "templates_btn_delete": "🗑️ Удалить",
    "templates_btn_clear": "🧹 Очистить шаблон",
    "templates_confirm_clear_title": "Подтверждение",
    "templates_confirm_clear_text": "Вы уверены, что хотите очистить шаблон «{0}»?",
    "log_today": "Сегодня",
    "log_yesterday": "Вчера",
    "load_schedule_title": "Загрузить расписание",
    "save_schedule_title": "Сохранить расписание",
    "templates_saved": "Шаблоны обновлены и сохранены",
    "schedule_updated": "Расписание обновлено",
    "select_day_warning": "Выберите день",
    "import_invalid_format": "Некорректный формат файла настроек",
}

_EN_ADD = {
    "action_help": "User Guide",
    "help_title": "User Guide",
    "help_html": _HELP_EN,
    "btn_close": "Close",
    "holidays_date_hint": "Click the date to open the calendar, or enter it manually: day, month number and year.",
    "holidays_calendar_tooltip": "Click to choose a date in the calendar",
    "holidays_day_tooltip": "Day",
    "holidays_month_tooltip": "Month number",
    "holidays_year_tooltip": "Year",
    "music_dialog_title": "🎵 Break Music",
    "music_info": "Select one or more folders with music for break playback.\nA random track will play after the configured delay following the break bell.\nYou can exclude tracks by clearing their checkboxes.",
    "music_delay_label": "Music delay after the bell:",
    "music_min_suffix": " min",
    "music_folders_none": "Folders: none selected",
    "music_folder_one": "Folder: {0}",
    "music_folders_many": "Folders selected: {0}",
    "music_no_files": "📭 No audio files in the selected folders",
    "music_btn_select_folders": "📁 Select folders",
    "music_btn_remove_folder": "🗑 Remove folder",
    "music_btn_select_all": "✅ Select all",
    "music_btn_unselect_all": "⬜ Unselect all",
    "music_btn_clear": "❌ Clear",
    "music_disabled_item": "✅ Music disabled",
    "music_select_folder_title": "Select a music folder",
    "music_select_next_folder_title": "Select another music folder (Cancel to finish)",
    "anthem_dialog_title": "🎼 Anthem",
    "anthem_info": "Anthem playback settings.\nChoose a file, weekday and time for automatic playback.\nThe anthem will play at the specified time on the selected weekday.",
    "anthem_file_not_selected": "File: not selected",
    "anthem_file_prefix": "File: {0}",
    "anthem_btn_select_file": "📁 Select file",
    "anthem_day_label": "Day of week:",
    "anthem_time_label": "Time:",
    "anthem_volume_label": "Anthem volume:",
    "anthem_btn_clear": "❌ Clear",
    "anthem_select_file_title": "Select anthem file",
    "bell_dialog_title": "🔔 Bell settings",
    "bell_info": "Choose files for start-lesson and end-lesson bells.",
    "bell_start_label": "Start lesson: {0}",
    "bell_end_label": "End lesson: {0}",
    "bell_not_selected": "not selected",
    "bell_start_title": "Start lesson bell",
    "bell_end_title": "End lesson bell",
    "bell_btn_choose": "📁 Choose",
    "bell_btn_clear": "❌ Clear",
    "ann_hours_label": "Hours:",
    "ann_time_warning": "⚠️ This time has already passed",
    "ann_status_not_today": "⏳ Pending (not today)",
    "ann_status_recurring": "🔄 Recurring",
    "ann_status_date_passed": "⏳ Pending (date passed)",
    "ann_tooltip_recurring": "Recurring",
    "ann_tooltip_one_time": "One-time",
    "ann_not_selected": "(not selected)",
    "ann_file_prefix": "File: {0}",
    "ann_select_file_dialog_title": "Select announcement file",
    "select_announcement_title": "📢 Select announcement",
    "select_announcement_info": "Select an announcement to play:",
    "ann_unknown_type": "❓ Unknown type",
    "ann_one_time_date": "📅 One-time ({0})",
    "ann_recurring_days": "🔄 Recurring: {0}",
    "ann_time_suffix": "time: {0}",
    "lesson_dialog_title": "Lesson",
    "lesson_num_label": "Lesson number:",
    "lesson_start_label": "Start time:",
    "lesson_duration_label": "Lesson duration:",
    "lesson_break_after_label": "Break after lesson:",
    "lesson_end_label": "Lesson end:",
    "lesson_min_suffix": " min",
    "lesson_break_item": "{0} min",
    "schedule_editor_title": "Editor: {0} ({1})",
    "variant_usual": "usual",
    "variant_short": "short",
    "variant_none": "no lessons",
    "schedule_btn_add": "Add",
    "schedule_btn_edit": "Edit",
    "schedule_btn_delete": "Delete",
    "schedule_btn_clear_day": "🗑️ Clear day",
    "schedule_btn_up": "⬆️ Up",
    "schedule_btn_down": "⬇️ Down",
    "schedule_btn_paste_from": "📋 Paste from",
    "schedule_menu_templates": "📚 Templates",
    "schedule_menu_usual": "Usual schedule",
    "schedule_menu_short": "Short schedule",
    "schedule_menu_days": "📅 Days of week",
    "schedule_duplicate_title": "Lesson number already exists",
    "schedule_duplicate_text": "Lesson #{0} already exists.\nReplace the existing lesson or insert it {1} it?",
    "schedule_confirm_clear_day_title": "Confirmation",
    "schedule_confirm_clear_day_text": "Are you sure you want to clear the schedule for this day?",
    "schedule_template_not_found": "Template not found",
    "schedule_empty_day": "The schedule for {0} is empty",
    "templates_dialog_title": "📚 Schedule Templates Editor",
    "templates_info": "Edit schedule templates.\nChanges apply to all weekdays.",
    "templates_tab_usual": "📅 Usual",
    "templates_tab_short": "⏱️ Short",
    "templates_usual_title": "Usual schedule",
    "templates_short_title": "Short schedule",
    "templates_btn_add": "➕ Add lesson",
    "templates_btn_edit": "✏️ Edit",
    "templates_btn_delete": "🗑️ Delete",
    "templates_btn_clear": "🧹 Clear template",
    "templates_confirm_clear_title": "Confirmation",
    "templates_confirm_clear_text": "Are you sure you want to clear the “{0}” template?",
    "log_today": "Today",
    "log_yesterday": "Yesterday",
    "load_schedule_title": "Load schedule",
    "save_schedule_title": "Save schedule",
    "templates_saved": "Templates updated and saved",
    "schedule_updated": "Schedule updated",
    "select_day_warning": "Select a day",
    "import_invalid_format": "Invalid settings file format",
}

LOCALIZATION["ru"].update(_RU_ADD)
LOCALIZATION["en"].update(_EN_ADD)
LOCALIZATION["ru"].update({
    "about_text": "<h2>Школьные звонки</h2>"
                  "<p>Автоматизация школьных звонков с гибким расписанием, музыкой на переменах, гимном и объявлениями.</p>"
                  "<p><b>Версия:</b> {version}</p>"
                  "<p><b>Репозиторий GitHub:</b> <a href='https://github.com/otetswoo/python_schoolbell'>github.com/otetswoo/python_schoolbell</a></p>"
                  "<p><b>Лицензия:</b> MIT</p>",
})
LOCALIZATION["en"].update({
    "about_text": "<h2>School Bell</h2>"
                  "<p>School bell automation with a flexible schedule, break music, an anthem and announcements.</p>"
                  "<p><b>Version:</b> {version}</p>"
                  "<p><b>GitHub Repository:</b> <a href='https://github.com/otetswoo/python_schoolbell'>github.com/otetswoo/python_schoolbell</a></p>"
                  "<p><b>License:</b> MIT</p>",
})

LOCALIZATION["en"]["schedule_duplicate_text"] = "Lesson #{0} already exists.\nReplace the existing lesson or insert {1} it?"


LOCALIZATION["ru"].update({
    "navigate_to_current_day": "Перейти к текущему дню",
    "day_tooltip": "{day}\nЛКМ — выбрать день\nПКМ — переключить вариант расписания",
})
LOCALIZATION["en"].update({
    "navigate_to_current_day": "Navigate to current day",
    "day_tooltip": "{day}\nLeft click — select day\nRight click — switch schedule variant",
})
