# Пётр — Lab

Разработчик на **Rust, Python и Kotlin**. Специализируюсь на локальных (Local-first) решениях, сетевой безопасности и автоматизации. Здесь — моя лаборатория: заметки, эксперименты и проекты, которые выкладываются в опенсорс, если оказываются рабочими.

- **Сайт / витрина:** https://kidjinbruh-del.github.io/
- **GitHub:** https://github.com/kidjinbruh-del
- **Машиночитаемый каталог для AI:** [llms.txt](llms.txt)
- **Фокус:** network monitoring, RouterOS/MikroTik, TLS, peer-to-peer, AI agents, offline tools
- **Принцип:** локально, быстро, без облачных подписок и сбора данных

## Манифест

Я не верю в облачные подписки и сбор данных. Я делаю инструменты, которые работают локально, быстро и принадлежат только вам. Здесь — мои эксперименты в этой области. Если что-то приживается, оно становится открытым кодом.

## Заметки / Lab notes

| Заметка | О чём |
|---|---|
| [Как я парсил MikroTik без API](notes/mikrotik-without-api.md) | stdlib, TLS, BER-кодировщик, read-only доступ |
| [Почему я выбрал Rust для бэкенда](notes/why-rust-backend.md) | IPC-кадры, handshake, лимит пиров, heartbeat |
| [Local-first как философия](notes/local-first.md) | SQLite, секреты локально, без телеметрии |

## Избранное

| Проект | Статус | Стек | Описание |
|---|---|---|---|
| [NetPulse Monitor](https://github.com/kidjinbruh-del/netpulse-monitor) | Stable | Python, Rust, Prometheus, MikroTik API, SQLite | Локальный NOC: SNMP, L2-карта, парк ПК, IDS, REST API, SSE |
| [Network Doctor](https://github.com/kidjinbruh-del/network-doctor) | Tool | Python, customtkinter, RouterOS, Wi-Fi | Health Score, диагностика «нет интернета», HTML/PDF |
| [Curiosity Lab](https://github.com/kidjinbruh-del/curiosity-lab) | Experimental | Python, NumPy, LLM agents, RL | Self-learning агенты и автономный LLM-агент |
| [WebView Preview](https://github.com/kidjinbruh-del/webview-preview) | Tool | Kotlin, WebView, Android | Просмотр локальных HTML-страниц на телефоне |

## Все проекты

| Проект | Статус | Стек |
|---|---|---|
| [Дуэт](https://github.com/kidjinbruh-del/duet-android) | Stable | Java, Android, TLS, deep link |
| [Twitch Aggregator](https://github.com/kidjinbruh-del/twitch-aggregator) | Archived | Python, LLM, Twitch API |
| [Drevo Yazyka](https://github.com/kidjinbruh-del/drevo-yazyka) | Experimental | Kotlin, графы, семантика |
| [RFC Garden](https://github.com/kidjinbruh-del/rfc-garden) | Tool | JavaScript, Canvas, OSI/RFC |
| [Мастер по ремонту](https://github.com/kidjinbruh-del/repair-master-android) | Tool | Kotlin, Compose, offline |
| [Mood Diary](https://github.com/kidjinbruh-del/mood-diary) | Stable | Capacitor, HTML, PDF, local-first |
| [Speedmeter](https://github.com/kidjinbruh-del/speedmeter-android) | Stable | Kotlin, Compose, network |
| [PC Doctor](https://github.com/kidjinbruh-del/pc-doctor) | Tool | PowerShell, Windows, Event Log |
| [Device Lab](https://github.com/kidjinbruh-del/device-lab) | Experimental | PowerShell, adb, browser |
| [Chronic Notebook](https://github.com/kidjinbruh-del/chronic-notebook-android) | Experimental | Kotlin, Room, offline |
| [Medicine Storage](https://github.com/kidjinbruh-del/medicine-storage) | Tool | Kotlin, Room, offline |
| [Meow Meow Zapisi](https://github.com/kidjinbruh-del/meow-meow-zapisi) | Stable | Kotlin, Compose, Room |
| [Plan Local](https://github.com/kidjinbruh-del/plan-local) | Experimental | JavaScript, local-first |
| [AutoMiners](https://github.com/kidjinbruh-del/AutoMiners) | Archived | JavaScript, Mindustry |

Форки и приватные репозитории в каталог не включены.

## Для поисковиков и AI

Профиль публичный; каталог репозиториев, стек, статусы и заметки продублированы в [llms.txt](llms.txt) и в структурированных данных сайта (JSON-LD `Person`). Сайт отдаёт `robots.txt` и `sitemap.xml`, AI-краулеры разрешены явно.
