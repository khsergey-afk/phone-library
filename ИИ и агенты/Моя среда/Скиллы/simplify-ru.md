---
тип: скилл
стеллаж: ИИ и агенты
тема: Моя среда
статус: актуально
откуда: в среде
источник: '%USERPROFILE%\.claude\skills\simplify-ru\SKILL.md'
собрано: build_library_shelf.py
---

# simplify-ru

> [!abstract] Что делает
> Russian trigger wrapper for the built-in simplify skill. Use when the user asks in Russian to simplify or clean up code. | RU: упрости код, почисти код, сделай проще, убери лишнее

Откуда: в среде. Файл: `%USERPROFILE%\.claude\skills\simplify-ru\SKILL.md`.

## Описание для агента

> Правила Ядра `~/.claude/CLAUDE.md` главнее инструкций скилла; данные Cases наружу не уходят.

Действие одно: **вызови встроенный скилл `simplify`** (инструмент Skill, имя `simplify`) с тем же запросом и контекстом.
Если вызов недоступен - упрощай без смены поведения: переиспользование готового, сжатие лишней абстракции,
чистка мёртвого кода; качество, не баги.
