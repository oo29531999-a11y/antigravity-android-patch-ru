#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator for Antigravity Android full Russian UI translator (ru_i18n.js).
Outputs a self-contained, zero-dependency, React-safe WebView patch bundle.
"""

import json
import os
import re
import sys

# Exact string dictionary: English UI string -> Natural, concise Russian translation
# Keys are matched both exact-trimmed and case-insensitively (for exact entries).
EXACT_DICT = {
    # === Core Actions & Buttons ===
    "Cancel": "Отмена",
    "Close": "Закрыть",
    "Close (Esc)": "Закрыть (Esc)",
    "Close (Escape)": "Закрыть (Escape)",
    "Copied": "Скопировано",
    "Copied!": "Скопировано!",
    "Copy": "Копировать",
    "Copy code": "Копировать код",
    "Copy Path": "Копировать путь",
    "Copy path": "Копировать путь",
    "Copy File Path": "Копировать путь к файлу",
    "Copy File Name": "Копировать имя файла",
    "Copy link": "Копировать ссылку",
    "Copy Link": "Копировать ссылку",
    "Copy value": "Копировать значение",
    "Copy error": "Копировать ошибку",
    "Copied error": "Ошибка скопирована",
    "Copy error to clipboard": "Копировать ошибку в буфер",
    "Copy error messages": "Копировать сообщения об ошибках",
    "Copy command": "Копировать команду",
    "Copy Command": "Копировать команду",
    "Copy output": "Копировать вывод",
    "Copy Image": "Копировать изображение",
    "Copy image": "Копировать изображение",
    "Copy Content": "Копировать содержимое",
    "Copy as Markdown": "Копировать как Markdown",
    "Copy to clipboard": "Копировать в буфер",
    "Copy full URL to clipboard": "Копировать полный URL",
    "Copy debug info": "Копировать отладочную информацию",
    "Copy email address": "Копировать эл. почту",
    "Copy sign-in link": "Копировать ссылку для входа",
    "Copy thinking": "Копировать ход мыслей",
    "Copy section content": "Копировать содержимое раздела",
    "Copy description": "Копировать описание",
    "Copy schema JSON": "Копировать JSON-схему",
    "Copy trajectory ID": "Копировать ID траектории",
    "Copy this subtree JSON": "Копировать JSON поддерева",
    "Copy raw string value": "Копировать исходную строку",
    "Copy response": "Копировать ответ",
    "Copy prompt": "Копировать промпт",
    "Copy Config File Path": "Копировать путь к конфигу",
    "Path copied!": "Путь скопирован!",
    "Link copied to clipboard.": "Ссылка скопирована в буфер обмена.",
    "Conversation copied as Markdown to clipboard": "Диалог скопирован как Markdown",
    "Click to copy full command": "Нажмите, чтобы скопировать команду",
    "Click to copy URL": "Нажмите, чтобы скопировать URL",
    "Back": "Назад",
    "BACK": "НАЗАД",
    "Forward": "Вперёд",
    "Go Back": "Назад",
    "Go Forward": "Вперёд",
    "Go to": "Перейти к",
    "Go to Home": "На главную",
    "Back to home": "На главную",
    "Back to": "Назад к",
    "Back to Automations": "Назад к автоматизациям",
    "Back to resource menu": "Назад в меню ресурсов",
    "Open": "Открыть",
    "Dismiss": "Скрыть",
    "Delete": "Удалить",
    "Delete Permanently": "Удалить навсегда",
    "Permanently delete": "Удалить навсегда",
    "Remove": "Убрать",
    "Remove all": "Удалить все",
    "Add": "Добавить",
    "+ Add": "+ Добавить",
    "Edit": "Изменить",
    "Save": "Сохранить",
    "Saved": "Сохранено",
    "Saved!": "Сохранено!",
    "Save & Continue": "Сохранить и продолжить",
    "Save Configuration": "Сохранить конфигурацию",
    "Save Comment": "Сохранить комментарий",
    "Create": "Создать",
    "Create New": "Создать новый",
    "Use Existing": "Использовать существующий",
    "Creating…": "Создание…",
    "Apply": "Применить",
    "Reset": "Сбросить",
    "Reset State": "Сбросить состояние",
    "Refresh": "Обновить",
    "Reload": "Перезагрузить",
    "Reload app": "Перезагрузить приложение",
    "Reload Window": "Перезагрузить окно",
    "Restart": "Перезапустить",
    "Retry": "Повторить",
    "Try again": "Повторить",
    "Try Again": "Повторить",
    "Continue": "Продолжить",
    "Confirm": "Подтвердить",
    "Confirm Selection": "Подтвердить выбор",
    "Submit": "Отправить",
    "Send": "Отправить",
    "Sent!": "Отправлено!",
    "Sent Message": "Отправлено сообщение",
    "Skip": "Пропустить",
    "Done": "Готово",
    "OK": "ОК",
    "Got it": "Понятно",
    "Yes": "Да",
    "No": "Нет",
    "Other": "Другое",
    "Other (write your answer)": "Другое (введите свой ответ)",
    "More": "Ещё",
    "More actions": "Ещё действия",
    "More Actions": "Ещё действия",
    "More options": "Дополнительно",
    "More info": "Подробнее",
    "Learn more": "Подробнее",
    "Learn more.": "Подробнее.",
    "learn more": "подробнее",
    "Learn more about": "Подробнее о",
    "Show": "Показать",
    "Hide": "Скрыть",
    "Show more": "Показать ещё",
    "Show Less": "Показать меньше",
    "Show All": "Показать все",
    "Show details": "Показать подробности",
    "See all": "Показать все",
    "See less": "Свернуть",
    "See more...": "Показать ещё...",
    "See more results": "Показать больше результатов",
    "Expand": "Развернуть",
    "Collapse": "Свернуть",
    "Expand All": "Развернуть все",
    "Collapse All": "Свернуть все",
    "Expand All Folders": "Развернуть все папки",
    "Collapse All Folders": "Свернуть все папки",
    "Expand Diffs": "Развернуть изменения",
    "Collapse Diffs": "Свернуть изменения",
    "Select All": "Выбрать все",
    "Clear": "Очистить",
    "Clear search": "Очистить поиск",
    "Clear Search": "Очистить поиск",
    "Clear search (Esc)": "Очистить поиск (Esc)",
    "Clear filter": "Сбросить фильтр",
    "Search": "Поиск",
    "Search...": "Поиск...",
    "Searching": "Поиск",
    "Searching…": "Поиск…",
    "Searched": "Поиск выполнен",
    "Find": "Найти",
    "Find in Pane": "Найти на панели",
    "Filter": "Фильтр",
    "Rename": "Переименовать",
    "Undo": "Отменить",
    "Confirm Undo": "Подтвердить отмену",
    "Undo To Here": "Откатить до этого шага",
    "Enable": "Включить",
    "Enabled": "Включено",
    "Disable": "Отключить",
    "Disabled": "Отключено",
    "Install": "Установить",
    "Installing": "Установка",
    "Installed": "Установлено",
    "Uninstall": "Удалить",
    "Update": "Обновить",
    "Updating…": "Обновление…",
    "Update Available": "Доступно обновление",
    "Update Anyway": "Всё равно обновить",
    "Check for Updates": "Проверить обновления",
    "A new version is available.": "Доступна новая версия.",
    "checking for updates": "проверка обновлений",
    "available for download": "доступно для загрузки",
    "Download": "Скачать",
    "Upload": "Загрузить",
    "Uploading…": "Загрузка…",
    "Upload Files": "Загрузить файлы",
    "Uploads": "Загрузки",
    "No uploads": "Нет загрузок",
    "Cut": "Вырезать",
    "Paste": "Вставить",
    "Paste code": "Вставить код",
    "Paste code here": "Вставьте код сюда",
    "Paste auth code": "Вставить код авторизации",
    "Paste key": "Вставить ключ",
    "Share": "Поделиться",
    "Export": "Экспорт",
    "Start": "Запустить",
    "Stop": "Остановить",
    "Pause": "Пауза",
    "Play": "Воспроизвести",
    "Pause (k)": "Пауза (k)",
    "Play (k)": "Воспроизвести (k)",
    "Launch": "Запустить",
    "Connect": "Подключить",
    "Connected": "Подключено",
    "Reconnect": "Переподключить",
    "Disconnect": "Отключить",
    "Authenticate": "Авторизоваться",
    "Validate": "Проверить",
    "Renew": "Продлить",
    "Change": "Изменить",
    "Browse": "Обзор",
    "Configure": "Настроить",
    "Manage": "Управление",
    "Post": "Опубликовать",
    "Previous": "Назад",
    "Next": "Далее",
    "First": "Первый",
    "Last": "Последний",
    "Previous (←)": "Предыдущий (←)",
    "Next (→)": "Следующий (→)",
    "Before": "До",
    "After": "После",
    "All": "Все",
    "None": "Нет",
    "Default": "По умолчанию",
    "Custom": "Свой",
    "Auto": "Авто",
    "Auto (detected)": "Авто (определено)",
    "Active": "Активно",
    "Ready": "Готово",
    "Pending": "Ожидание",
    "Waiting": "Ожидание",
    "Starting": "Запуск",
    "Running": "Выполняется",
    "Working": "Работает",
    "Processing": "Обработка",
    "In Progress": "В процессе",
    "Completed": "Завершено",
    "Stopped": "Остановлено",
    "Canceling": "Отмена",
    "Blocked": "Заблокировано",
    "Errored": "Ошибка",
    "Error": "Ошибка",
    "Errors": "Ошибки",
    "Unknown": "Неизвестно",
    "Unknown error": "Неизвестная ошибка",
    "Skipped": "Пропущено",
    "Idle": "Ожидание",
    "Backoff": "Пауза перед повтором",
    "Loading": "Загрузка",
    "Loading...": "Загрузка...",
    "(still loading…)": "(загрузка…)",
    "New": "Новое",
    "Now": "Сейчас",
    "Recommended": "Рекомендуется",
    "Deprecated": "Устарело",
    "Excluded": "Исключено",
    "Approved": "Одобрено",
    "Approved · ready to submit": "Одобрено · готово к отправке",
    "Requested changes": "Запрошены изменения",
    "Conflict": "Конфликт",
    "Merge Conflict": "Конфликт слияния",
    "Not Found": "Не найдено",
    "Not available": "Недоступно",
    "No results": "Нет результатов",
    "No results found": "Ничего не найдено",
    "No results found.": "Ничего не найдено.",
    "No matching results": "Совпадений не найдено",
    "No matching": "Нет совпадений",
    "0 results": "0 результатов",
    "Something went wrong": "Что-то пошло не так",
    "Something went wrong!": "Что-то пошло не так!",
    "An error was thrown.": "Произошла ошибка.",
    "Hide Error": "Скрыть ошибку",
    "Show Error": "Показать ошибку",
    "Dismiss error": "Скрыть ошибку",
    "Full Error": "Полная ошибка",
    "Error Details:": "Подробности ошибки:",
    "Error ID:": "ID ошибки:",
    "Check again": "Проверить снова",
    "Added": "Добавлено",
    "Removed": "Удалено",
    "Modified": "Изменено",
    "Edited": "Изменено",
    "Created": "Создано",
    "Deleted": "Удалено",
    "Renamed": "Переименовано",
    "Left": "Слева",
    "Right": "Справа",
    "Up": "Вверх",
    "Down": "Вниз",
    "LEFT": "СЛЕВА",
    "RIGHT": "СПРАВА",
    "UP": "ВВЕРХ",

    # === Approvals & Permissions Actions ===
    "Accept": "Принять",
    "Accept Step": "Принять шаг",
    "Reject": "Отклонить",
    "Deny": "Отклонить",
    "Decline": "Отклонить",
    "Allow": "Разрешить",
    "Block": "Заблокировать",
    "Allow Once": "Разрешить один раз",
    "Allow once": "Разрешить один раз",
    "Always Allow": "Всегда разрешать",
    "Always Ask": "Всегда спрашивать",
    "Always Proceed": "Всегда продолжать",
    "Always run": "Всегда выполнять",
    "Ask first": "Сначала спрашивать",
    "Proceed": "Продолжить",
    "Proceed Anyway": "Всё равно продолжить",
    "Proceed in Sandbox": "Выполнить в песочнице",
    "Proceed with Plan": "Продолжить по плану",
    "Auto-proceeded with": "Автоматически выполнено:",
    "Proceeded with": "Выполнено:",
    "Review": "Проверка",
    "Require Review": "Требовать проверку",
    "Request Review": "Запросить проверку",
    "Review Changes": "Проверить изменения",
    "Confirmation required to execute this step": "Требуется подтверждение для выполнения этого шага",
    "Waiting for user input": "Ожидание ответа пользователя",
    "Input required": "Требуется ввод",
    "Action required": "Требуется действие",
    "Needs attention": "Требует внимания",
    "Needs Attention": "Требует внимания",
    "Blocked, needs input": "Приостановлено — нужен ответ",
    "For Turn": "На этот ход",
    "Add to allowlist": "Добавить в белый список",
    "Added to allowlist": "Добавлено в белый список",
    "Open allowlist": "Открыть белый список",
    "Remove policy": "Удалить правило",

    # === Sidebar, Navigation, Conversations & Workspaces ===
    "Sidebar": "Боковая панель",
    "Toggle Sidebar": "Боковая панель",
    "Toggle sidebar": "Боковая панель",
    "Close Sidebar": "Закрыть боковую панель",
    "Toggle Sidebar, conversations need attention": "Боковая панель (есть диалоги, требующие внимания)",
    "Toggle Auxiliary Pane": "Дополнительная панель",
    "Toggle Overview Panel": "Панель обзора",
    "New Conversation": "Новый диалог",
    "New conversation": "Новый диалог",
    "New Conversation in Workspace": "Новый диалог в рабочей области",
    "New Conversation in Project": "Новый диалог в проекте",
    "Standalone Conversation": "Отдельный диалог",
    "Conversation": "Диалог",
    "Conversations": "Диалоги",
    "Other Conversations": "Другие диалоги",
    "Conversation History": "История диалогов",
    "Open Conversation History": "Открыть историю диалогов",
    "Search Conversations": "Поиск диалогов",
    "Search conversations...": "Поиск диалогов...",
    "Search for conversations...": "Поиск диалогов...",
    "Search conversations (by name or Cascade ID)": "Поиск диалогов (по названию или Cascade ID)",
    "Search by name or Cascade ID...": "Поиск по названию или Cascade ID...",
    "Search conversations with": "Поиск диалогов с",
    "No conversations yet": "Диалогов пока нет",
    "No conversations found": "Диалоги не найдены",
    "No conversations available": "Нет доступных диалогов",
    "Pinned Conversations": "Закреплённые диалоги",
    "Pin": "Закрепить",
    "Unpin": "Открепить",
    "Pin conversation": "Закрепить диалог",
    "Unpin conversation": "Открепить диалог",
    "Pin tab": "Закрепить вкладку",
    "Unpin tab": "Открепить вкладку",
    "Pinned Actions": "Закреплённые действия",
    "Archive": "В архив",
    "Archived": "Архив",
    "Archived Only": "Только архивные",
    "Archive conversation": "Архивировать диалог",
    "Archive Conversation": "Архивировать диалог",
    "Conversation Archived": "Диалог архивирован",
    "This chat is archived.": "Этот чат в архиве.",
    "Restore": "Восстановить",
    "Restore Conversation": "Восстановить диалог",
    "Rename Conversation": "Переименовать диалог",
    "Edit Conversation Title": "Изменить название диалога",
    "Conversation Name": "Название диалога",
    "Conversation name": "Название диалога",
    "Conversation ID": "ID диалога",
    "Delete Conversation": "Удалить диалог",
    "Are you sure you want to delete this conversation? This action cannot be undone.": "Вы уверены, что хотите удалить этот диалог? Это действие необратимо.",
    "Are you sure you want to delete": "Вы уверены, что хотите удалить",
    "Are you sure you want to delete the": "Вы уверены, что хотите удалить",
    "Are you sure you want to delete the workspace": "Вы уверены, что хотите удалить рабочую область",
    "? This action cannot be undone.": "? Это действие нельзя отменить.",
    "This cannot be undone.": "Это действие нельзя отменить.",
    "This will permanently delete": "Это навсегда удалит",
    "Share Conversation (Preview)": "Поделиться диалогом (предпросмотр)",
    "Generate Share Link": "Создать ссылку для доступа",
    "Generating Link": "Создание ссылки",
    "Stop execution": "Остановить выполнение",
    "Stop Execution": "Остановить выполнение",
    "Mark Read": "Отметить прочитанным",
    "Mark Unread": "Отметить непрочитанным",
    "Mark All as Read": "Отметить все прочитанными",
    "Only Unread": "Только непрочитанные",
    "Fork": "Ответвить",
    "Fork Conversation": "Создать ответвление диалога",
    "Forked from": "Ответвление от",
    "Fork conversation in this folder": "Ответвить диалог в этой папке",
    "Keeps working in this folder. Nothing is copied.": "Продолжает работу в этой папке. Файлы не копируются.",
    "Create fork in shared workspace": "Ответвить в общей рабочей области",
    "Create fork in new workspace": "Ответвить в новой рабочей области",
    "Creating Fork...": "Создание ответвления...",
    "Fork warning": "Предупреждение об ответвлении",
    "Failed to fork conversation": "Не удалось создать ответвление",
    "Conversation unavailable": "Диалог недоступен",
    "The conversation could not be loaded because its data was not found.": "Не удалось загрузить диалог: данные не найдены.",
    "This conversation is not on disk. Delete it to remove it from your sidebar.": "Этот диалог отсутствует на диске. Удалите его, чтобы убрать из боковой панели.",
    "Failed to rename conversation": "Не удалось переименовать диалог",
    "Failed to delete conversation": "Не удалось удалить диалог",
    "Failed to stop conversation": "Не удалось остановить диалог",
    "Couldn't mark conversations as read": "Не удалось отметить диалоги прочитанными",
    "Conversation Log": "Журнал диалога",
    "New Group": "Новая группа",
    "Group name": "Название группы",
    "Rename Group": "Переименовать группу",
    "Move to Group": "Переместить в группу",
    "Remove from Group": "Убрать из группы",
    "Drop to add to group": "Перетащите для добавления в группу",
    "A group with this name already exists.": "Группа с таким именем уже существует.",
    "Display Options": "Настройки отображения",
    "Display": "Отображение",
    "Group By": "Группировка",
    "Group By Workspace": "По рабочим областям",
    "Group By Project": "По проектам",
    "Sidebar grouped by workspace": "Панель сгруппирована по рабочим областям",
    "Sidebar grouped by project": "Панель сгруппирована по проектам",
    "Updated sidebar grouping": "Группировка боковой панели обновлена",
    "Sort By": "Сортировка",
    "Last Updated": "По обновлению",
    "Last Prompt": "По последнему запросу",
    "Custom Order": "Свой порядок",
    "Subtitles": "Подзаголовки",
    "Decorations": "Оформление",
    "Last 7 days": "За последние 7 дней",
    "Workspace": "Рабочая область",
    "Workspaces": "Рабочие области",
    "All Workspaces": "Все рабочие области",
    "Current workspace": "Текущая рабочая область",
    "New Workspace": "Новая рабочая область",
    "Add Workspace": "Добавить рабочую область",
    "Open Workspace": "Открыть рабочую область",
    "Select Workspace": "Выбрать рабочую область",
    "Select workspace": "Выбрать рабочую область",
    "Archive Workspace": "Архивировать рабочую область",
    "Workspace Name": "Имя рабочей области",
    "Name workspace...": "Название рабочей области...",
    "Available workspaces": "Доступные рабочие области",
    "Search workspaces...": "Поиск рабочих областей...",
    "Search Recent Workspaces": "Поиск недавних рабочих областей",
    "Search past workspaces...": "Поиск прошлых рабочих областей...",
    "No workspaces found": "Рабочие области не найдены",
    "No workspaces open.": "Нет открытых рабочих областей.",
    "Delete workspace": "Удалить рабочую область",
    "Unmount workspace": "Отмонтировать рабочую область",
    "Remount workspace": "Перемонтировать рабочую область",
    "Switch IDE Workspace": "Переключить рабочую область IDE",
    "Show temporary and forked workspaces": "Показать временные и ответвлённые области",
    "This conversation is in a different workspace.": "Этот диалог относится к другой рабочей области.",
    "This project is associated with a different workspace.": "Этот проект связан с другой рабочей областью.",
    "Workspace mismatch actions": "Действия при несовпадении рабочей области",
    "Workspace setup warning": "Предупреждение настройки рабочей области",
    "Workspace Creation": "Создание рабочей области",
    "Failed to create workspace.": "Не удалось создать рабочую область.",
    "Connect to Remote Workspace": "Подключиться к удалённой области",
    "Recent Remote Workspaces": "Недавние удалённые области",
    "Add recent remote workspace": "Добавить недавнюю удалённую область",
    "Workspace + Worktree": "Рабочая область + Worktree",
    "Project + Worktree": "Проект + Worktree",
    "Project": "Проект",
    "Projects": "Проекты",
    "Other Projects": "Другие проекты",
    "New Project": "Новый проект",
    "Create Project": "Создать проект",
    "Create New Project": "Создать новый проект",
    "Create Cloud Project": "Создать облачный проект",
    "Select Project": "Выбрать проект",
    "No Project": "Без проекта",
    "No project selected": "Проект не выбран",
    "Not in Project": "Вне проекта",
    "No projects created": "Проекты не созданы",
    "You don't have any projects created. Please create a project first.": "У вас пока нет проектов. Сначала создайте проект.",
    "Project Name": "Название проекта",
    "Enter project name...": "Введите название проекта...",
    "Project Settings": "Настройки проекта",
    "Open project settings": "Открыть настройки проекта",
    "Project options": "Параметры проекта",
    "Archive project": "Архивировать проект",
    "Search Projects": "Поиск проектов",
    "Search projects...": "Поиск проектов...",
    "A project with this name already exists.": "Проект с таким именем уже существует.",
    "Could not create project": "Не удалось создать проект",
    "Failed to save project": "Не удалось сохранить проект",
    "in this project": "в этом проекте",
    "Folder": "Папка",
    "Folders": "Папки",
    "Open Folder": "Открыть папку",
    "Open folder": "Открыть папку",
    "Open Folder (Interactive)": "Открыть папку (интерактивно)",
    "Add Folder": "Добавить папку",
    "Add folder path": "Добавить путь к папке",
    "Select Folder(s)": "Выбрать папки",
    "Select a folder.": "Выберите папку.",
    "No folders added yet.": "Папки ещё не добавлены.",
    "Folder doesn't exist": "Папка не существует",
    "Missing Folder": "Отсутствующая папка",
    "Missing Folders": "Отсутствующие папки",
    "Directories": "Каталоги",
    "Empty directory": "Пустая папка",
    "Working directory:": "Рабочий каталог:",
    "Working Directory:": "Рабочий каталог:",
    "Worktree": "Worktree",
    "New Worktree": "Новый Worktree",
    "New worktree": "Новый Worktree",
    "Select Worktree": "Выбрать Worktree",
    "Previous Worktrees": "Предыдущие Worktree",
    "No previous worktrees": "Нет предыдущих Worktree",
    "Loading worktrees...": "Загрузка worktree...",
    "Search past worktrees...": "Поиск прошлых worktree...",
    "Configure Worktree Branches": "Настроить ветки Worktree",
    "Worktrees are a git feature. This folder is shared as is.": "Worktree — функция Git. Эта папка используется напрямую.",
    "Worktrees are available for Git repositories": "Worktree доступны для Git-репозиториев",
    "Worktrees are not available for this project": "Worktree недоступны для этого проекта",
    "Run in your current workspace": "Запустить в текущей рабочей области",
    "Run in a new worktree": "Запустить в новом worktree",
    "Run in a new git worktree": "Запустить в новом Git worktree",
    "Clone current workspace into a new independent workspace": "Клонировать текущую область в новую независимую",
    "Failed to create worktree": "Не удалось создать worktree",

    # === Composer, Input, Voice, Model Selector & Modes ===
    "Ask anything, @ to mention, / for actions": "Спросите что угодно, @ — контекст, / — действия",
    "Ask anything, @ to mention": "Спросите что угодно, @ — контекст",
    "Message subagent, @ to mention, / for actions": "Сообщение субагенту, @ — контекст, / — действия",
    "Message subagent, @ to mention": "Сообщение субагенту, @ — контекст",
    ", / for actions": ", / — действия",
    "Message input": "Поле ввода сообщения",
    "Send message": "Отправить сообщение",
    "Send Now": "Отправить сейчас",
    "Send immediately": "Отправить сразу",
    "Queue message": "В очередь",
    "Queued Messages": "Сообщения в очереди",
    "Queued messages": "Сообщения в очереди",
    "Collapse queued messages": "Свернуть очередь сообщений",
    "Expand queued messages": "Развернуть очередь сообщений",
    "Sends after agent finishes working": "Отправится после завершения работы агента",
    "Cancel Sending Message": "Отменить отправку сообщения",
    "Add a message...": "Добавить сообщение...",
    "Add an optional message, ⏎ to submit comments": "Добавьте сообщение (необязательно), ⏎ — отправить комментарии",
    "Add Context": "Добавить контекст",
    "Add context": "Добавить контекст",
    "Add to Chat": "Добавить в чат",
    "Add to Chat/Quote": "Добавить в чат / цитировать",
    "Quote": "Цитировать",
    "Quote Selection": "Цитировать выделенное",
    "Comment on Selection": "Комментировать выделенное",
    "Mention": "Упомянуть",
    "Mentions": "Упоминания",
    "Mention Page": "Упомянуть страницу",
    "At mention code block": "Упомянуть блок кода (@)",
    "At Mention Code Block": "Упомянуть блок кода (@)",
    "Media": "Медиа",
    "Invalid Media": "Некорректный медиафайл",
    "Loading media...": "Загрузка медиа...",
    "Media actions": "Действия с медиа",
    "Image": "Изображение",
    "Images": "Изображения",
    "Video": "Видео",
    "Screen Recording": "Запись экрана",
    "Text attachment": "Текстовое вложение",
    "Image attachment": "Изображение",
    "Video attachment": "Видео",
    "Record Audio": "Записать аудио",
    "Record voice memo": "Записать голосовое",
    "Recording": "Запись",
    "Stop Recording": "Остановить запись",
    "Stop recording": "Остановить запись",
    "Cancel recording": "Отменить запись",
    "Remove audio": "Удалить аудио",
    "Start Voice Recording": "Начать запись голоса",
    "Stop Voice Recording": "Остановить запись голоса",
    "Toggle Voice Recording": "Переключить запись голоса",
    "Finalizing transcription...": "Завершение распознавания речи...",
    "Sending transcribed message...": "Отправка распознанного сообщения...",
    "Model": "Модель",
    "Models": "Модели",
    "Select Model": "Выбрать модель",
    "No Model Selected": "Модель не выбрана",
    "No models available": "Нет доступных моделей",
    "No Models Available": "Нет доступных моделей",
    "Loading models...": "Загрузка моделей...",
    "Error Loading Models": "Ошибка загрузки моделей",
    "Select another model": "Выбрать другую модель",
    "Select Model to Send Message": "Выберите модель для отправки сообщения",
    "Select a model using the model selector in the input box": "Выберите модель в переключателе под полем ввода",
    "Model selector loading": "Загрузка списка моделей",
    "Toggle Model Selector": "Выбор модели",
    "Edit Model": "Изменить модель",
    "Add Model": "Добавить модель",
    "Add Custom Model": "Добавить свою модель",
    "Edit Custom Model": "Изменить свою модель",
    "Model Label": "Название модели",
    "Model URL": "URL модели",
    "Max Tokens Until Compaction": "Макс. токенов до сжатия",
    "Low": "Низкий",
    "Medium": "Средний",
    "High": "Высокий",
    "Extra": "Сверхвысокий",
    "Max": "Макс.",
    "Planning": "Планирование",
    "Fast": "Быстрый",
    "Slow": "Медленный",
    "Mode": "Режим",
    "Autonomous Mode": "Автономный режим",
    "Autonomous mode active: the agent works independently and does not ask questions or request new permissions.": "Автономный режим активен: агент работает самостоятельно, не задавая вопросов и не запрашивая разрешений.",
    "The agent works with autonomy-enhancing features and does not ask questions or request new permissions.": "Агент работает автономно и не задаёт вопросов и не запрашивает новые разрешения.",
    "Best of N": "Лучший из N",
    "Best of N Models": "Модели «Лучший из N»",
    "Trigger multiple response variants from the same prompt.": "Запустить несколько вариантов ответа на один запрос.",
    "Best-of-N Started": "Запущен режим «Лучший из N»",
    "Best-of-N Ended": "Режим «Лучший из N» завершён",
    "Best of N mode is not available": "Режим «Лучший из N» недоступен",
    "Failed to start Best of N mode": "Не удалось запустить режим «Лучший из N»",
    "Number of responses": "Количество ответов",
    "Enable Best-of-2": "Включить «Лучший из 2»",
    "Tip: Complex tasks get better results with multiple responses.": "Совет: для сложных задач лучше сравнивать несколько ответов.",
    "Start Best-of-": "Запустить Лучший из ",
    "Don't show this for 2 days": "Не показывать 2 дня",
    "Custom agents are not available in Best of N mode.": "Пользовательские агенты недоступны в режиме «Лучший из N».",
    "Cannot start best-of-N mode while the agent is running": "Нельзя запустить «Лучший из N», пока агент работает",
    "Cannot start best-of-N mode: some subagents are still running.": "Нельзя запустить «Лучший из N»: субагенты ещё работают.",
    "Cannot start best-of-N mode: background tasks are still running.": "Нельзя запустить «Лучший из N»: фоновые задачи ещё выполняются.",
    "Ask a quick question without interrupting the main conversation.": "Задайте быстрый вопрос, не прерывая основной диалог.",
    "Side Question:": "Побочный вопрос:",
    "Previous side question": "Предыдущий побочный вопрос",
    "Next side question": "Следующий побочный вопрос",
    "Delete side question": "Удалить побочный вопрос",
    "Minimize side question": "Свернуть побочный вопрос",
    "Resize side question panel": "Изменить размер панели вопроса",
    "Failed to start conversation": "Не удалось начать диалог",
    "Failed to proceed": "Не удалось продолжить",
    "Failed to continue": "Не удалось продолжить",
    "Failed to stop agent": "Не удалось остановить агента",

    # === Thinking, Tool Steps & Chat Stream ===
    "Thinking": "Думает",
    "Thinking...": "Думает...",
    "Thought Process": "Ход мыслей",
    "Compacting": "Сжатие контекста",
    "The conversation was compacted to fit within the context window.": "Диалог был сжат, чтобы уместиться в окно контекста.",
    "The conversation was compacted while generating this response.": "Во время генерации ответа диалог был сжат.",
    "This conversation grew too large, so the history before this point may be missing or incomplete.": "Диалог стал слишком большим — ранняя история может быть неполной.",
    "Analyzing": "Анализ",
    "Analyzed": "Проанализировано",
    "Analyzing content": "Анализ содержимого",
    "Analyzed content": "Содержимое проанализировано",
    "Analyzing Task Log": "Анализ журнала задачи",
    "Analyzed Task Log": "Журнал задачи проанализирован",
    "Executing": "Выполнение",
    "Executed": "Выполнено",
    "Reading": "Чтение",
    "Read": "Прочитано",
    "Ran": "Выполнено",
    "Running command": "Выполнение команды",
    "Ran command": "Выполнена команда",
    "This command ran in the sandbox.": "Эта команда выполнена в песочнице.",
    "Confirm the command is safe to run outside of the sandbox with full network and disk access.": "Убедитесь, что команду безопасно запускать вне песочницы (с полным доступом к сети и диску).",
    "Sources": "Источники",
    "Source": "Источник",
    "Click to learn more about sources": "Нажмите, чтобы узнать больше об источниках",
    "Page contents": "Содержимое страницы",
    "Page title:": "Заголовок страницы:",
    "Section header:": "Заголовок раздела:",
    "Read URL rejected": "Чтение URL отклонено",
    "Read resource:": "Чтение ресурса:",
    "List resources:": "Список ресурсов:",
    "No content available for this resource": "Нет содержимого для этого ресурса",
    "No resources available": "Нет доступных ресурсов",
    "Show fewer resources": "Показать меньше ресурсов",
    "Show all resources": "Показать все ресурсы",
    "Found references to": "Найдены ссылки на",
    "Semantic searching": "Семантический поиск",
    "Semantic searched": "Семантический поиск выполнен",
    "Inspected commit": "Проверен коммит",
    "Files to edit:": "Файлы для изменения:",
    "Modified files:": "Изменённые файлы:",
    "Web search prioritized results from": "Поиск в сети с приоритетом:",
    "Tool arguments": "Аргументы инструмента",
    "Tool Output": "Вывод инструмента",
    "Full output written to": "Полный вывод записан в",
    "Output": "Вывод",
    "Cancel step": "Отменить шаг",
    "Cancel Step": "Отменить шаг",
    "Cancel Task": "Отменить задачу",
    "Cancel task": "Отменить задачу",
    "Cancel All Tasks": "Отменить все задачи",
    "Stop Task": "Остановить задачу",
    "User cancelled agent execution.": "Пользователь отменил выполнение агента.",
    "Agent terminated due to error": "Агент завершил работу из-за ошибки",
    "Error while editing": "Ошибка при редактировании",
    "Error while viewing": "Ошибка при просмотре",
    "Error while editing notebook": "Ошибка при редактировании ноутбука",
    "Error while reading notebook": "Ошибка при чтении ноутбука",
    "Error while searching": "Ошибка при поиске",
    "Error while searching filesystem": "Ошибка поиска по файлам",
    "Error while running command": "Ошибка выполнения команды",
    "Error while semantic searching": "Ошибка семантического поиска",
    "Error while analyzing directory": "Ошибка анализа каталога",
    "Error while searching the web": "Ошибка поиска в сети",
    "Error while running MCP tool": "Ошибка выполнения MCP-инструмента",
    "Canceled edit to": "Отменено изменение",
    "Canceled creation of": "Отменено создание",
    "Canceled deletion of": "Отменено удаление",
    "Canceled bookmark of": "Отменена закладка",
    "Canceled removal of bookmark": "Отменено удаление закладки",
    "Bookmarked": "Добавлено в закладки",
    "Removed bookmark": "Закладка удалена",
    "Failed to edit": "Не удалось изменить",
    "Failed to build": "Ошибка сборки",
    "Built": "Собрано",
    "Test failed": "Тест не пройден",
    "Tested": "Протестировано",
    "Unknown edit": "Неизвестное изменение",
    "Unknown file edit": "Неизвестное изменение файла",
    "Load older messages": "Загрузить старые сообщения",
    "No more older messages": "Больше нет старых сообщений",
    "The agent has questions for you:": "У агента есть вопросы к вам:",
    "The agent has a question for you:": "У агента есть вопрос к вам:",
    "Click to respond to the questions.": "Нажмите, чтобы ответить на вопросы.",
    "Click to respond to the question.": "Нажмите, чтобы ответить на вопрос.",
    "Previous question": "Предыдущий вопрос",
    "Next question": "Следующий вопрос",
    "Cancel questionnaire": "Отменить опрос",
    "Good response": "Хороший ответ",
    "Bad response": "Плохой ответ",
    "Good Response": "Хороший ответ",
    "Bad Response": "Плохой ответ",
    "Thank you! ❤️": "Спасибо! ❤️",
    "Thanks for your feedback!": "Спасибо за отзыв!",
    "What did you like? Select any that apply (optional).": "Что вам понравилось? Выберите подходящее (необязательно).",
    "What was off? Select any that apply (optional).": "Что пошло не так? Выберите подходящее (необязательно).",
    "What did you like about this response?": "Что вам понравилось в этом ответе?",
    "Tell us anything else here (optional)": "Расскажите подробнее (необязательно)",
    "Submit & Reroll": "Отправить и перегенерировать",
    "User message": "Сообщение пользователя",
    "Agent response": "Ответ агента",
    "Artifact updated by agent": "Артефакт обновлён агентом",
    "Dismiss artifact update notice": "Скрыть уведомление об обновлении артефакта",
    "Goal Verification": "Проверка цели",
    "Goal": "Цель",
    "Goals": "Цели",
    "User Intent": "Намерение пользователя",
    "Session Summary": "Итоги сессии",
    "Code Change Summary": "Сводка изменений кода",
    "Knowledge Generation": "Генерация знаний",
    "Wait for": "Ожидание",
    "You can prompt the model to try again or start a new conversation if the error persists.": "Попробуйте повторить запрос или начните новый диалог, если ошибка сохраняется.",
    "Too many requests, please try again in a bit!": "Слишком много запросов — попробуйте чуть позже!",
    "No internet. Agent features may not work.": "Нет интернета. Функции агента могут не работать.",
    "Lost connection to the language server. Agent features may not work.": "Потеряно соединение с сервером. Функции агента могут не работать.",
    "Lost connection to the remote instance. Please wait a minute or refresh the page.": "Потеряно соединение с удалённым сервером. Подождите минуту или обновите страницу.",
    "Connecting to language server...": "Подключение к серверу...",
    "This conversation is also open in another app. Sending messages from both may cause conflicts.": "Этот диалог открыт в другом приложении. Одновременная отправка может вызвать конфликт.",

    # === Browser Subagent & Preview ===
    "Browser": "Браузер",
    "Launching the browser...": "Запуск браузера...",
    "Antigravity would like to use the browser.": "Antigravity запрашивает доступ к браузеру.",
    "Confirm Browser Interaction": "Подтвердить действие в браузере",
    "Open Browser Setup": "Открыть настройку браузера",
    "Deny setting up browser": "Отказаться от настройки браузера",
    "No browser pages open": "Нет открытых страниц браузера",
    "Active Browser page": "Активная страница браузера",
    "Pages currently open in Antigravity's Browser instance are shown below.": "Ниже показаны страницы, открытые в браузере Antigravity.",
    "Open in Browser": "Открыть в браузере",
    "Open System Browser": "Открыть в системном браузере",
    "Open in external browser": "Открыть во внешнем браузере",
    "Open with External Browser": "Открыть во внешнем браузере",
    "Open in Built-in Browser": "Открыть во встроенном браузере",
    "Open in Preview Tab": "Открыть во вкладке предпросмотра",
    "Open in Preview Pane": "Открыть на панели предпросмотра",
    "Open Preview": "Открыть предпросмотр",
    "Open in preview": "Открыть в предпросмотре",
    "Open in new tab": "Открыть в новой вкладке",
    "Open in New Tab": "Открыть в новой вкладке",
    "Open in Tab": "Открыть во вкладке",
    "Open in new window": "Открыть в новом окне",
    "Open URL": "Открыть URL",
    "View Page": "Просмотр страницы",
    "Clicking": "Нажатие",
    "Clicked": "Нажато",
    "Pressing": "Нажатие клавиши",
    "Pressed": "Клавиша нажата",
    "Clicking in Browser": "Клик в браузере",
    "Clicked in Browser": "Клик в браузере выполнен",
    "Dragging in Browser": "Перетаскивание в браузере",
    "Dragged in Browser": "Перетаскивание выполнено",
    "Moving Mouse in Browser": "Перемещение курсора в браузере",
    "Moved Mouse in Browser": "Курсор перемещён в браузере",
    "Typing into Browser": "Ввод текста в браузере",
    "Typed into Browser": "Текст введён в браузере",
    "Simulating Key Press in Browser": "Нажатие клавиши в браузере",
    "Simulated Key Press in Browser": "Клавиша нажата в браузере",
    "Selecting Option in Browser": "Выбор пункта в браузере",
    "Selected Option in Browser": "Пункт выбран в браузере",
    "Scrolling in Browser": "Прокрутка в браузере",
    "Scrolled in Browser": "Прокрутка выполнена",
    "Scrolling up in Browser": "Прокрутка вверх в браузере",
    "Scrolled up in Browser": "Прокручено вверх в браузере",
    "Scrolling down in Browser": "Прокрутка вниз в браузере",
    "Scrolled down in Browser": "Прокручено вниз в браузере",
    "Resizing Browser window": "Изменение размера окна браузера",
    "Resized Browser window": "Размер окна браузера изменён",
    "Taking Screenshot": "Создание скриншота",
    "Took Screenshot": "Скриншот сделан",
    "Opening URL in Browser": "Открытие URL в браузере",
    "Opened URL in Browser": "URL открыт в браузере",
    "Reading Browser Page in Browser": "Чтение страницы браузера",
    "Read Browser Page in Browser": "Страница браузера прочитана",
    "Refreshing Browser page": "Обновление страницы браузера",
    "Refreshed Browser page": "Страница браузера обновлена",
    "Retrieving Browser Pages": "Получение списка страниц браузера",
    "Retrieved Browser Pages": "Список страниц браузера получен",
    "Retrieving Console Logs from Browser": "Чтение логов консоли браузера",
    "Retrieved Console Logs from Browser": "Логи консоли браузера получены",
    "Extracting DOM elements": "Извлечение DOM-элементов",
    "Extracted DOM elements": "DOM-элементы извлечены",
    "Captured DOM tree for": "Получено DOM-дерево для",
    "Fetching network requests": "Получение сетевых запросов",
    "Fetched network requests": "Сетевые запросы получены",
    "Fetching network request": "Получение сетевого запроса",
    "Fetched network request": "Сетевой запрос получен",
    "Fetched network request for page.": "Получен сетевой запрос страницы.",
    "Fetched network requests for page.": "Получены сетевые запросы страницы.",
    "View network requests": "Посмотреть сетевые запросы",
    "View network request": "Посмотреть сетевой запрос",
    "Capture screenshot": "Сделать скриншот",
    "Capture console logs": "Снять логи консоли",
    "Screenshot": "Скриншот",
    "Console logs": "Логи консоли",
    "Capturing": "Захват",
    "Asking": "Запрос",
    "Asked": "Запрошено",
    "Web Preview": "Веб-предпросмотр",
    "Preview": "Предпросмотр",
    "Preview unavailable": "Предпросмотр недоступен",
    "Preview is not available for this file type.": "Предпросмотр недоступен для этого типа файла.",
    "Embedded web preview": "Встроенный веб-предпросмотр",
    "Address bar": "Адресная строка",
    "Enter a URL (e.g. http://localhost:8080)": "Введите URL (например, http://localhost:8080)",
    "Taking longer than usual to load": "Загрузка занимает больше времени, чем обычно",
    "Denied Sites": "Запрещённые сайты",
    "Site Allowlist": "Белый список сайтов",
    "The agent was prevented from accessing some sites": "Агенту был запрещён доступ к некоторым сайтам",
    "The Agent attempted to interact with some sites that are not allowlisted": "Агент попытался открыть сайты не из белого списка",
    "Add them to allow future interactions": "Добавьте их для разрешения в будущем",
    "Show JavaScript Result": "Показать результат JavaScript",
    "JavaScript Result": "Результат JavaScript",
    "No Javascript Result Output": "Нет вывода JavaScript",
    "Rendering playback": "Подготовка записи...",
    "Error rendering playback": "Ошибка рендеринга записи",
    "Playback available": "Запись доступна",
    "Loading Browser recording...": "Загрузка записи браузера...",
    "Error loading Browser recording": "Ошибка загрузки записи браузера",
    "Agent can scroll on browser pages to access more content.": "Агент может прокручивать страницы браузера.",

    # === Files, Diffs, Git, Artifacts, Terminal, Tabs ===
    "File": "Файл",
    "Files": "Файлы",
    "Open File": "Открыть файл",
    "View File": "Просмотр файла",
    "File Viewer": "Просмотр файла",
    "Virtual File Viewer": "Виртуальный просмотр файла",
    "File Explorer": "Проводник",
    "File explorer": "Проводник",
    "Recent Files": "Недавние файлы",
    "Recent files": "Недавние файлы",
    "Modified Files": "Изменённые файлы",
    "Files Changed": "Изменено файлов",
    "No file changes": "Нет изменений в файлах",
    "No changes to review": "Нет изменений для проверки",
    "No files or folders found": "Файлы и папки не найдены",
    "File not found": "Файл не найден",
    "Failed to read file content": "Не удалось прочитать файл",
    "Binary file": "Бинарный файл",
    "Binary file not shown": "Бинарный файл не отображается",
    "Search files...": "Поиск файлов...",
    "Search for files in the project...": "Поиск файлов в проекте...",
    "Search across files...": "Поиск по файлам...",
    "Search file contents...": "Поиск по содержимому файлов...",
    "Open File Search": "Поиск файлов",
    "File Picker": "Выбор файла",
    "File path breadcrumbs": "Путь к файлу",
    "Code Search": "Поиск по коду",
    "Open in Code Search": "Открыть в поиске по коду",
    "Type to search for code across your workspace.": "Введите текст для поиска по коду в рабочей области.",
    "Code search is not available.": "Поиск по коду недоступен.",
    "Changes": "Изменения",
    "Agent Edits": "Правки агента",
    "Files modified by the agent in this conversation": "Файлы, изменённые агентом в этом диалоге",
    "View Diff": "Показать отличия",
    "Open Diff": "Открыть отличия",
    "Viewing Diff": "Просмотр отличий",
    "Toggle file diff": "Переключить отличия файла",
    "View Stacked Diff": "Единый вид (Stacked)",
    "View Split Diff": "Раздельный вид (Split)",
    "Show Whitespace Changes": "Показать пробельные изменения",
    "Hide Whitespace Changes": "Скрыть пробельные изменения",
    "Failed to fetch diffs": "Не удалось загрузить отличия",
    "Failed to load some diffs": "Не удалось загрузить часть отличий",
    "Staged Changes": "Индексированные изменения",
    "Branch Changes": "Изменения ветки",
    "Manifest Changes": "Изменения манифеста",
    "Uncommitted": "Незафиксированные",
    "Include unstaged changes": "Включить неиндексированные изменения",
    "Stage change": "Индексировать изменение",
    "Unstage change": "Снять с индекса",
    "Discard": "Отменить изменения",
    "Discard unstaged changes": "Отменить неиндексированные изменения",
    "Added (Staged)": "Добавлено (в индексе)",
    "Untracked (Unstaged)": "Неотслеживаемый",
    "Commit": "Коммит",
    "Commit succeeded": "Коммит выполнен",
    "Failed to Commit": "Ошибка коммита",
    "Failed to Generate Commit Message": "Не удалось сгенерировать сообщение коммита",
    "Amend": "Дополнить коммит (Amend)",
    "Amend succeeded": "Коммит дополнен",
    "Failed to Amend": "Ошибка дополнения коммита",
    "Push": "Отправить (Push)",
    "Push succeeded": "Отправка (Push) выполнена",
    "Failed to Push": "Ошибка отправки (Push)",
    "Commit staged changes": "Зафиксировать индексированные изменения",
    "Stage and commit all changes": "Индексировать и зафиксировать все изменения",
    "Amend staged changes into the current commit": "Дополнить текущий коммит индексированными изменениями",
    "Stage and amend all changes into the current commit": "Индексировать и дополнить текущий коммит всеми изменениями",
    "Both staged and unstaged changes are being committed.": "Фиксируются и индексированные, и неиндексированные изменения.",
    "Only staged changes are being committed.": "Фиксируются только индексированные изменения.",
    "Branch": "Ветка",
    "Select branch": "Выбрать ветку",
    "Select Default Branch": "Выбрать ветку по умолчанию",
    "Configure Branches": "Настроить ветки",
    "No branches": "Нет веток",
    "Revert file changes": "Откатить изменения файлов",
    "Artifact": "Артефакт",
    "Artifacts": "Артефакты",
    "Artifact Viewer": "Просмотр артефакта",
    "Artifact Name": "Имя артефакта",
    "Export artifact": "Экспорт артефакта",
    "Export Artifact": "Экспорт артефакта",
    "Export as PDF": "Экспорт в PDF",
    "Documents": "Документы",
    "No documents": "Нет документов",
    "Links": "Ссылки",
    "No links": "Нет ссылок",
    "Comments": "Комментарии",
    "Comment": "Комментарий",
    "Leave a comment": "Оставить комментарий",
    "Write a comment...": "Написать комментарий...",
    "Submit comment": "Отправить комментарий",
    "Edit comment": "Изменить комментарий",
    "Delete comment": "Удалить комментарий",
    "View comments": "Посмотреть комментарии",
    "View or edit comment": "Просмотр или редактирование комментария",
    "Click to view or edit comment": "Нажмите для просмотра или правки комментария",
    "Add inline comment": "Добавить комментарий к строке",
    "Artifact Comments": "Комментарии к артефакту",
    "File Diff Comments": "Комментарии к отличиям",
    "File Comments": "Комментарии к файлу",
    "Select text in the artifact to add a comment": "Выделите текст в артефакте, чтобы добавить комментарий",
    "Drag to select a region to comment": "Выделите область для комментария",
    "Comments unavailable at this screen size": "Комментарии недоступны при таком размере экрана",
    "Terminal": "Терминал",
    "Terminals": "Терминалы",
    "Standalone Terminals": "Отдельные терминалы",
    "Open Terminal": "Открыть терминал",
    "New Terminal": "Новый терминал",
    "Add Terminal": "Добавить терминал",
    "Delete Terminal": "Удалить терминал",
    "Split Terminal": "Разделить терминал",
    "Toggle Terminal": "Переключить терминал",
    "New Terminal Tab": "Новая вкладка терминала",
    "Insert in terminal": "Вставить в терминал",
    "Insert in Terminal": "Вставить в терминал",
    "Terminal: Add to Chat": "Терминал: добавить в чат",
    "No active terminals": "Нет активных терминалов",
    "No active terminals. Click + to create one.": "Нет активных терминалов. Нажмите +, чтобы создать.",
    "Creating terminal...": "Создание терминала...",
    "Connecting to terminal...": "Подключение к терминалу...",
    "Failed to create terminal": "Не удалось создать терминал",
    "Resize terminal panes": "Изменить размер панелей терминала",
    "New Tab": "Новая вкладка",
    "New tab": "Новая вкладка",
    "Close Tab": "Закрыть вкладку",
    "Close tab": "Закрыть вкладку",
    "Close other tabs": "Закрыть другие вкладки",
    "Close tabs to the right": "Закрыть вкладки справа",
    "Split": "Разделить",
    "Split Right": "Разделить вправо",
    "Split Down": "Разделить вниз",
    "Remove From Split": "Убрать из разделения",
    "Remove from Split": "Убрать из разделения",
    "Split Conversation Vertically": "Разделить диалог вертикально",
    "Split Conversation Horizontally": "Разделить диалог горизонтально",
    "Equalize Split Panes": "Выровнять разделённые панели",
    "Maximize": "Развернуть",
    "Minimize": "Свернуть",
    "Maximize Pane": "Развернуть панель",
    "Restore Pane": "Восстановить панель",
    "Maximize Width": "Максимальная ширина",
    "Minimize Width": "Обычная ширина",
    "Enter Fullscreen": "На весь экран",
    "Exit Fullscreen": "Выйти из полноэкранного режима",
    "Fullscreen (f)": "На весь экран (f)",
    "Exit fullscreen (f)": "Выйти из полного экрана (f)",
    "Toggle Fullscreen": "Полноэкранный режим",
    "Full View": "Полный вид",
    "Custom View": "Пользовательский вид",
    "View": "Вид",
    "Window": "Окно",
    "New Window": "Новое окно",
    "New Editor Window": "Новое окно редактора",
    "Open side-by-side view": "Открыть рядом",
    "Close panel": "Закрыть панель",
    "Search tabs, files, plugins, subagents, artifacts, tasks...": "Поиск вкладок, файлов, плагинов, субагентов, артефактов, задач...",
    "Search for content to open": "Поиск содержимого для открытия",
    "Search results": "Результаты поиска",

    # === Subagents, Background Tasks & Automations ===
    "Agent": "Агент",
    "Agents": "Агенты",
    "Select Agent": "Выбрать агента",
    "Agent options": "Параметры агента",
    "Custom Agents": "Пользовательские агенты",
    "Loading custom agents...": "Загрузка пользовательских агентов...",
    "Refresh custom agents": "Обновить пользовательских агентов",
    "No Custom Agents or Plugins": "Нет пользовательских агентов или плагинов",
    "Agent Script": "Скрипт агента",
    "New Agent Script": "Новый скрипт агента",
    "Subagent": "Субагент",
    "Subagents": "Субагенты",
    "No subagents": "Нет субагентов",
    "Stop Subagent": "Остановить субагент",
    "Stop subagent": "Остановить субагент",
    "Stop All Subagents": "Остановить всех субагентов",
    "Subagent ended": "Субагент завершил работу",
    "Loading subagent...": "Загрузка субагента...",
    "Collapse subagents": "Свернуть субагентов",
    "Expand subagents": "Развернуть субагентов",
    "This subagent was killed and can no longer be messaged.": "Этот субагент остановлен, отправка сообщений невозможна.",
    "View child subagents": "Показать дочерних субагентов",
    "Child Subagent": "Дочерний субагент",
    "Child Subagents (": "Дочерние субагенты (",
    "Background Tasks": "Фоновые задачи",
    "No background tasks": "Нет фоновых задач",
    "Background Task Output": "Вывод фоновой задачи",
    "Task Logs": "Логи задачи",
    "Task not found": "Задача не найдена",
    "Active Tasks & Conversations:": "Активные задачи и диалоги:",
    "Automations": "Автоматизации",
    "Automation": "Автоматизация",
    "New Automation": "Новая автоматизация",
    "Add Automation": "Добавить автоматизацию",
    "Add automation": "Добавить автоматизацию",
    "Start Automation": "Запустить автоматизацию",
    "No automations configured.": "Автоматизации не настроены.",
    "Failed to create automation.": "Не удалось создать автоматизацию.",
    "Edit automation title": "Изменить название автоматизации",
    "Automation credentials expired": "Срок действия учётных данных автоматизации истёк",
    "Automation credentials expiring soon": "Срок действия учётных данных скоро истечёт",
    "Scheduled": "По расписанию",
    "Scheduled Task": "Запланированная задача",
    "Scheduled Tasks": "Запланированные задачи",
    "Not scheduled": "Не запланировано",
    "Schedule": "Расписание",
    "Trigger": "Триггер",
    "Triggered": "Сработало",
    "Trigger Type": "Тип триггера",
    "Time Trigger": "По времени",
    "Event Trigger": "По событию",
    "Hourly": "Каждый час",
    "Daily": "Ежедневно",
    "Weekly": "Еженедельно",
    "Run Now": "Запустить сейчас",
    "Delete Task": "Удалить задачу",
    "Edit task title": "Изменить название задачи",
    "Cron expression e.g. 0 */6 * * *": "Cron-выражение, напр. 0 */6 * * *",
    "Prompt": "Промпт",
    "Prompt to run when triggered...": "Промпт при срабатывании...",
    "Prompt to execute on schedule...": "Промпт для запуска по расписанию...",
    "Enter a prompt for the agent to run...": "Введите промпт для агента...",
    "Events": "События",
    "Recent Events": "Недавние события",
    "Loading events...": "Загрузка событий...",
    "No events recorded": "Событий нет",
    "No events recorded.": "Событий пока нет.",
    "Logs": "Логи",
    "Full Logs": "Полные логи",
    "View Logs": "Посмотреть логи",
    "Loading logs...": "Загрузка логов...",
    "Empty log": "Журнал пуст",
    "Close Logs Modal": "Закрыть окно логов",
    "Chief of Staff": "Руководитель агентов",
    "Chief of Staff Dashboard": "Панель руководителя",
    "Welcome to your Chief of Staff": "Добро пожаловать в панель руководителя",
    "Pick a suggestion below to get started, or ask me anything.": "Выберите подсказку ниже или задайте любой вопрос.",
    "Sent to Chief of Staff": "Отправлено руководителю",
    "Review pending conversations": "Проверить ожидающие диалоги",
    "Generate personalized rules": "Создать персональные правила",
    "Discover helpful skills & plugins": "Найти полезные навыки и плагины",

    # === Settings Tabs & Sections ===
    "Settings": "Настройки",
    "Settings -": "Настройки —",
    "Open Settings": "Открыть настройки",
    "Close Settings": "Закрыть настройки",
    "Open settings menu": "Открыть меню настроек",
    "Settings Unavailable": "Настройки недоступны",
    "Go to global settings": "Перейти к глобальным настройкам",
    "Use Global Settings": "Использовать глобальные настройки",
    "Show settings anyway": "Всё равно показать настройки",
    "General": "Основные",
    "Account": "Аккаунт",
    "Accounts": "Аккаунты",
    "Appearance": "Внешний вид",
    "Editor": "Редактор",
    "Editor Settings": "Настройки редактора",
    "Open Editor Settings": "Открыть настройки редактора",
    "Tab": "Автодополнение (Tab)",
    "Notifications": "Уведомления",
    "Notification Settings": "Настройки уведомлений",
    "Notification Preferences": "Параметры уведомлений",
    "Enable Notifications": "Включить уведомления",
    "Open Preferences": "Открыть параметры",
    "Open System Preferences": "Открыть системные настройки",
    "Customizations": "Кастомизация",
    "Customizations & Skills": "Кастомизация и навыки",
    "Customizations views": "Разделы кастомизации",
    "Default Customizations": "Стандартная кастомизация",
    "Other Customizations": "Другая кастомизация",
    "Loading customizations...": "Загрузка кастомизации...",
    "Loading workspace customizations...": "Загрузка кастомизации рабочей области...",
    "Refresh customizations": "Обновить кастомизацию",
    "Search customizations...": "Поиск кастомизации...",
    "No customizations match your search.": "Ничего не найдено по запросу.",
    "No matching customizations found.": "Подходящие элементы не найдены.",
    "There are no customizations enabled.": "Кастомизация не включена.",
    "App": "Приложение",
    "Application": "Приложение",
    "Shortcuts": "Горячие клавиши",
    "Keyboard shortcuts": "Горячие клавиши",
    "Open Keyboard Shortcuts": "Открыть горячие клавиши",
    "Keyboard shortcuts for quick navigation and control.": "Сочетания клавиш для быстрой навигации и управления.",
    "Models & Usage": "Модели и квоты",
    "Manage your model quota and credits.": "Управление квотами моделей и кредитами.",
    "Model Quota": "Квота моделей",
    "Quota": "Квота",
    "No quota information available.": "Нет данных о квоте.",
    "Refresh quota and credits data": "Обновить данные о квоте и кредитах",
    "Plan": "Тариф",
    "Your Plan:": "Ваш тариф:",
    "Upgrade": "Улучшить тариф",
    "See Plans": "Смотреть тарифы",
    "View plans": "Смотреть тарифы",
    "View Usage": "Использование",
    "Usage": "Использование",
    "Model Credits": "Кредиты моделей",
    "Enable AI Credit Overages": "Разрешить перерасход AI-кредитов",
    "Enable Overages": "Включить перерасход",
    "Get More AI Credits": "Получить больше AI-кредитов",
    "Purchase Credits": "Купить кредиты",
    "Insufficient AI Credits": "Недостаточно AI-кредитов",
    "Model quota reached": "Квота модели исчерпана",
    "Baseline model quota reached": "Базовая квота модели исчерпана",
    "AI Credits Used to Generate Response": "AI-кредиты, потраченные на ответ",
    "See Activity": "Смотреть активность",
    "Token Usage": "Расход токенов",
    "Tokens": "Токены",
    "Loading token usage...": "Загрузка расхода токенов...",
    "No token data available.": "Нет данных по токенам.",
    "Context usage": "Использование контекста",
    "Context Window": "Окно контекста",
    "Developer": "Разработчик",
    "Advanced": "Расширенные",
    "Advanced Settings": "Расширенные настройки",
    "Labs": "Эксперименты (Labs)",
    "Try out early-stage features before they ship. These may be changed or removed at any time. These features are experimental, and we make no guarantees about performance or functionality.": "Опробуйте ранние экспериментальные функции. Они могут быть изменены или удалены в любой момент без гарантий стабильности.",
    "About": "О приложении",
    "Version": "Версия",
    "App version": "Версия приложения",
    "Version Info": "О версии",
    "Remote Control": "Удалённое управление",
    "Enable Remote Control": "Включить удалённое управление",
    "Open in Remote Control": "Открыть в удалённом управлении",
    "Work with local agents from another device.": "Работайте с локальными агентами с другого устройства.",
    "Device Name": "Имя устройства",
    "Enter device name...": "Введите имя устройства...",
    "Show Remote Control QR code": "Показать QR-код удалённого управления",
    "Remote Control link": "Ссылка удалённого управления",
    "Continue your work from another device with Remote Control. Scan the QR code or open the link below.": "Продолжите работу с другого устройства. Отсканируйте QR-код или откройте ссылку ниже.",
    "Nickname": "Псевдоним",

    # === Appearance & Theme ===
    "Theme": "Тема",
    "Light": "Светлая",
    "Dark": "Тёмная",
    "System": "Системная",
    "Default Light": "Светлая (по умолчанию)",
    "Default Dark": "Тёмная (по умолчанию)",
    "Light Theme": "Светлая тема",
    "Dark Theme": "Тёмная тема",
    "Light Mode": "Светлый режим",
    "Dark Mode": "Тёмный режим",
    "Switch to Light Mode": "Переключить на светлую тему",
    "Switch to Dark Mode": "Переключить на тёмную тему",
    "Toggle Between Light/Dark Themes": "Переключить светлую/тёмную тему",
    "Inherit Editor": "Как в редакторе",
    "Desktop Mode": "Режим рабочего стола",
    "Use desktop viewport and user agent for the workspace": "Использовать десктопный масштаб и User-Agent",
    "Contrast": "Контрастность",
    "Preset": "Пресет",
    "Reset to preset": "Сбросить пресет",
    "Background": "Фон",
    "Foreground": "Текст",
    "Accent": "Акцент",
    "Configure the agent's visual theme and display preferences.": "Настройка темы оформления и параметров отображения.",
    "Conversation Width": "Ширина диалога",
    "Configure the maximum width of the conversation panel.": "Максимальная ширина панели диалога.",
    "Markdown Artifact Width": "Ширина Markdown-артефактов",
    "Configure the default width of markdown artifacts.": "Стандартная ширина Markdown-артефактов.",
    "Narrow": "Узкая",
    "Wide": "Широкая",
    "Fill": "На всю ширину",

    # === Agent Settings, Permissions & Security ===
    "Agent Settings": "Настройки агента",
    "Agent Behavior": "Поведение агента",
    "Execution": "Выполнение",
    "Permissions": "Разрешения",
    "Permission Settings": "Настройки разрешений",
    "Global Permissions": "Глобальные разрешения",
    "Local Permissions": "Локальные разрешения",
    "Permission Details": "Подробности разрешений",
    "Permission Preset": "Профиль разрешений",
    "Security Preset": "Профиль безопасности",
    "Agent security mode": "Режим безопасности агента",
    "Manage Permissions": "Управление разрешениями",
    "Configure global allowed and denied resource permissions.": "Настройка глобальных разрешений и запретов для ресурсов.",
    "Configure agent execution, queued message delivery, and permissions.": "Настройка выполнения агента, очереди сообщений и разрешений.",
    "Configure workspace-specific permissions, resources, and customizations.": "Настройка разрешений, ресурсов и кастомизации этой рабочей области.",
    "Controls the actions the agent can take.": "Определяет, какие действия может выполнять агент.",
    "Full access": "Полный доступ",
    "Full machine": "Вся система",
    "Agents have full access to your machine and external resources.": "Агенты имеют полный доступ к устройству и внешним ресурсам.",
    "Sandboxed": "В песочнице",
    "Agents run in a secure sandbox that restricts access to external resources outside of your trusted folders.": "Агенты работают в изолированной песочнице с доступом только к доверенным папкам.",
    "Strict": "Строгий",
    "Strict Mode": "Строгий режим",
    "Terminal commands always require review and the agent cannot access files outside of its given workspaces.": "Команды терминала всегда требуют подтверждения, а доступ к файлам ограничен рабочей областью.",
    "Agent will always ask to review in strict mode.": "В строгом режиме агент всегда запрашивает подтверждение.",
    "Agent cannot modify files outside of the workspace in strict mode.": "В строгом режиме агент не может менять файлы вне рабочей области.",
    "Enable Sandbox Mode (Preview)": "Включить режим песочницы (Preview)",
    "Restricts agent tools to a secure, isolated local sandbox.": "Ограничивает инструменты агента изолированной локальной песочницей.",
    "Enable Terminal Sandbox": "Песочница для терминала",
    "Run terminal commands with sandbox restrictions.": "Запускать команды терминала с ограничениями песочницы.",
    "Sandbox Allow Network": "Сеть в песочнице",
    "Allow sandboxed commands to make network requests.": "Разрешить сетевые запросы командам в песочнице.",
    "When enabled, sandboxed commands are allowed to make network requests.": "Если включено, команды в песочнице могут обращаться к сети.",
    "Terminal Commands": "Команды терминала",
    "Commands Outside Sandbox": "Команды вне песочницы",
    "Terminal Command Auto Execution": "Автозапуск команд терминала",
    "Controls whether terminal commands require your approval before running.": "Определяет, требуется ли подтверждение перед запуском команд терминала.",
    "Every command requires approval.": "Каждая команда требует подтверждения.",
    "Ask before sensitive operations.": "Спрашивать перед опасными операциями.",
    "Vetted (Preview)": "С проверкой (Preview)",
    "Security agent decides if commands run.": "Агент безопасности решает, запускать ли команду.",
    "Auto (Preview)": "Авто (Preview)",
    "Automatically decide if commands run.": "Автоматическое решение о запуске команд.",
    "Turbo": "Турбо",
    "Turbo mode": "Турбо-режим",
    "Run all commands without restrictions.": "Выполнять все команды без ограничений.",
    "Allow List Terminal Commands": "Разрешённые команды терминала",
    "The agent auto-executes commands matched by an allow list entry.": "Агент автоматически выполняет команды из белого списка.",
    "Deny List Terminal Commands": "Запрещённые команды терминала",
    "The agent asks for permission before executing commands matched by a deny list entry.": "Агент запрашивает подтверждение для команд из чёрного списка.",
    "Agent Non-Workspace File Access": "Доступ к файлам вне области",
    "Allows the agent to access files outside of your current workspace.": "Разрешает агенту доступ к файлам за пределами текущей рабочей области.",
    "Outside of folders file access policy": "Политика доступа к файлам вне папок",
    "Configures how the agent tries to access files outside of its working folders.": "Настраивает доступ агента к файлам вне рабочих папок.",
    "File Access": "Доступ к файлам",
    "File Permissions": "Разрешения на файлы",
    "File Access Rules": "Правила доступа к файлам",
    "File Reads": "Чтение файлов",
    "File Writes": "Запись файлов",
    "Read Files": "Чтение файлов",
    "Write Files": "Запись файлов",
    "Paths the agent can read.": "Пути, доступные агенту для чтения.",
    "Paths the agent can modify.": "Пути, доступные агенту для изменения.",
    "Paths the agent can read inside this workspace.": "Пути для чтения в этой рабочей области.",
    "Paths the agent can modify inside this workspace.": "Пути для изменения в этой рабочей области.",
    "Workspace File Access": "Доступ к файлам области",
    "Workspace Command Access": "Доступ к командам области",
    "Workspace Web Access": "Веб-доступ области",
    "Advanced File Access": "Расширенный доступ к файлам",
    "Advanced Command Access": "Расширенный доступ к командам",
    "Advanced Web Access": "Расширенный веб-доступ",
    "Terminal & Tooling Permissions": "Разрешения терминала и инструментов",
    "Tool Permissions": "Разрешения инструментов",
    "Network Permissions": "Сетевые разрешения",
    "Network Access Rules": "Правила сетевого доступа",
    "Read URLs": "Чтение URL",
    "Execute URLs": "Действия на URL",
    "URLs the agent can read or open in the browser.": "URL, которые агент может открывать и читать.",
    "URLs the agent can actuate on using the browser.": "URL, на которых агент может выполнять действия.",
    "URLs the agent can read or open in this workspace.": "URL для чтения в этой рабочей области.",
    "URLs the agent can actuate on in this workspace.": "URL для действий в этой рабочей области.",
    "Browser Actuation Permissions": "Разрешения действий в браузере",
    "Browser Actuation Rules": "Правила действий в браузере",
    "Allow/deny agent browser actuation access to specific URLs.": "Разрешить или запретить действия агента на указанных URL.",
    "Allow/deny agent read access to specific files or directories.": "Разрешить или запретить чтение указанных файлов и папок.",
    "Allow/deny agent write access to specific files or directories.": "Разрешить или запретить запись указанных файлов и папок.",
    "Allow/deny agent read access to specific URLs or domains.": "Разрешить или запретить чтение указанных URL и доменов.",
    "Allow/deny specific terminal commands.": "Разрешить или запретить указанные команды терминала.",
    "Allow/deny agent command execution outside the sandbox.": "Разрешить или запретить запуск команд вне песочницы.",
    "Configure allowed and denied paths for file reads and writes.": "Настройка разрешённых и запрещённых путей для чтения и записи.",
    "Configure allowed and denied URLs for reading.": "Настройка разрешённых и запрещённых URL для чтения.",
    "Configure allowed and denied URLs for browser actuation.": "Настройка разрешённых и запрещённых URL для действий в браузере.",
    "Configure allowed terminal commands.": "Настройка разрешённых команд терминала.",
    "Configure allowed commands outside the sandbox.": "Настройка разрешённых команд вне песочницы.",
    "Configure external tools via Model Context Protocol.": "Настройка внешних инструментов по протоколу MCP.",
    "Configure GitHub access policies.": "Настройка политик доступа к GitHub.",
    "Terminal commands the agent can execute.": "Команды терминала, которые может запускать агент.",
    "Commands the agent can run outside the sandbox.": "Команды, которые агент может запускать вне песочницы.",
    "Terminal commands the agent can execute in this workspace.": "Команды терминала для этой рабочей области.",
    "Commands the agent can run outside the sandbox in this workspace.": "Команды вне песочницы для этой рабочей области.",
    "Access rules": "Правила доступа",
    "Access grants": "Предоставленный доступ",
    "Allowed Domains": "Разрешённые домены",
    "Organization Allowed Domains (Read-Only)": "Разрешённые домены организации (только чтение)",
    "Review Policy": "Политика проверки",
    "Plan Review Policy": "Политика проверки плана",
    "Whether the agent asks you to review its documents.": "Запрашивать ли проверку документов, созданных агентом.",
    "Agent always asks for review.": "Агент всегда запрашивает проверку.",
    "The agent always asks for review.": "Агент всегда запрашивает проверку.",
    "Agent never asks for review. This maximizes the autonomy of the Agent, but also has the highest risk of the Agent operating over unsafe or injected Artifact content.": "Агент не запрашивает проверку. Максимальная автономность, но повышенный риск при работе с небезопасными артефактами.",
    "The agent never asks for review. This maximizes the autonomy of the agent, but also has the highest risk of the agent operating over unsafe or injected artifact content.": "Агент не запрашивает проверку. Максимальная автономность, но повышенный риск.",
    "The agent always asks for confirmation before executing terminal commands (except those in the Allow list).": "Агент всегда запрашивает подтверждение перед запуском команд (кроме белого списка).",
    "Modify permissions for file, terminal, and MCP tools.": "Изменить разрешения для файлов, терминала и MCP.",
    "Modify permissions for file and terminal tools.": "Изменить разрешения для файлов и терминала.",
    "Edit permission target": "Изменить объект разрешения",
    "Resolving permissions...": "Проверка разрешений...",
    "Enter file or directory path...": "Введите путь к файлу или папке...",
    "Enter URL pattern...": "Введите шаблон URL...",
    "Enter command (e.g., git, blaze)...": "Введите команду (напр., git, npm)...",
    "Enter tool name or server...": "Введите имя инструмента или сервера...",
    "Enter directory path...": "Введите путь к каталогу...",

    # === General / Chat / Editor / Notifications Settings ===
    "Chat Settings": "Настройки чата",
    "Context Menus": "Контекстные меню",
    "Custom Context Menus": "Свои контекстные меню",
    "Replace the default browser right-click menu with quick actions.": "Заменить стандартное меню ПКМ на быстрые действия.",
    "Suggestions": "Подсказки",
    "Suggestions in Editor": "Подсказки в редакторе",
    "Show suggestions when typing in the editor": "Показывать подсказки при вводе в редакторе",
    "Context": "Контекст",
    "Updater": "Обновления",
    "Automatic Check for Updates": "Автопроверка обновлений",
    "Agent Auto-Fix Lints": "Автоисправление ошибок линтера",
    "Give the agent awareness of lint errors created by its edits so it can fix them without explicit prompting.": "Агент видит ошибки линтера после своих правок и сам их исправляет.",
    "Configure when follow-up messages are sent.": "Настройка отправки последующих сообщений.",
    "Confirm Window Reload": "Подтверждать перезагрузку окна",
    "Enable Demo Mode (Beta)": "Демо-режим (Бета)",
    "Command Setup Script": "Скрипт инициализации оболочки",
    "A shell setup script run before every command the agent executes.": "Shell-скрипт, выполняемый перед каждой командой агента.",
    "Validating setup script…": "Проверка скрипта…",
    "Setup script ran successfully.": "Скрипт успешно выполнен.",
    "Setup script failed.": "Ошибка выполнения скрипта.",
    "Enable Shell Integration": "Интеграция с оболочкой",
    "Enable Sounds for Agent": "Звуки агента",
    "Play a sound when the agent finishes generating a response.": "Воспроизводить звук, когда агент завершит ответ.",
    "Enable Notifications for Agent": "Уведомления агента",
    "Show browser notifications when your action is needed or execution finishes.": "Показывать уведомления, когда нужно ваше действие или задача завершена.",
    "Manage your notification preferences.": "Управление параметрами уведомлений.",
    "Sound": "Звук",
    "Volume": "Громкость",
    "Chime volume": "Громкость сигнала",
    "Set the volume of agent sounds.": "Громкость звуковых сигналов агента.",
    "Auto-Expand Changes Overview": "Автораскрытие обзора изменений",
    "Automatically expand the Changes Overview toolbar when the agent finishes generating a response.": "Автоматически раскрывать панель изменений после ответа агента.",
    "Auto-Open Edited Files": "Автооткрытие изменённых файлов",
    "Open files in the background if the agent creates or edits them": "Открывать в фоне файлы, созданные или изменённые агентом",
    "Open files in the background if Agent creates or edits them": "Открывать в фоне файлы, созданные или изменённые агентом",
    "Open Agent on Reload": "Открывать агента при перезагрузке",
    "Open the agent panel on window reload": "Открывать панель агента при перезагрузке окна",
    "Open Agent panel on window reload": "Открывать панель агента при перезагрузке окна",
    "Verbose Agent Chat": "Подробный чат агента",
    "Display and preserve intermediate thinking steps.": "Показывать и сохранять промежуточные шаги рассуждений.",
    "Let the agent access past conversations to inform its responses.": "Разрешить агенту обращаться к прошлым диалогам для контекста.",
    "Explain and Fix in Current Conversation": "«Объяснить и исправить» в текущем диалоге",
    "Include Jetski Default Customizations": "Включить стандартные настройки",
    "Include default customizations, such as default skills.": "Включить стандартные навыки и кастомизацию.",
    "Prevent Sleep": "Не переходить в спящий режим",
    "Prevent the computer from sleeping while the app is running.": "Предотвращать переход устройства в спящий режим во время работы.",
    "Keep In Menu Bar": "Держать в строке меню",
    "Enable Browser Tools": "Инструменты браузера",
    "Browser Javascript Execution Policy": "Выполнение JavaScript в браузере",
    "Controls whether the agent can run custom JavaScript to automate complex browser actions.": "Определяет, может ли агент запускать JavaScript для автоматизации браузера.",
    "Block all browser JavaScript execution.": "Запретить выполнение JavaScript в браузере.",
    "Prompt for approval before running browser scripts.": "Запрашивать подтверждение перед запуском скриптов.",
    "Allow full browser script execution without prompting.": "Разрешить запуск скриптов в браузере без подтверждения.",
    "Chrome Binary Path": "Путь к Chrome/Chromium",
    "Browser User Profile Path": "Путь к профилю браузера",
    "Browser CDP Port": "Порт Chrome CDP",
    "Show Selection Actions": "Действия при выделении",
    "Selection Actions": "Действия при выделении",
    "Tab to Jump": "Переход по Tab",
    "Tab to Import": "Импорт по Tab",
    "Tab Speed": "Скорость подсказок Tab",
    "Set the speed of tab suggestions": "Скорость появления подсказок Tab",
    "Highlight After Accept": "Подсветка после принятия",
    "Tab Gitignore Access": "Доступ Tab к .gitignore",
    "Configure tab completion, suggestions, and navigation behavior.": "Настройка автодополнения Tab, подсказок и навигации.",
    "Configure editor-specific behaviors and shortcuts.": "Настройка поведения редактора и горячих клавиш.",
    "Inline Actions": "Встроенные действия",
    "Enable Telemetry": "Включить телеметрию",
    "Telemetry": "Телеметрия",
    "Conversation Telemetry": "Телеметрия диалога",
    "Telemetry is disabled in Settings": "Телеметрия отключена в настройках",
    "Telemetry is off for all conversations.": "Телеметрия отключена для всех диалогов.",
    "Telemetry is off for this conversation.": "Телеметрия отключена для этого диалога.",
    "Marketing Emails": "Рекламная рассылка",
    "Danger Zone": "Опасная зона",

    # === Customizations: Skills, Rules, Hooks, MCP, Plugins, Bundles ===
    "Plugins": "Плагины",
    "Plugin details": "О плагине",
    "Plugin metadata": "Метаданные плагина",
    "Loading plugin...": "Загрузка плагина...",
    "Loading plugins...": "Загрузка плагинов...",
    "Loading installed plugins...": "Загрузка установленных плагинов...",
    "Loading available plugins...": "Загрузка доступных плагинов...",
    "No plugins available": "Нет доступных плагинов",
    "No plugins available.": "Нет доступных плагинов.",
    "No Plugins Available": "Нет доступных плагинов",
    "No matching plugins found.": "Подходящие плагины не найдены.",
    "No plugins match your search.": "Нет плагинов по вашему запросу.",
    "No plugins available in the marketplace.": "В магазине нет доступных плагинов.",
    "Create plugin": "Создать плагин",
    "Create a Plugin with the Agent": "Создать плагин с помощью агента",
    "Create with Prompt": "Создать по промпту",
    "Marketplace": "Магазин",
    "Explore the plugin marketplace": "Открыть магазин плагинов",
    "Bundles": "Наборы",
    "What's in this bundle": "Что входит в этот набор",
    "Loading bundle...": "Загрузка набора...",
    "See more in Bundles": "Показать ещё наборы",
    "See less in Bundles": "Свернуть наборы",
    "See more in Plugins": "Показать ещё плагины",
    "See less in Plugins": "Свернуть плагины",
    "Built In": "Встроенные",
    "UI Extensions": "Расширения UI",
    "UI extensions": "Расширения UI",
    "Extensions": "Расширения",
    "Start Extension": "Запустить расширение",
    "Extension Is Loading": "Загрузка расширения",
    "Skills": "Навыки",
    "Skill": "Навык",
    "Active Skills": "Активные навыки",
    "Installed Skills": "Установленные навыки",
    "Recommended Skills": "Рекомендуемые навыки",
    "Enable Recommended Skills": "Включить рекомендуемые навыки",
    "Manage Skills": "Управление навыками",
    "Refresh Skills": "Обновить навыки",
    "Refresh skills": "Обновить навыки",
    "Refresh skills paths": "Обновить пути навыков",
    "Delete Skill": "Удалить навык",
    "Customize Global Skills": "Настроить глобальные навыки",
    "Skill Custom Paths": "Пользовательские пути навыков",
    "Loading skills...": "Загрузка навыков...",
    "Loading skills…": "Загрузка навыков…",
    "No skills available": "Нет доступных навыков",
    "No skills loaded.": "Навыки не загружены.",
    "No skills or rules yet.": "Навыков и правил пока нет.",
    "No skills or rules match this filter.": "Нет навыков и правил по фильтру.",
    "Skills & Rules": "Навыки и правила",
    "Skills and Rules Settings": "Настройки навыков и правил",
    "Search skills…": "Поиск навыков…",
    "Search all skills on Agent Market…": "Поиск навыков в Agent Market…",
    "Close skills panel": "Закрыть панель навыков",
    "Skills are instructions that extend what Agent can do.": "Навыки — это инструкции, расширяющие возможности агента.",
    "This skill is installed in your workspace": "Этот навык установлен в вашей рабочей области",
    "Rules": "Правила",
    "Hooks": "Хуки",
    "Manage Hooks": "Управление хуками",
    "Agent Hooks Configuration": "Настройка хуков агента",
    "+ Add Hook": "+ Добавить хук",
    "Add Hook Card": "Добавить карточку хука",
    "Delete Hook": "Удалить хук",
    "Add Handler": "Добавить обработчик",
    "Delete Handler": "Удалить обработчик",
    "New hook name": "Имя нового хука",
    "Loading hooks...": "Загрузка хуков...",
    "Configure hooks that run on agent lifecycle events.": "Настройка хуков для событий жизненного цикла агента.",
    "MCP Servers": "MCP-серверы",
    "MCP servers": "MCP-серверы",
    "MCP Tools": "MCP-инструменты",
    "Add MCP": "Добавить MCP",
    "Add MCP Server": "Добавить MCP-сервер",
    "Add MCP Servers": "Добавить MCP-серверы",
    "Delete MCP Server": "Удалить MCP-сервер",
    "Installed MCP Servers": "Установленные MCP-серверы",
    "Refresh MCP servers": "Обновить MCP-серверы",
    "Loading MCP servers...": "Загрузка MCP-серверов...",
    "No MCP servers installed": "MCP-серверы не установлены",
    "MCP Servers Disabled": "MCP-серверы отключены",
    "Open MCP Config": "Открыть конфиг MCP",
    "Edit Config": "Изменить конфиг",
    "Search MCP servers by name": "Поиск MCP-серверов по имени",
    "Search for MCP servers to add to your configuration": "Поиск MCP-серверов для добавления",
    "External tools the agent can call via Model Context Protocol.": "Внешние инструменты, доступные агенту через протокол MCP.",
    "Click to disable tool": "Нажмите, чтобы отключить инструмент",
    "Click to enable tool": "Нажмите, чтобы включить инструмент",
    "Configured servers": "Настроенные серверы",
    "Managed by plugin": "Управляется плагином",
    "Fix with Agent": "Исправить с помощью агента",
    "Ask the agent to diagnose and fix this server": "Попросить агента продиагностировать и починить сервер",
    "Setup required": "Требуется настройка",
    "Sign-in required": "Требуется вход",
    "Needs re-auth": "Нужна повторная авторизация",
    "Account connected.": "Аккаунт подключён.",
    "Set up authentication": "Настроить авторизацию",
    "Signed-in accounts": "Подключённые аккаунты",
    "Add account": "Добавить аккаунт",
    "Commands": "Команды",
    "Command": "Команда",
    "Command Palette": "Палитра команд",
    "Open Command Palette": "Открыть палитру команд",
    "Search for commands...": "Поиск команд...",
    "Search conversations, commands, and code...": "Поиск диалогов, команд и кода...",
    "Customize": "Настроить",
    "Customize Sections": "Настроить разделы",
    "Options": "Параметры",
    "Actions": "Действия",
    "UI Actions": "Действия интерфейса",
    "Status": "Статус",
    "Type": "Тип",
    "Name": "Имя",
    "Description": "Описание",
    "Overview": "Обзор",
    "Local": "Локально",
    "Global": "Глобально",
    "Resources": "Ресурсы",
    "Add Resource": "Добавить ресурс",
    "Remove resource": "Удалить ресурс",
    "No resources added yet.": "Ресурсы ещё не добавлены.",
    "Loading resources...": "Загрузка ресурсов...",
    "Filter resources...": "Фильтр ресурсов...",
    "No matching resources found.": "Подходящие ресурсы не найдены.",
    "Failed to load resources": "Не удалось загрузить ресурсы",
    "Setup": "Настройка",
    "Complete Setup": "Завершить настройку",
    "Quick Start": "Быстрый старт",

    # === Account, Auth, Onboarding & Feedback ===
    "Sign in": "Войти",
    "Sign Out": "Выйти",
    "Sign out": "Выйти",
    "Signing Out...": "Выход...",
    "Sign in again": "Войти снова",
    "Sign in with a different account": "Войти под другим аккаунтом",
    "Continue with Google": "Войти через Google",
    "Continue with Google Cloud": "Войти через Google Cloud",
    "Continue with different account": "Войти под другим аккаунтом",
    "Continue with SSO": "Войти через SSO",
    "Sign In with SSO": "Войти через SSO",
    "Use Business Account": "Бизнес-аккаунт",
    "Business Account Sign In": "Вход в бизнес-аккаунт",
    "Not Signed In": "Вход не выполнен",
    "Having trouble signing in?": "Проблемы со входом?",
    "Reopen sign-in page": "Открыть страницу входа снова",
    "Re-open sign-in popup": "Открыть окно входа снова",
    "Restart sign-in": "Начать вход заново",
    "Waiting for you to finish signing in…": "Ожидание завершения входа…",
    "Authentication Required": "Требуется авторизация",
    "Authorization Required": "Требуется авторизация",
    "Verification required": "Требуется подтверждение",
    "Complete verification": "Пройти проверку",
    "Log in to use the agent": "Войдите, чтобы использовать агента",
    "To use the agent, please login": "Войдите в аккаунт для работы с агентом",
    "Welcome to": "Добро пожаловать в",
    "Get started": "Начать",
    "What best describes you?": "Что лучше всего описывает вас?",
    "We'll tailor the experience to you.": "Мы адаптируем интерфейс под ваши задачи.",
    "General work": "Повседневные задачи",
    "Research, writing, and everyday tasks, without code.": "Исследования, тексты и повседневные задачи без кода.",
    "The full developer experience with code and tooling.": "Полный набор инструментов разработки и работы с кодом.",
    "Build new features": "Создавать функции",
    "Debug and fix": "Отлаживать и исправлять",
    "Research anything": "Исследовать темы",
    "Write and edit docs": "Писать и править документы",
    "Email": "Эл. почта",
    "Terms of Service": "Условия использования",
    "Terms of Service & Data Use": "Условия использования и данные",
    "Privacy Notice": "Политика конфиденциальности",
    "Google Privacy Policy": "Политика конфиденциальности Google",
    "Security Notice & Data Use": "Безопасность и использование данных",
    "Terms and Privacy:": "Условия и конфиденциальность:",
    "By using this app, you agree to its": "Используя это приложение, вы принимаете",
    "Manage License": "Управление лицензией",
    "Select License": "Выбрать лицензию",
    "Select your license": "Выберите лицензию",
    "Choose a License": "Выберите лицензию",
    "Other License": "Другая лицензия",
    "Available licenses": "Доступные лицензии",
    "Loading licenses...": "Загрузка лицензий...",
    "License Required": "Требуется лицензия",
    "Project Required": "Требуется проект",
    "Select Billing Model": "Выберите модель оплаты",
    "Billing model": "Модель оплаты",
    "Choose Region": "Выберите регион",
    "Location": "Регион",
    "United States": "США",
    "Europe": "Европа",
    "Feedback": "Обратная связь",
    "Provide Feedback": "Оставить отзыв",
    "Send Feedback": "Отправить отзыв",
    "Feedback Type": "Тип отзыва",
    "More feedback options": "Другие варианты отзыва",
    "Steps to Reproduce": "Шаги для воспроизведения",
    "Please list the steps to reproduce the issue": "Опишите шаги для воспроизведения проблемы",
    "Attach Antigravity server logs": "Прикрепить логи сервера Antigravity",
    "Attach a screenshot (optional)": "Прикрепить скриншот (необязательно)",
    "Send feedback as": "Отправить отзыв от имени",
    "Thank you! Your feedback has been submitted successfully.": "Спасибо! Ваш отзыв успешно отправлен.",
    "An error occurred while submitting your feedback. Please try again.": "Не удалось отправить отзыв. Попробуйте ещё раз.",
    "Upload Debug Bundle": "Загрузить отладочный пакет",
    "Upload debug bundle": "Загрузить отладочный пакет",
    "Download Diagnostics": "Скачать диагностику",
    "Last Used": "Последний",
    "Manage your plan, credentials, and general preferences.": "Управление тарифом, учётными данными и основными параметрами.",

    # === Media, PDF, Zoom, Find & Debug ===
    "Zoom": "Масштаб",
    "Zoom In": "Увеличить",
    "Zoom Out": "Уменьшить",
    "Zoom in": "Увеличить",
    "Zoom out": "Уменьшить",
    "Zoom in (+)": "Увеличить (+)",
    "Zoom out (-)": "Уменьшить (-)",
    "Reset Zoom": "Сбросить масштаб",
    "Reset zoom": "Сбросить масштаб",
    "Reset zoom (0)": "Сбросить масштаб (0)",
    "Zoom Level": "Масштаб",
    "Fit to Width": "По ширине",
    "Fit to Page": "По странице",
    "Previous Page": "Предыдущая страница",
    "Next Page": "Следующая страница",
    "Current Page": "Текущая страница",
    "Toggle Thumbnails": "Миниатюры",
    "Show Thumbnail Sidebar": "Показать панель миниатюр",
    "Hide Thumbnail Sidebar": "Скрыть панель миниатюр",
    "Download PDF": "Скачать PDF",
    "Download SVG": "Скачать SVG",
    "Download video": "Скачать видео",
    "Download image": "Скачать изображение",
    "Save Video": "Сохранить видео",
    "Save Image": "Сохранить изображение",
    "Mute (m)": "Без звука (m)",
    "Unmute (m)": "Включить звук (m)",
    "Back 5s (←)": "Назад 5 с (←)",
    "Forward 5s (→)": "Вперёд 5 с (→)",
    "Seek": "Перемотка",
    "2x playback speed": "Скорость 2×",
    "Playback speed (< / >)": "Скорость воспроизведения (< / >)",
    "Enable Text Selection": "Включить выделение текста",
    "Disable Text Selection": "Выключить выделение текста",
    "Table options": "Параметры таблицы",
    "Open Search": "Открыть поиск",
    "Match case": "Учитывать регистр",
    "Match Case (Aa)": "Учитывать регистр (Aa)",
    "Match whole word": "Слово целиком",
    "Match Whole Word (ab)": "Слово целиком (ab)",
    "Use regular expression": "Регулярное выражение",
    "Use Regular Expression (.*)": "Регулярное выражение (.*)",
    "Previous match": "Предыдущее совпадение",
    "Next match": "Следующее совпадение",
    "Previous match (Shift+Enter)": "Предыдущее (Shift+Enter)",
    "Next match (Enter)": "Следующее (Enter)",
    "Previous Match (Shift+Enter)": "Предыдущее (Shift+Enter)",
    "Next Match (Enter)": "Следующее (Enter)",
    "Unfold code block": "Развернуть блок кода",
    "Fold code block": "Свернуть блок кода",
    "Failed to load image": "Не удалось загрузить изображение",
    "Image preview not available": "Предпросмотр изображения недоступен",
    "Failed to render diagram": "Не удалось отрисовать диаграмму",
    "Failed to render math": "Не удалось отрисовать формулу",
    "Render failed": "Ошибка отрисовки",
    "More toolbar actions": "Ещё действия панели",
    "Debug Mode": "Режим отладки",
    "Debug (Enabled)": "Отладка (вкл.)",
    "Debug (Disabled)": "Отладка (выкл.)",
    "View Debug": "Отладка",
    "Trajectory Debug View": "Отладка траектории",
    "Loading trajectory...": "Загрузка траектории...",
    "Failed to load trajectory": "Не удалось загрузить траекторию",
    "Timeline": "Хронология",
    "Steps": "Шаги",
    "Step": "Шаг",
    "Step Type": "Тип шага",
    "Step Details": "Детали шага",
    "Step Timing": "Тайминги шага",
    "Step Preview": "Предпросмотр шага",
    "Metadata": "Метаданные",
    "Response": "Ответ",
    "System Prompt": "Системный промпт",
    "System Instruction": "Системная инструкция",
    "Search steps...": "Поиск шагов...",
    "Total": "Всего",
    "Grand Total": "Общий итог",
    "Cumulative Total": "Накопительный итог",
    "Size": "Размер",
    "Count": "Количество",
    "Bytes": "Байты",
    "Time": "Время",
    "Uptime": "Время работы",
    "Environment": "Окружение",
    "Select Environment": "Выбрать окружение",
    "No environments found": "Окружения не найдены",
    "Environment Status": "Статус окружения",
    "Navigation": "Навигация",
    "Layout Controls": "Управление раскладкой",
    "Focus Input": "Фокус на ввод",
    "Open Conversation Picker": "Выбор диалога",
    "Open Workspace Selector": "Выбор рабочей области",
    "Select Next Conversation": "Следующий диалог",
    "Select Previous Conversation": "Предыдущий диалог",
    "Previous Pane Tab": "Предыдущая вкладка панели",
    "Next Pane Tab": "Следующая вкладка панели",
    "Previous Aux Pane Tab": "Предыдущая доп. вкладка",
    "Next Aux Pane Tab": "Следующая доп. вкладка",
    "Toggle Editor": "Переключить редактор",
    "Toggle Project Selector": "Выбор проекта",
    "Toggle Environment Selector": "Выбор окружения",
    "Open IDE": "Открыть IDE",
    "Open Antigravity IDE": "Открыть Antigravity IDE",
    "Open in Antigravity IDE": "Открыть в Antigravity IDE",
    "Open in Hub": "Открыть в Hub",
    "Custom Flags": "Пользовательские флаги",
    "Search flags": "Поиск флагов",
    "No matching flags": "Флаги не найдены",
    "Turn on a flag you don't have": "Включить дополнительный флаг",
    "Reset Onboarding": "Сбросить обучение",
    "Reset NUX": "Сбросить подсказки",
    "Delete Data Directory": "Удалить каталог данных",
    "GitHub Policies": "Политики GitHub",
    "GitHub Permissions": "Разрешения GitHub",
    "GitHub Personal Access Token": "Персональный токен GitHub",
    "Manage fine-grained permissions for GitHub.": "Настройка детальных разрешений для GitHub.",
    "Repositories": "Репозитории",
    "Organizations": "Организации",
    "Contents": "Содержимое",
    "Read access": "Доступ на чтение",
    "Issues": "Задачи (Issues)",
    "Issue creation": "Создание задач",
    "Pull requests": "Pull Requests",
    "Pull request creation": "Создание Pull Requests",
    "Remote branches": "Удалённые ветки",
    "Workflow runs": "Запуски Workflow",
    "Workflow files": "Файлы Workflow",
    "Workflow refs": "Ветки/теги Workflow",
    "Run visibility": "Видимость запусков",
    "+ Add issue policy": "+ Правило для задач",
    "+ Add pull request policy": "+ Правило для PR",
    "+ Add branch policy": "+ Правило для веток",
    "+ Add workflow run policy": "+ Правило для workflow",
    "+ Add Organization policy": "+ Правило для организации",
    "Delete repository policy": "Удалить правило репозитория",
    "Delete organization policy": "Удалить правило организации",
    "Host": "Хост",
    "Create a token": "Создать токен",
    "Authenticated as": "Выполнен вход как",
    "Hide token": "Скрыть токен",
    "Show token": "Показать токен",
    "Tip": "Совет",
    "Dismiss Tip": "Скрыть совет",
    "Dismiss notification": "Скрыть уведомление",
    "Dismiss toast": "Закрыть уведомление",
    "Collapse toast": "Свернуть уведомление",
    "Previous toast": "Предыдущее уведомление",
    "Next toast": "Следующее уведомление",
    "Dismiss service announcement": "Скрыть объявление",
    "New models have been enabled for you!": "Для вас включены новые модели!",
    "Monday": "Понедельник",
    "Tuesday": "Вторник",
    "Wednesday": "Среда",
    "Thursday": "Четверг",
    "Friday": "Пятница",
    "Saturday": "Суббота",
    "Sunday": "Воскресенье",
    "Today": "Сегодня",
    "Yesterday": "Вчера",
    "Tomorrow": "Завтра",
    "Just now": "Только что",
    "just now": "только что",
    "less than a minute ago": "меньше минуты назад",
    "half a minute ago": "полминуты назад",
    "about 1 hour ago": "около 1 часа назад",
    "1 minute ago": "1 минуту назад",
    "1 hour ago": "1 час назад",
    "1 day ago": "1 день назад",
    "1 week ago": "1 неделю назад",
    "1 month ago": "1 месяц назад",
    "1 year ago": "1 год назад",
    "about 1 week ago": "около 1 недели назад",
    "about 1 month ago": "около 1 месяца назад",
    "about 1 year ago": "около 1 года назад",
    "over 1 year ago": "более 1 года назад",
    "almost 1 year ago": "почти 1 год назад",
    "User": "Пользователь",
    "USER": "ПОЛЬЗОВАТЕЛЬ",
    "MODEL": "МОДЕЛЬ",
    "TOOL": "ИНСТРУМЕНТ",
    "Tool": "Инструмент",
    "HUMAN": "ЧЕЛОВЕК",
    "Your changes were not saved. Please try again.": "Изменения не сохранились. Попробуйте ещё раз.",
    "Please fill out all required values to continue.": "Заполните все обязательные поля для продолжения.",
    "Next: Review Permissions": "Далее: проверить разрешения",
    "View documentation": "Открыть документацию",
    "Click to open docs": "Открыть документацию",
    "Click to Open Docs": "Открыть документацию",
    "Click to view more": "Нажмите, чтобы увидеть больше",
    "Upload to Google Drive": "Загрузить на Google Диск",
    "Uploading to Drive…": "Загрузка на Диск…",
    "Uploading to Google Drive…": "Загрузка на Google Диск…",
    "Uploaded to Google Drive": "Загружено на Google Диск",
    "Connect Google Drive": "Подключить Google Диск",
    "Google Drive": "Google Диск",
    "Google Docs": "Google Документы",
    "Google Sheets": "Google Таблицы",
    "Google Slides": "Google Презентации",
    "Connect your Google Drive account to attach Docs, Sheets, Slides, files, and folders.": "Подключите Google Диск для прикрепления документов, таблиц, файлов и папок.",
    "Import AI Studio Project": "Импорт проекта из AI Studio",
    "Type absolute path or navigate folders...": "Введите путь или выберите папку...",
    "Select category to search...": "Выберите категорию поиска...",
    "Search GoB repositories...": "Поиск репозиториев GoB...",
    "Target text in PDF...": "Поиск текста в PDF...",
    "Enter authorization code...": "Введите код авторизации...",
    "Enter bot name (optional)": "Имя бота (необязательно)",
    "Enter avatar URL (optional)": "URL аватара (необязательно)",
    "Enter workspace name (e.g., my-feature)": "Имя рабочей области (напр., my-feature)",
    "e.g., /path/to/file": "напр., /path/to/file",
    "e.g., https://example.com": "напр., https://example.com",
    "e.g., npm test": "напр., npm test",
    "e.g., curl": "напр., curl",
    "Select an option...": "Выберите вариант...",
    "Code snippet": "Фрагмент кода",
    "(no title)": "(без названия)",
    "... (truncated)": "... (обрезано)",
    "History": "История",
    "Communication": "Коммуникация",
    "Research & Codenav": "Исследование и навигация",
    "Features": "Функции",
    "Tool Calls": "Вызовы инструментов",
    "Tool Calls (": "Вызовы инструментов (",
    "Tool Call ID:": "ID вызова инструмента:",
    "Arguments Schema": "Схема аргументов",
    "Checkpoint": "Контрольная точка",
    "Unused": "Не использовано",
    "Unused Capacity": "Свободная ёмкость",
    "Tool Defs": "Определения инструментов",
    "Active Context Start": "Начало активного контекста",
    "Select a step in the timeline to inspect": "Выберите шаг на шкале времени для просмотра",
    "No step data available": "Нет данных по шагу",
    "By phase": "По фазам",
    "By kind": "По типу",
    "By step type": "По типу шага",
    "Activity": "Активность",
    "Stacked": "Стопкой",
    "Side-by-side layout": "Рядом",
    "Stacked layout": "Друг под другом",
    "Debug view layout": "Раскладка отладки",
    "Collapse idle": "Скрыть простои",
    "Color": "Цвет",
    "Lanes": "Дорожки",
    "Emphasize": "Выделить",
    "Parent Conversation": "Родительский диалог",
    "Root Conversation": "Корневой диалог",
    "← Parent": "← Родитель",
    "Execution ID": "ID выполнения",
    "Execution Metadata": "Метаданные выполнения",
    "Trajectory Metadata": "Метаданные траектории",
    "Generator Metadata": "Метаданные генератора",
    "Cascade Config": "Конфигурация Cascade",
    "Cascade ID": "ID Cascade",
    "Cascade ID:": "ID Cascade:",
    "Trajectory ID": "ID траектории",
    "Trajectory ID:": "ID траектории:",
    "Agent ID:": "ID агента:",
    "Invocation": "Вызов",
    "Go to Next Invocation": "К следующему вызову",
    "Go to Latest Invocation": "К последнему вызову",
    "Prompt & Tools": "Промпт и инструменты",
    "Queue Wait": "Ожидание в очереди",
    "Queue": "Очередь",
    "Streaming Generation": "Потоковая генерация",
    "Streaming": "Поток",
    "Tool Call Generation": "Генерация вызова инструмента",
    "Tool Execution": "Выполнение инструмента",
    "Time to First Token (TTFT)": "Время до первого токена (TTFT)",
    "First Token": "Первый токен",
    "Started": "Запущено",
    "Termination": "Завершение",
    "Sender Agent": "Агент-отправитель",
    "Excluded Step": "Исключённый шаг",
    "Hidden Active Step": "Скрытый активный шаг",
    "Excluded & Hidden Step": "Исключённый и скрытый шаг",
    "Loading earlier steps…": "Загрузка ранних шагов…",
    "Loading later steps…": "Загрузка поздних шагов…",
    "Step details have been cleared": "Детали шага очищены",
    "No trajectory metadata available": "Нет метаданных траектории",
    "Trajectory Stats": "Статистика траектории",
    "Open in Trajectory Dashboard": "Открыть в панели траекторий",
    "Switch Roles": "Сменить роли",
    "Correctness": "Корректность",
    "Did what I wanted": "Сделал то, что нужно",
    "Correct code": "Верный код",
    "Exceptional work": "Отличная работа",
    "Understanding Intent": "Понимание задачи",
    "Intent understanding": "Понимание задачи",
    "Grasped nuance": "Уловил нюансы",
    "Proactive solution": "Проактивное решение",
    "Used context well": "Хорошо использовал контекст",
    "Clear & concise": "Ясно и кратко",
    "Helpful explanation": "Полезное объяснение",
    "Good questions": "Хорошие вопросы",
    "Thorough research": "Глубокое исследование",
    "Excellent tool usage": "Отличная работа с инструментами",
    "Quality": "Качество",
    "Thorough testing": "Тщательное тестирование",
    "Highly independent": "Высокая самостоятельность",
    "Elegant code": "Элегантный код",
    "Ignored": "Проигнорировал",
    "Misunderstood": "Неверно понял",
    "Forgot context": "Забыл контекст",
    "Hallucinated": "Галлюцинации",
    "Bad clarification": "Неудачное уточнение",
    "Undercommunicated": "Мало пояснений",
    "Stale info": "Устаревшая информация",
    "Overfixated": "Зациклился",
    "Laziness": "Лень",
    "Hacky/lazy code": "Костыльный код",
    "Lacked initiative": "Не хватило инициативы",
    "Incomplete / Gave up": "Не закончил / сдался",
    "Generations": "Генерации",
    "Too many surveys": "Слишком много опросов",
    "Prompt too simple": "Запрос слишком простой",
    "Not suitable for Best-of-N": "Не подходит для «Лучший из N»",
    "In a rush": "Спешу",
    "Why are you opting out of auto-triggered Best-of-N?": "Почему вы отказываетесь от авто-запуска «Лучший из N»?",
    "(Optional) Tell us more or type your reason...": "(Необязательно) Укажите причину...",
    "Reason for opting out": "Причина отказа",
    "Updates to your sidebar": "Обновления боковой панели",
    "Sidebar Updates": "Обновления боковой панели",
    "Command Center": "Командный центр",
    "Getting scripts...": "Загрузка скриптов...",
    "Loading instances...": "Загрузка экземпляров...",
    "Instances": "Экземпляры",
    "Standalone": "Автономный",
    "Hover to preview": "Наведите для предпросмотра",
    "Operating System": "Операционная система",
    "Host Environment": "Среда хоста",
    "Binary": "Бинарник",
    "User Type": "Тип пользователя",
    "Override feature environment": "Переопределить окружение функций",
    "Feature Environment Override": "Переопределение окружения",
    "Workspace URI Switcher": "Переключатель URI рабочей области",
    "Desktop": "Десктоп",
    "Mobile": "Мобильный",
    "External": "Внешний",
    "Enterprise": "Корпоративный",
    "when not in a project": "вне проекта",
    "MCP Install Error:": "Ошибка установки MCP:",
    "MCP Configuration Error:": "Ошибка конфигурации MCP:",
    "MCP Authentication Error:": "Ошибка авторизации MCP:",
    "MCP Restart Error:": "Ошибка перезапуска MCP:",
    "Custom Agent Error:": "Ошибка пользовательского агента:",
    "Plugin Operation Error:": "Ошибка операции с плагином:",
    "Skills Configuration Error:": "Ошибка конфигурации навыков:",
    "Build With Google Plugins": "Плагины Build With Google",
    "Build with Google": "Build with Google",
    "Local Windows environment": "Локальная среда Windows",
    "Adds an Autonomous Mode switch to the modes dropdown below the input box. Turns sent with it on run non-interactively: the agent does not ask questions or request new permissions.": "Добавляет переключатель «Автономный режим» под полем ввода. Агент работает без вопросов и запросов разрешений.",
    "Show a floating notification card when background conversations need your input. Answer questions, approve commands, and grant permissions without leaving your current conversation. Share feedback at go/inline-actions-feedback.": "Показывать всплывающую карточку, когда фоновым диалогам требуется ваш ответ или подтверждение.",
    "Manager Error": "Ошибка менеджера",
    "Manager Error:": "Ошибка менеджера:",
    "Process Error": "Ошибка процесса",
    "Process Error:": "Ошибка процесса:",
    "Sidecar error": "Ошибка Sidecar",
    "Download this site as an app to get notified when the agent needs your attention or completes a task.": "Установите приложение, чтобы получать уведомления, когда агент ждёт ответа или завершил задачу.",
    "Get notified when the agent needs your attention or completes a task.": "Получать уведомления, когда агент ждёт ответа или завершил задачу.",
    "Review and approve": "Проверить и одобрить",
    "Auto-approve": "Автоодобрение",
    "Always allow": "Всегда разрешать",
    "Ask every time": "Спрашивать каждый раз",
    "New chat": "Новый чат",
    "New Chat": "Новый чат",
    "Copy message": "Копировать сообщение",
    "Regenerate": "Сгенерировать заново",
    "Stop generating": "Остановить генерацию",
    "Attach file": "Прикрепить файл",
    "Attach image": "Прикрепить изображение",
    "Send": "Отправить",
    "Sending...": "Отправка..."
}

JS_TEMPLATE = r'''(function(){
/**
 * patches/ru_i18n.js - Complete Russian Interface Translator for Antigravity Android.
 *
 * Features:
 * - Zero-modification to main.js (100% React-reconciliation-safe in-place TextNode patching).
 * - Strict protection of user prompts, AI responses, thinking bodies, code blocks,
 *   terminals, diff contents, file names, and Google Symbols icon ligatures.
 * - O(1) exact dictionary (800+ entries) + dynamic regex/pluralization engine.
 * - Live RU/EN toggle persisted in localStorage ('ag_ui_lang', default 'ru')
 *   with a native-styled Language row injected into Settings -> Appearance.
 */
'use strict';

if (window.__agRuI18n && window.__agRuI18n.__installed) {
  return;
}

var STORAGE_KEY = 'ag_ui_lang';
var LANG = 'ru';
try {
  var saved = localStorage.getItem(STORAGE_KEY);
  if (saved === 'en' || saved === 'ru') LANG = saved;
} catch (_) {}

// Exact translation dictionary (generated from main.js UI extraction)
var EXACT = __EXACT_JSON__;

// Build case-insensitive map for exact phrases >= 3 chars (excluding all-caps acronyms)
var EXACT_LOWER = Object.create(null);
(function () {
  var keys = Object.keys(EXACT);
  for (var i = 0; i < keys.length; i++) {
    var k = keys[i];
    if (k.length >= 3 && !(k === k.toUpperCase() && k.indexOf(' ') === -1)) {
      var lk = k.toLowerCase();
      if (!(lk in EXACT_LOWER)) EXACT_LOWER[lk] = EXACT[k];
    }
  }
})();

// Proper Russian plural helper: ruPlural(5, 'шаг', 'шага', 'шагов') -> 'шагов'
function ruPlural(n, one, few, many) {
  var num = Math.abs(parseInt(n, 10));
  if (isNaN(num)) return many;
  var mod100 = num % 100;
  var mod10 = num % 10;
  if (mod100 >= 11 && mod100 <= 19) return many;
  if (mod10 === 1) return one;
  if (mod10 >= 2 && mod10 <= 4) return few;
  return many;
}

function fmtDurationRu(s) {
  return s
    .replace(/\b(\d+)\s*h\b/g, '$1 ч')
    .replace(/\b(\d+)\s*m\b/g, '$1 мин')
    .replace(/\b(\d+)\s*s\b/g, '$1 с')
    .replace(/\b(\d+)\s*ms\b/g, '$1 мс');
}

// Dynamic regex rules: [RegExp, replacementFn]
var RULES = [
  // Thinking / Working durations
  [/^Thought for\s+(.+)$/, function (_, d) { return 'Думал ' + fmtDurationRu(d); }],
  [/^Thinking for\s+(.+)$/, function (_, d) { return 'Думает ' + fmtDurationRu(d); }],
  [/^Worked for\s+(.+)$/, function (_, d) { return 'Работал ' + fmtDurationRu(d); }],
  [/^Stopped after\s+(.+)$/, function (_, d) { return 'Остановлено через ' + fmtDurationRu(d); }],
  [/^Waiting for command completion \(up to (\d+) seconds?\)$/, function (_, n) {
    return 'Ожидание завершения команды (до ' + n + ' с)';
  }],

  // Relative timestamps (date-fns & compact formats)
  [/^less than (\d+) minutes? ago$/i, function (_, n) {
    return 'меньше ' + n + ' ' + ruPlural(n, 'минуты', 'минут', 'минут') + ' назад';
  }],
  [/^(about |over |almost )?(\d+)\s+seconds?\s+ago$/i, function (_, p, n) {
    var pref = p ? (p.trim().toLowerCase() === 'about' ? 'около ' : p.trim().toLowerCase() === 'over' ? 'более ' : 'почти ') : '';
    return pref + n + ' ' + ruPlural(n, 'секунду', 'секунды', 'секунд') + ' назад';
  }],
  [/^(about |over |almost )?(\d+)\s+minutes?\s+ago$/i, function (_, p, n) {
    var pref = p ? (p.trim().toLowerCase() === 'about' ? 'около ' : p.trim().toLowerCase() === 'over' ? 'более ' : 'почти ') : '';
    return pref + n + ' ' + ruPlural(n, 'минуту', 'минуты', 'минут') + ' назад';
  }],
  [/^(about |over |almost )?(\d+)\s+hours?\s+ago$/i, function (_, p, n) {
    var pref = p ? (p.trim().toLowerCase() === 'about' ? 'около ' : p.trim().toLowerCase() === 'over' ? 'более ' : 'почти ') : '';
    return pref + n + ' ' + ruPlural(n, 'час', 'часа', 'часов') + ' назад';
  }],
  [/^(about |over |almost )?(\d+)\s+days?\s+ago$/i, function (_, p, n) {
    var pref = p ? (p.trim().toLowerCase() === 'about' ? 'около ' : p.trim().toLowerCase() === 'over' ? 'более ' : 'почти ') : '';
    return pref + n + ' ' + ruPlural(n, 'день', 'дня', 'дней') + ' назад';
  }],
  [/^(about |over |almost )?(\d+)\s+weeks?\s+ago$/i, function (_, p, n) {
    var pref = p ? (p.trim().toLowerCase() === 'about' ? 'около ' : p.trim().toLowerCase() === 'over' ? 'более ' : 'почти ') : '';
    return pref + n + ' ' + ruPlural(n, 'неделю', 'недели', 'недель') + ' назад';
  }],
  [/^(about |over |almost )?(\d+)\s+months?\s+ago$/i, function (_, p, n) {
    var pref = p ? (p.trim().toLowerCase() === 'about' ? 'около ' : p.trim().toLowerCase() === 'over' ? 'более ' : 'почти ') : '';
    return pref + n + ' ' + ruPlural(n, 'месяц', 'месяца', 'месяцев') + ' назад';
  }],
  [/^(about |over |almost )?(\d+)\s+years?\s+ago$/i, function (_, p, n) {
    var pref = p ? (p.trim().toLowerCase() === 'about' ? 'около ' : p.trim().toLowerCase() === 'over' ? 'более ' : 'почти ') : '';
    return pref + n + ' ' + ruPlural(n, 'год', 'года', 'лет') + ' назад';
  }],
  [/^(\d+)s ago$/, function (_, n) { return n + ' с назад'; }],
  [/^(\d+)m ago$/, function (_, n) { return n + ' мин назад'; }],
  [/^(\d+)h ago$/, function (_, n) { return n + ' ч назад'; }],
  [/^(\d+)d ago$/, function (_, n) { return n + ' дн назад'; }],
  [/^(\d+)w ago$/, function (_, n) { return n + ' нед назад'; }],
  [/^Today\s+(.+)$/, function (_, t) { return 'Сегодня ' + t; }],
  [/^Yesterday\s+(.+)$/, function (_, t) { return 'Вчера ' + t; }],
  [/^today at\s+(.+)$/i, function (_, t) { return 'сегодня в ' + t; }],
  [/^tomorrow at\s+(.+)$/i, function (_, t) { return 'завтра в ' + t; }],
  [/^Valid until\s+(.+)$/, function (_, t) { return 'Действует до ' + t; }],
  [/^expires in\s+(.+)$/i, function (_, t) { return 'истекает через ' + fmtDurationRu(t); }],
  [/^Updated\s+(.+)$/, function (_, t) { return 'Обновлено: ' + translateCore(t); }],

  // Tool & file execution summaries
  [/^Viewed\s+(.+)$/, function (_, p) { return 'Просмотрен ' + p; }],
  [/^Edited\s+(.+)$/, function (_, p) { return 'Изменён ' + p; }],
  [/^Editing\s+(.+)$/, function (_, p) { return 'Изменение ' + p; }],
  [/^Created\s+(.+)$/, function (_, p) { return 'Создан ' + p; }],
  [/^Creating\s+workspace\s+"([^"]+)"\.\.\.$/, function (_, w) { return 'Создание рабочей области «' + w + '»...'; }],
  [/^Creating\s+(.+)$/, function (_, p) { return 'Создание ' + p; }],
  [/^Deleted\s+"([^"]+)"\.?$/, function (_, p) { return 'Удалено «' + p + '».'; }],
  [/^Deleted\s+(.+)$/, function (_, p) { return 'Удалён ' + p; }],
  [/^Reading\s+(.+)$/, function (_, p) { return 'Чтение ' + p; }],
  [/^Listing\s+(.+)$/, function (_, p) { return 'Просмотр папки ' + p; }],
  [/^Listed directory\s+(.+)$/, function (_, p) { return 'Просмотрена папка ' + p; }],
  [/^Explored\s+(.+)$/, function (_, p) { return 'Изучено ' + p; }],
  [/^Searched for files:\s*(.+)$/, function (_, p) { return 'Поиск файлов: ' + p; }],
  [/^Searched for\s+"(.+)"$/, function (_, q) { return 'Поиск «' + q + '»'; }],
  [/^Searched web:\s*"(.+)"$/, function (_, q) { return 'Поиск в сети: «' + q + '»'; }],
  [/^Code search:\s*"(.+)"$/, function (_, q) { return 'Поиск по коду: «' + q + '»'; }],
  [/^Internal search:\s*"(.+)"$/, function (_, q) { return 'Внутренний поиск: «' + q + '»'; }],
  [/^Searching\s+(.+)$/, function (_, p) { return 'Поиск ' + p; }],
  [/^Read URL:\s*(.+)$/, function (_, u) { return 'Прочитан URL: ' + u; }],
  [/^Opened browser:\s*(.+)$/, function (_, u) { return 'Открыт браузер: ' + u; }],
  [/^Browser task:\s*"(.+)"$/, function (_, q) { return 'Задача браузера: «' + q + '»'; }],
  [/^Ran command:\s*(.+)$/, function (_, c) { return 'Выполнена команда: ' + c; }],
  [/^Used MCP tool:\s*(.+)$/, function (_, t) { return 'MCP-инструмент: ' + t; }],
  [/^Used tool:\s*(.+)$/, function (_, t) { return 'Инструмент: ' + t; }],
  [/^Invoked subagent:\s*(.+)$/, function (_, s) { return 'Запущен субагент: ' + s; }],
  [/^Generated image:\s*"(.+)"$/, function (_, q) { return 'Создано изображение: «' + q + '»'; }],
  [/^Executing task:\s*(.+)$/, function (_, t) { return 'Выполнение задачи: ' + t; }],
  [/^Typing '(.+)' in Browser$/, function (_, t) { return 'Ввод «' + t + '» в браузере'; }],
  [/^Typed '(.+)' in Browser$/, function (_, t) { return 'Введено «' + t + '» в браузере'; }],
  [/^Process exited with code (\d+)\.?$/, function (_, c) { return 'Процесс завершён с кодом ' + c + '.'; }],
  [/^Exited with code (\d+)\.?$/, function (_, c) { return 'Завершено с кодом ' + c + '.'; }],

  // Permissions & Approval prompts
  [/^Save rule to always allow (.+)\?$/, function (_, x) { return 'Сохранить правило «Всегда разрешать ' + x + '»?'; }],
  [/^Allow (.+)\?$/, function (_, x) { return 'Разрешить ' + x + '?'; }],
  [/^Allow (.+)$/, function (_, x) { return 'Разрешить ' + x; }],
  [/^Requesting permission to (.+)$/, function (_, x) { return 'Запрос разрешения: ' + x; }],
  [/^Agent needs permission to act on (.+)$/, function (_, x) { return 'Агенту нужно разрешение для действий на ' + x; }],
  [/^Agent needs permission to execute JavaScript on (.+)$/, function (_, x) { return 'Агенту нужно разрешение на запуск JavaScript на ' + x; }],
  [/^Yes, save rule for '(.+)' in this conversation$/, function (_, x) { return 'Да, сохранить правило для «' + x + '» в этом диалоге'; }],
  [/^Yes, and always allow '(.+)' in this conversation$/, function (_, x) { return 'Да, всегда разрешать «' + x + '» в этом диалоге'; }],
  [/^Yes, save rule for '(.+)' in this workspace$/, function (_, x) { return 'Да, сохранить правило для «' + x + '» в этой рабочей области'; }],
  [/^Yes, and always allow '(.+)' in this workspace$/, function (_, x) { return 'Да, всегда разрешать «' + x + '» в этой рабочей области'; }],
  [/^Yes, save rule for '(.+)' globally$/, function (_, x) { return 'Да, сохранить правило для «' + x + '» глобально'; }],
  [/^Yes, and always allow '(.+)'$/, function (_, x) { return 'Да, всегда разрешать «' + x + '»'; }],
  [/^Yes, save rule for '(.+)'\s+(.+)$/, function (_, x, s) { return 'Да, сохранить правило для «' + x + '» ' + translateCore(s); }],
  [/^Yes, and always allow '(.+)'\s+(.+)$/, function (_, x, s) { return 'Да, всегда разрешать «' + x + '» ' + translateCore(s); }],
  [/^Yes, save rule (.+)$/, function (_, x) { return 'Да, сохранить правило ' + x; }],
  [/^Yes, and always allow (.+)$/, function (_, x) { return 'Да, всегда разрешать ' + x; }],
  [/^Review permissions for (.+)$/, function (_, x) { return 'Проверьте разрешения для ' + x; }],
  [/^Requires manual confirmation:\s*(.+)$/, function (_, x) { return 'Требует ручного подтверждения: ' + x; }],

  // Counts, Headers, Lists & Pagination
  [/^Subagents \((\d+)\)$/, function (_, n) { return 'Субагенты (' + n + ')'; }],
  [/^Changes Overview \((\d+)\)$/, function (_, n) { return 'Обзор изменений (' + n + ')'; }],
  [/^Terminal \((\d+)\)$/, function (_, n) { return 'Терминал (' + n + ')'; }],
  [/^Artifacts \((\d+) Files? for Conversation\)$/, function (_, n) {
    return 'Артефакты (' + n + ' ' + ruPlural(n, 'файл', 'файла', 'файлов') + ')';
  }],
  [/^See all \((\d+)\)$/, function (_, n) { return 'Показать все (' + n + ')'; }],
  [/^See (\d+) more$/, function (_, n) { return 'Показать ещё ' + n; }],
  [/^See (\d+) more (.+)$/, function (_, n, w) { return 'Показать ещё ' + n + ' ' + translateCore(w); }],
  [/^\+(\d+) more \(Show all\)$/, function (_, n) { return 'ещё +' + n + ' (Показать все)'; }],
  [/^\+(\d+) more$/, function (_, n) { return 'ещё +' + n; }],
  [/^\+(\d+) attachments?$/, function (_, n) { return '+' + n + ' ' + ruPlural(n, 'вложение', 'вложения', 'вложений'); }],
  [/^(\d+) models? selected$/, function (_, n) { return 'Выбрано моделей: ' + n; }],
  [/^(\d+) files? changed$/, function (_, n) { return n + ' ' + ruPlural(n, 'файл изменён', 'файла изменены', 'файлов изменено'); }],
  [/^(\d+) files?$/, function (_, n) { return n + ' ' + ruPlural(n, 'файл', 'файла', 'файлов'); }],
  [/^\((\d+) steps?\)$/, function (_, n) { return '(' + n + ' ' + ruPlural(n, 'шаг', 'шага', 'шагов') + ')'; }],
  [/^(\d+) steps?$/, function (_, n) { return n + ' ' + ruPlural(n, 'шаг', 'шага', 'шагов'); }],
  [/^Question (\d+) of (\d+)$/, function (_, a, b) { return 'Вопрос ' + a + ' из ' + b; }],
  [/^Send all \((\d+)\)$/, function (_, n) { return 'Отправить все (' + n + ')'; }],
  [/^Add \((\d+)\)$/, function (_, n) { return 'Добавить (' + n + ')'; }],
  [/^Comment \((\d+)\)$/, function (_, n) { return 'Комментарий (' + n + ')'; }],
  [/^Best of N \((.+)\)$/, function (_, x) { return 'Лучший из N (' + x + ')'; }],
  [/^Load older messages, showing (\d+) of (\d+)$/, function (_, a, b) { return 'Загрузить старые сообщения (показано ' + a + ' из ' + b + ')'; }],
  [/^No more older messages, showing (\d+) of (\d+)$/, function (_, a, b) { return 'Все сообщения загружены (' + a + ' из ' + b + ')'; }],
  [/^Load (\d+) earlier steps$/, function (_, n) { return 'Загрузить ещё ' + n + ' ранних шагов'; }],
  [/^Load (\d+) later steps$/, function (_, n) { return 'Загрузить ещё ' + n + ' поздних шагов'; }],
  [/^Marked (\d+) conversations? as read$/, function (_, n) { return 'Отмечено прочитанными: ' + n; }],
  [/^View (\d+) side questions?$/, function (_, n) { return 'Показать побочные вопросы (' + n + ')'; }],
  [/^Proceed with implementation plan and (\d+) comments?$/, function (_, n) {
    return 'Продолжить по плану (' + n + ' ' + ruPlural(n, 'комментарий', 'комментария', 'комментариев') + ')';
  }],
  [/^Executions \((\d+)\)$/, function (_, n) { return 'Запуски (' + n + ')'; }],
  [/^Invocations \((\d+)\)$/, function (_, n) { return 'Вызовы (' + n + ')'; }],
  [/^Step #(\d+)$/, function (_, n) { return 'Шаг №' + n; }],
  [/^Step #(\d+):\s*(.+)$/, function (_, n, rest) { return 'Шаг №' + n + ': ' + rest; }],
  [/^Step #(\d+)\s*\((.+)\)$/, function (_, n, rest) { return 'Шаг №' + n + ' (' + rest + ')'; }],
  [/^Line (\d+)$/, function (_, n) { return 'Строка ' + n; }],
  [/^Fold lines (\d+)-(\d+)$/, function (_, a, b) { return 'Свернуть строки ' + a + '–' + b; }],
  [/^Unfold lines (\d+)-(\d+)$/, function (_, a, b) { return 'Развернуть строки ' + a + '–' + b; }],
  [/^Chunk (\d+)$/, function (_, n) { return 'Фрагмент ' + n; }],
  [/^Source (\d+)$/, function (_, n) { return 'Источник ' + n; }],

  // Model / Quota / Billing / Plan
  [/^Available AI Credits:\s*(.+)$/, function (_, x) { return 'Доступно AI-кредитов: ' + x; }],
  [/^Your Plan:\s*(.+)$/, function (_, x) { return 'Ваш тариф: ' + x; }],
  [/^Your plan's baseline quota will refresh on (.+)\.?$/, function (_, x) { return 'Базовая квота тарифа обновится ' + x + '.'; }],
  [/^Model unavailable, retrying in (\d+)s(.*)$/, function (_, s, rest) { return 'Модель недоступна, повтор через ' + s + ' с' + rest; }],
  [/^Model unavailable, retrying(.*)$/, function (_, rest) { return 'Модель недоступна, повтор' + rest; }],
  [/^Unused capacity:\s*(.+) tokens$/, function (_, x) { return 'Свободно в контексте: ' + x + ' токенов'; }],
  [/^Select model, current:\s*(.+)$/, function (_, x) { return 'Выбрать модель, текущая: ' + x; }],
  [/^Select workspace, current:\s*(.+)$/, function (_, x) { return 'Рабочая область, текущая: ' + x; }],
  [/^Select project, current:\s*(.+)$/, function (_, x) { return 'Проект, текущий: ' + x; }],
  [/^Select modes, current:\s*(.+)$/, function (_, x) { return 'Режимы, текущие: ' + x; }],
  [/^Agent permissions preset selector, current:\s*(.+)$/, function (_, x) { return 'Профиль разрешений, текущий: ' + translateCore(x); }],
  [/^Compare responses from (\d+) models side-by-side to find the best result\.$/, function (_, n) {
    return 'Сравните ответы от ' + n + ' моделей рядом, чтобы выбрать лучший результат.';
  }],

  // Git dynamic messages
  [/^Push (\d+) commits? to (.+)$/, function (_, n, b) { return 'Отправить ' + n + ' ' + ruPlural(n, 'коммит', 'коммита', 'коммитов') + ' в ' + b; }],
  [/^Pushed (\d+) commits? to (.+)\.?$/, function (_, n, b) { return 'Отправлено ' + n + ' ' + ruPlural(n, 'коммит', 'коммита', 'коммитов') + ' в ' + b + '.'; }],
  [/^Pushed to (.+)\.?$/, function (_, b) { return 'Отправлено в ' + b + '.'; }],
  [/^Publish (.+) to origin$/, function (_, b) { return 'Опубликовать ' + b + ' в origin'; }],
  [/^Published (.+) to origin\.?$/, function (_, b) { return 'Ветка ' + b + ' опубликована в origin.'; }],
  [/^Committed to (.+)\.?$/, function (_, b) { return 'Зафиксировано в ' + b + '.'; }],
  [/^Amended commit on (.+)\.?$/, function (_, b) { return 'Коммит дополнен в ' + b + '.'; }],
  [/^All changes since (.+)$/, function (_, x) { return 'Все изменения с ' + x; }],

  // Conversations, Subagents, Tabs, Actions
  [/^Conversation (\d+|[a-f0-9]{6,8})$/i, function (_, id) { return 'Диалог ' + id; }],
  [/^Forked from (.+)$/, function (_, x) { return 'Ответвление от ' + x; }],
  [/^Open Subagent:\s*(.+)$/, function (_, x) { return 'Открыть субагент: ' + x; }],
  [/^Subagent (.+)$/, function (_, x) { return 'Субагент ' + x; }],
  [/^subagent of "(.+)"$/, function (_, x) { return 'субагент «' + x + '»'; }],
  [/^View Diff for (.+)$/, function (_, x) { return 'Отличия: ' + x; }],
  [/^More actions for (.+)$/, function (_, x) { return 'Ещё действия: ' + x; }],
  [/^Move to Group:\s*(.+)$/, function (_, x) { return 'Переместить в группу: ' + x; }],
  [/^Environment:\s*(.+)$/, function (_, x) { return 'Окружение: ' + x; }],
  [/^Version (.+)$/, function (_, v) { return 'Версия ' + v; }],
  [/^Open (.+) skill$/, function (_, x) { return 'Открыть навык ' + x; }],
  [/^Install (.+)$/, function (_, x) { return 'Установить ' + x; }],
  [/^Configure (.+)$/, function (_, x) { return 'Настроить ' + x; }],
  [/^Set up (.+)$/, function (_, x) { return 'Настроить ' + x; }],
  [/^Enabled "([^"]+)"\.?$/, function (_, x) { return 'Включено «' + x + '».'; }],
  [/^Started "([^"]+)"\.?$/, function (_, x) { return 'Запущено «' + x + '».'; }],
  [/^Restarted "([^"]+)"\.?$/, function (_, x) { return 'Перезапущено «' + x + '».'; }],
  [/^Failed to start "([^"]+)"\.?$/, function (_, x) { return 'Не удалось запустить «' + x + '».'; }],
  [/^Failed to update "([^"]+)"\.?$/, function (_, x) { return 'Не удалось обновить «' + x + '».'; }],
  [/^Failed to delete "([^"]+)"\.?$/, function (_, x) { return 'Не удалось удалить «' + x + '».'; }],
  [/^Failed to save "([^"]+)"\.?$/, function (_, x) { return 'Не удалось сохранить «' + x + '».'; }],
  [/^Failed to enable plugin (.+)$/, function (_, x) { return 'Не удалось включить плагин ' + x; }],
  [/^No plugins found for "(.+)"\.?$/, function (_, x) { return 'Плагины по запросу «' + x + '» не найдены.'; }],
  [/^No MCP servers found for "(.+)"\.?$/, function (_, x) { return 'MCP-серверы по запросу «' + x + '» не найдены.'; }],
  [/^Search for "(.+)" in the Marketplace$/, function (_, x) { return 'Искать «' + x + '» в магазине'; }],
  [/^Are you sure you want to delete the hook "(.+)"\?$/, function (_, x) { return 'Удалить хук «' + x + '»?'; }],
  [/^Created automation "(.+)"\.?$/, function (_, x) { return 'Создана автоматизация «' + x + '».'; }],
  [/^Blocked · (.+)$/, function (_, x) { return 'Заблокировано · ' + translateCore(x); }],
  [/^Debug Mode (.+)$/, function (_, x) { return 'Режим отладки: ' + translateCore(x); }],
  [/^Error:\s*(.+)$/, function (_, x) { return 'Ошибка: ' + x; }],
  [/^Error while running:\s*(.+)$/, function (_, x) { return 'Ошибка при запуске: ' + x; }],
  [/^Error while running (.+)$/, function (_, x) { return 'Ошибка при запуске ' + x; }],
  [/^Failed to load PDF:\s*(.+)$/, function (_, x) { return 'Не удалось загрузить PDF: ' + x; }],
  [/^Failed to load trajectory:\s*(.+)$/, function (_, x) { return 'Не удалось загрузить траекторию: ' + x; }],
  [/^Failed to save settings:\s*(.+)$/, function (_, x) { return 'Не удалось сохранить настройки: ' + x; }],
  [/^Failed to create workspace:\s*(.+)$/, function (_, x) { return 'Не удалось создать рабочую область: ' + x; }],
  [/^Failed to create project:\s*(.+)$/, function (_, x) { return 'Не удалось создать проект: ' + x; }],
  [/^Could not open folder:\s*(.+)$/, function (_, x) { return 'Не удалось открыть папку: ' + x; }],
  [/^Search failed:\s*(.+)$/, function (_, x) { return 'Ошибка поиска: ' + x; }],
  [/^Attachment error:\s*(.+)$/, function (_, x) { return 'Ошибка вложения: ' + x; }],
  [/^Upload error:\s*(.+)$/, function (_, x) { return 'Ошибка загрузки: ' + x; }],
  [/^MCP error:\s*(.+)$/, function (_, x) { return 'Ошибка MCP: ' + x; }],
  [/^Preview unavailable — (.+)$/, function (_, x) { return 'Предпросмотр недоступен — ' + x; }],
  [/^File exceeds the 20MB display limit \((.+)MB\)\.?$/, function (_, n) { return 'Файл превышает лимит отображения 20 МБ (' + n + ' МБ).'; }],
  [/^Total media size exceeds (.+)MB limit$/, function (_, n) { return 'Общий размер медиа превышает лимит ' + n + ' МБ'; }],
  [/^Zoom (\d+)%, reset to fit$/, function (_, n) { return 'Масштаб ' + n + '%, сбросить по размеру'; }],
  [/^Playback speed (.+)x$/, function (_, n) { return 'Скорость воспроизведения ' + n + '×'; }],
  [/^Go to page (\d+)$/, function (_, n) { return 'Перейти на страницу ' + n; }],
  [/^Page (\d+) failed to load$/, function (_, n) { return 'Не удалось загрузить страницу ' + n; }],
  [/^Comment on page (\d+)$/, function (_, n) { return 'Комментарий на странице ' + n; }],
  [/^Search match on page (\d+)$/, function (_, n) { return 'Совпадение на странице ' + n; }],
  [/^Edit:\s*(.+)$/, function (_, x) { return 'Изменить: ' + x; }],
  [/^Delete:\s*(.+)$/, function (_, x) { return 'Удалить: ' + x; }],
  [/^Send now:\s*(.+)$/, function (_, x) { return 'Отправить сейчас: ' + x; }],
  [/^Work locally on (.+)$/, function (_, x) { return 'Работать локально в ' + x; }],
  [/^Work in (.+)$/, function (_, x) { return 'Работать в ' + x; }],
  [/^Worktree from (.+)$/, function (_, x) { return 'Worktree из ' + x; }],
  [/^Send message (.+)$/, function (_, x) { return 'Отправить сообщение ' + x; }],
  [/^Sign in to use (.+)!$/, function (_, x) { return 'Войдите, чтобы использовать ' + x + '!'; }],
  [/^Sorry, this account is ineligible to use (.+)$/, function (_, x) { return 'Этот аккаунт не подходит для использования ' + x; }],
  [/^Further action is required to use (.+)$/, function (_, x) { return 'Требуются дополнительные действия для использования ' + x; }],
  [/^Low contrast ratio \((.+):1\)\. Text may be hard to read\.$/, function (_, r) { return 'Низкий контраст (' + r + ':1). Текст может плохо читаться.'; }],
  [/^The folder “(.+)” does not exist\. Would you like to create it\?$/, function (_, p) { return 'Папка «' + p + '» не существует. Создать её?'; }],
  [/^“(.+)” isn’t a valid folder name\.$/, function (_, p) { return '«' + p + '» — недопустимое имя папки.'; }],
  [/^A file already exists at (.+)\.?$/, function (_, p) { return 'Файл уже существует: ' + p; }],
  [/^You have (\d+) conversations? in progress\. Updating will interrupt them, and they will automatically resume once the update completes\.$/, function (_, n) {
    return 'Активных диалогов: ' + n + '. Обновление приостановит их и автоматически возобновит после завершения.';
  }],
  [/^You have (\d+) conversations? in progress\. Updating will cancel them and you'll need to manually restart them\.$/, function (_, n) {
    return 'Активных диалогов: ' + n + '. Обновление отменит их, и потребуется перезапустить их вручную.';
  }],
  [/^Opens external link:\s*(.+)$/, function (_, u) { return 'Открыть внешнюю ссылку: ' + u; }],
  [/^Open URL in system browser:\s*(.+)$/, function (_, u) { return 'Открыть URL в системном браузере: ' + u; }],
  [/^(.+?)\s*\((Low|Medium|High|Extra|Max)\)$/, function (_, name, eff) {
    var map = { Low: 'Низкий', Medium: 'Средний', High: 'Высокий', Extra: 'Сверхвысокий', Max: 'Макс.' };
    return name + ' (' + (map[eff] || eff) + ')';
  }],
  [/^Show more \((\d+)\)$/, function (_, n) { return 'Показать ещё (' + n + ')'; }],
  [/^Show submitted \((\d+)\)$/, function (_, n) { return 'Показать отправленные (' + n + ')'; }],
  [/^Tool Calls \((\d+)\)$/, function (_, n) { return 'Вызовы инструментов (' + n + ')'; }],
  [/^Child Subagents \((\d+)\)$/, function (_, n) { return 'Дочерние субагенты (' + n + ')'; }],
  [/^Generation Steps \((\d+)\)$/, function (_, n) { return 'Шаги генерации (' + n + ')'; }],
  [/^System Prompt Sections \((\d+)\)$/, function (_, n) { return 'Разделы системного промпта (' + n + ')'; }],
  [/^Tools \((\d+)\)$/, function (_, n) { return 'Инструменты (' + n + ')'; }],
  [/^Message History \((\d+)\)$/, function (_, n) { return 'История сообщений (' + n + ')'; }]
];

function translateCore(text) {
  if (!text || text.length < 2 || text.length > 420) return text;
  // Fast ASCII-only skip: if already contains Cyrillic or no Latin letters, skip immediately
  if (!/[A-Za-z]/.test(text)) return text;

  var m = /^(\s*)([\s\S]*?)(\s*)$/.exec(text);
  if (!m) return text;
  var lead = m[1], core = m[2], trail = m[3];
  if (!core) return text;

  // 1. Exact lookup
  if (Object.prototype.hasOwnProperty.call(EXACT, core)) {
    return lead + EXACT[core] + trail;
  }

  // 2. Case-insensitive exact lookup (only if not an all-caps code token)
  if (core.length >= 3) {
    var lower = core.toLowerCase();
    if (Object.prototype.hasOwnProperty.call(EXACT_LOWER, lower)) {
      return lead + EXACT_LOWER[lower] + trail;
    }
  }

  // 3. Dynamic regex rules
  for (var i = 0; i < RULES.length; i++) {
    var rule = RULES[i];
    if (rule[0].test(core)) {
      var res = core.replace(rule[0], rule[1]);
      if (res !== core) return lead + res + trail;
    }
  }

  return text;
}

// === Strict Content Protection ===
// Tags whose text children must NEVER be translated (code, scripts, inputs, icons)
var SKIP_TAGS = {
  SCRIPT: 1, STYLE: 1, PRE: 1, CODE: 1, KBD: 1, SAMP: 1, VAR: 1,
  TEXTAREA: 1, SVG: 1, MATH: 1, NOSCRIPT: 1, TEMPLATE: 1
};

// Selectors representing user/AI prose, code editors, terminals, file names, or icon fonts
var ICON_SELECTOR = '.google-symbols, .material-symbols-outlined, .material-icons, .codicon';
var HARD_SKIP_SELECTOR =
  'pre, code, kbd, samp, svg, textarea, [contenteditable="true"], ' +
  '.xterm, .cm-editor, .monaco-editor, .code-line, .markdown-frontmatter, ' +
  '[data-testid="sidecar-logs-content"], [data-testid="code-gutter"], ' +
  '[data-testid="code-gutter-diff"], [data-testid="file-title-name"], ' +
  '[data-agy-i18n-ignore="true"]';

// Prose containers where body text is AI/User content, EXCEPT explicit UI chrome controls inside them
var PROSE_SKIP_SELECTOR =
  '[data-testid="planner-response-text"], [data-testid="user-input-step"], ' +
  '[data-testid="artifact-view"] .md-table-bleed, .cursor-edit';
var UI_CHROME_INSIDE_PROSE =
  'button, [role="button"], [role="menu"], [role="menuitem"], [role="tooltip"], ' +
  '[data-testid="markdown-table-menu"], [data-testid="markdown-table-copy-markdown"]';

function isNodeProtected(node) {
  var el = node.nodeType === 1 ? node : node.parentElement;
  if (!el) return true;
  if (SKIP_TAGS[el.tagName]) return true;
  try {
    if (el.closest(ICON_SELECTOR)) return true;
    if (el.closest(HARD_SKIP_SELECTOR)) return true;
    var prose = el.closest(PROSE_SKIP_SELECTOR);
    if (prose) {
      // Allow translating explicit UI buttons/menus inside prose (e.g., "Copy code", "Table options")
      var chrome = el.closest(UI_CHROME_INSIDE_PROSE);
      if (!chrome || !prose.contains(chrome)) return true;
    }
  } catch (_) {}
  return false;
}

// Track original English text per node & attribute for lossless RU <-> EN switching
var origTextMap = new WeakMap();
var lastSetTextMap = new WeakMap();
var origAttrMap = new WeakMap(); // Element -> { attrName: origValue }

var stats = {
  translatedNodes: 0,
  translatedAttrs: 0
};

function processTextNode(node) {
  if (!node || node.nodeType !== 3) return;
  if (isNodeProtected(node)) return;

  var current = node.nodeValue;
  if (!current || !current.trim()) return;

  // Detect if React updated the node since our last translation
  var lastSet = lastSetTextMap.get(node);
  if (lastSet === undefined || current !== lastSet) {
    origTextMap.set(node, current);
  }
  var orig = origTextMap.get(node);

  if (LANG === 'en') {
    if (orig !== undefined && current !== orig) {
      lastSetTextMap.set(node, orig);
      node.nodeValue = orig;
    }
    return;
  }

  var translated = translateCore(orig);
  if (translated !== current) {
    lastSetTextMap.set(node, translated);
    node.nodeValue = translated;
    stats.translatedNodes++;
  }
}

var TRANSLATABLE_ATTRS = ['placeholder', 'title', 'aria-label', 'data-placeholder'];

function processElementAttrs(el) {
  if (!el || el.nodeType !== 1) return;
  if (SKIP_TAGS[el.tagName]) return;
  try {
    if (el.matches && el.matches(ICON_SELECTOR)) return;
    if (el.closest && el.closest('[data-agy-i18n-ignore="true"]')) return;
  } catch (_) {}

  var store = origAttrMap.get(el);
  for (var i = 0; i < TRANSLATABLE_ATTRS.length; i++) {
    var attr = TRANSLATABLE_ATTRS[i];
    if (!el.hasAttribute(attr)) continue;
    var val = el.getAttribute(attr);
    if (!val || !val.trim()) continue;

    if (!store) {
      store = Object.create(null);
      origAttrMap.set(el, store);
    }
    var lastAttrKey = '__last_' + attr;
    if (!(attr in store) || val !== store[lastAttrKey]) {
      store[attr] = val;
    }
    var orig = store[attr];

    if (LANG === 'en') {
      if (val !== orig) {
        store[lastAttrKey] = orig;
        el.setAttribute(attr, orig);
      }
      continue;
    }

    var translated = translateCore(orig);
    if (translated !== val) {
      store[lastAttrKey] = translated;
      el.setAttribute(attr, translated);
      stats.translatedAttrs++;
    }
  }
}

function walkSubtree(root) {
  if (!root) return;
  if (root.nodeType === 3) {
    processTextNode(root);
    return;
  }
  if (root.nodeType !== 1 && root.nodeType !== 11) return;

  // Short-circuit protected subtrees immediately (massive perf boost during AI streaming!)
  if (root.nodeType === 1) {
    if (SKIP_TAGS[root.tagName]) return;
    try {
      if (root.matches(ICON_SELECTOR) || root.matches(HARD_SKIP_SELECTOR)) return;
    } catch (_) {}
    processElementAttrs(root);
  }

  var walker = document.createTreeWalker(
    root,
    NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT,
    {
      acceptNode: function (n) {
        if (n.nodeType === 1) {
          if (SKIP_TAGS[n.tagName]) return NodeFilter.FILTER_REJECT;
          try {
            if (n.matches(ICON_SELECTOR) || n.matches(HARD_SKIP_SELECTOR)) {
              return NodeFilter.FILTER_REJECT;
            }
          } catch (_) {}
          return NodeFilter.FILTER_ACCEPT;
        }
        return NodeFilter.FILTER_ACCEPT;
      }
    }
  );

  var cur = walker.nextNode();
  while (cur) {
    if (cur.nodeType === 3) {
      processTextNode(cur);
    } else if (cur.nodeType === 1) {
      processElementAttrs(cur);
    }
    cur = walker.nextNode();
  }
}

// === Native Language Switcher in Settings -> Appearance ===
var SWITCHER_ID = 'agy-ru-i18n-lang-row';

function updateSwitcherButtons(row) {
  if (!row) return;
  var titleEl = row.querySelector('[data-agy-lang-title]');
  var descEl = row.querySelector('[data-agy-lang-desc]');
  var ruBtn = row.querySelector('[data-agy-lang-btn="ru"]');
  var enBtn = row.querySelector('[data-agy-lang-btn="en"]');
  if (titleEl) titleEl.textContent = LANG === 'ru' ? 'Язык интерфейса' : 'Interface Language';
  if (descEl) {
    descEl.textContent = LANG === 'ru'
      ? 'Перевод интерфейса Antigravity на русский язык'
      : 'Translate Antigravity interface to Russian';
  }
  var activeCls = 'px-2.5 py-1 text-xs font-medium rounded-md transition-colors cursor-pointer bg-primary text-primary-foreground';
  var idleCls = 'px-2.5 py-1 text-xs font-medium rounded-md transition-colors cursor-pointer text-muted-foreground hover:text-foreground';
  if (ruBtn) ruBtn.className = LANG === 'ru' ? activeCls : idleCls;
  if (enBtn) enBtn.className = LANG === 'en' ? activeCls : idleCls;
}

function ensureAppearanceLanguageRow() {
  try {
    var existing = document.getElementById(SWITCHER_ID);
    if (existing) {
      updateSwitcherButtons(existing);
      return;
    }
    // Locate the Appearance card (contains "Desktop Mode" / "Режим рабочего стола" or "Theme" / "Тема")
    var cards = document.querySelectorAll('div.rounded-xl.border.divide-y');
    for (var i = 0; i < cards.length; i++) {
      var card = cards[i];
      var txt = card.textContent || '';
      var isAppearanceCard =
        (txt.indexOf('Desktop Mode') !== -1 || txt.indexOf('Режим рабочего стола') !== -1) ||
        ((txt.indexOf('Theme') !== -1 || txt.indexOf('Тема') !== -1) &&
         (txt.indexOf('Contrast') !== -1 || txt.indexOf('Контрастность') !== -1));
      if (!isAppearanceCard) continue;

      var row = document.createElement('div');
      row.id = SWITCHER_ID;
      row.setAttribute('data-agy-i18n-ignore', 'true');
      row.className = 'py-2 px-3 w-full bg-transparent flex justify-between gap-4 items-center';

      var left = document.createElement('div');
      left.className = 'flex-1 flex flex-col gap-0.5';
      var title = document.createElement('span');
      title.setAttribute('data-agy-lang-title', '1');
      title.className = 'text-sm font-medium text-foreground select-none';
      var desc = document.createElement('span');
      desc.setAttribute('data-agy-lang-desc', '1');
      desc.className = 'text-xs text-muted-foreground select-none';
      left.appendChild(title);
      left.appendChild(desc);

      var right = document.createElement('div');
      right.className = 'inline-flex items-center gap-1 p-0.5 rounded-lg border border-border bg-secondary/40 shrink-0';

      var ruBtn = document.createElement('button');
      ruBtn.type = 'button';
      ruBtn.setAttribute('data-agy-lang-btn', 'ru');
      ruBtn.textContent = 'Русский';
      ruBtn.addEventListener('click', function (ev) {
        ev.preventDefault();
        ev.stopPropagation();
        setLang('ru');
      });

      var enBtn = document.createElement('button');
      enBtn.type = 'button';
      enBtn.setAttribute('data-agy-lang-btn', 'en');
      enBtn.textContent = 'English';
      enBtn.addEventListener('click', function (ev) {
        ev.preventDefault();
        ev.stopPropagation();
        setLang('en');
      });

      right.appendChild(ruBtn);
      right.appendChild(enBtn);
      row.appendChild(left);
      row.appendChild(right);
      updateSwitcherButtons(row);
      card.appendChild(row);
      return;
    }
  } catch (_) {}
}

// === Batched MutationObserver ===
var pendingNodes = new Set();
var flushScheduled = false;

function scheduleFlush() {
  if (flushScheduled) return;
  flushScheduled = true;
  var raf = window.requestAnimationFrame || function (fn) { return setTimeout(fn, 16); };
  raf(function () {
    flushScheduled = false;
    var nodes = Array.from(pendingNodes);
    pendingNodes.clear();
    for (var i = 0; i < nodes.length; i++) {
      var n = nodes[i];
      if (n && n.isConnected) {
        walkSubtree(n);
      }
    }
    ensureAppearanceLanguageRow();
  });
}

function setHtmlLang() {
  try {
    if (document.documentElement) {
      document.documentElement.lang = LANG === 'ru' ? 'ru' : 'en';
    }
  } catch (_) {}
}

function rescan() {
  setHtmlLang();
  if (document.body) {
    walkSubtree(document.body);
  }
  ensureAppearanceLanguageRow();
}

function setLang(next) {
  if (next !== 'ru' && next !== 'en') return LANG;
  LANG = next;
  try { localStorage.setItem(STORAGE_KEY, LANG); } catch (_) {}
  rescan();
  return LANG;
}

function install() {
  setHtmlLang();

  var observer = new MutationObserver(function (mutations) {
    for (var i = 0; i < mutations.length; i++) {
      var m = mutations[i];
      if (m.type === 'characterData') {
        if (m.target && !isNodeProtected(m.target)) {
          pendingNodes.add(m.target);
        }
      } else if (m.type === 'attributes') {
        if (m.target && m.target.nodeType === 1) {
          processElementAttrs(m.target);
        }
      } else if (m.type === 'childList') {
        var added = m.addedNodes;
        for (var j = 0; j < added.length; j++) {
          var node = added[j];
          if (node.nodeType === 1) {
            if (!SKIP_TAGS[node.tagName]) {
              pendingNodes.add(node);
            }
          } else if (node.nodeType === 3) {
            if (!isNodeProtected(node)) {
              pendingNodes.add(node);
            }
          }
        }
      }
    }
    if (pendingNodes.size > 0) {
      scheduleFlush();
    }
  });

  function startObserving() {
    if (!document.body) return;
    observer.observe(document.body, {
      subtree: true,
      childList: true,
      characterData: true,
      attributes: true,
      attributeFilter: TRANSLATABLE_ATTRS
    });
    rescan();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', startObserving, { once: true });
  } else {
    startObserving();
  }

  // Extra safety pass right after React initial mount settles
  setTimeout(rescan, 350);
  setTimeout(rescan, 1200);
}

window.__agRuI18n = {
  __installed: true,
  version: '1.0.0',
  getLang: function () { return LANG; },
  setLang: setLang,
  toggle: function () { return setLang(LANG === 'ru' ? 'en' : 'ru'); },
  translate: translateCore,
  rescan: rescan,
  stats: function () {
    return {
      lang: LANG,
      dictSize: Object.keys(EXACT).length,
      rulesCount: RULES.length,
      translatedNodes: stats.translatedNodes,
      translatedAttrs: stats.translatedAttrs
    };
  }
};

install();
try {
  console.info('[AGY ru_i18n] active (lang=' + LANG + ', dict=' + Object.keys(EXACT).length + ', rules=' + RULES.length + ').');
} catch (_) {}

})();
'''


def build(output_path):
    exact_json = json.dumps(EXACT_DICT, ensure_ascii=False, indent=2, sort_keys=True)
    code = JS_TEMPLATE.replace('__EXACT_JSON__', exact_json)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(code)
    print(f"Built {output_path}: {len(code):,} bytes, {len(EXACT_DICT)} exact entries")


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'ru_i18n.js')
    build(out)
