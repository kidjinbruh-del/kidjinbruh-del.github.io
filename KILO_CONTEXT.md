# KILO / рабочая память проекта

Этот файл — концентрированный контекст для продолжения работы без пересказа всей переписки. Читать при каждом новом заходе. Язык общения с пользователем — **русский**. Режим — **Senior Engineer**: сначала проверка, потом правка, потом верификация; если проверка не прошла — вернуться к пункту.

---

## 1. Полные пути (важно)

| Что | Путь |
|---|---|
| **GitHub Pages — сайт** (основной рабочий каталог сайта) | `C:\Users\ebann\Documents\kidjinbruh-del.github.io` |
| **Профильный репозиторий** `kidjinbruh-del` | `C:\Users\ebann\Documents\kidjinbruh-del` |
| Android-приложение «Дуэт» | `C:\Users\ebann\Documents\Default Project\duet-android` |
| NetPulse (текущая ветка, **ЗАМОРОЖЕНА — не трогать**) | `C:\Users\ebann\Documents\Default Project\netpulse-monitor-development` |
| NetPulse/Codex-снапшот `739101d` (**ЗАМОРОЖЕН**) | `C:\Users\ebann\Documents\Default Project\netpulse-gpt-739101d` |
| Android SDK (найден, не стандартный путь) | `C:\Users\ebann\Documents\Default Project\android-build-tools` |
| JDK 17 внутри SDK | `C:\Users\ebann\Documents\Default Project\android-build-tools\jdk-17.0.20.1+1` |
| GitHub CLI | `C:\Users\ebann\AppData\Local\Programs\GitHub CLI\gh.exe` (v2.106.0) |
| Временные клоны/артефакты сессии | `C:\Users\ebann\AppData\Local\Temp\opencode` (можно чистить) |

⚠️ **Запрет пользователя:** работы с NetPulse больше не вести. Все силы — сайт, профиль, Android-приложение.

---

## 2. GitHub-аккаунт и публичность

- Логин: `kidjinbruh-del`; имя профиля: **Пётр** (была опечатка `kidjinbruh-dell`, исправлено через веб UI).
- Bio: «Разработчик на Rust, Python и Kotlin. Local-first инструменты, сетевая безопасность, автоматизация. Заметки и проекты: kidjinbruh-del.github.io»
- Сайт в профиле: `https://kidjinbruh-del.github.io/`
- Профиль **публичный**, 22 публичных репозитория, 6 закреплённых.
- `hireable` не включать — пользователь не ищет работу.
- Токен GitHub хранится в keyring через `gh auth login --with-token`; **никогда не печатать токен в чат/логи**.
- PAT имеет права создавать/удалять репозитории, пушить, редактировать репозитории, **но не имеет права `PATCH /user`** — поля профиля менялись через браузер GitHub.

Закреплённые репозитории (проверено через GraphQL `pinnedItems`):
`netpulse-monitor`, `rfc-garden`, `duet-android`, `twitch-aggregator`, `chronic-notebook-android`, `drevo-yazyka`.

---

## 3. Сайт `kidjinbruh-del.github.io`

### Что где лежит

| Файл | Назначение |
|---|---|
| `index.html` | Главная: LAB, hero, About, Manifest, Lab notes, Selected (4), Archive (14), кнопка «Показать все проекты» |
| `notes/*.html` | Полные тексты заметок (перенесены на сайт) |
| `notes/*.md` | Те же заметки в markdown для AI/исходников |
| `images/*.svg` | Векторные иллюстрации проектов |
| `images/shots/*.png` | Реальные скриншоты (NetPulse, Network Doctor, Mood Diary, Speedmeter) |
| `images/twitch-preview.png` | PNG-график вместо SVG (совместимость с GitHub) |
| `llms.txt` | Машиночитаемый каталог: Person, Skills, ссылки, заметки, проекты со статусами |
| `robots.txt` | Явно разрешены GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, Google-Extended; sitemap |
| `sitemap.xml` | Главная и llms.txt |
| `yandex_157b8b8e0712b001.html` | Файл подтверждения Яндекс.Вебмастера (проверен: 200) |
| `README.md` | Краткое описание репозитория; **без раздела «Для поисковиков и AI»** — пользователь просил убрать |

### Позиционирование

Это **Digital Garden / Lab**, не витрина и не резюме. Бренд `LAB`, подзаголовок: «Здесь я экспериментирую с сетями, ИИ и локальными данными. Всё, что работает, выкладываю в опенсорс». Манифест про local-first. Никаких «CV», «услуг», «ищу работу», «Open to work».

### Статусы проектов

NetPulse — Stable; Curiosity Lab — Experimental; Twitch Aggregator — Archived; WebView Preview — Tool. Остальные тоже помечены.

### Как править и публиковать

```powershell
 cd C:\Users\ebann\Documents\kidjinbruh-del.github.io
 git pull
 # правим файлы
 git add -A
 git commit -m "..."
 git push origin HEAD
 # ждём сборку Pages и проверяем:
 gh api repos/kidjinbruh-del/kidjinbruh-del.github.io/pages/builds/latest --jq .status
 curl.exe -I https://kidjinbruh-del.github.io/
```

Pages собирается ~10–25 сек; пока `building` — старый контент/404. Проверять без query-параметров (`?v=` может давать 404).

Тот же `index.html`/`README.md`/`llms.txt`/`images`/`notes` дублируются в профильном репозитории `C:\Users\ebann\Documents\kidjinbruh-del` — при изменении сайта синхронизировать и там, если меняется контент, видимый в профиле.

---

## 4. Профильный репозиторий `kidjinbruh-del`

- `README.md` — полный профиль: Обо мне, манифест, 3 заметки, избранное, все 18 проектов со статусами и стеком.
- `llms.txt` —machine-readable версия того же для AI.
- `private: false`, description «Лаборатория: заметки и проекты по сетям, AI и local-first», homepage на сайт, topics `lab`, `local-first`, `notes`, `portfolio`, `projects`.
- Прямой доступ без авторизации проверен: `https://github.com/kidjinbruh-del` отдаёт профиль и README.
- GitHub `robots.txt` разрешает обход профиля и AI-краулеров — проблема «не в выдаче» была в индексации/внешних ссылках, не в приватности.

---

## 5. Заметки (Lab notes)

Три заметки, есть и `.md`, и `.html`:

1. `notes/mikrotik-without-api.html` — «Как я парсил MikroTik без API» (stdlib, TLS, BER, read-only).
2. `notes/why-rust-backend.html` — «Почему я выбрал Rust для бэкенда» (IPC, handshake, 8 пиров, heartbeat).
3. `notes/local-first.html` — «Local-first как философия» (SQLite, локальные секреты, без телеметрии).

Карточки на главной ведут на `/notes/*.html` — проверено 200.

---

## 6. Скриншоты в закреплённых репозиториях

В каждый из 6 закреплённых репозиториев загружен `docs/preview.png` (у Twitch сначала был `.svg`, потом заменён на `.png`) и добавлен в начало README:

- `netpulse-monitor` — дашборд NetPulse;
- `rfc-garden` — «сад» протоколов;
- `duet-android` — экран отправки задачи;
- `twitch-aggregator` — PNG-график `TWITCH AGGREGATOR`, создан через System.Drawing (альтернатива — `twitch_png.ps1` в Temp);
- `chronic-notebook-android` — экран измерения;
- `drevo-yazyka` — дерево значений.

 GitHub Pinned-плитки не показывают картинки — превью видно при открытии репозитория.

---

## 7. Android-приложение «Дуэт»

Путь: `C:\Users\ebann\Documents\Default Project\duet-android`.

- Стек: Java 17, Android SDK 34, minSdk 26, Gradle wrapper 8.7, AGP 8.5.2, без Compose и внешних сетевых библиотек.
- Сборка:

```powershell
$sdk='C:\Users\ebann\Documents\Default Project\android-build-tools'
$env:ANDROID_HOME=$sdk; $env:ANDROID_SDK_ROOT=$sdk
$env:JAVA_HOME="$sdk\jdk-17.0.20.1+1"
$env:PATH="$env:JAVA_HOME\bin;$env:PATH"
.\gradlew.bat :app:assembleDebug --no-daemon
```

- APK: `app/build/outputs/apk/debug/app-debug.apk`, дублируется в `apk/Duet-0.2.apk` в репозитории и в Release v0.2.
- Приглашение: компактная ссылка `duet://join/<base64url>`; несёт код, SHA-256 сертификата хоста и адрес хоста; при открытии оба поля заполняются и запускается подключение. Старый формат `duet:v1|...` поддерживается.
- TLS: самоподписанный сертификат в AndroidKeyStore, HMAC-подобный пиннинг по отпечатку; ошибки TLS логируются через `Log.e` и показываются в UI.
- Локальный HTTP-релей `relay/duet_relay.py` — только для доверенной Wi‑Fi.

---

## 8. История решений (коротко)

- `kidjinbruh-del.github.io`: LAB-дизайн, заметки, манифест, статусы, рабочие кнопки, навигация Notes, PNG для Twitch, Yandex-файл.
- Удалены с GitHub и с диска репозитории `proff-tech-site`, `proff-tech-landing`, `proff-tech-parts`, `prom-pfth-site`, `prom-pfth-archive`.
- Очистка диска: освобождено ~37 ГБ (эмулятор, тест-артефакты, кэши, node_modules, AVD, Rust toolchain, кэш обновлений Windows). Свободно ~168 ГБ.
- NetPulse: два коммита (`65ba268`, `700c539`) и отдельный GPT-снапшот; **больше не трогать**.
- Payment/AI image generation: баланс OpenCode Models исчерпан — изображения делаются локально (SVG/System.Drawing), не через `generate_image`.

---

## 9. Чего НЕ делать

1. Не работать с NetPulse — прямой запрет пользователя.
2. Не печатать и не сохранять GitHub-токен в файлы/чат.
3. Не удалять `LICENSE`, `APK`, `Android SDK`, репозитории без явного подтверждения.
4. Не добавлять корпоративные формулировки («резюме», «CV», «услуги», «ищу работу»).
5. Не коммитить `.env`, keystore, `dist/`, `node_modules`, `__pycache__`, `.gradle`, `target`.
6. Не проверять сайт с `?v=` — Pages может ответить 404.

---

## 10. Текущие открытые задачи

- Дождаться подтверждения Яндекс.Вебмастера (файл уже на сайте), затем отправить `sitemap.xml`.
- По желанию — Google Search Console / Bing Webmaster (нужны доступы пользователя).
- Внешние обратные ссылки на сайт (попытка добавить во все README не сработала: скрипт вернул `updated=0`).
- Проверить видимость в живой выдаче, когда поисковики проиндексируют страницу (инструмент websearch сейчас недоступен, HTTP 402).

---

## 11. Быстрые проверки

```powershell
# сайт
curl.exe -I https://kidjinbruh-del.github.io/
curl.exe -I https://kidjinbruh-del.github.io/llms.txt
curl.exe -I https://kidjinbruh-del.github.io/yandex_157b8b8e0712b001.html

# git
git -C C:\Users\ebann\Documents\kidjinbruh-del.github.io status -sb
git -C C:\Users\ebann\Documents\kidjinbruh-del status -sb

# профиль
$gh="$env:LOCALAPPDATA\Programs\GitHub CLI\gh.exe"
& $gh api user --jq '{name,bio,blog,public_repos}'
& $gh api repos/kidjinbruh-del/kidjinbruh-del --jq '{private,description,homepage}'
```


## 12. IndexNow (Bing / Яндекс / Seznam / Naver)
- Ключ: `indexnow-f83a0f279d284c1fbe1a7abc28357fe3.txt` в корне сайта (содержимое = ключ).
- Скрипт: `indexnow_ping.py` — проверяет, что ключ опубликован, и POST-ит список URL на `https://api.indexnow.org/IndexNow`.
- Запуск: `python indexnow_ping.py [optional-url ...]`; без аргументов пингует главную, llms.txt, KILO_CONTEXT.md и три страницы notes.
- Google IndexNow не поддерживает — для него только GSC.
- Новый ключ можно сгенерировать `python setup_indexnow.py` (создаст новый файл, старый удалить вручную).


## 13. Файлы подтверждения поисковиков (НЕ УДАЛЯТЬ)
- `googlec7bc68e238263672.html` — файл GSC, содержимое `google-site-verification: googlec7bc68e238263672.html`, проверен 200.
- Мета-тег Google в `<head>` обеих копий `index.html`: `LGrVccWaK5eJJ42OvEHV3MybCQSRAkmxH_oJ-_lMBlw`, проверен на главной.
- `BingSiteAuth.xml` — файл Bing Webmaster, проверен 200.
- `yandex_157b8b8e0712b001.html` — файл Яндекс.Вебмастера, проверен 200.
- Mail.ru — мета-тег/файл ещё не передан пользователем.


## 14. Диагностика «AI не видит профиль» (04.12.2026)
- GitHub Search API: `search/users?q=kidjinbruh-del` → 1 пользователь; `search/repositories?q=user:kidjinbruh-del` → 24 репозитория.
- Прямой анонимный запрос `https://github.com/kidjinbruh-del` → 200, полный профиль и README.
- DuckDuckGo уже показывает `kidjinbruh-del · GitHub` и репозитории — часть индексов видит.
- Bing: `kidjinbruh-del github` → «There are no results»; `site:github.com/kidjinbruh-del` → мусорные результаты. Это основная причина, почему Bing-поддерживаемые AI не находят профиль.
- Файлы подтверждения GSC/Bing/Яндекс и IndexNow загружены; пользователь должен нажать «Подтвердить» в кабинетах и отправить sitemap (нужен его доступ).
- IndexNow вернул HTTP 202 для 6 URL, но мгновенная индексация не гарантирована.
