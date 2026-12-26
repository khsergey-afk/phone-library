# Вектор 6 (внутренний): что уже есть в Forja в агентском слое и в надстройке над CLI

Собрано scout-агентом 25.12.2026. Факты с путями и строками; выводов нет. Все пути — от корня проекта Forja, если не указано иное.

## 0. Главное

- Forja не владеет харнессом: агент запускается чужим CLI (`claude`) в ConPTY через `powershell.exe -NoLogo -NoExit -Command`, состояние читается по экрану и хукам, своего цикла LLM/вызова инструментов нет.
- Своего цикла нет и в коде: `app/src-tauri/crates/forja-adapters/src/llm.rs:64-88` — один HTTP chat/completions с JSON Schema, без tools; `app/src-tauri/crates/forja-core/src/llm/bot.rs:1-2,41-47` — headless `claude -p --output-format json --no-session-persistence --setting-sources "" --strict-mcp-config --tools ""` (фиксированный вызов без инструментов).
- Решение 13.12.2026 — путь A (терминал в панели), путь C (ACP-клиент как в Zed) в развитии (#371): `wiki/2026-12_оболочка-агента/2026-12-13_разбор_варианты-оболочки.md:5,35-43,84`.
- Решение 23.12.2026 (в задаче #560): тяжёлые внешние вещи (OmniScope и подобное) подключать через агента/API, а не встраивать в код Forja. Отдельной записи в `wiki/log-forja.md` не найдено; зафиксировано в БД `tasks` (#560, descr) и `.forja/задачи.md:110-111`.
- Надстройка Forja живёт в `~/.claude`, `~/.claude.json`, `AGENTS.md` и `.forja/`.

## 1. Разведки `wiki/2026-12_оболочка-агента/`

- `2026-12-13_разбор_варианты-оболочки.md:5`: «Кривой у нас не терминал, а слой догадок о состоянии. Настоящий терминал уже встроен и умеет прямой ввод.»
- Там же :43: «Рекомендация — A. Он отвечает прямому запросу «полный опыт как в терминале», использует то, что уже стоит (xterm + PTY), и снимает догадки официальными хуками.»
- Там же :84: «Решение владельца 13.12.2026: сейчас идём путём A (терминал в панели), путь C (ACP-клиент как в Zed) — в развитии. Задача в трекере — #371».
- Варианты 13.12: A — терминал в панели (xterm + PTY, хуки, приёмы herdr); B — чат поверх SDK (4–6 срезов, свой рендер вместо TUI); C — ACP-клиент как Zed (5–8 срезов, `claude-agent-acp` 0.23.1, нативной ACP у Claude нет). B и C не отменены навсегда.
- `2026-12-13_протоколы-разведка.md:16,39,76-82,100,114-125,131-145` — Agent SDK, флаги CLI, ACP, hooks.
- `2026-12-13_открытые-оболочки-разведка.md:137-159` — таблица 12 оболочек и лицензий.
- `2026-12-13_herdr-разбор.md:8,22,43-45,67,88-98` — PTY, детекция состояния, Job Object kill-on-close.
- `2026-12-13_терминал-разведка.md:11-16,58-60,78-89` — xterm 6, portable-pty 0.9.0.
- `2026-12-15_режимы-сеанса_разведка.md:3-10,14-28,70-82` — цепочка `term.mode` → `pty.rs:308-310`; `2026-12-15_режимы-сеанса_план.md:7-8,19-26,76-81`.
- `2026-12-15_сверка-модели_план.md:1-10` — #384.

## 2. Записи журнала `wiki/log-forja.md`

- :1235-1252 — переворот 13.12 (путь A, терминал, хуки CLI, ACP в развитии), шов сеанса.
- :1235-1242: «Решение владельца: сейчас путь A — терминал как основной вид панели (xterm, клавиатура в PTY, состояние из хуков CLI, приёмы herdr), в развитии — путь C, ACP-клиент как в Zed.»
- :1385-1411 — #371 (живые жалобы, маркеры); :1413-1431 — #384 (14.12); :1552-1581 — #386 (15.12).
- :1958-1967 — скан архитектуры: «`local-models.mjs` — паттерн MCP-инструмента над SQLite… отсутствующие (MCP-чтение `forja.db`/`analytics.db`, обратный канал «аналитика→агент», домен analytics)».
- :2059-2067 — 5 механизмов доступа, `private.json` (MCP).
- 08.12 :34-37 — эмпирика `disabledMcpServers` (per-project в `~/.claude.json`); 08.12 :69-73 — гонка Forja↔CLI.

## 3. Задачи в базе трекера (`%APPDATA%/Forja/forja.db`, таблица `tasks`)

- #371 «Панель агента: терминал как основной вид (путь A), в развитии — ACP как в Zed» — todo; A1–A3 + шов состояния.
- #560 «MCP-шов Forja: внешние инструменты работают с задачами, проектами и документами» — todo (design, tags api,mcp). Решение 23.12.2026; Tauri commands — внутренний шов UI, наружу не отдаётся; stdio MCP `local-models` — помощники; локальный HTTP только для хука разрешений; публичного шва к данным Forja нет. План: stdio MCP по образцу `local-models`, через те же Rust-функции/БД, без копии SQL в JS.
- #455 «Внедрение docflow срезами С-1..С-6» — doing; С-5 datasette-mcp, С-6 свой MCP на SDK v2 (`wiki/2026-12_docflow/2026-12-19_docflow_проектное-решение-v1.md:141-144,369-370`), кода ещё нет.
- #494 «Документы проекта…» — doing.

## 4. Код агентского слоя

- Домен `app/src-tauri/crates/forja-core/src/agent/` — «среда агента», 33 команды (`mod.rs:1-13`).
- `pty.rs:133-240,278-377,699-788`: `pty_spawn`, `spawn_plan`; `program: "powershell.exe"`, args `["-NoLogo","-NoExit","-Command", command]` (:369-371); команда для `kind == "claude"`: `format!("{INIT_UTF8}; {claude}")` (:335); флаги `claude[flags] [--resume id] [--permission-mode]`, `--settings <Forja hooks>`; env `FORJA_HOOK_TOKEN`/`FORJA_TAB`/`FORJA_STATUS_DIR`/`FORJA_PROMPT`; `env_remove` 23 переменных; `JobGuard::assign_pty`; `agent_rules` (:699-788) раскладывает помеченные копии в `~/.qwen/QWEN.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md` и не трогает чужие файлы без маркера `<!-- Forja:`.
- `perm.rs:45-96,146-217,331-365`: `TcpListener 127.0.0.1:0`, токен SHA256, пути `/permission` и `/pretooluse`, guards из `project_deny`. `perm.rs:81-84`: `settings = {"hooks": {"PermissionRequest": [{"hooks": [permit]}], "PreToolUse": [{"matcher": "Bash|PowerShell", "hooks": [pre]}]}}`.
- `trust.rs:55-75,109-152`: `.mcp.json`, `hasTrustDialogAccepted`.
- `env.rs:45-68,204-243,245-269`: `env_switch` (хуки/MCP), `~/.claude/forja/выключено.json`; `env_save` запрещает править `settings.json` (`env.rs:24`, тест :319-321).
- `sessions.rs:21,113-146,182-244`: чтение `~/.claude/projects/*.jsonl`, `claude_results`/`changes`/`feed`.
- `statusline.rs:55-99`: установка `~/.claude/statusline.js` из `app/resources` с маркером «// Forja: строка статуса, версия 1»; чужой файл не перезаписывает без force.
- `provider.rs`/`provider_cli.rs`/`prov_install.rs`: карты провайдеров, консоль `prov`; `claude.rs` — `claude_login_state`.
- `app/src-tauri/crates/forja-adapters/src/agent_env.rs:1-5,19-37,42-99,179-190`: единый путь `~/.claude` (`CLAUDE_CONFIG_DIR`, иначе `USERPROFILE\.claude`), одна механика правки файла среды (копия → запись → git-коммит).
- Фронт: `app/src/components/Terminal.tsx` (xterm, `attachCustomKeyEventHandler`, scanMode 8 строк, stepMode Shift+Tab), `AgentHead.tsx` (+`PermCard:194`), `AgentFoot.tsx` (режим/папка/модель), `AskCard.tsx`, `TrustCard.tsx`, `SessionBar.tsx`; `app/src/lib/agent/session.ts:300-316` (`tauriPty` invoke `pty_spawn/write/resize/kill`); `app/src/lib/permLive.ts:13-37` (`perm-request` → `perm_answer`).

## 5. Скрипты, хуки, скиллы как доменные инструменты

- `~/.claude/scripts/`: `agent-ledger.mjs`, `anonymize.py`, `models.mjs`, `wiki_cleanup_candidates.py`, `docflow/{receiver.py, schema.sql, test_receiver.py}`, `backup_to_d.ps1`, `providers.json`.
- `~/.claude/skills/task-tracker/scripts/task_tracker.py`.
- `app/scripts/`: `check_window.mjs`, `check_arch.mjs`, `check_frame.mjs`, `check_db.mjs`, `check_migrations.mjs`, `check_design.mjs`, `check_scale.mjs`, `check_code.mjs`, `anonymize.py`, `release.mjs`, `ingest_doc.py`, `probe-*.mjs`.
- `~/.claude/hooks/` — 18 файлов; в `~/.claude/settings.json` подключены 14: `presentation-gate.js`, `playwright-squeeze.js`, `model-router.js`, `compact-snapshot.js`, `fs-guard.js`, `env-file-guard.js`, `rm-tmp-allow.js`, `upload-guard.js`, `local-data-guard.js`, `layout-guard.js`, `mcp-usage-check.js`, `chats-index.js`, `lint-weekly.js`, `wiki-cleanup.js`, `selfclean.js`, `herdr-agent-state.ps1`, `log-reminder.js`, `agent-log.js`, `coder-reminder.js`; не подключён `delegate-gate.js`. (Список в settings.json:65,71-264; в разделе отмечено 14 задействованных.)
- Скиллы `~/.claude/skills/` — 42 папки (anonymize, coding-pipeline, deep-research, task-tracker, omniscope-ru, research-pipeline, ui-ux-pro-ru и др.).
- Хуки, которые Forja ставит агенту: отдельный сгенерированный `%APPDATA%/Forja/hooks/claude-settings.json` через `--settings` (`perm.rs:50-53,69-87`, `pty.rs:151-154,304-307`) — `PermissionRequest` + `PreToolUse(Bash|PowerShell)`; `statusline.js` (`FORJA_TAB`/`FORJA_STATUS_DIR`).

## 6. Архитектура

- `app/arch.json` (approved 2026-11-30, 27 доменов): `agent` (16 файлов: `launchRun`, `session`, `sessionParse`, `modeQueue`, `statusWatch`, `turnState`…), `assign` (8), `models` (15: `agentModel`, `envRoles`, `trust`…), `env` (8), `forge` (13: `agentAssets`, `agentTriggers`, `agentsCenter`, `kits`…), `privacy` (4), `memory` (8), `settings`, `docs`, `projects`, `shell`.
- Границы (`app/ARCHITECTURE.md:8-23,30-52,75-85`): плоский слой заморожен, домен наружу только `index.ts`, нельзя import store/views/components/modules, SQL в UI запрещён (исключения — списки `sqlInUi`/`sqlTasksInLib`/`deepImports`/`domainUpImports` в `arch.json`), гейт `npm run check:arch` на commit.

## 7. База `forja.db` (52 миграции)

- Таблицы: `tasks` (530), `files` (1507), `task_files` (172), `projects` (13), `project_docs` (26), `project_doc_pairs`, `task_sessions` (5, миграция 051), `task_tools` (0, 042), `tools_cache` (0, 042), `project_deny` (039), `settings` (104), `events` (1), `notifications` (3132).
- Таблиц `sessions` и `spend` нет: журналы сеансов — `~/.claude/projects/*.jsonl` + связь `task_sessions`; расход считается из логов в `%APPDATA%/Forja/usage/claude-usage.json` (`llm/usage.rs:1-3,82`).
- Источник правды схемы: `app/src-tauri/migrations/` + `data/mod.rs:173-175` (`migrations()`).

## 8. Внешние инструменты в дереве

- Публичных внешних инструментов нет, кроме `app/mcp/local-models.mjs` (5 инструментов: `local_read`, `local_ask`, `local_status`, `wiki_search`, `web_search`; запуск `node --use-system-ca .../local-models.mjs` по stdio; зарегистрирован в `~/.claude.json` `mcpServers.local-models`) и локального HTTP для хука разрешений (`perm.rs:70-79`).
- Планируются С-5 `datasette-mcp` и С-6 свой MCP (#455) — кода ещё нет.

## 9. Что Forja уже кладёт агенту как надстройку

**В `~/.claude`:**
- `statusline.js` (маркер «// Forja: строка статуса, версия 1»), `statusline.rs:64-85` — из `app/resources/statusline.js`, чужой файл не перезаписывает без force.
- `forja/выключено.json` (`env.rs:45-49`) — своё хранилище выключенного.
- `CLAUDE.md` = Ядро (`agent_env.rs:34`, источник правил).
- `settings.json`: Forja управляет только переключателями хуков (`env_switch`, `env.rs:204-243`, с копией в backups и git-коммитом) и `skillOverrides` (`lib/env/env.ts:265-305`); `env_save` запрещает править `settings.json` напрямую.
- `~/.claude.json`: пишет `hasTrustDialogAccepted` (`env.rs:254-269`, `trust.rs:135-152`), `disabledMcpServers` per-project, переключает `mcpServers` без удаления записей (`log-forja.md:34-37`).

**В папке проекта:**
- `AGENTS.md` — создаёт `lib/memory/scaffold.ts:20-38`; правит только блоки `<!-- forja:ядро|правила|данные|обезличивание -->` (`project/rules_block.rs:10-16`, `deny.rs:45-50,421-429`; `scaffold.ts:1-8,69-78`).
- `.claude/settings.local.json` — только свои правила, помеченные `.forja-deny.json` (`deny.rs:3-4,16-17,511-535`).
- `.forja/{передача.md, задачи.md, сеансы.md, агенты.json, поручения/, отключено/}` (`scaffold.ts`, `docs/files.rs:613-635`, `lib/assign/assign.ts:133-139`).
- Блоки `AGENTS.md` и `--settings`-хуки — механика, управляемая приложением; `settings.local.json` — правила проекта через `deny.rs`.

**Пользовательское по умолчанию (Forja читает/переключает, но не создаёт):**
- хуки `~/.claude/hooks/` (18 файлов; исключение `herdr-agent-state.ps1` — comment «installed by herdr»);
- скиллы `~/.claude/skills/`;
- `mcpServers` в `~/.claude.json`, `enabledPlugins` и `permissions` в `~/.claude/settings.json`.

## Резюме (12–15 строк)

1. Forja — тонкая оболочка над чужим CLI: `claude` в ConPTY через `powershell.exe`, состояние — по экрану и хукам; своего цикла LLM/инструментов нет.
2. Свой LLM-вызов есть только одиночный, без инструментов (bot.rs, `claude -p --tools ""`).
3. Решения: 13.12 — путь A (терминал), ACP (путь C) в развитии (#371); 23.12 — тяжёлое через API/MCP, не встраивать (#560).
4. #560 (MCP-шов) и #455 (docflow, С-5/С-6 свой MCP) в очереди; публичного шва к `forja.db` пока нет.
5. `local-models.mjs` — готовый образец stdio MCP-сервера в дереве (5 инструментов).
6. Forja уже управляет: `~/.claude/statusline.js`, `~/.claude/forja/выключено.json`, `~/.claude.json` (доверие, `disabledMcpServers`), переключателями хуков и `skillOverrides` в `settings.json`, блоками `AGENTS.md`, `.claude/settings.local.json` (через `deny.rs`), `.forja/`.
7. Пользовательские по умолчанию: 18 хуков, 42 скилла, `mcpServers`, `enabledPlugins`.
8. Forja ставит агенту собственный `--settings` с хуками `PermissionRequest` и `PreToolUse(Bash|PowerShell)` и свой statusline.
9. `agent_rules` раскладывает правила в `~/.qwen/QWEN.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md` (помеченные копии, чужие файлы не трогает).
10. Скрипты-инструменты размазаны: `~/.claude/scripts`, `~/.claude/skills/task-tracker/scripts`, `app/scripts` (check_*, check_window).
11. Сессии-транскрипты читаются из `~/.claude/projects/*.jsonl`; связи с задачами — `task_sessions`; расход — `usage/claude-usage.json`.
12. В схеме 52 миграции, 27 доменов; SQL в UI запрещён, гейт `check:arch`.
13. Отдельной записи «своё API вместо встраивания в код» в журнале не найдено — решение только в #560 и снимке задач.
14. Таблиц `sessions`/`spend` в БД нет.
