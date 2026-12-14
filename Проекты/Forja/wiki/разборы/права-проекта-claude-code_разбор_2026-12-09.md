# Права и режим работы агента в настройках проекта Claude Code

**Вывод.** Ограничения агента на уровне проекта живут в двух файлах: общий для всех
`.claude/settings.json` (коммитится в git намеренно) и личный `.claude/settings.local.json` (Claude Code
сам добавляет маску в глобальные git-excludes при первой своей записи — вручную гитигнорить не нужно;
созданный руками файл игнорировать сам). Внутри — `permissions`: списки `allow` (без вопроса), `ask`
(спрашивает) и `deny` (запрещено) с правилами вида `Bash(git push *)`, режим по умолчанию
`permissions.defaultMode` и расширение рабочей зоны `additionalDirectories`. Порядок разбора правил
жёсткий: **deny → ask → allow**, специфичность порядок не меняет; списки из разных файлов сливаются,
а не замещаются. Режимы `auto` и `bypassPermissions` из проектных файлов не действуют — только
пользовательский `~/.claude/settings.json`, managed или флаг запуска. Правила исполняет Claude Code,
а не модель; файлы настроек перечитываются живой сессией без перезапуска. Проверено по докам 09.12.2026
(settings, permissions, permission-modes).

## Разбор

### 1. Файлы и приоритет

- Стек «сверху вниз»: managed (организация) → `--settings` (сессия) → `.claude/settings.local.json`
  → `.claude/settings.json` → `~/.claude/settings.json`. Один и тот же ключ — значение из высшего
  источника; списки правил (`permissions.allow` и др.) — слияние из всех файлов.
- local — «You, in this one project only» («Personal overrides for one project»); общий —
  «Everyone working in the folder» («Team permissions, hooks, plugins, env»).
- Git: общий файл — «commit it so teammates get it»; local — «Claude Code keeps it out of git when it
  creates the file» (маска `**/.claude/settings.local.json` в глобальный excludes, не в `.gitignore`
  проекта). Allow-правила local действуют без trust-шага, пока файл не закоммичен; allow и
  `additionalDirectories` из закоммиченного файла работают только после доверия папки, deny/ask — сразу.
- На Windows (и вне git-репозитория) local от кнопки «Yes, and don't ask again» пишется в стартовый
  каталог, а не в корень репозитория — для показа «откуда правило» проверять оба места.
- Доверие к папке и per-project состояние — в `~/.claude.json` (отдельный файл состояния, руками не править).
- Файлы перечитываются живой сессией: «watches your settings files and reloads them when they change».

### 2. Правила allow/ask/deny

- Определения: allow — «use the specified tool without manual approval»; ask — подтверждение; deny — запрет.
- Разбор: «Rules are evaluated in order: deny, then ask, then allow. The first match in that order
  determines the outcome, and rule specificity doesn't change the order» — deny не обходится узким allow,
  ask сильнее allow.
- Формат: `Tool` или `Tool(specifier)`: `Bash(npm run build)` (точно), `Bash(git push *)` (маска),
  `Read(./.env)`, `WebFetch(domain:example.com)`, параметровые `Agent(model:opus)`,
  `Bash(run_in_background:true)`, `Skill(skill:)`. Голое имя в deny (`Bash`) убирает инструмент целиком
  из контекста; deny Bash заодно глушит PowerShell.
- По умолчанию (режим default/Manual) без вопроса: чтения в рабочих каталогах и встроенный набор
  read-only Bash-команд; всё остальное (Bash, правки файлов, WebFetch, WebSearch) — с вопросом.
- Правила исполняет Claude Code, не модель: инструкции в промте и CLAUDE.md правил не меняют.
- Панель `/permissions` показывает все правила с файлом-источником — образец для Forja.

### 3. Режим работы (permissions.defaultMode)

| Значение | Поведение |
|---|---|
| `default` (Manual) | спрашивает перед правками, командами, сетью |
| `acceptEdits` | правки файлов и простые команды файловой системы — без вопроса |
| `plan` | читает и исследует, исходники не правит |
| `auto` | без рутинных вопросов, фоновый классификатор сверяет действие с задачей |
| `dontAsk` | молча отказывает во всём, что спросило бы; разрешённое заранее работает |
| `bypassPermissions` | пропускает вопросы (кроме того, что не одобряется никак) |

- Старт режима: флаг запуска → `defaultMode` из настроек → встроенный default.
- **`auto` и `bypassPermissions` из `.claude/settings.json`/`settings.local.json` не действуют** — только
  user/managed/флаг. Гасить режимы: `permissions.disableBypassPermissionsMode` / `disableAutoMode` =
  `"disable"` (сила — в managed).
- Deny работает во всех режимах, включая bypass. Shift+Tab в сессии циклит режим поверх файла, в файл
  не пишет; на десктопе выбранный режим помнится по папке.

### 4. Git-действия — практический набор

```json
{ "permissions": {
  "allow": ["Bash(git commit *)"],
  "deny":   ["Bash(git push *)"] } }
```

— коммит без вопроса, push запрещён; перенеси правило в `ask`, если нужно спрашивать. Оговорки: `*`
после подкоманды (`Bash(git * main)` — ошибка, о которой предупреждает старт); правило матчит команду
«как написано» — обходные формы (`git -C . push`) не ловит.

### 5. Что ещё проектного влияет на права

- `permissions.additionalDirectories` — рабочая зона шире корня (для авто-чтения и acceptEdits).
- `hooks` — проектные хуки разрешены; PreToolUse-хук — второй контур ограничений (может блокировать вызовы).
- `env` — переменные сессии; большинство значений из общего файла ждут trust.
- `outputStyle` — Claude Code пишет в local (на права не влияет).

### Чего в документированной механике нет

- «Память выбранного в Shift+Tab режима по папке» в CLI (память по папке — только десктопный селектор).
- Действия `auto`/`bypassPermissions` из проектных файлов (осознанное ограничение, до v2.1.257 bypass
  работал отовсюду).
- Поля для правки правил через файл другого уровня: правило живёт там, куда его записали (`/permissions`
  или руками), перелива между уровнями нет.

## Основания

- Официальные доки Claude Code, чтение 09.12.2026: settings, permissions, permission-modes
  (адреса в тексте), индекс доков от 09.12.
- Цитаты дословные — в тексте выше; хвост страницы permissions (Read/Edit-паттерны, MCP-правила, Agent)
  дочитан не полностью, для форматов этих правил при реализации перечитать страницу в браузере.

## Допущения

- Механика может меняться между версиями CLI (пример: bypass из файлов перестал действовать после
  v2.1.257) — при возврате к теме перечитать settings/permissions.
- Для Forja: правки от имени владельца целесообразно писать в `settings.local.json` (высший файловый
  приоритет, без trust-шага, вне git); «для команды» — в `settings.json`. Проверить на живом CLI
  поведение перечитывания после записи файлов инструментом Forja (гипотеза, план проверки — живой сеанс).
