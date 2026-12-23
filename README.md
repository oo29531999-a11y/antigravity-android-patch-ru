<div align="center">

# Antigravity Android — Полный русский патч (`antigravity-android-patch-ru`)

**Полная, безопасная и нативная локализация интерфейса Antigravity для Android на русский язык**

![Platform](https://img.shields.io/badge/Platform-Android%20ARM64-3DDC84?style=flat-square&logo=android&logoColor=white)
![Region](https://img.shields.io/badge/Region-Работает%20из%20России-EF4444?style=flat-square)
![Language](https://img.shields.io/badge/Language-Русский%20%7C%20English-0284C7?style=flat-square)
![Dictionary](https://img.shields.io/badge/UI%20Strings-1%20970%2B%20%7C%20209%20Rules-6366F1?style=flat-square)
![APK Signer](https://img.shields.io/badge/APK%20Signature-v1%20%2B%20v2%20(OpenSSL%203)-10B981?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square)

<br/><br/>

[![Скачать готовый APK v1.0.0](https://img.shields.io/badge/Скачать_готовый_APK-v1.0.0_(99_МБ)-16A34A?style=for-the-badge&logo=android&logoColor=white)](https://github.com/oo29531999-a11y/antigravity-android-patch-ru/releases/download/v1.0.0/Antigravity-Android-RU.apk)

</div>

---

## О проекте

**`antigravity-android-patch-ru`** — это полноценный русификатор веб-интерфейса **Antigravity на Android** (`com.agy`), а также готовый пропатченный APK и автономный набор инструментов для его пересборки без Java/JDK.

> [!IMPORTANT]
> **Пропатчено и работает из России:** готовый файл [`Antigravity-Android-RU.apk`](https://github.com/oo29531999-a11y/antigravity-android-patch-ru/releases/download/v1.0.0/Antigravity-Android-RU.apk) в разделе [Releases](https://github.com/oo29531999-a11y/antigravity-android-patch-ru/releases/tag/v1.0.0) уже содержит **обход региональных ограничений (`region-bypass`)** и **полный русский перевод интерфейса** — работает из России сразу после установки!

Перевод работает на уровне WebView **без модификации основного React-бандла `main.js`**, поддерживает мгновенное переключение между **Русским** и **English** прямо в настройках приложения и строго защищает пользовательский контент, ответы ИИ, код и иконки.

### Ключевые возможности

- **Пропатчен и работает из России**: готовая сборка включает обход региональной блокировки и полностью русифицированный интерфейс из коробки.

- **Полное покрытие интерфейса**: **1 970 точных UI-фраз**, извлечённых из оригинального бандла, + **209 динамических regex-правил** с правильными русскими склонениями числительных (`1 файл / 2 файла / 5 файлов`, `Думал 12 с`, `5 минут назад`, `Вопрос 1 из 3`, `Выполнена команда: ...`).
- **Переключатель языка в настройках**: встроенная нативная строка **«Язык интерфейса» (`Русский` / `English`)** в разделе **Настройки → Внешний вид** с сохранением в `localStorage` и мгновенным переключением без перезагрузки.
- **100% безопасность для React**: перевод изменяет только `TextNode.nodeValue` и UI-атрибуты (`placeholder`, `title`, `aria-label`, `data-placeholder`) на месте, без обёрточных тегов — React Fiber reconciliation никогда не ломается.
- **Защита контента и иконок**: строго исключены сообщения пользователя, ответы и ход мыслей ИИ (`planner-response-text`, `user-input-step`, `.cursor-edit`), содержимое артефактов, `<pre>`/`<code>`, терминал (`.xterm`), диффы, имена файлов и лигатуры шрифта `.google-symbols`.
- **Устойчивость к перезапускам**: CLI-установщик автоматически обходит особенность `CoreInstaller.isWebExtracted()` в Android-приложении, сохраняя патч между холодными запусками.
- **Сборка готового русского APK прямо на телефоне**: встроенные Python-скрипты перепаковывают APK с 4-байтным выравниванием и подписывают его схемами **v1 (JAR + PKCS#7)** и **v2 (APK Signature Scheme v2, RSA-2048 SHA-256)** через системный OpenSSL 3 — за ~3 секунды и без установки JDK.

---

## Скриншоты

<div align="center">

| Главный экран и чат | Меню настроек | Основные настройки |
| :---: | :---: | :---: |
| <img src="docs/screenshots/01_main_screen.png" alt="Главный экран Antigravity на русском" width="240" /> | <img src="docs/screenshots/02_settings_menu.png" alt="Меню настроек на русском" width="240" /> | <img src="docs/screenshots/03_settings_general.png" alt="Основные настройки на русском" width="240" /> |

</div>

---

## Что переведено

| Раздел интерфейса | Покрытие |
|---|---|
| **Боковая панель и навигация** | Диалоги, рабочие области, проекты, worktree, группы, архив, закрепление, сортировка, фильтры, поиск |
| **Поле ввода и чат** | Подсказки (`Спросите что угодно, @ — контекст, / — действия`), вложения, голосовые, очередь сообщений, побочные вопросы |
| **Модели и режимы** | Выбор модели, уровни рассуждений (`Низкий` / `Средний` / `Высокий` / `Сверхвысокий` / `Макс.`), Автономный режим, «Лучший из N», квоты и кредиты |
| **Настройки (все вкладки)** | Основные, Внешний вид, Режим рабочего стола, Аккаунт, Разрешения, Уведомления, Кастомизация, Модели и квоты, Горячие клавиши, Удалённое управление, Эксперименты, Разработчик |
| **Шаги агента и инструменты** | Ход мыслей (`Думал X с`), просмотр/правка/создание файлов, команды терминала, браузер, субагенты, фоновые задачи, автоматизации, MCP, навыки, плагины, хуки |
| **Git, Diff, Артефакты и отладка** | Коммит, Amend, Push, Stage/Unstage, Stacked/Split Diff, PDF/медиа-просмотрщик, отладчик траекторий |

---

## Архитектура

```mermaid
flowchart LR
    A["build_ru_i18n.py<br/>(Словарь + 209 правил)"] --> B["dist/ru_i18n.js<br/>(Самодостаточный патч)"]
    B --> C["Способ 1: Патч на телефоне<br/>(agy-ru install -> theme_sync.js)"]
    B --> D["Способ 2: Сборка APK<br/>(pack_apk.py -> assets/web/)"]
    D --> E["sign_apk.py<br/>(OpenSSL 3: v1 + v2)"]
    E --> F["Готовый подписанный APK"]
```

---

## Быстрая установка (прямо внутри Antigravity на телефоне)

Выполните в терминале Antigravity:

```bash
git clone https://github.com/oo29531999-a11y/antigravity-android-patch-ru.git
bash antigravity-android-patch-ru/install.sh
```

После установки **полностью закройте Antigravity из списка недавних приложений и откройте снова**. Интерфейс сразу загрузится на русском языке.

### Управление через CLI `agy-ru`

После установки в `$PREFIX/bin` доступна команда `agy-ru`:

```bash
agy-ru status      # Проверить статус переводчика и защиту от перезаписи
agy-ru install     # Установить / повторно применить после обновления APK
agy-ru uninstall   # Удалить патч и вернуть оригинальный английский интерфейс
agy-ru rebuild     # Пересобрать ru_i18n.js после правок в build_ru_i18n.py и применить
agy-ru test        # Проверить синтаксис JS, словарь, защиту и отдачу локальным сервером
```

---

## Сборка готового русского APK

Вы можете встроить перевод напрямую в любой APK Antigravity (`assets/web/index.html` + `assets/web/generated/patches/ru_i18n.js`) прямо на телефоне или на Linux/macOS (требуется только Python 3 и OpenSSL 3 `libcrypto.so.3`):

```bash
# 1. Перепаковать и выровнять APK (4-байтное выравнивание ресурсов, 4096-байтное для .so)
python3 tools/pack_apk.py \
  "/storage/emulated/0/Download/antigravity.apk" \
  "dist/ru_i18n.js" \
  "antigravity-ru-unsigned.apk"

# 2. Подписать схемами v1 (JAR + PKCS#7) + v2 (APK Signing Block, RSA-2048 SHA-256)
python3 tools/sign_apk.py \
  "antigravity-ru-unsigned.apk" \
  "/storage/emulated/0/Download/antigravity-ru.apk"

# 3. Удалить временный неподписанный файл
rm -f "antigravity-ru-unsigned.apk"
```

> [!NOTE]
> При первом запуске `sign_apk.py` создаст постоянный ключ `signing_key.pem` и сертификат `signing_cert.der` рядом со скриптом (исключены из Git через `.gitignore`). Поскольку подпись нового APK отличается от оригинала, перед установкой пересобранного APK поверх оригинального нужно предварительно удалить старую версию.

---

## Структура репозитория

```text
antigravity-android-patch-ru/
├── README.md               # Документация проекта
├── CHANGELOG.md            # История изменений
├── LICENSE                 # Лицензия MIT
├── .gitignore              # Исключение ключей, APK и временных файлов
├── install.sh              # Быстрая установка на Android в одну команду
├── bin/
│   └── agy-ru              # CLI-менеджер патча (install / uninstall / rebuild / status / test)
├── src/
│   └── build_ru_i18n.py    # Исходный словарь (1 970 фраз), 209 правил и генератор бандла
├── dist/
│   └── ru_i18n.js          # Готовый собранный WebView-переводчик
└── tools/
    ├── pack_apk.py         # Перепаковщик APK + ZIP-выравнивание
    └── sign_apk.py         # Автономный APK-подписывальщик v1 + v2 на OpenSSL 3
```

---

## Как добавить или исправить перевод

1. Откройте [`src/build_ru_i18n.py`](src/build_ru_i18n.py) и добавьте нужную пару `"English phrase": "Русский перевод"` в `EXACT_DICT` (или regex-правило в `RULES`).
2. Пересоберите бандл:
   ```bash
   python3 src/build_ru_i18n.py dist/ru_i18n.js
   ```
3. Если патч установлен на телефоне, обновите его командой `agy-ru rebuild`.

---

## Частые вопросы (FAQ)

<details>
<summary><b>Как переключить язык обратно на английский?</b></summary>

Откройте **Настройки → Внешний вид → Язык интерфейса** и выберите **English** — интерфейс переключится мгновенно, без перезапуска приложения. Для полного удаления патча выполните `agy-ru uninstall`.
</details>

<details>
<summary><b>Переводчик не портит код, ответы ИИ и иконки?</b></summary>

Нет. Все блоки кода (`<pre>`, `<code>`), терминал (`.xterm`), поля ввода (`[contenteditable="true"]`), ответы и ход мыслей ИИ (`planner-response-text`, `.cursor-edit`), сообщения пользователя (`user-input-step`) и иконки (`.google-symbols`) строго исключены из обработки на уровне DOM-обхода.
</details>

<details>
<summary><b>Что произойдёт после обновления APK Antigravity?</b></summary>

При установке новой версии официального APK ассеты `files/web/` обновятся, а исходники патча в `~/.gemini/ru-i18n/` и утилита `agy-ru` останутся на месте — просто выполните `agy-ru install` и перезапустите приложение.
</details>

---

## Лицензия

Проект распространяется под лицензией [MIT](LICENSE).
