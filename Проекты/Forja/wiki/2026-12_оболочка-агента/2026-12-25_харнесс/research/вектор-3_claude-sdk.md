# Вектор 3: официальные точки расширения Claude Code для надстройки внешнего приложения

Дата разведки: 25.12.2026. Постановка: не «свой харнесс», а официальные швы, через которые приложение добавляет свой слой рядом с чужим CLI-агентом. Все страницы открыты напрямую (md-версии официальной документации на `code.claude.com`) и сверены по тексту; даты публикации на страницах не указаны. Выводов и рекомендаций нет.

## 0. Карта слоя расширений

**F1.** Официальная документация выделяет слой расширений над базовым агентивным циклом: `CLAUDE.md` (постоянный контекст), output styles (роль, тон, формат), skills (знания и вызываемые рабочие процессы), code intelligence через language server, MCP (внешние сервисы и инструменты), subagents, dynamic workflows, cross-session messaging, hooks (скрипт, HTTP-запрос, вызов MCP-инструмента, промпт или субагент на событии жизненного цикла), plugins и marketplaces как упаковку и распространение. Плагины связывают skills, hooks, subagents и MCP-серверы в одну устанавливаемую единицу; имена skill плагина отделены префиксом, например `/my-plugin:review`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Extend Claude Code» | URL: https://code.claude.com/docs/en/features-overview.md
Дата проверки: 25.12.2026 | checked: true

**F2.** В документации прямо различаются «указания, которым Claude следует» (`CLAUDE.md`, `.claude/rules/*.md`, output styles, skill) и «принудительно исполняемые» механизмы (`settings.json`: `permissions`, `hooks`, `env`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Explore the .claude directory» | URL: https://code.claude.com/docs/en/claude-directory.md
Дата проверки: 25.12.2026 | checked: true

## 1. Иерархия настроек и где что живёт

**F3.** Четыре файла настроек плюс управляемые настройки организации: пользовательский `~/.claude/settings.json` (все проекты на машине); общий проект `.claude/settings.json` (в git-репозитории коммитится); локальный проект `.claude/settings.local.json` (только этот проект, Claude Code добавляет его в глобальные excludes при первом сохранении); managed — `managed-settings.json`, политика MDM или серверные настройки из консоли claude.ai. На Windows `~/.claude` означает `%USERPROFILE%\.claude`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Settings files and precedence» | URL: https://code.claude.com/docs/en/settings.md
Дата проверки: 25.12.2026 | checked: true

**F4.** Приоритет от высшего к низшему: managed settings → командная строка (`--settings <file-or-json>` на одну сессию) → `.claude/settings.local.json` → `.claude/settings.json` → `~/.claude/settings.json`. Переменные окружения не являются уровнем этой лестницы: для каждой пары «переменная ↔ ключ» приоритет определяется отдельно (например, `ANTHROPIC_MODEL` в оболочке сильнее `model` из любого файла, а `ANTHROPIC_DEFAULT_MODEL` применяется только если ни один файл не задал `model`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Settings files and precedence» | URL: https://code.claude.com/docs/en/settings.md
Дата проверки: 25.12.2026 | checked: true

**F5.** Списковые ключи (например, `permissions.allow`) по уровням объединяются, а не перезаписываются; исключения: `fallbackModel`, `modelPicker`, `availableModels`, `modelSettings`. Для некоторых секретных ключей более строгое значение нижнего уровня может возобладать над managed.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Settings files and precedence» | URL: https://code.claude.com/docs/en/settings.md
Дата проверки: 25.12.2026 | checked: true

**F6.** Claude Code следит за файлами настроек и перезагружает их в работающей сессии, включая `permissions`, `hooks` и `apiKeyHelper`; запускается событие `ConfigChange` при прямом редактировании файлов настроек (не для managed-поставок из MDM или консоли).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Settings files and precedence» | URL: https://code.claude.com/docs/en/settings.md
Дата проверки: 25.12.2026 | checked: true

**F7.** `CLAUDE_CONFIG_DIR` переносит домашний каталог конфигурации: туда складываются настройки, история сессий, плагины и `.claude.json`. Переменная ставится в оболочке, пользовательских настройках или managed; в `env` проекта и локальных настроек игнорируется; в файле настроек требует абсолютного пути. Дополнительно `CLAUDE_CODE_PROJECT_DIR_NAME` (вместе с `CLAUDE_CONFIG_DIR`, с версии 2.1.234) задаёт имя папки `projects/` для транскриптов и auto memory вместо производного от рабочего каталога; вне `CLAUDE_CONFIG_DIR` переменная игнорируется. `CLAUDE_CODE_TMPDIR` переносит временный каталог сессии; путь этого каталога приходит в хуках полем `scratchpad_dir` (с версии 2.1.257).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Environment variables reference»; «Explore the .claude directory» | URL: https://code.claude.com/docs/en/env-vars.md ; https://code.claude.com/docs/en/claude-directory.md
Дата проверки: 25.12.2026 | checked: true

**F8.** Отдельный служебный файл `~/.claude.json` Claude Code ведёт сам: учётные данные, конфигурации MCP-серверов, состояние по проектам (включая решения о доверии `hasTrustDialogAccepted`) и глобальные ключи, которые пишет `/config`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Settings files and precedence»; «Connect Claude Code to tools via MCP» | URL: https://code.claude.com/docs/en/settings.md ; https://code.claude.com/docs/en/mcp.md
Дата проверки: 25.12.2026 | checked: true

**F9.** Структура проектного `.claude/`: `settings.json`, `settings.local.json`, `rules/*.md`, `skills/<name>/SKILL.md`, `commands/*.md`, `agents/*.md`, `agent-memory/<name>/`, `workflows/*.js`, `output-styles/*.md`; корень проекта — `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`, `.mcp.json`. Пользовательский уровень `~/.claude/` содержит те же виды конфигурации плюс `plugins/` (клонированные маркетплейсы, установленные версии, `installed_plugins.json`, `data/`, `mcpb/`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Explore the .claude directory» | URL: https://code.claude.com/docs/en/claude-directory.md
Дата проверки: 25.12.2026 | checked: true

**F10.** Для файлов `skills/<name>/SKILL.md`, `commands/*.md`, `agents/*.md`, output styles и rules конфигурация задаётся YAML frontmatter в начале файла; у skills полный набор полей включает `name`, `description`, `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `disallowed-tools`, `model`, `effort`, `context`, `agent`, `background`, `hooks`, `paths`, `shell`, `metadata`, `license`, `compatibility`; у `agents/*.md` — `name`, `description`, `tools`, `disallowedTools`, `model`, `permissionMode`, `maxTurns`, `autoCompactWindow`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort`, `isolation`, `color`, `initialPrompt`, `omitClaudeMd`, `experimental`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Explore the .claude directory» | URL: https://code.claude.com/docs/en/claude-directory.md
Дата проверки: 25.12.2026 | checked: true

**F11.** В Agent SDK параметр `settingSources` (Python: `setting_sources`) управляет загрузкой файловых источников: `"user"`, `"project"`, `"local"`; при пропуске эквивалентен `["user", "project", "local"]`, при `[]` отключает пользовательские, проектные и локальные файловые настройки. Не управляются этим параметром: managed policy settings, глобальный `~/.claude.json`, auto memory в `~/.claude/projects/<project>/memory/`, коннекторы claude.ai и часть ограничений песочницы `sandbox.credentials`. Клиентская строка `claude --setting-sources user,project` — аналог в CLI.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Use Claude Code features in the SDK»; «CLI reference» | URL: https://code.claude.com/docs/en/agent-sdk/claude-code-features.md ; https://code.claude.com/docs/en/cli-reference.md
Дата проверки: 25.12.2026 | checked: true

## 2. Хуки: события, формат входа/выхода, блокировки и подмешивание

**F12.** Официальный список содержит 35 событий: `SessionStart`, `Setup`, `UserPromptSubmit`, `UserPromptExpansion`, `PreSkillShellCommand`, `PreToolUse`, `PermissionRequest`, `PermissionDenied`, `PostToolUse`, `PostToolUseFailure`, `PostToolBatch`, `Notification`, `MessageDisplay`, `SubagentStart`, `SubagentStop`, `TaskCreated`, `TaskCompleted`, `Stop`, `StopFailure`, `Interrupt`, `TeammateIdle`, `InstructionsLoaded`, `ConfigChange`, `CwdChanged`, `DirectoryAdded`, `FileChanged`, `WorktreeCreate`, `WorktreeRemove`, `PreCompact`, `PostCompact`, `PreModelSwitch`, `PostModelSwitch`, `Elicitation`, `ElicitationResult`, `SessionEnd`. Каденции: на сессию (`SessionStart`, `SessionEnd`), на ход (`UserPromptSubmit`, `Stop`, `StopFailure`, `Interrupt`), на каждый вызов инструмента в цикле (`PreToolUse`, `PostToolUse`, кроме `EndConversation`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F13.** Конфигурация трёх уровней: событие → группа совпадений (`matcher`) → обработчик. Хуки объявляются в `~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed policy, `hooks/hooks.json` плагина, frontmatter skill или frontmatter subagent. Записи хуков из разных уровней объединяются, а не заменяют друг друга; один и тот же обработчик, заданный в нескольких файлах настроек, выполняется один раз. Хуки из настроек, managed и плагинов работают и внутри субагентов, а во входных полях несут `agent_id` и `agent_type`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F14.** Пять типов обработчиков: `command` (shell-команда), `http` (POST по URL), `mcp_tool` (вызов инструмента настроенного MCP-сервера), `prompt` (одноходовая оценка моделью), `agent` (субагент с инструментами; экспериментально). Общие поля: `type`, `if` (синтаксис правил разрешений, например `Bash(git *)` или `Edit(*.ts)`; проверяется только на `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PermissionRequest`, `PermissionDenied`, `PreSkillShellCommand`), `timeout`, `statusMessage`, `once` (только в frontmatter skill). Поля command: `command`, `args` (exec-форма без оболочки), `async`, `asyncRewake`, `shell` (`bash` или `powershell`; на Windows по умолчанию Git Bash, иначе PowerShell), `onFailure` (`continue` или `block`, с версии 2.1.295). Для HTTP-хуков существуют allowlist `allowedHttpHookUrls` и `httpHookAllowedEnvVars`. Администратор может включить `allowManagedHooksOnly` и `disableAllHooks`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F15.** `matcher`: `"*"`, `""` или отсутствие — все события; только буквы, цифры, `_`, `-`, пробелы, `,` и `|` — точная строка или список через `|`/`,`; любой другой символ — неякорённое JavaScript-регулярное выражение (`RegExp.prototype.test`). Что фильтруется: для `PreToolUse`/`PostToolUse`/`PostToolUseFailure`/`PermissionRequest`/`PermissionDenied` — имя инструмента (`Bash`, `Edit|Write`, `mcp__.*`); для `SessionStart` — `startup`, `resume`, `clear`, `compact`, `fork`; для `SessionEnd` — `clear`, `resume`, `logout`, `prompt_input_exit`, `other`; для `Notification` — типы уведомлений (включая `permission_prompt`, `idle_prompt`, `agent_needs_input`, `agent_completed`); для `SubagentStart`/`SubagentStop` — тип агента; для `PreCompact`/`PostCompact` — `manual`, `auto`; для `ConfigChange` — `user_settings`, `project_settings`, `local_settings`, `policy_settings`, `skills`; для `FileChanged` — имена файлов для наблюдения. События без matcher: `UserPromptSubmit`, `PostToolBatch`, `Stop`, `TeammateIdle`, `TaskCreated`, `TaskCompleted`, `WorktreeCreate`, `WorktreeRemove`, `MessageDisplay`, `CwdChanged`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F16.** Общие входные поля JSON (command — через stdin, http — тело POST): `session_id`, `prompt_id` (UUID текущего промпта, совпадает с `prompt.id` в OpenTelemetry), `transcript_path`, `cwd`, `scratchpad_dir`, `permission_mode` (`default`, `plan`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`; режим Manual приходит как `default`), `effort` (`level`: `low`, `medium`, `high`, `xhigh`, `max`), `model`, `context_window` (`context_window_size`), `hook_event_name`, плюс `agent_id` и `agent_type` для субагентов и в-process teammates.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F17.** Дополнительные входные поля `PreToolUse`: `tool_name`, `tool_input`, `tool_use_id`, для MCP-инструментов — `mcp_server` с `name` и `source` (`plugin`, `sdk`, `user`, `project` и др.; рекомендуется основывать решения о доверии на `source`, а не на префиксе имени). Для `Write`, `Edit`, `Read` поле `tool_input.file_path` всегда абсолютное; `~` и относительные пути раскрываются до хуков; на Windows приходят обратные слеши, поэтому сравнение требует нормализации разделителей.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F18.** `SessionStart` получает `source` (`startup`, `resume`, `clear`, `compact`, `fork`), опционально `model`, `agent_type`, `session_title`, а при `resume`/`fork` с версии 2.1.251 ещё `seconds_since_last_response`, `context_tokens`, `prompt_cache_likely_expired`, `estimated_cache_write_usd`. На выходе поддерживает `additionalContext`, `initialUserMessage`, `sessionTitle`, `watchPaths`, `reloadSkills`, а также запись переменных окружения через `CLAUDE_ENV_FILE` для последующих shell-команд сессии. Поддерживаются только `type: "command"` и `type: "mcp_tool"`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F19.** `Stop` получает `stop_hook_active`, `last_assistant_message` (текст финального ответа без разбора транскрипта), `background_tasks` (массив с `id`, `type`, `status`, `description`, `command`, `agent_type`, `server`, `tool`, `name`) и `session_crons` (`id`, `schedule`, `recurring`, `prompt`), что позволяет отличить завершение сессии от паузы в ожидании фоновой работы. Действует предел в 8 последовательных продолжений через Stop-хук, поднимаемый `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`. `SessionEnd` получает `reason` (`clear`, `resume`, `logout`, `prompt_input_exit`, `other`), не имеет управления решением и имеет таймаут по умолчанию 1,5 с (поднимается через `timeout` до 60 с или `CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F20.** Коды выхода command-хука: `0` — успех, применяется JSON из stdout; `2` — блокирующая ошибка на событиях с поддержкой блокировки, причина — stderr (если JSON задал решение, используется его `reason`); любой другой код — неблокирующая ошибка, если у хука не задано `onFailure: "block"`. У `WorktreeCreate`/`WorktreeRemove` любой ненулевой код означает отказ.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F21.** Блокировка кодом 2 поддерживается на `PreToolUse`, `UserPromptSubmit`, `UserPromptExpansion`, `PreSkillShellCommand`, `Stop`, `SubagentStop`, `TeammateIdle`, `TaskCreated`, `TaskCompleted`, `ConfigChange`, `PostToolBatch`, `PreCompact`, `PreModelSwitch`, `Elicitation`, `ElicitationResult`, `WorktreeCreate`, `WorktreeRemove`. На `PostToolUse`, `PostToolUseFailure`, `Notification`, `SessionStart`, `SessionEnd`, `SubagentStart`, `CwdChanged`, `DirectoryAdded`, `FileChanged`, `PostCompact`, `PostModelSwitch`, `InstructionsLoaded`, `Setup`, `StopFailure`, `Interrupt`, `PermissionDenied`, `MessageDisplay`, `PermissionRequest` код 2 действие не отменяет (у `PermissionRequest` решение задаётся только через объект `decision`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F22.** Универсальные поля JSON-вывода: `continue` (по умолчанию `true`; `false` завершает ход), `stopReason`, `suppressOutput` (не имеет эффекта), `systemMessage` (предупреждение пользователю; в Agent SDK и `--output-format stream-json` может прийти как `SDKInformationalMessage`), `terminalSequence` (разрешённые OSC `0`/`1`/`2`/`9`/`99`/`777` и BEL; работает только в интерактивном сеансе и не в фоновом хуке). Строки `additionalContext`, `systemMessage`, `initialUserMessage` и обычный stdout ограничены 10 000 символов; при превышении результат сохраняется в файл в каталоге сессии и подменяется путём с превью до 2 000 символов.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F23.** Управление инструментами через `hookSpecificOutput` на `PreToolUse`: `permissionDecision` принимает `"allow"` (пропуск запроса разрешения, кроме действий, не одобряемых автоматически), `"deny"` (блокировка), `"ask"` (запрос подтверждения), `"defer"` (завершение хода для продолжения позже; только в неинтерактивном режиме с `-p`); `permissionDecisionReason`; `updatedInput` (полная замена объекта входных параметров перед выполнением, правила разрешений пересчитываются для изменённого входа); `additionalContext` (подмешивается в контекст Claude как системное напоминание). При нескольких `PreToolUse`-хуках приоритет: `deny` > `defer` > `ask` > `allow`. Верхнеуровневые `decision`/`reason` для `PreToolUse` объявлены устаревшими. На `PostToolUse` и `PostToolUseFailure` доступно `additionalContext`; на `PermissionRequest` — `updatedInput` и `decision.behavior` (`allow`/`deny`/`ask`); на `Stop`/`SubagentStop` — `decision: "block"` с `reason` или `hookSpecificOutput.additionalContext`, чтобы продолжить работу.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F24.** Асинхронные хуки (`"async": true`) выполняются в фоне и не могут блокировать или управлять поведением; `asyncRewake` разбудит Claude при коде 2 с текстом ошибки как system reminder. Хуки запускаются параллельно; если prompt/agent-хуков больше 12, одновременно выполняются 12. В macOS/Linux command-хуки не имеют управляющего терминала и не могут писать в `/dev/tty`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

## 3. Skills и plugins

**F25.** Skill — папка с `SKILL.md` (YAML frontmatter между `---` и инструкции в Markdown); имя команды задаётся папкой или полем `name`, `description` используется для автоматического выбора. Поддерживается динамическая подстановка контекста строкой `` !`команда` `` (или блоком ` ```! `), выполняемой до показа навыка Claude; поле `shell` задаёт `bash` или `powershell`. Точки установки: managed settings directory, `~/.claude/skills/`, `.claude/skills/` проекта, вложенные `<subdir>/.claude/skills/`, `--add-dir`, плагин (`/plugin-name:skill-name`), синхронизация с аккаунта claude.ai. Поддерживаются симлинки папок навыков; имена `synced` и `anthropic-skills` зарезервированы.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Extend Claude with skills» | URL: https://code.claude.com/docs/en/skills.md
Дата проверки: 25.12.2026 | checked: true

**F26.** Управление доступом к навыкам: `disable-model-invocation: true` запрещает автоматический вызов Claude (только `/name` вручную), `user-invocable: false` скрывает из `/` меню (только вызов моделью), `allowed-tools` временно разрешает инструменты без запроса после вызова навыка, `disallowed-tools` запрещает их на время действия, `context: fork` выполняет навык в отдельном субагенте (`agent`, `background`), `paths` задаёт glob-условия активации по файлам, `hooks` задаёт хуки навыка, `metadata` — произвольные ключи для собственного инструмента. Ограничение доступа на уровне сессии — через правила разрешений `Skill(...)` и настройки видимости. Суммарный текст `description` + `when_to_use` обрезается до 1 536 символов в списке навыков.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Extend Claude with skills» | URL: https://code.claude.com/docs/en/skills.md
Дата проверки: 25.12.2026 | checked: true

**F27.** `.claude/commands/*.md` — более старый однофайловый формат той же механики: `.claude/commands/deploy.md` вызывается как `/deploy`, вложенный `.claude/commands/frontend/component.md` — как `/frontend:component`. Поддерживает те же frontmatter-поля, кроме `name` и `paths`. Для новых вещей рекомендуется skill, так как тот несёт вспомогательные файлы.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Extend Claude with skills»; «Explore the .claude directory» | URL: https://code.claude.com/docs/en/skills.md ; https://code.claude.com/docs/en/claude-directory.md
Дата проверки: 25.12.2026 | checked: true

**F28.** Плагин — каталог компонентов с манифестом `.claude-plugin/plugin.json` (обязательно только `name`; иначе Claude Code именует плагин по папке при `--plugin-dir`). Компоненты по умолчанию: `skills/<name>/SKILL.md`, `commands/`, `agents/`, `hooks/hooks.json` (формат «hooks» тот же, что в `settings.json`), `.mcp.json` в корне плагина (допускается и без обёртки `mcpServers`), `output-styles/`, `lsp/`, `channel`, `monitors`, executables, themes, а также модули JavaScript (`modules` в `hooks/hooks.json`) — плагин с таким модулем называется mod и может рисовать панели и добавлять команды. Внутрь `.claude-plugin/` кладётся только `plugin.json`; компоненты там не загружаются.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Plugins overview»; «Create a Claude Code plugin»; «Add components to a plugin» | URL: https://code.claude.com/docs/en/plugins/overview.md ; https://code.claude.com/docs/en/plugins/create.md ; https://code.claude.com/docs/en/plugins/components.md
Дата проверки: 25.12.2026 | checked: true

**F29.** Переменные для хуков плагина: `CLAUDE_PLUGIN_ROOT`, `CLAUDE_PLUGIN_DATA` и `CLAUDE_PLUGIN_OPTION_<KEY>` для каждого значения `userConfig`. Инструмент MCP-сервера плагина имеет полное имя `mcp__plugin_<plugin>_<server>__<tool>`; matcher только по имени сервера не срабатывает. Хуки плагина регистрируются при загрузке плагина в сессию и не ждут вызова его навыков.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Add components to a plugin» | URL: https://code.claude.com/docs/en/plugins/components.md
Дата проверки: 25.12.2026 | checked: true

**F30.** Загрузка плагина на одну сессию без установки: `claude --plugin-dir <path>` (каталог или `.zip`; повторяется; с версии 2.1.265 можно передать папку плагинов), `claude --plugin-url <url>` (zip по URL), либо переменная окружения `CLAUDE_CODE_PLUGIN_DIRS` (с 2.1.280; игнорируется в настройках проекта и local). Постоянная загрузка: установка из маркетплейса с областью user / project / local, либо skills-directory plugin — папка в `~/.claude/skills/` или `<project>/.claude/skills/` с `.claude-plugin/plugin.json` (загружается без флага и установки, имя вида `<name>@skills-dir`; команда `claude plugin init` создаёт такую структуру). Управление: `claude plugin install/uninstall/enable/disable/update/list/details/configure/validate/eval/test`, `/plugin`, `/reload-plugins`; в SDK аналог `--plugin-dir` — опция `plugins`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Create a Claude Code plugin»; «Plugin commands reference»; «Plugins overview» | URL: https://code.claude.com/docs/en/plugins/create.md ; https://code.claude.com/docs/en/plugins/cli-reference.md ; https://code.claude.com/docs/en/plugins/overview.md
Дата проверки: 25.12.2026 | checked: true

**F31.** Маркетплейс — репозиторий или каталог с `.claude-plugin/marketplace.json`, перечень плагинов и источников их загрузки; добавляется через `claude plugin marketplace add` (GitHub, git URL, HTTP-адрес `marketplace.json`, локальный путь) или ключ `extraKnownMarketplaces` в настройках. Anthropic добавляет официальный маркетплейс `claude-plugins-official` при первом интерактивном запуске терминала, если политика не блокирует. Установленный плагин требует трёх слоёв: запись в настройках (`enabledPlugins`), файлы в `~/.claude/plugins/`, загрузка в сессию. Любой установленный плагин исполняет код с правами пользователя.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Plugins overview»; «Plugin commands reference» | URL: https://code.claude.com/docs/en/plugins/overview.md ; https://code.claude.com/docs/en/plugins/cli-reference.md
Дата проверки: 25.12.2026 | checked: true

## 4. Subagents, output styles, statusLine

**F32.** Subagent задаётся Markdown-файлом в `.claude/agents/` (проект, поиск вверх до корня репозитория, рекурсивно), `~/.claude/agents/` (все проекты) или managed settings directory; [--add-dir] также подключает `.claude/agents/`. Обязательны frontmatter `name` (до 256 символов, без `:`) и `description`; тело файла становится system prompt субагента (базовый system prompt Claude Code не добавляется). Встроенные типы: `general-purpose`, `Explore`, `Plan`; файлы отслеживаются на диске без перезапуска (кроме `--add-dir`). Плагинные субагенты игнорируют `hooks`, `mcpServers`, `permissionMode`, `initialPrompt`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Create custom subagents» | URL: https://code.claude.com/docs/en/sub-agents.md
Дата проверки: 25.12.2026 | checked: true

**F33.** В frontmatter субагента доступны ограничение инструментов (`tools`, `disallowedTools`), модель (`model`: `sonnet`, `opus`, `haiku`, `fable`, полный ID или `inherit`), `permissionMode` (`default`, `acceptEdits`, `auto`, `dontAsk`, `bypassPermissions`, `plan`, `manual`), `maxTurns`, `autoCompactWindow` (от 100 000 токенов), предзагрузка навыков `skills`, собственные `mcpServers` (имя существующего сервера или inline-определение), `hooks`, `memory` (`user`, `project`, `local`), `background`, `omitClaudeMd`, `effort`, `isolation: worktree`, `color`, `initialPrompt`, `experimental.cacheTtl` (`5m` или `1h`). Inline MCP-сервер из `.claude/agents/` загружается только после принятия workspace trust.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Create custom subagents» | URL: https://code.claude.com/docs/en/sub-agents.md
Дата проверки: 25.12.2026 | checked: true

**F34.** Output style — Markdown-файл с frontmatter в `~/.claude/output-styles`, `.claude/output-styles` или managed settings directory; плагины также несут `output-styles/`. Поля: `name`, `description`, `keep-coding-instructions` (по умолчанию `false`; при `true` сохраняется встроенная секция инструкций по разработке ПО), `force-for-plugin` (только для плагинов; автоматически применяет стиль при включённом плагине и переопределяет `outputStyle`). Выбор: `/output-style <style>` или `/config`. Инструкции стиля отправляются с каждым запросом; стиль влияет на основную беседу и fork, но не на обычных субагентов с собственным system prompt.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Output styles» | URL: https://code.claude.com/docs/en/output-styles.md
Дата проверки: 25.12.2026 | checked: true

**F35.** `statusLine` задаётся в `~/.claude/settings.json` или project settings: `{"statusLine": {"type": "command", "command": "...", "padding": 2, "refreshInterval": 1, "hideVimModeIndicator": true}}`. Скрипт получает JSON на stdin и выводит строку в stdout, не расходуя токены API; обновляется при старте/resume, новом сообщении ассистента, `/compact`, смене режима разрешений, vim-режима, изменении `command`, по таймеру `refreshInterval` и по истечении `resets_at`/`expires_at` у лимитов и кэша; дебаунс 300 мс; `COLUMNS`/`LINES` передаются в окружении. Доступные поля: `session_id`, `session_name`, `prompt_id`, `transcript_path`, `version`, `model.id`, `model.display_name`, `cwd`, `workspace.current_dir`, `workspace.project_dir`, `workspace.added_dirs`, `workspace.git_worktree`, `workspace.repo.*`, `cost.total_cost_usd`, `cost.total_duration_ms`, `cost.total_api_duration_ms`, `cost.total_lines_added`, `cost.total_lines_removed`, `context_window.*`, `rate_limits.*`, `prompt_cache`, `effort.level`, `thinking.enabled`, `output_style.name`, `agent.name`, `pr.*`, `worktree.*`, `vim.mode`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Customize your status line» | URL: https://code.claude.com/docs/en/statusline.md
Дата проверки: 25.12.2026 | checked: true

## 5. MCP-серверы в CLI

**F36.** Три области конфигурации: local (по умолчанию, только текущий проект, хранится в `~/.claude.json` под путём проекта), project (`.mcp.json` в корне проекта, коммитится в git), user (все проекты, `~/.claude.json`). Порядок при совпадении имён: local → project → user → плагины → коннекторы claude.ai; `managedMcpServers` из управляемых настроек стоит выше всех. Запись сервера берётся целиком из источника более высокого приоритета, поля не сливаются.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Connect Claude Code to tools via MCP» | URL: https://code.claude.com/docs/en/mcp.md
Дата проверки: 25.12.2026 | checked: true

**F37.** Типы подключений: локальный stdio (`claude mcp add [options] <name> -- <command> [args...]`, с `--env KEY=value`), удалённые `http` (`--transport http`, в JSON `type` принимает `streamable-http` как псевдоним), `sse` (`--transport sse`; с версии 2.1.265 сначала пробуется HTTP и при отказе переключается на SSE), `ws` (только через `.mcp.json` или `add-json`, без флага `--transport`). Имеются `claude mcp add-json`, `get`, `list`, `remove`, `reset-project-choices`, `import-desktop-config`, `add --web`; в `.mcp.json` поддерживается раскрытие переменных окружения в `command`, `args`, `env`, `url`, `headers`, но учётные данные Claude в `url`/`headers` удаляются (читаются как пустые). `"type": "sdk"` допустим только в SDK-хосте и пропускается в `.mcp.json`/`~/.claude.json`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Connect Claude Code to tools via MCP» | URL: https://code.claude.com/docs/en/mcp.md
Дата проверки: 25.12.2026 | checked: true

**F38.** Для серверов из проектного `.mcp.json` в интерактивной сессии требуется одобрение (сброс — `claude mcp reset-project-choices`), причём запрос не показывается в `claude -p`, Agent SDK и cloud-сессиях: серверы загружаются без запроса. Исключить сервер можно через `disabledMcpjsonServers`, `--setting-sources` без `project` или `--strict-mcp-config` (тогда загружаются только серверы из `--mcp-config`). Для `headersHelper` требуется принятие workspace trust для папки, где объявлен сервер (без доверия подключается только статический `headers`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Connect Claude Code to tools via MCP» | URL: https://code.claude.com/docs/en/mcp.md
Дата проверки: 25.12.2026 | checked: true

**F39.** Права и доверие к инструментам: имена MCP-инструментов имеют вид `mcp__<server>__<tool>` (для плагина `mcp__plugin_<plugin>_<server>__<tool>`); правила разрешений, `allowed-tools`, поле `tools` субагента и matcher хуков оперируют этими полными именами. Сервер может пометить инструмент `_meta["anthropic/requiresUserInteraction"]: true` — тогда запрос подтверждения показывается в каждом режиме, включая `acceptEdits`, `auto`, `bypassPermissions`, правила `allow` его не обходят, а в `dontAsk` или `-p` без ответчика вызов отклоняется. `_meta["anthropic/maxResultSizeChars"]` поднимает порог результата с 50 000 символов до максимума 500 000; `MAX_MCP_OUTPUT_TOKENS` меняет общий лимит; полное имя длиннее 128 символов Claude Code не передаёт модели. `--permission-prompt-tool mcp__<server>__<tool>` позволяет внешнему MCP-серверу отвечать на запросы разрешений в неинтерактивном режиме, но не может одобрить инструмент с `requiresUserInteraction`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Connect Claude Code to tools via MCP»; «CLI reference» | URL: https://code.claude.com/docs/en/mcp.md ; https://code.claude.com/docs/en/cli-reference.md
Дата проверки: 25.12.2026 | checked: true

**F40.** Обратная интеграция: `claude mcp serve` запускает сам Claude Code как stdio MCP-сервер для другого приложения; в конфигурации клиента указывается `{"mcpServers": {"claude-code": {"type": "stdio", "command": "claude", "args": ["mcp", "serve"]}}}`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Connect Claude Code to tools via MCP» | URL: https://code.claude.com/docs/en/mcp.md
Дата проверки: 25.12.2026 | checked: true

**F41.** Организация может ограничивать серверы через `allowedMcpServers`/`deniedMcpServers` и файл `managed-mcp.json` (исключительный контроль).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Connect Claude Code to tools via MCP» | URL: https://code.claude.com/docs/en/mcp.md
Дата проверки: 25.12.2026 | checked: true

## 6. Headless / stream-json как интеграционный шов

**F42.** `-p` (`--print`) запускает Claude Code неинтерактивно; при успехе код выхода 0, при сбое — ненулевой. Без `--bare` `claude -p` обнаруживает и загружает хуки, skills, команды, subagents, MCP-серверы, auto memory и CLAUDE.md так же, как интерактивная сессия, включая файлы рабочего каталога и `~/.claude`, но без диалога доверия и без запроса одобрения `.mcp.json`. `--bare` пропускает автообнаружение и работает быстрее, оставляя только `Bash`, чтение и правку файлов; контент подаётся флагами `--append-system-prompt`, `--settings`, `--mcp-config`, `--agents`, `--plugin-dir`, `--plugin-url`, а хуки не запускаются даже при передаче через `--settings` или плагин; `--bare` не использует логин claude.ai, требуя `ANTHROPIC_API_KEY` или `apiKeyHelper`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Run Claude Code programmatically» | URL: https://code.claude.com/docs/en/headless.md
Дата проверки: 25.12.2026 | checked: true

**F43.** `--output-format` принимает `text` (по умолчанию), `json` (итог, `session_id`, метаданные, `is_error`, `structured_output` при `--json-schema`) и `stream-json` (построчно JSON-события в реальном времени; с `--verbose` и `--include-partial-messages` приходят дельты токенов,_FILTER `type == "stream_event"` и `event.delta.type == "text_delta"`). В успешном `result`-сообщении — финальный текст, накопленная стоимость и метаданные сессии; `result` нужно искать по `type`, так как после него могут прийти сообщения от фоновых задач. При медленном чтении потока Claude Code ждёт до 30 секунд на сброс очереди.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Run Claude Code programmatically»; «CLI reference» | URL: https://code.claude.com/docs/en/headless.md ; https://code.claude.com/docs/en/cli-reference.md
Дата проверки: 25.12.2026 | checked: true

**F44.** `--input-format` в print-режиме принимает `text` или `stream-json` (не `streaming-json`); `--replay-user-messages` возвращает большинство пользовательских сообщений из stdin обратно в stdout для подтверждения (требует обоих форматов `stream-json`). Для программы на языке кроме Python и TypeScript официальная документация рекомендует запускать CLI как подпроцесс с `-p` и `--output-format json`. В SDK потоковый вход использует объекты вида `{"type": "user", "message": {"role": "user", "content": text}, "parent_tool_use_id": null}` с полем `priority` для управления порядком чтения.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «CLI reference»; «Agent SDK overview»; «Send messages to a running agent» | URL: https://code.claude.com/docs/en/cli-reference.md ; https://code.claude.com/docs/en/agent-sdk/overview.md ; https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode.md
Дата проверки: 25.12.2026 | checked: true

**F45.** `--resume`/`-r` принимает ID сессии, имя (`--name`) или абсолютный путь к `.jsonl`-транскрипту; `--continue` продолжает последнюю беседу; `--fork-session` при resume создаёт новый ID; `--session-id` задаёт UUID заранее; `--no-session-persistence` отключает сохранение в print-режиме.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «CLI reference»; «Run Claude Code programmatically» | URL: https://code.claude.com/docs/en/cli-reference.md ; https://code.claude.com/docs/en/headless.md
Дата проверки: 25.12.2026 | checked: true

**F46.** `--mcp-config <file-or-json>` (список, разделённый пробелами) подключает MCP-серверы на сессию; с `-p` перед первым ходом ожидаются ещё не подключённые серверы до таймаута `MCP_TIMEOUT` (по умолчанию 30 с). `--strict-mcp-config` отключает серверы из `.mcp.json`, `~/.claude.json` и плагинов, оставляя только переданные через `--mcp-config`. В `--output-format json` поле `mcp_server_errors` перечисляет пропущенные при валидации записи `--mcp-config`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «CLI reference»; «Run Claude Code programmatically» | URL: https://code.claude.com/docs/en/cli-reference.md ; https://code.claude.com/docs/en/headless.md
Дата проверки: 25.12.2026 | checked: true

**F47.** `--permission-mode` задаёт стартовый режим: `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions` (или `manual` как псевдоним `default`); переопределяет `defaultMode` из файлов. `--permission-prompts none` в print-режиме отклоняет все запросы без ответчика; при `--output-format stream-json` отказы приходят как системные сообщения `permission_denied`, а финальный `result` перечисляет их в `permission_denials`. Для автоматического одобрения отдельных инструментов есть `--allowedTools`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «CLI reference»; «Run Claude Code programmatically» | URL: https://code.claude.com/docs/en/cli-reference.md ; https://code.claude.com/docs/en/headless.md
Дата проверки: 25.12.2026 | checked: true

**F48.** Для наблюдаемости в потоке: `--include-hook-events` добавляет события жизненного цикла хуков (`hook_started`, `hook_progress`, `hook_response`; события `SessionStart` и `Setup` всегда включены, а `Notification`, `SessionEnd`, `PreCompact`, `PostCompact` никогда не дают `hook_started`); `--forward-subagent-text` (или `CLAUDE_CODE_FORWARD_SUBAGENT_TEXT`) добавляет текстовые и мыслительные блоки субагентов с `parent_tool_use_id`; `--prompt-suggestions`, `--max-turns`, `--max-budget-usd`, `--init`, `--init-only`, `--maintenance` (запуск Setup-хуков), `--setting-sources`, `--settings`, `--system-prompt`, `--system-prompt-file`, `--append-system-prompt`, `--append-system-prompt-file`, `--agents`, `--add-dir`, `--restricted`, `--safe-mode`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «CLI reference»; «Run Claude Code programmatically» | URL: https://code.claude.com/docs/en/cli-reference.md ; https://code.claude.com/docs/en/headless.md
Дата проверки: 25.12.2026 | checked: true

## 7. Транскрипты и состояние сессий на диске

**F49.** По умолчанию транскрипты хранятся как JSONL по пути `~/.claude/projects/<project>/<session-id>.jsonl`, где `<project>` — путь рабочего каталога с заменой неалфавитно-цифровых символов на `-` (свыше 200 символов усекается с добавлением хеша полного пути). Каждая строка — JSON-объект: сообщение, вызов или результат инструмента, запись запроса к модели либо метаданные.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Manage sessions» | URL: https://code.claude.com/docs/en/sessions.md
Дата проверки: 25.12.2026 | checked: true

**F50.** Официальная оговорка: формат записей внутренний и меняется между релизами, поэтому скрипты, разбирающие `.jsonl` напрямую, могут ломаться на любом выпуске; для опоры на данные сессии рекомендованы `/export`, `claude -p --output-format json`, поле `transcript_path` из хуков и status line, `SessionEnd`-хук для архивации и Agent SDK.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Manage sessions» | URL: https://code.claude.com/docs/en/sessions.md
Дата проверки: 25.12.2026 | checked: true

**F51.** В `transcript_path`, получаемом хуком, транскрипт пишется асинхронно и может отставать от памяти сессии; для финального текста ответа в `Stop`/`SubagentStop` предписано использовать `last_assistant_message`, а не чтение файла. При возобновлении (`resume`/`fork`) `SessionStart` получает `seconds_since_last_response`, `context_tokens`, `prompt_cache_likely_expired`, `estimated_cache_write_usd`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Hooks reference» | URL: https://code.claude.com/docs/en/hooks.md
Дата проверки: 25.12.2026 | checked: true

**F52.** Рядом с транскриптом в `~/.claude/` лежат plaintext-данные: `projects/<project>/<session>/subagents/` (транскрипты субагентов), `tool-results/` (крупные выводы инструментов и полные копии изображений от MCP), `mcp-tasks/`, `sessions/` (маленькие файлы для каждой запущенной сессии, включая обнаружение конкурентных сессий и сбоев; удаляются при выходе; отсюда `claude agents --json`), `file-history/<session>/` (снимки до правки для checkpoint restore, 100 последних чекпоинтов), `session-env/`, `tasks/`, `debug/`, `plans/`, `backups/`, `usage-data/`. Стандартный срок автоматической очистки `cleanupPeriodDays` — 30 дней (минимум 1). Запись транскриптов отключается `CLAUDE_CODE_SKIP_PROMPT_HISTORY`; размер файла в `-p`/SDK ограничивается `CLAUDE_CODE_TRANSCRIPT_LOCAL_GC`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Explore the .claude directory»; «Manage sessions» | URL: https://code.claude.com/docs/en/claude-directory.md ; https://code.claude.com/docs/en/sessions.md
Дата проверки: 25.12.2026 | checked: true

**F53.** При одновременном `--resume` одной сессии в двух терминалах или двух `claude -p` оба процесса пишут в один транскрипт, и сообщения могут теряться; для разделения требуется `--fork-session`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Manage sessions» | URL: https://code.claude.com/docs/en/sessions.md
Дата проверки: 25.12.2026 | checked: true

## 8. Claude Agent SDK — кратко, как альтернативный способ встраивания

**F54.** Claude Agent SDK даёт те же инструменты, агентивный цикл и управление контекстом, что Claude Code, программируется на TypeScript и Python; это библиотека, запускающая бинарник Claude Code (`@anthropic-ai/claude-agent-sdk` и `claude-agent-sdk`), а не отдельный движок. Официальная формулировка переименования в migration guide: «The Claude Code SDK has been renamed to the Claude Agent SDK»; пакеты изменились с `@anthropic-ai/claude-code` → `@anthropic-ai/claude-agent-sdk` и `claude-code-sdk` → `claude-agent-sdk`, Python-тип `ClaudeCodeOptions` → `ClaudeAgentOptions`; дата переименования на странице не указана.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Agent SDK overview»; «Migrate to Claude Agent SDK» | URL: https://code.claude.com/docs/en/agent-sdk/overview.md ; https://code.claude.com/docs/en/agent-sdk/migration-guide.md
Дата проверки: 25.12.2026 | checked: true

**F55.** Требования: Node.js 18.14+ или Python 3.10+, аккаунт Anthropic и API-ключ. Обе SDK-библиотеки бандлят нативный бинарник Claude Code; исключения — исходный дистрибутив Python на неподдерживаемой платформе (например, ARM64 Windows, где нужно установить Claude Code нативно и иметь его в `PATH`) и установка TypeScript без optional dependencies (`npm ci --omit=optional`, затем `pathToClaudeCodeExecutable`).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Quickstart» | URL: https://code.claude.com/docs/en/agent-sdk/quickstart.md
Дата проверки: 25.12.2026 | checked: true

**F56.** Управление правами в SDK: режимы `default`, `acceptEdits`, `plan`, `auto`, `dontAsk`, `bypassPermissions`, декларативные `allowed_tools`/`disallowed_tools`, правила `allow`/`ask`/`deny` из загруженных файлов настроек, хуки и callback `canUseTool` как последний шаг, если предыдущие не определили решение. Автоодобренные вызовы до `canUseTool` не доходят; при `permissionMode: 'bypassPermissions'` или слишком широкий список `allowedTools` TypeScript SDK выдаёт предупреждение `CLAUDE_SDK_CAN_USE_TOOL_SHADOWED`.
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Configure permissions» | URL: https://code.claude.com/docs/en/agent-sdk/permissions.md
Дата проверки: 25.12.2026 | checked: true

**F57.** Условия использования: работа Claude Agent SDK регулируется Commercial Terms of Service Anthropic, включая использование для продуктов и услуг, предоставляемых собственным клиентам, если отдельный компонент не покрыт своей лицензией в `LICENSE`. Если не было предварительного одобрения, Anthropic не разрешает сторонним разработчикам предлагать логин claude.ai или лимиты подписки в своих продуктах, включая агентов на Claude Agent SDK; предписана аутентификация через API-ключ. Брендинг: разрешены «Claude Agent», «Claude» внутри меню «Agents», «{YourAgentName} Powered by Claude»; запрещены «Claude Code» и «Claude Code Agent».
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Agent SDK overview» | URL: https://code.claude.com/docs/en/agent-sdk/overview.md
Дата проверки: 25.12.2026 | checked: true

**F58.** Маршрутизация через шлюз: `ANTHROPIC_BASE_URL` переопределяет API-endpoint для прокси или шлюза; при забросе на не-Anthropic хост отключается Remote Control; `CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST` заставляет Claude Code игнорировать переменные выбора провайдера, endpoint и аутентификации в файлах настроек. Поддерживаются Amazon Bedrock, Google Cloud's Agent Platform и Microsoft Foundry (собственные учётные данные провайдера).
Источник: Anthropic | год: нет на странице | издание: Claude Code Docs, «Environment variables reference»; «Run Claude Code programmatically» | URL: https://code.claude.com/docs/en/env-vars.md ; https://code.claude.com/docs/en/headless.md
Дата проверки: 25.12.2026 | checked: true

## Не найдено

- Дата переименования Claude Code SDK в Claude Agent SDK: на официальной странице миграции формулировка есть, календарная дата не указана; вкладка changelog ведёт на `github.com/anthropics/claude-agent-sdk-typescript/blob/main/CHANGELOG.md` и `...-python/blob/main/CHANGELOG.md` (не открывались).
- Точная дата публикации всех перечисленных страниц документации: на страницах не выводится.
- Формат конкретного JSON-объекта на stdin для `claude -p --input-format stream-json` в документации CLI не развёрнут (указаны только допустимые значения `text` и `stream-json` и пример объекта `SDKUserMessage` в SDK); не найдено.
- Публичные примеры интеграций и критика (вес, закрытость) — вне переориентированной постановки, не разбрались; при необходимости отдельный заход по блогам Anthropic и репозиториям `anthropics/claude-agent-sdk-demos`.

## Таблица источников

| № | Организация / автор | Издание, документ | Год / дата публикации | URL | Проверено |
| - | - | - | - | - | - |
| 1 | Anthropic | Claude Code Docs, «Extend Claude Code» | нет на странице | https://code.claude.com/docs/en/features-overview.md | 25.12.2026 |
| 2 | Anthropic | Claude Code Docs, «Explore the .claude directory» | нет на странице | https://code.claude.com/docs/en/claude-directory.md | 25.12.2026 |
| 3 | Anthropic | Claude Code Docs, «Settings files and precedence» | нет на странице | https://code.claude.com/docs/en/settings.md | 25.12.2026 |
| 4 | Anthropic | Claude Code Docs, «Environment variables reference» | нет на странице | https://code.claude.com/docs/en/env-vars.md | 25.12.2026 |
| 5 | Anthropic | Claude Code Docs, «Hooks reference» | нет на странице | https://code.claude.com/docs/en/hooks.md | 25.12.2026 |
| 6 | Anthropic | Claude Code Docs, «Extend Claude with skills» | нет на странице | https://code.claude.com/docs/en/skills.md | 25.12.2026 |
| 7 | Anthropic | Claude Code Docs, «Plugins overview» | нет на странице | https://code.claude.com/docs/en/plugins/overview.md | 25.12.2026 |
| 8 | Anthropic | Claude Code Docs, «Create a Claude Code plugin» | нет на странице | https://code.claude.com/docs/en/plugins/create.md | 25.12.2026 |
| 9 | Anthropic | Claude Code Docs, «Add components to a plugin» | нет на странице | https://code.claude.com/docs/en/plugins/components.md | 25.12.2026 |
| 10 | Anthropic | Claude Code Docs, «Plugin commands reference» | нет на странице | https://code.claude.com/docs/en/plugins/cli-reference.md | 25.12.2026 |
| 11 | Anthropic | Claude Code Docs, «Create custom subagents» | нет на странице | https://code.claude.com/docs/en/sub-agents.md | 25.12.2026 |
| 12 | Anthropic | Claude Code Docs, «Output styles» | нет на странице | https://code.claude.com/docs/en/output-styles.md | 25.12.2026 |
| 13 | Anthropic | Claude Code Docs, «Customize your status line» | нет на странице | https://code.claude.com/docs/en/statusline.md | 25.12.2026 |
| 14 | Anthropic | Claude Code Docs, «Connect Claude Code to tools via MCP» | нет на странице | https://code.claude.com/docs/en/mcp.md | 25.12.2026 |
| 15 | Anthropic | Claude Code Docs, «Run Claude Code programmatically» | нет на странице | https://code.claude.com/docs/en/headless.md | 25.12.2026 |
| 16 | Anthropic | Claude Code Docs, «CLI reference» | нет на странице | https://code.claude.com/docs/en/cli-reference.md | 25.12.2026 |
| 17 | Anthropic | Claude Code Docs, «Manage sessions» | нет на странице | https://code.claude.com/docs/en/sessions.md | 25.12.2026 |
| 18 | Anthropic | Claude Code Docs, «Agent SDK overview» | нет на странице | https://code.claude.com/docs/en/agent-sdk/overview.md | 25.12.2026 |
| 19 | Anthropic | Claude Code Docs, «Migrate to Claude Agent SDK» | нет на странице | https://code.claude.com/docs/en/agent-sdk/migration-guide.md | 25.12.2026 |
| 20 | Anthropic | Claude Code Docs, «Quickstart» (Agent SDK) | нет на странице | https://code.claude.com/docs/en/agent-sdk/quickstart.md | 25.12.2026 |
| 21 | Anthropic | Claude Code Docs, «Use Claude Code features in the SDK» | нет на странице | https://code.claude.com/docs/en/agent-sdk/claude-code-features.md | 25.12.2026 |
| 22 | Anthropic | Claude Code Docs, «Configure permissions» (Agent SDK) | нет на странице | https://code.claude.com/docs/en/agent-sdk/permissions.md | 25.12.2026 |
| 23 | Anthropic | Claude Code Docs, «Send messages to a running agent» | нет на странице | https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode.md | 25.12.2026 |
