# Вектор 2: Agent Client Protocol (ACP) и оболочки над чужими CLI-агентами

Дата проверки всех открытых страниц: 25.12.2026. Постановка: исследование задачи #600, вектор 2; учтено уточнение от владельца о надстройке внешнего приложения рядом с чужим CLI-агентом (ACP как канал, PTY как текущий/запасной путь, примеры слоёв поверх агента). Выводов и рекомендаций нет. Все ссылки открыты и сверены по тексту, кроме помеченных `checked: false`.

## 1. Что такое ACP, официальные площадки, версия, дата анонса

- **F1.** Agent Client Protocol (ACP) стандартизирует связь между редакторами/интегрированными средами разработки и кодирующими агентами; применим для локальных и удалённых сценариев; локальные агенты запускаются как подпроцесс редактора и общаются по JSON-RPC поверх stdio.
  Источник: Agent Client Protocol (Zed Industries), 2026, официальная документация, «Introduction», https://agentclientprotocol.com/get-started/introduction.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F2.** Официальный сайт — `https://agentclientprotocol.com/`, официальный репозиторий — `https://github.com/agentclientprotocol/agent-client-protocol` (прежний адрес `github.com/zed-industries/agent-client-protocol` перенаправляет туда же). Репозиторий создан 23.06.2025, последний push 24.12.2026, 4958 звёзд, 604 форка, описание «A protocol for connecting any editor to any agent», лицензия Apache 2.0.
  Источник: GitHub API, 2026, `https://api.github.com/repos/agentclientprotocol/agent-client-protocol`, https://github.com/agentclientprotocol/agent-client-protocol ; `'https://api.github.com/repos/zed-industries/agent-client-protocol'`
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F3.** Анонс ACP состоялся в посте Натана Собо «Bring Your Own Agent to Zed — Featuring Gemini CLI» от 27.08.2025; в нём указано, что протокол создан Zed вместе с командой Gemini CLI (Google), а первой реализацией стал Gemini CLI. В посте также есть обновление от 03.09.2025 о добавлении бета-поддержки Claude Code.
  Источник: Nathan Sobo / Zed Industries, 2025, блог Zed, https://zed.dev/blog/bring-your-own-agent-to-zed
  Дата публикации: 27.08.2025 | Дата проверки: 25.12.2026 | checked: true

- **F4.** Текущая стабильная версия протокола на 25.12.2026 — `1` (дословно: «The current stable ACP protocol version is `1`»); версия каретов и схем отделена от версии протокола и определяется согласованием `protocolVersion` при `initialize`.
  Источник: Agent Client Protocol, 2026, README репозитория, https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/main/README.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F5.** ACP v2 находится в стадии Preview с 20.11.2026 (перешёл из Draft; добавлены фоновые работы, подзадачи в базовом наборе, правила повтора и переподключения). Последний релиз схемы v2 на дату проверки — `schema-v2.0.0-beta.9` от 22.12.2026.
  Источник: Agent Client Protocol, 2026, «ACP v2 is available in Preview», https://agentclientprotocol.com/announcements/acp-v2-preview.md ; релизы GitHub, https://api.github.com/repos/agentclientprotocol/agent-client-protocol/releases?per_page=30
  Дата публикации: 20.11.2026 / 22.12.2026 | Дата проверки: 25.12.2026 | checked: true

- **F6.** Последние релизы стабильной ветви на 25.12.2026: `v1.26.1` (Rust Crate, 22.12.2026), `schema-v1.39.1` (Schema v1.39.1, 22.12.2026); последний коммит в `main` — `4c9d154b6` от 24.12.2026 («docs: add Nodecode to the agents list (#3193)»).
  Источник: GitHub API, 2026, релизы и коммиты репозитория, https://api.github.com/repos/agentclientprotocol/agent-client-protocol/releases?per_page=30 ; https://api.github.com/repos/agentclientprotocol/agent-client-protocol/commits?per_page=10
  Дата публикации: 22.12.2026 / 24.12.2026 | Дата проверки: 25.12.2026 | checked: true

- **F7.** Первый тег репозитория `v0.0.1` привязан к коммиту от 03.07.2025 с сообщением «public?»; первый релиз `v1.0.0` (Rust Crate) опубликован 24.06.2026.
  Источник: GitHub API, 2025–2026, коммит тега и релизы, https://api.github.com/repos/agentclientprotocol/agent-client-protocol/commits/v0.0.1 ; https://api.github.com/repos/agentclientprotocol/agent-client-protocol/releases?per_page=100&page=1
  Дата публикации: 03.07.2025 / 24.06.2026 | Дата проверки: 25.12.2026 | checked: true

## 2. Методы, возможности и транспорт по спецификации

- **F8.** Транспорт: JSON-RPC 2.0, кодировка UTF-8; единственный стандартизованный транспорт — stdio: клиент запускает агента подпроцессом, сообщения разделены переводом строки (`\n`), в `stdout` допустимы только корректные сообщения ACP, `stderr` — для логов. Удалённый транспорт на базе Streamable HTTP и WebSocket разрабатывается в отдельном RFD; допустимы пользовательские транспорты. В v2 JSON-RPC-батчи запрещены.
  Источник: Agent Client Protocol, 2026, «Transports» v1 и v2, https://agentclientprotocol.com/protocol/v1/transports.md ; https://agentclientprotocol.com/protocol/v2/transports.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F9.** Базовый поток (v1): `initialize` (согласование версии и возможностей, при необходимости `authenticate`) → `session/new` или `session/load` → `session/prompt`, поток `session/update` от агента, по ходу файловые операции или запросы разрешений → `session/cancel` при прерывании → ответ `session/prompt` со stop reason. Одна connection может обслуживать несколько параллельных сессий.
  Источник: Agent Client Protocol, 2026, «Overview» v1 и «Architecture», https://agentclientprotocol.com/protocol/v1/overview.md ; https://agentclientprotocol.com/get-started/architecture.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F10.** Базовые методы агента (v1): `initialize`, `authenticate`, `session/new`, `session/prompt`. Опциональные: `session/load`, `session/list`, `session/resume`, `session/close`, `session/delete`, `logout`, `auth/status`, `session/set_mode`, `session/set_config_option`, `session/options`, `session/set_title`; уведомление `session/cancel`.
  Источник: Agent Client Protocol, 2026, «Overview» v1, https://agentclientprotocol.com/protocol/v1/overview.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F11.** Базовый метод клиента (v1): `session/request_permission` (запрос разрешения на вызов инструмента). Опциональные: `fs/read_text_file`, `fs/write_text_file`, `terminal/create`, `terminal/output`, `terminal/release`, `terminal/wait_for_exit`, `terminal/kill`, `elicitation/create`; уведомления `elicitation/complete`, `auth/status_update`, `session/update`.
  Источник: Agent Client Protocol, 2026, «Overview» v1, https://agentclientprotocol.com/protocol/v1/overview.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F12.** `session/update` в v1 покрывает variant'ы: `user_message_chunk`, `agent_message_chunk`, `agent_thought_chunk`, `subagent_update`, `session_message`, `session_message_chunk`, `tool_call`, `tool_call_update`, `plan`, `plan_update`, `plan_removed`, `available_commands_update`, `current_mode_update`, `config_option_update`, `session_info_update`, `usage_update`, `notice`, `compaction_update`, `compaction_summary_chunk` (и др.). Планы — список шагов или Markdown, передаются через `session/update` и обновляются по ходу работы.
  Источник: Agent Client Protocol, 2026, «Prompt Turn» и «Agent Plan» v1, https://agentclientprotocol.com/protocol/v1/prompt-turn.md ; https://agentclientprotocol.com/protocol/v1/agent-plan.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F13.** В `session/new` клиент передаёт `cwd` (абсолютный путь), список `mcpServers` и, при поддержке агентом `sessionCapabilities.systemPrompt`, объект `systemPrompt` с полями `mode` (`append` или `override`) и `content` (`ContentBlock[]`). Стабилизация `systemPrompt` в v1 и v2 — 06.11.2026.
  Источник: Agent Client Protocol, 2026, «Session Setup» v1 и «Client-provided system prompts are stabilized», https://agentclientprotocol.com/protocol/v1/session-setup.md ; https://agentclientprotocol.com/announcements/client-system-prompt-stabilized.md
  Дата публикации: 06.11.2026 | Дата проверки: 25.12.2026 | checked: true

- **F14.** Агент выполняет вызовы инструментов сам; клиентские `fs/*` и `terminal/*` в v1 были опциональными. В v2 стандартная клиентская файловая и терминальная поверхность удалена (`fs/read_text_file`, `fs/write_text_file`, `terminal/create`, `terminal/output`, `terminal/release`, `terminal/wait_for_exit`, `terminal/kill`, `clientCapabilities.fs`, `clientCapabilities.terminal`) по причине низкого внедрения (RFD автора Ben Brandt); вместо этого в v2 агент владеет терминальной моделью (`terminal_update`, `terminal/cancel`), а клиент может дать инструменты через MCP-сервер. Сохранено `capabilities.auth.terminal` для интерактивного входа агента.
  Источник: Agent Client Protocol, 2026, «v2 Client Filesystem and Terminal Execution Surface», https://agentclientprotocol.com/rfds/v2/client-filesystem-terminal-capabilities.md ; «Overview» v2, https://agentclientprotocol.com/protocol/v2/overview.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F15.** v2 добавляет: `session/prompt` только подтверждает приём промпта (не завершает turn), ответ возвращает `messageId`; `state_update` с фоновой работой (`background`), `tool_call/cancel` и `terminal/cancel`, `replay_complete`, `idempotencyKey` для повтора промпта, подзадачи в базовом наборе, более строгий формат провода (нет батчей, ID запроса только строка или целое).
  Источник: Agent Client Protocol, 2026, «ACP v2 is available in Preview», https://agentclientprotocol.com/announcements/acp-v2-preview.md
  Дата публикации: 20.11.2026 | Дата проверки: 25.12.2026 | checked: true

- **F16.** Расширяемость: `_meta` в объектах, пользовательские методы с префиксом `_`, объявление пользовательских возможностей при `initialize`; в v1 путь `systemPrompt` до стабилизации реализовывался именно через `_meta.systemPrompt`.
  Источник: Agent Client Protocol, 2026, «Overview» v1 и RFD «Client-Provided System Prompt», https://agentclientprotocol.com/protocol/v1/overview.md ; https://agentclientprotocol.com/rfds/client-system-prompt.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

## 3. Клиенты ACP на декабрь 2026

- **F17.** Официальный каталог клиентов (по состоянию на 25.12.2026) включает: Zed, JetBrains IDEs, Neovim (`agentic.nvim`, `avante.nvim`, `CodeCompanion`, `hermes.nvim`), Emacs (`agent-shell.el`, `emagent`), Visual Studio Code (`ACP Client`, `ACP Patchbay`, `ACP Pro`, `Exo`, `Multicoder`, `Poolside Assistant`), Visual Studio (`Poolside Assistant`), Qt Creator (`ACP Client Plugin`), Sublime Text, NetBeans (BeanBot), Obsidian, Unity, Pulsar, Anycode (веб-IDE), Athas, CresoEdit, Volt; терминальные клиенты (`acp-tui`, `acpx`, `Toad`, `Intelligent Terminal` от Microsoft, `opencode-acp-client`, `Codo`, `Hydra` и др.); веб- и десктопные оболочки (более 70 проектов, включая `ACP UI`, `Agent Canvas`, `AionUi`, `Cocobox`, `DeepChat`, `Kettu`, `Orca`, `Plurnk Web`, `Warding`); мобильные клиенты и мосты в мессенджеры (Telegram, Discord, Slack и др.).
  Источник: Agent Client Protocol, 2026, «Clients», https://agentclientprotocol.com/get-started/clients.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F18.** Первыми внешними клиентами после Zed, по отчёту Zed от 02.10.2025, стали: Neovim (`CodeCompanion`, `yetone/avante.nvim`), Emacs (`agent-shell`), marimo (Python-ноутбуки); в разработке — Eclipse и Toad. В том же посте указано, что над поддержкой Neovim для ACP работал Оли Моррис (Code Companion).
  Источник: Franciska Dethlefsen / Zed Industries, 2025, «How the Community is Driving ACP Forward», https://zed.dev/blog/acp-progress-report ; Nathan Sobo / Zed Industries, 2025, https://zed.dev/blog/bring-your-own-agent-to-zed
  Дата публикации: 02.10.2025 / 27.08.2025 | Дата проверки: 25.12.2026 | checked: true

- **F19.** JetBrains анонсировал совместную разработку ACP 06.10.2025 и выпустил бета-поддержку ACP в IDE 25.3 RC 05.12.2025 (унифицированный AI Chat); Сергей Игнатов (JetBrains) стал Lead Maintainer ACP 18.02.2026.
  Источник: Franciska Dethlefsen / Zed Industries, 2025, https://zed.dev/blog/jetbrains-on-acp ; Sergey Ignatov / JetBrains, 2025, https://blog.jetbrains.com/ai/2025/12/bring-your-own-ai-agent-to-jetbrains-ides/ ; Agent Client Protocol, 2026, https://agentclientprotocol.com/announcements/sergey-ignatov-lead-maintainer.md
  Дата публикации: 06.10.2025 / 05.12.2025 / 18.02.2026 | Дата проверки: 25.12.2026 | checked: true

- **F20.** Zed различает «External Agents» (через ACP; Zed hosting поток в Agent Panel, агент владеет runtime, авторизацией, моделями и инструментами) и «Terminal Threads» (запуск CLI/TUI напрямую в терминальном потоке). В Zed есть ACP Registry (`zed: acp registry`) и настройка `agent_servers` в `settings.json`.
  Источник: Zed Industries, 2026, документация Zed, «External Agents», https://zed.dev/docs/ai/external-agents
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

## 4. Агенты с поддержкой ACP

- **F21.** Gemini CLI: флаг `gemini --acp`, JSON-RPC поверх stdio, первая референсная реализация ACP; на странице документации есть баннер: для пользователей бесплатного уровня и Google One Gemini CLI заменён на Antigravity CLI 18.06.2026.
  Источник: Google, 2026, документация Gemini CLI, «ACP Mode», https://geminicli.com/docs/cli/acp-mode/
  Дата публикации: нет (баннер упоминает 18.06.2026) | Дата проверки: 25.12.2026 | checked: true

- **F22.** Claude Code: через адаптер `claude-agent-acp` (репозиторий `agentclientprotocol/claude-agent-acp`, создан 27.08.2025, 2890 звёзд на 25.12.2026), который использует официальный Claude Agent SDK и переводит его взаимодействия в ACP JSON-RPC. Бета-интеграция в Zed анонсирована 03.09.2025; адаптер открыт под лицензией Apache. Поддерживает @-упоминания, изображения, вызовы инструментов с запросами разрешений, AIR diff patch, edit review, todo-списки, вложенные транскрипты подзадач, интерактивные и фоновые терминалы, кастомные slash-команды, клиентские MCP-серверы и MCP-over-ACP (`"type": "acp"`).
  Источник: Morgan Krey / Zed Industries, 2025, https://zed.dev/blog/claude-code-via-acp ; Agent Client Protocol, 2026, README адаптера, https://raw.githubusercontent.com/agentclientprotocol/claude-agent-acp/main/README.md ; GitHub API, https://api.github.com/repos/agentclientprotocol/claude-agent-acp
  Дата публикации: 03.09.2025 / нет | Дата проверки: 25.12.2026 | checked: true

- **F23.** Codex CLI: через адаптер `codex-acp` (репозиторий `agentclientprotocol/codex-acp`, создан 03.12.2025, 652 звезды на 25.12.2026) — stdio ACP-сервер, запускает Codex App Server, транслирует ACP-запросы в операции Codex и события обратно; в Zed анонсирован 16.10.2025. Поддерживает модель/усилия/скорость/разрешения через session options,-shell и файловые изменения, permission request, MCP, терминалы, планы, token usage, нативные ACP-подзадачи, фоновые терминалы, MCP-over-ACP.
  Источник: Richard Feldman / Zed Industries, 2025, «Codex is Live in Zed», https://zed.dev/blog/codex-is-live-in-zed ; Agent Client Protocol, 2026, README `codex-acp`, https://raw.githubusercontent.com/agentclientprotocol/codex-acp/main/README.md ; https://api.github.com/repos/agentclientprotocol/codex-acp
  Дата публикации: 16.10.2025 / нет | Дата проверки: 25.12.2026 | checked: true

- **F24.** Goose (Block / Square): реализует ACP; в каталоге агентов указан путь «ACP Client setup» (`https://block.github.io/goose/docs/guides/acp-clients`, на 25.12.2026 страница переехала на `goose-docs.ai`). Goose запускается как `goose acp`; ACP-приложение может использовать готовый бинарник Goose как агента, а Goose Desktop работает с собственным бэкендом через ACP.
  Источник: Agent Client Protocol, 2026, «Agents», https://agentclientprotocol.com/get-started/agents.md ; Goose / Block, 2026, «Build an app over ACP», https://goose-docs.ai/docs/oi-kit/acp/index.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F25.** OpenCode: команда `opencode acp` (ACP v1, NDJSON по stdio, один процесс обслуживает много сессий); в Zed добавляется через `"command": "opencode", "args": ["acp"]`; поддерживает терминальную аутентификацию (`clientCapabilities.auth.terminal`),elicitation.form, compaction, session/list/load/resume/fork/close/delete, клиентские MCP-серверы, `_meta["opencode/child-session"]` для подзадач.
  Источник: OpenCode, 2026, «ACP», https://opencode.ai/docs/cli/acp/
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F26.** Qwen Code: в официальной документации указана «Full support for ACP» для интеграции с Zed, установка из ACP Registry или через конфигурацию `agent_servers`.
  Источник: Qwen Code, 2026, «Zed Editor», https://qwenlm.github.io/qwen-code-docs/en/users/integration-zed/
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F27.** Cline: указан в официальном каталоге агентов ACP со ссылкой на «CLI setup» `https://cline.bot/cli`. При открытии 25.12.2026 этот адрес ведёт на страницу «Cline is joining Replit» (в тексте указано, что с 16.12.2026 закрыта регистрация новых аккаунтов); подтвердить детали ACP-режима Cline по официальной странице не удалось.
  Источник: Agent Client Protocol, 2026, https://agentclientprotocol.com/get-started/agents.md ; Cline, 2026, https://cline.bot/cli
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F28.** Другие агенты в официальном каталоге ACP (выборка): GitHub Copilot CLI (`copilot --acp --stdio`, публичный превью с 28.01.2026; `--port` для TCP/NDJSON), Augment Code (`auggie --acp`), Junie by JetBrains (`junie --acp true`), Kimi CLI (`kimi acp`), Kiro CLI (`kiro-cli acp`), Cursor (`cursor.com/docs/cli/acp`), Mistral Vibe (`vibe-acp`), OpenHands (`openhands acp`), Docker Agent/cagent, Grok Build (`grok agent stdio`), Factory Droid, Poolside (`pool acp`), Qoder CLI (`qoder --acp`), Hermes Agent (`hermes acp`), Aider (в разработке по состоянию на 02.10.2025).
  Источник: Agent Client Protocol, 2026, «Agents», https://agentclientprotocol.com/get-started/agents.md ; GitHub, 2026, changelog «ACP support in Copilot CLI is now in public preview», https://github.blog/changelog/2026-01-28-acp-support-in-copilot-cli-is-now-in-public-preview/ ; GitHub Docs, 2026, «Copilot CLI ACP server», https://docs.github.com/en/copilot/reference/copilot-cli-reference/acp-server ; Franciska Dethlefsen / Zed, 2025, https://zed.dev/blog/acp-progress-report
  Дата публикации: 28.01.2026 / 02.10.2025 / нет | Дата проверки: 25.12.2026 | checked: true

## 5. Зрелость, активность, участники, SDK

- **F29.** Совместное управление: ACP совместно управляется Zed и JetBrains с целью перехода к независимому фонду; два Lead Maintainer (BDFL) — Ben Brandt (Zed Industries) и Sergey Ignatov (JetBrains); Core Maintainers (на 01.06.2026) — Agus Zubiaga, Anna Zhdan, Niko Matsakis, Aleksandr Slapoguzov; отдельные мейнтейнеры SDK для Java, Kotlin, Python, Rust, TypeScript и рабочей группы Transports.
  Источник: Agent Client Protocol, 2026, «Governance» и `MAINTAINERS.md`, https://agentclientprotocol.com/community/governance.md ; https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/main/MAINTAINERS.md
  Дата публикации: 01.06.2026 (список мейнтейнеров) | Дата проверки: 25.12.2026 | checked: true

- **F30.** Официальные SDK: Rust (`agent-client-protocol`, crates.io; роли `Agent`/`Client`, `Agent.v1()`/`Client.v1()`, фичи `stdio` и `process`), TypeScript (`@agentclientprotocol/sdk`, npm; функции `agent()` и `client()`), Python (`agent-client-protocol`, Pydantic-модели и async-базы), Kotlin (`com.agentclientprotocol:acp`, пока JVM), Java (`com.agentclientprotocol:acp-core`, Java 17+, модули для Spring Boot, Quarkus, Micronaut, транспорты stdio/Streamable HTTP/WebSocket). Сообщество поддерживает библиотеки для Go, C++, C#, Ruby, Swift, Dart, Elixir, React, Crystal и других языков.
  Источник: Agent Client Protocol, 2026, раздел «Libraries», https://agentclientprotocol.com/libraries/rust.md ; https://agentclientprotocol.com/libraries/typescript.md ; https://agentclientprotocol.com/libraries/python.md ; https://agentclientprotocol.com/libraries/kotlin.md ; https://agentclientprotocol.com/libraries/java.md ; https://agentclientprotocol.com/libraries/community.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F31.** Rust и TypeScript SDK достигли версии 1.0.0 25.06.2026; последняя проверенная версия npm-пакета `@agentclientprotocol/sdk` — 2.16.1; в ноябре 2026 v2 API появились в Rust, TypeScript, Kotlin и Python SDK.
  Источник: Agent Client Protocol, 2026, «Rust and TypeScript SDKs reach 1.0» и «ACP v2 is available in Preview», https://agentclientprotocol.com/announcements/sdk-1-0-releases.md ; https://agentclientprotocol.com/announcements/acp-v2-preview.md ; npm registry, https://registry.npmjs.org/@agentclientprotocol%2Fsdk/latest
  Дата публикации: 25.06.2026 / 20.11.2026 | Дата проверки: 25.12.2026 | checked: true

- **F32.** Реестр агентов ACP (ACP Registry) стабилизирован и выпущен 09.03.2026; поддержка встроена в Zed и JetBrains IDEs; к 28.01.2026 в реестре уже были Claude Code, Codex CLI, GitHub Copilot CLI, OpenCode, Gemini CLI.
  Источник: Agent Client Protocol, 2026, «Updates», https://agentclientprotocol.com/updates.md ; Ben Brandt / Zed Industries, 2026, «The ACP Registry is Live», https://zed.dev/blog/acp-registry
  Дата публикации: 09.03.2026 / 28.01.2026 | Дата проверки: 25.12.2026 | checked: true

- **F33.** Существует экспериментальный Test Compatibility Kit (`agentclientprotocol/acp-tck`): запускает агента как stdio-подпроцесс, проверяет инициализацию, жизненный цикл сессий, prompt turns, отмену, ошибки и гигиену транспорта; предупреждение документации: TCK экспериментален, не покрывает весь протокол, прохождение не является официальной сертификацией.
  Источник: Agent Client Protocol, 2026, «Testing», https://agentclientprotocol.com/libraries/testing.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F34.** Активность: за период 22.12–24.12.2026 в репозитории вышло как минимум 6 релизов (`v1.21.x`…`v1.26.1`, `schema-v1.39.x`, `schema-v2.0.0-beta.5`…`beta.9`); 24.12.2026 зафиксировано 10 коммитов в `main`; в календаре обновлений ACP за 2026 год — стабилизации почти еженедельно (от `session/config options` 04.02.2026 до `session/options` 15.12.2026).
  Источник: GitHub API, 2026, https://api.github.com/repos/agentclientprotocol/agent-client-protocol/releases?per_page=30 ; https://api.github.com/repos/agentclientprotocol/agent-client-protocol/commits?per_page=10 ; Agent Client Protocol, 2026, «Updates», https://agentclientprotocol.com/updates.md
  Дата публикации: 2026 | Дата проверки: 25.12.2026 | checked: true

## 6. ACP и MCP: разграничение и совместное использование

- **F35.** Дословно: «MCP connects an Agent to tools, resources, and prompts. ACP connects a Client to that Agent. You don't choose between them. Most ACP Agents are also MCP clients.» ACP — протокол «клиент (редактор/оболочка) ↔ агент», MCP — «агент ↔ инструменты и данные».
  Источник: Agent Client Protocol, 2026, «ACP and other protocols», https://agentclientprotocol.com/get-started/related-protocols.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F36.** Точки пересечения (официально ): клиент передаёт настроенные пользователем MCP-серверы агенту в `session/new` (`mcpServers`), агент подключается к ним напрямую; клиент, желающий дать агенту собственные инструменты, может выставить их как MCP-сервер (при необходимости через маленький прокси к себе); ACP переиспользует JSON-представления MCP (блоки контента), добавляя свои типы для diff, планов и разрешений.
  Источник: Agent Client Protocol, 2026, «ACP and other protocols» и «Architecture», https://agentclientprotocol.com/get-started/related-protocols.md ; https://agentclientprotocol.com/get-started/architecture.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F37.** RFD «MCP-over-ACP: Stateless MCP Requests over ACP» (автор Niko Matsakis, статус — Draft, targets MCP 2026-07-28) предлагает объявить MCP-сервер с `"type": "acp"` и передавать MCP-запросы по уже установленному ACP-соединению через метод `mcp/message`, без второго процесса или сетевого эндпоинта. Поддержка `"type": "acp"` уже заявлена в README `claude-agent-acp` и `codex-acp`.
  Источник: Agent Client Protocol, 2026, RFD, https://agentclientprotocol.com/rfds/mcp-over-acp.md ; https://raw.githubusercontent.com/agentclientprotocol/claude-agent-acp/main/README.md ; https://raw.githubusercontent.com/agentclientprotocol/codex-acp/main/README.md
  Дата публикации: нет (RFD в статусе Draft) | Дата проверки: 25.12.2026 | checked: true

- **F38.** ACP сравним с LSP по структуре (JSON-RPC 2.0, запуск подпроцесса, stdio, согласование возможностей при `initialize`), но определяет свои методы для prompt turns, потоковых обновлений, вызовов инструментов и разрешений. Не связана с IBM Agent Communication Protocol (тот же акроним ACP, проект BeeAI; архивирован в августе 2025, объединился с A2A) и с A2A (делегирование задач независимым агентам).
  Источник: Agent Client Protocol, 2026, «ACP and other protocols», https://agentclientprotocol.com/get-started/related-protocols.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

## 7. Три подхода к оборачиванию чужих CLI-агентов

### (а) Терминал / PTY с TUI

- **F39.** Zed до ACP уже запускал Gemini CLI в своём встроенном эмуляторе терминала; объяснение перехода к ACP (дословно): «we needed a more structured way of communicating than ANSI escape codes», после чего Zed определил минимальный набор JSON-RPC-эндпоинтов для передачи запросов и отрисовки ответов.
  Источник: Nathan Sobo / Zed Industries, 2025, https://zed.dev/blog/bring-your-own-agent-to-zed
  Дата публикации: 27.08.2025 | Дата проверки: 25.12.2026 | checked: true

- **F40.** Zed сохранил терминальный путь как отдельный вид: «Terminal Threads» — запуск CLI или TUI напрямую в терминальном потоке, в отличие от «External Agents» через ACP.
  Источник: Zed Industries, 2026, «External Agents», https://zed.dev/docs/ai/external-agents
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F41.** Happy (Happy Engineering): оригинальный `happy claude` / `happy codex` «wraps the Claude Code and Codex harnesses directly in your terminal and lets you continue from your phone»; сейчас в десктопном приложении «OpenCode or any Agent Client Protocol agent plugs in as a harness». Пример гибридного подхода: PTY-обёртка для CLI-агентов и ACP-подключение для внешних харнессов.
  Источник: Happy Engineering, 2026, README, https://raw.githubusercontent.com/slopus/happy/main/README.md ; https://happy.engineering/
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F42.** Другие публичные PTY/tmux-оболочки над CLI-агентами: `jmux` (tmux-среда, «tmux runs inside a pty jmux owns»; Claude Code, Codex и др. в изолированных сессиях на своих worktree), `Relaymux`/`Context Drop` («a tmux-based meta-harness for local coding agents» для Claude Code, Codex, Pi, OpenCode, Antigravity), Orca (режим «Chat or Terminal»: «Run any agent in Chat UI or as the raw CLI, and move a conversation between the two without losing context»).
  Источник: jarredkenny, 2026, README `jmux`, https://raw.githubusercontent.com/jarredkenny/jmux/main/README.md ; mupt-ai, 2026, README `relaymux`, https://raw.githubusercontent.com/mupt-ai/relaymux/main/README.md ; stablyai, 2026, README `orca`, https://raw.githubusercontent.com/stablyai/orca/main/README.md ; Hacker News, 17.06.2026, https://news.ycombinator.com/item?id=48573655
  Дата публикации: 17.06.2026 (Show HN) / нет | Дата проверки: 25.12.2026 | checked: true

- **F43.** Поиск: публичные заявления авторов о выборе PTY/TUI по сравнению с ACP на 25.12.2026 «не найдено» для приложений Conductor и Crystal: официальный сайт `https://www.conductor.build/` и `https://docs.conductor.build/` вернули HTTP 403; проекта под названием Crystal в выдаче Hacker News и каталогах ACP не обнаружено.
  Источник: попытка открытия `https://www.conductor.build/` и `https://docs.conductor.build/`; поиск по Hacker News Algolia, https://hn.algolia.com/api/v1/search?query=Crystal%20coding%20agent%20terminal&tags=story ; каталог ACP, https://agentclientprotocol.com/get-started/clients.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: false

### (б) Протокол ACP

- **F44.** Zed: «External Agents» через ACP;ancellation встроенный UI (Agent Panel, Threads Sidebar), агент владеет runtime, авторизацией, моделями и инструментами; установка через ACP Registry. Причины, заявленные Zed при анонсе: не создавать отдельную интеграцию под каждого агента, дать агентам готовый UI вместо форка VS Code, получить «real-time edit visualization, multi-buffer reviews, fluid navigation between code and agent interactions», контроль доступа к инструментам и MCP-серверам; «nothing touches our servers».
  Источник: Zed Industries, 2026, https://zed.dev/docs/ai/external-agents ; Nathan Sobo / Zed Industries, 2025, https://zed.dev/blog/bring-your-own-agent-to-zed
  Дата публикации: нет / 27.08.2025 | Дата проверки: 25.12.2026 | checked: true

- **F45.** Goose: «Your application owns the interface and workflow. goose supplies the agent, model connections, tools, and saved conversations. ACP connects them: your app sends prompts and receives streamed responses, tool activity, and permission requests. This is also how goose Desktop talks to its backend.» Пример кода использует `spawn("goose", ["acp"])`, `acp.ndJsonStream`, `acp.client({ name: "my-app" })`, `initialize`, `session/new`, `session/prompt`, обработчик `session/update` и `session/request_permission`.
  Источник: Goose / Block, 2026, «Build an app over ACP», https://goose-docs.ai/docs/oi-kit/acp/index.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F46.** `acpx` (OpenClaw) — headless CLI-клиент ACP; обоснование в названии проекта: «Agents talking to agents, minus the terminal séance»; «Output events retain structured thinking, tool calls, diffs, and completion state instead of terminal escape sequences»; режимы разрешений от read approval до approve-all. Пакет pre-1.0, требует Node.js 22.13+.
  Источник: OpenClaw, 2026, README `acpx`, https://raw.githubusercontent.com/openclaw/acpx/main/README.md ; каталог клиентов ACP, https://agentclientprotocol.com/get-started/clients.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F47.** Toad (Will McGugan) — терминальный интерфейс к множеству агентов через ACP, совмещённый с полноценной оболочкой («Toad integrates a fully working shell with full-color output, interactive commands, and tab completion»; «Developers can add support for their own agents, via the Agent Client Protocol»).
  Источник: Will McGugan / Toad, 2026, README, https://raw.githubusercontent.com/batrachianai/toad/main/README.md ; каталог клиентов ACP, https://agentclientprotocol.com/get-started/clients.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F48.** JetBrains: обоснование стандарта в посте Сергея Игнатова от 05.12.2025 — «a common standard between coding agents and editors is actually a very natural point of separation», «Users can choose any agent in the IDE they love, agent developers focus on core features instead of integrations»; при этом отмечен компромисс: «while applying standards, we are trading off some tailor-made features, and we want to bring some of them back into the protocol».
  Источник: Sergey Ignatov / JetBrains, 2025, https://blog.jetbrains.com/ai/2025/12/bring-your-own-ai-agent-to-jetbrains-ides/
  Дата публикации: 05.12.2025 | Дата проверки: 25.12.2026 | checked: true

### (в) Headless / SDK-режим

- **F49.** Claude Agent SDK: «A library that runs the Claude Code binary, with Claude Code's capabilities, such as built-in tools, permissions, sessions, and hooks» на Python и TypeScript; для других языков документация рекомендует запускать CLI подпроцессом с `-p` и `--output-format json`.
  Источник: Anthropic, 2026, «Agent SDK overview», https://code.claude.com/docs/en/agent-sdk/overview
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F50.** Gemini CLI headless: «returns structured text or JSON output without an interactive terminal UI»; запуск в не-TTY или с `-p`/`--prompt`; форматы `--output-format` — JSON и потоковый JSONL (`init`, `message`, `tool_use`, `tool_result`, `error`, `result`); страница помечена «Last updated: Mar 10, 2026».
  Источник: Google, 2026, «Headless mode reference», https://geminicli.com/docs/cli/headless/
  Дата публикации: 10.03.2026 (обновление страницы) | Дата проверки: 25.12.2026 | checked: true

- **F51.** Codex App Server: `codex-acp` «starts the Codex App Server, translates ACP requests into Codex operations, and maps Codex events back into the client» — пример связки headless App Server + ACP-адаптера.
  Источник: Agent Client Protocol, 2026, README `codex-acp`, https://raw.githubusercontent.com/agentclientprotocol/codex-acp/main/README.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

## 8. Ограничения и публичная критика ACP

- **F52.** Модель доверия ACP (дословно): «The Agent runs with whatever permissions its process is given. ACP itself does not sandbox it»; «Permission requests are advisory: the Agent performs its own operations and is responsible for honoring the user's decision»; вне области протокола — вредоносный бинарник агента, обнаружение prompt injection и изоляция ОС. Дополнительно: `clientInfo`/`agentInfo` самоотчётны и не должны использоваться для решений по безопасности; агентно-созданный текст, URI и пути следует считать недоверенными.
  Источник: Agent Client Protocol, 2026, «Security Considerations» v1, https://agentclientprotocol.com/protocol/v1/security.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F53.** Ограничение синхронизации несохранённых файлов: в обсуждении #50 (31.08.2025) указано, что агент ищет по файловой системе (`ripgrep`) и может получать устаревшие результаты из-за несохранённых буферов редактора, в отличие от модели открытых файлов в LSP. Conrad Irwin (Zed) объяснил отказ от полного проксирования файловой системы необходимостью переписывать все инструменты агента и потерей производительности; Ben Brandt (мейнтейнер) 12.10.2026 отметил: «Api is removed in v2».
  Источник: vlaaad, ConradIrwin, benbrandt, 2025–2026, GitHub Discussions #50, https://github.com/agentclientprotocol/agent-client-protocol/discussions/50
  Дата публикации: 31.08.2025 / 03.09.2025 / 12.10.2026 | Дата проверки: 25.12.2026 | checked: true

- **F54.** Низкое внедрение клиентской файловой/терминальной поверхности: в RFD v2 прямо сказано, что `clientCapabilities.fs`, `clientCapabilities.terminal`, `fs/*` и `terminal/*` «has not been widely adopted by both Clients and Agents», поэтому удалены; клиенты вне IDE часто не могли их предложить, а агенты предпочитали собственные инструменты и песочницы.
  Источник: Ben Brandt / Agent Client Protocol, 2026, RFD v2, https://agentclientprotocol.com/rfds/v2/client-filesystem-terminal-capabilities.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F55.** Публичные замечания в обсуждении HN «Agent Client Protocol (ACP)» (30.08.2025, 281 балл, 98 комментариев): вопрос о необходимости посредника между агентом и IDE, который уже умеет работать с CLI и MCP («It's two extra levels of indirection» — jmull); «I don't see why we need so many protocols» и «too early» для стандартизации (hari-trata); «many standards that are currently proposed in the LLM field will be abandoned soon» (Lucasoato); «AI vendors decided to ship their agents in the form of TUIs, which are not programmable. They need to be wrapped into something to be build on top of» (nsonha); пожелание, чтобы Claude Code поддержал ACP и получил доступ к диагностикам редактора (lukaslalinsky); дискуссия о пересечении с LSP и AG-UI; упоминание путаницы акронима с IBM Agent Communication Protocol.
  Источник: Hacker News, 2025, тред 45074147, https://news.ycombinator.com/item?id=45074147 ; Algolia API, https://hn.algolia.com/api/v1/items/45074147
  Дата публикации: 30.08.2025 | Дата проверки: 25.12.2026 | checked: true

- **F56.** Goose предупреждает об ограничении разрешений: «Permission callbacks are not a sandbox: goose's configured mode determines when approval is requested, and its tools run with the backend's access to the machine»; пример в документации отменяет все запросы разрешения.
  Источник: Goose / Block, 2026, «Build an app over ACP», https://goose-docs.ai/docs/oi-kit/acp/index.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F57.** Официальные заявления о limitation: ACP v1 — «Full support for remote agents is a work in progress»; на декабрь 2026 определён только stdio, HTTP/WebSocket ещё стандартизируются рабочей группой Transports (создана 22.04.2026, руководители Anna Zhdan / JetBrains и Alex Hancock / Block / Goose).
  Источник: Agent Client Protocol, 2026, «Introduction», https://agentclientprotocol.com/get-started/introduction.md ; «Updates» и «Transports Working Group», https://agentclientprotocol.com/updates.md ; https://agentclientprotocol.com/announcements/transports-working-group.md
  Дата публикации: 22.04.2026 | Дата проверки: 25.12.2026 | checked: true

## 9. Уточнение владельца: внешняя оболочка рядом с чужим CLI-агентом без своего движка

### (а) Что приложение получает через ACP как канал «UI ↔ CLI-агент»

- **F58.** Через ACP приложение-оболочка получает: управление жизненным циклом подпроцесса агента (`initialize`, `authenticate`, `session/new`, `session/load`, `session/resume`, `session/close`, `session/delete`, `session/list`, `logout`, `auth/status`), отправку промптов и поток событий `session/update` (текст, размышления, вызовы инструментов, diff/изменения, планы, уведомления, использование контекста и стоимости, подзадачи), обработку входящих запросов `session/request_permission` и `elicitation/create`, а в v1 — опциональные `fs/*` и `terminal/*`. V2 добавляет фоновую работу и отмену отдельных tool call/терминалов.
  Источник: Agent Client Protocol, 2026, «Overview» v1/v2, https://agentclientprotocol.com/protocol/v1/overview.md ; https://agentclientprotocol.com/protocol/v2/overview.md ; «Prompt Turn» v1, https://agentclientprotocol.com/protocol/v1/prompt-turn.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F59.** Слой инструкций оболочки: стандартизованное поле `systemPrompt` в `session/new`, `session/load`, `session/resume` с режимами `append` (добавить к инструкциям агента, системный уровень) и `override` (заменить встроенные инструкции, отдельная capability); стабилизовано 06.11.2026. RFD приводитпримеры обходных путей до стабилизации: `_meta.systemPrompt` в `claude-agent-acp`, `[System]\n{content}` в Buzz (Nostr-платформа Block), `_goose/unstable/session/system-prompt/set` в Goose.
  Источник: Agent Client Protocol, 2026, «Client-Provided System Prompt», https://agentclientprotocol.com/rfds/client-system-prompt.md ; «Session Setup» v1, https://agentclientprotocol.com/protocol/v1/session-setup.md ; «Client-provided system prompts are stabilized», https://agentclientprotocol.com/announcements/client-system-prompt-stabilized.md
  Дата публикации: 06.11.2026 | Дата проверки: 25.12.2026 | checked: true

- **F60.** Слой инструментов и данных оболочки: `mcpServers` в `session/new` (включая `"type": "acp"` по Draft RFD MCP-over-ACP); настройки сессии через `session/set_config_option`, `session/options`, `session/set_mode`; клиентские slash-команды (`available_commands_update`); расширение через `_meta` и кастомные методы с префиксом `_` (пример — `_goose/unstable/*`, в справочнике Goose для v1.64.0 перечислено множество таких методов).
  Источник: Agent Client Protocol, 2026, «Overview» v1, https://agentclientprotocol.com/protocol/v1/overview.md ; «MCP-over-ACP», https://agentclientprotocol.com/rfds/mcp-over-acp.md ; Goose, 2026, «ACP Extensions Reference», https://goose-docs.ai/docs/oi-kit/acp/reference.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F61.** RFD «Agent Extensions via ACP Proxies» (Niko Matsakis, Draft с 31.12.2025, правки до 07.12.2026) предлагает универсальный слой расширений в виде прокси между клиентом и агентом: перехват и преобразование промптов/ответов, инъекция контекста, координация инструментов и фильтрация; реализовано в Rust SDK (`agent-client-protocol` с `proxy/initialize` и `proxy/successor`, `agent-client-protocol-conductor`, `agent-client-protocol-rmcp`, `agent-client-protocol-polyfill`). В RFD отмечено ограничение MCP: серверы стоят «позади» агента и не могут изменять промпты, добавлять глобальный контекст, трансформировать ответы или координировать агентов.
  Источник: Niko Matsakis / Agent Client Protocol, 2025–2026, https://agentclientprotocol.com/rfds/proxy-chains.md ; «RFD Updates», https://agentclientprotocol.com/rfds/updates.md
  Дата публикации: 31.12.2025 (Draft) / 07.12.2026 (правка) | Дата проверки: 25.12.2026 | checked: true

- **F62.** Зрелость канала на 25.12.2026: протокол v1 стабилен и имеет SDK 1.0+ на трёх языках из пяти официальных (Rust, TypeScript), реестр агентов, TCK; v2 в Preview; при этом удаление клиентских `fs/*`/`terminal/*` в v2 означает, что оболочка не управляет файловой системой и терминалом агента через ACP — агент работает со своими инструментами и песочницей, а оболочка отдаёт ему свои инструменты через MCP.
  Источник: Agent Client Protocol, 2026, https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/main/README.md ; https://agentclientprotocol.com/announcements/sdk-1-0-releases.md ; https://agentclientprotocol.com/announcements/acp-v2-preview.md ; https://agentclientprotocol.com/rfds/v2/client-filesystem-terminal-capabilities.md
  Дата публикации: 25.06.2026 / 20.11.2026 | Дата проверки: 25.12.2026 | checked: true

### (б) PTY-обёртка как путь и что даёт ACP поверх

- **F63.** PTY-обёртка сохраняет работу с любым CLI/TUI без поддержки ACP и интерактивные terminal-потоки входа, но получает от агента только поток ANSI/текста терминала; на это указывает формулировка Zed о «более структурированном способе общения, чем ANSI escape codes» и наличие в Zed отдельного режима Terminal Threads. ACP поверх PTY даёт структурированные сообщения и вызовы инструментов, поток diff и планов, запросы разрешений, управление сессиями и MCP, а также отдельный `auth.terminal`-метод для интерактивного логина (стабилизован 20.08.2026).
  Источник: Nathan Sobo / Zed Industries, 2025, https://zed.dev/blog/bring-your-own-agent-to-zed ; Zed Industries, 2026, https://zed.dev/docs/ai/external-agents ; Morgan Krey / Zed Industries, 2025, https://zed.dev/blog/claude-code-via-acp ; Agent Client Protocol, 2026, «Terminal authentication is stabilized», https://agentclientprotocol.com/announcements/auth-methods-stabilized.md
  Дата публикации: 27.08.2025 / 03.09.2025 / 20.08.2026 | Дата проверки: 25.12.2026 | checked: true

- **F64.** Что именно даёт ACP на примере Claude Code в Zed (заявление Zed): «Run Claude Code as a first-class citizen in Zed's high-performance editor, not just a terminal interface», «Follow along in real-time as it edits across multiple files, with full syntax highlighting and language server support», «Review and approve granular changes in a multibuffer - accept or reject individual code hunks», «Keep Claude Code's task list anchored in your sidebar», «Define custom workflows with Claude Code's custom slash commands».
  Источник: Morgan Krey / Zed Industries, 2025, «Claude Code: Now in Beta in Zed», https://zed.dev/blog/claude-code-via-acp
  Дата публикации: 03.09.2025 | Дата проверки: 25.12.2026 | checked: true

- **F65.** Ограничение разрешений общее для обоих каналов: ACP не изолирует агент, а `session/request_permission` — рекомендательный запрос; в Goose явно указано, что callback разрешения не является песочницей.
  Источник: Agent Client Protocol, 2026, https://agentclientprotocol.com/protocol/v1/security.md ; Goose / Block, 2026, https://goose-docs.ai/docs/oi-kit/acp/index.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

### (в) Примеры приложений, добавляющих свой слой к CLI-агенту через ACP или PTY

- **F66.** Goose Desktop: собственный UI поверх goose-бэкенда через ACP; приложение владеет интерфейсом и рабочим процессом, goose — агентом, моделями, инструментами и сохранёнными беседами; goose дополнительно предоставляет собственные ACP-методы `_goose/unstable/*` (в справочнике для Goose v1.64.0).
  Источник: Goose / Block, 2026, https://goose-docs.ai/docs/oi-kit/acp/index.md ; https://goose-docs.ai/docs/oi-kit/acp/reference.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F67.** Buzz (Block, Nostr-платформа для командной работы): персонажи агентов (поведенческие инструкции, роль, контекст платформы) подаются оболочкой как системные инструкции; до стабилизации `systemPrompt` вставлял `[System]\n{content}` в пользовательское сообщение, что не доходило до системного слота модели.
  Источник: Agent Client Protocol, 2026, RFD «Client-Provided System Prompt», https://agentclientprotocol.com/rfds/client-system-prompt.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F68.** Happy: добавляет к чужим CLI-харнессам мобильный доступ со сквозным шифрованием, мультиплеер, панель подписок и «native stats, charts, tables, and buttons» в чате; работает и через PTY-обёртку (`happy claude`, `happy codex`), и через ACP-харнессы.
  Источник: Happy Engineering, 2026, https://raw.githubusercontent.com/slopus/happy/main/README.md ; https://happy.engineering/
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F69.** Orca: добавляет к Claude Code/Codex свои worktree, ботов в Slack/Linear/GitHub, оркестрацию воркеров, мобильный клиент; допускает один и тот же агент в «Chat UI» (ACP) и «raw CLI» (терминал) с переносом контекста.
  Источник: stablyai, 2026, README `orca`, https://raw.githubusercontent.com/stablyai/orca/main/README.md ; каталог клиентов ACP, https://agentclientprotocol.com/get-started/clients.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F70.** Context Drop (`relaymux`): добавляет поверх сессий Claude Code, Codex, Pi, OpenCode и Antigravity обмен сообщениями между агентами, передачу файлов и оркестратор; для работы требует установки CLI/скилла в харнессы, а MCP и брифинги в начале сессии включаются отдельно.
  Источник: mupt-ai, 2026, README `relaymux`, https://raw.githubusercontent.com/mupt-ai/relaymux/main/README.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

- **F71.** Слой поверх агента через ACP-адаптеры: `claude-agent-acp` и `codex-acp` реализуют расширения AIR (JetBrains) через `_meta` — diff patch, permission presentation, goal, session failure, tool call contract; это пример того, как внешняя оболочка добавляет собственные возможности, не форкая агента.
  Источник: Agent Client Protocol, 2026, README `claude-agent-acp`, https://raw.githubusercontent.com/agentclientprotocol/claude-agent-acp/main/README.md ; README `codex-acp`, https://raw.githubusercontent.com/agentclientprotocol/codex-acp/main/README.md
  Дата публикации: нет | Дата проверки: 25.12.2026 | checked: true

## Не найдено

- Официальные публичные заявления авторов Conductor и Crystal о выборе PTY/TUI против ACP: `https://www.conductor.build/` и `https://docs.conductor.build/` вернули 403; по «Crystal» в каталоге ACP и выдаче Hacker News совпадений не найдено (F43).
- Подтверждённая на 25.12.2026 официальная страница настройки ACP для Cline (`https://cline.bot/cli` ведёт на страницу о присоединении к Replit; `docs.cline.bot/cli/acp` не ответил) — детали ACP-режима Cline не проверены (F27).
- Официальная страница Goose «ACP Client setup» по адресу из каталога ACP (`https://block.github.io/goose/docs/guides/acp-clients`) — 404, перемещена на `goose-docs.ai`; проверено по новому адресу (F24).
- Дата публикации для большинства страниц документации `agentclientprotocol.com`, README репозиториев и документации вендоров на самих страницах не указана — в списке FACT помечено «дата публикации: нет»; датой проверки служит 25.12.2026.

## Таблица источников

| № | Название / документ | Автор, организация | Дата | URL |
|---|---|---|---|---|
| 1 | Introduction | Agent Client Protocol | нет | https://agentclientprotocol.com/get-started/introduction.md |
| 2 | Architecture | Agent Client Protocol | нет | https://agentclientprotocol.com/get-started/architecture.md |
| 3 | ACP and other protocols | Agent Client Protocol | нет | https://agentclientprotocol.com/get-started/related-protocols.md |
| 4 | Agents / Clients / Registry | Agent Client Protocol | нет | https://agentclientprotocol.com/get-started/agents.md ; https://agentclientprotocol.com/get-started/clients.md ; https://agentclientprotocol.com/get-started/registry.md |
| 5 | Bring Your Own Agent to Zed — Featuring Gemini CLI | Nathan Sobo, Zed Industries | 27.08.2025 | https://zed.dev/blog/bring-your-own-agent-to-zed |
| 6 | How the Community is Driving ACP Forward | Franciska Dethlefsen, Zed Industries | 02.10.2025 | https://zed.dev/blog/acp-progress-report |
| 7 | Claude Code: Now in Beta in Zed | Morgan Krey, Zed Industries | 03.09.2025 | https://zed.dev/blog/claude-code-via-acp |
| 8 | Codex is Live in Zed | Richard Feldman, Zed Industries | 16.10.2025 | https://zed.dev/blog/codex-is-live-in-zed |
| 9 | ACP Brings JetBrains on Board | Franciska Dethlefsen, Zed Industries | 06.10.2025 | https://zed.dev/blog/jetbrains-on-acp |
| 10 | The ACP Registry is Live | Ben Brandt, Zed Industries | 28.01.2026 | https://zed.dev/blog/acp-registry |
| 11 | Bring your own AI agent to JetBrains IDEs | Sergey Ignatov, JetBrains | 05.12.2025 | https://blog.jetbrains.com/ai/2025/12/bring-your-own-ai-agent-to-jetbrains-ides/ |
| 12 | External Agents (документация Zed) | Zed Industries | нет | https://zed.dev/docs/ai/external-agents |
| 13 | Репозиторий, релизы, теги, коммиты, MAINTAINERS.md | Agent Client Protocol / GitHub API | 2025–2026 | https://github.com/agentclientprotocol/agent-client-protocol ; https://api.github.com/repos/agentclientprotocol/agent-client-protocol/releases?per_page=30 ; https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/main/MAINTAINERS.md |
| 14 | Обновления и анонсы ACP (Updates, RFD Updates, v2 Preview, SDK 1.0, systemPrompt, auth.terminal, Transports WG) | Agent Client Protocol | 2026 | https://agentclientprotocol.com/updates.md ; https://agentclientprotocol.com/rfds/updates.md ; https://agentclientprotocol.com/announcements/acp-v2-preview.md ; https://agentclientprotocol.com/announcements/sdk-1-0-releases.md ; https://agentclientprotocol.com/announcements/client-system-prompt-stabilized.md ; https://agentclientprotocol.com/announcements/auth-methods-stabilized.md ; https://agentclientprotocol.com/announcements/transports-working-group.md |
| 15 | Спецификация v1: Overview, Initialization, Session Setup, Prompt Turn, Tool Calls, Agent Plan, File System, Terminals, Transports, Security, Extensibility | Agent Client Protocol | нет | https://agentclientprotocol.com/protocol/v1/overview.md ; https://agentclientprotocol.com/protocol/v1/initialization.md ; https://agentclientprotocol.com/protocol/v1/session-setup.md ; https://agentclientprotocol.com/protocol/v1/prompt-turn.md ; https://agentclientprotocol.com/protocol/v1/tool-calls.md ; https://agentclientprotocol.com/protocol/v1/agent-plan.md ; https://agentclientprotocol.com/protocol/v1/file-system.md ; https://agentclientprotocol.com/protocol/v1/terminals.md ; https://agentclientprotocol.com/protocol/v1/transports.md ; https://agentclientprotocol.com/protocol/v1/security.md |
| 16 | Спецификация v2: Overview, Transports, Migration; RFD v2 Client Filesystem and Terminal Execution Surface | Agent Client Protocol / Ben Brandt | нет | https://agentclientprotocol.com/protocol/v2/overview.md ; https://agentclientprotocol.com/protocol/v2/transports.md ; https://agentclientprotocol.com/rfds/v2/client-filesystem-terminal-capabilities.md |
| 17 | RFD: Client-Provided System Prompt, Agent Extensions via ACP Proxies, MCP-over-ACP | wpfleger96, Niko Matsakis / Agent Client Protocol | 2025–2026 | https://agentclientprotocol.com/rfds/client-system-prompt.md ; https://agentclientprotocol.com/rfds/proxy-chains.md ; https://agentclientprotocol.com/rfds/mcp-over-acp.md |
| 18 | Библиотеки и Testing (Rust, TypeScript, Python, Kotlin, Java, Community, TCK) | Agent Client Protocol | нет | https://agentclientprotocol.com/libraries/rust.md ; https://agentclientprotocol.com/libraries/typescript.md ; https://agentclientprotocol.com/libraries/python.md ; https://agentclientprotocol.com/libraries/kotlin.md ; https://agentclientprotocol.com/libraries/java.md ; https://agentclientprotocol.com/libraries/community.md ; https://agentclientprotocol.com/libraries/testing.md |
| 19 | ACP Mode / Headless mode reference | Google (Gemini CLI) | 10.03.2026 (обновление) | https://geminicli.com/docs/cli/acp-mode/ ; https://geminicli.com/docs/cli/headless/ |
| 20 | README `claude-agent-acp`, README `codex-acp` | Agent Client Protocol | нет | https://raw.githubusercontent.com/agentclientprotocol/claude-agent-acp/main/README.md ; https://raw.githubusercontent.com/agentclientprotocol/codex-acp/main/README.md |
| 21 | ACP (документация OpenCode) | OpenCode | нет | https://opencode.ai/docs/cli/acp/ |
| 22 | Build an app over ACP / ACP Extensions Reference / oi-kit | Goose (Block) | нет | https://goose-docs.ai/docs/oi-kit/acp/index.md ; https://goose-docs.ai/docs/oi-kit/acp/reference.md ; https://goose-docs.ai/docs/oi-kit/index.md |
| 23 | Zed Editor (интеграция Qwen Code) | Qwen Code | нет | https://qwenlm.github.io/qwen-code-docs/en/users/integration-zed/ |
| 24 | Copilot CLI ACP server / changelog ACP public preview | GitHub | 28.01.2026 / нет | https://docs.github.com/en/copilot/reference/copilot-cli-reference/acp-server ; https://github.blog/changelog/2026-01-28-acp-support-in-copilot-cli-is-now-in-public-preview/ |
| 25 | Cline: страница по адресу `/cli` | Cline | 16.12.2026 (упомянуто в тексте) | https://cline.bot/cli |
| 26 | Agent SDK overview | Anthropic | нет | https://code.claude.com/docs/en/agent-sdk/overview |
| 27 | README `happy`, README `orca`, README `acpx`, README `toad`, README `jmux`, README `relaymux` | Happy Engineering, stablyai, OpenClaw, Will McGugan, jarredkenny, mupt-ai | нет | https://raw.githubusercontent.com/slopus/happy/main/README.md ; https://raw.githubusercontent.com/stablyai/orca/main/README.md ; https://raw.githubusercontent.com/openclaw/acpx/main/README.md ; https://raw.githubusercontent.com/batrachianai/toad/main/README.md ; https://raw.githubusercontent.com/jarredkenny/jmux/main/README.md ; https://raw.githubusercontent.com/mupt-ai/relaymux/main/README.md |
| 28 | Unsaved file synchronisation (Discussion #50) | vlaaad, ConradIrwin, benbrandt | 31.08.2025–12.10.2026 | https://github.com/agentclientprotocol/agent-client-protocol/discussions/50 |
| 29 | HN «Agent Client Protocol (ACP)» | Hacker News | 30.08.2025 | https://news.ycombinator.com/item?id=45074147 ; https://hn.algolia.com/api/v1/items/45074147 |
| 30 | npm `@agentclientprotocol/sdk` latest | npm registry | 25.12.2026 (проверка) | https://registry.npmjs.org/@agentclientprotocol%2Fsdk/latest |
