# Уровни среды Claude Code: приоритеты и отключение для проекта

**Вывод.** Документированная механика уровней (scope) даёт три модели: «побеждает более узкий уровень» —
MCP-серверы (local → project → user) и субагенты (project → user), «побеждает более широкий уровень» —
навыки (personal → project, противоположно субагентам), «всё складывается» — хуки и память (CLAUDE.md/
AGENTS.md). Отключить элемент «для одного проекта, не трогая глобально» можно: коннекторы —
`disabledMcpServers` в секции проекта `~/.claude.json` (та механика, что пишет панель `/mcp`); агенты —
deny-правило `Agent(имя)` в проектном `.claude/settings.json`; навыки — `skillOverrides` в проектном
`.claude/settings.local.json`. Для хуков точечного отключения нет — только `disableAllHooks` целиком
(проектный `false` побеждает пользовательский `true`), либо удалить запись из файла. При совпадении имён
MCP-конфиг не сливается по полям — берётся запись победителя целиком; конфликт правил памяти машиной не
разрешается (модель выбирает произвольно), противоречия ловит анкета правил, а не приоритет.
Проверено по докам 09.12.2026 и по локальному `~/.claude.json` (ключ `disabledMcpServers` присутствует
в нескольких проектных секциях — механика работает в этой среде).

## Разбор

### 1. MCP-серверы

- Хранение: local (по умолчанию) и user — в `~/.claude.json`; project — `.mcp.json` в корне проекта.
- Приоритет при совпадении имён: local → project → user → плагины → коннекторы claude.ai;
  `managedMcpServers` выше всех. «The entire server from that source is used; fields are not merged
  across scopes» — поля между уровнями не сливаются.
- Per-project opt-out: тумблер в панели `/mcp` пишет `disabledMcpServers` в секцию конкретного проекта
  `~/.claude.json`; сервер остаётся в конфиге, но не подключается в этом проекте (статус «⊘ Disabled for
  this project»). Отдельные списки `disabledMcpjsonServers`/`enabledMcpjsonServers` управляют одобрением
  серверов из `.mcp.json` — с opt-out не связаны. Сброс выборов проекта: `claude mcp reset-project-choices`.
- Источник: https://code.claude.com/docs/en/mcp

### 2. Субагенты

- Приоритет: managed settings → флаг `--agents` → `.claude/agents` проекта → `~/.claude/agents` → плагины.
  «When multiple subagents share the same name, Claude Code uses the one from the higher-priority location».
  Проектные ищутся вверх по дереву — ближайший к рабочей папке побеждает.
- Отключение: поля `enabled` в паспорте нет. Способ — `{"permissions": {"deny": ["Agent(имя)"]}}`,
  работает и для встроенных; правило в проектном `.claude/settings.json` — и есть отключение глобального
  агента в проекте.
- Источник: https://code.claude.com/docs/en/sub-agents

### 3. Навыки (skills)

- Приоритет: enterprise → personal (`~/.claude/skills`) → project (`.claude/skills`) — личный навык
  побеждает проектный. «With `deploy` in both `~/.claude/skills/` and the project's `.claude/skills/`,
  `/deploy` runs the personal one». Команды слиты со скиллами; при коллизии скилл побеждает файл команды.
- Отключение: шапка (`disable-model-invocation`, `user-invocable: false`); `skillOverrides` со значениями
  `"on"`/`"name-only"`/`"user-invocable-only"`/`"off"` — меню `/skills` пишет его в проектный
  `.claude/settings.local.json`, значит личный навык отключается точечно для одного проекта;
  `disableBundledSkills` — для встроенных. На плагинные `skillOverrides` не действует.
- Источник: https://code.claude.com/docs/en/skills

### 4. Хуки

- Уровни (`~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed,
  плагины) складываются: «Hook entries merge across settings levels rather than replacing each other».
  Дубликат одного обработчика выполняется один раз.
- «There is no way to disable an individual hook while keeping it in the configuration» — точечного
  отключения нет. `disableAllHooks: true` — всё или ничего; проектный `false` побеждает пользовательский
  `true`, managed не гасится снизу.
- Источник: https://code.claude.com/docs/en/hooks

### 5. Slash-команды

- Слиты со скиллами (`.claude/commands` работает как прежде); приоритет и отключение — как у навыков
  (personal → project; `skillOverrides`, deny `Skill(имя)`).
- Источник: https://code.claude.com/docs/en/skills

### 6. Память (CLAUDE.md / AGENTS.md)

- Все найденные файлы конкатенируются: managed → `~/.claude/CLAUDE.md` → проектный `CLAUDE.md` →
  `CLAUDE.local.md`; по дереву от верхних к рабочей папке. «All discovered files are concatenated into
  context rather than overriding each other».
- «Neither set overrides the other: if a user rule and a project rule conflict, Claude may follow either
  one» — конфликт не разрешается механически.
- AGENTS.md читается по умолчанию, только если на проектном пути нет CLAUDE.md/CLAUDE.local.md;
  переключатель — «Project instructions» в `/config` (`claude-md-or-agents-md`).
- Источник: https://code.claude.com/docs/en/memory

### Чего в документированной механике нет

- Точечного отключения отдельного user-хука для проекта (только удаление записи или `disableAllHooks`).
- Поля `enabled`/`disabled` в шапках паспортов субагентов и навыков (отключение — через settings).
- Поля `disabled` внутри `.mcp.json` (project opt-out живёт в `~/.claude.json`, не в файле проекта).
- Слияния полей MCP-конфига между уровнями (берётся запись победителя целиком).
- Действия `skillOverrides` на плагинные навыки (только `/plugin`).
- «Проект перекрывает user» для хуков и памяти (там слияние; перекрытие документировано только для MCP,
  субагентов и навыков — у навыков порядок противоположен субагентам).

## Основания

- Официальные доки Claude Code, чтение 09.12.2026: mcp, sub-agents, skills, hooks, memory
  (адреса в разделах выше).
- Локальная проверка `~/.claude.json`: ключ `disabledMcpServers` в нескольких проектных секциях;
  `enabledMcpServers` не встречается.

## Допущения

- Страницы доков на дату 09.12.2026; механика может меняться в будущих версиях CLI — при возврате к
  теме перечитать разделы mcp/skills/hooks.
- Проверка локального файла сделана агентом по докам (grep-факты со строками 1832/1941/2556/3753);
  при использовании в коде править машины записи аккуратно — чужие секции `~/.claude.json` не трогать.
