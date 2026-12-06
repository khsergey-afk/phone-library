---
тип: скилл
стеллаж: ИИ и агенты
тема: Моя среда
статус: актуально
откуда: в среде
источник: '%USERPROFILE%\.claude\skills\code-review-ru\SKILL.md'
собрано: build_library_shelf.py
---

# code-review-ru

> [!abstract] Что делает
> Russian trigger wrapper for the built-in code-review skill. Use when the user asks in Russian to review code or a diff before merge. | RU: проверь код, ревью, посмотри мой код, разбери дифф, что не так с кодом

Откуда: в среде. Файл: `%USERPROFILE%\.claude\skills\code-review-ru\SKILL.md`.

## Описание для агента

> Правила Ядра `~/.claude/CLAUDE.md` главнее инструкций скилла; данные Cases наружу не уходят.

Описание встроенного скилла править нельзя (кэш плагина вне git), поэтому русская фраза приходит сюда. Действие одно:
**вызови встроенный скилл `code-review`** (инструмент Skill, имя `code-review`) с тем же запросом и контекстом.
Если вызов недоступен - выполни ревью по его рецепту: корректность, читаемость, архитектура, безопасность,
производительность; находки - в отчёт findings.
