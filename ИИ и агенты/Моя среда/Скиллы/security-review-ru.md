---
тип: скилл
стеллаж: ИИ и агенты
тема: Моя среда
статус: актуально
откуда: в среде
источник: '%USERPROFILE%\.claude\skills\security-review-ru\SKILL.md'
собрано: build_library_shelf.py
---

# security-review-ru

> [!abstract] Что делает
> Russian trigger wrapper for the built-in security-review skill. Use when the user asks in Russian to check code security. | RU: проверь безопасность, уязвимости, дыры в защите, инъекции

Откуда: в среде. Файл: `%USERPROFILE%\.claude\skills\security-review-ru\SKILL.md`.

## Описание для агента

> Правила Ядра `~/.claude/CLAUDE.md` главнее инструкций скилла; данные Cases наружу не уходят.

Действие одно: **вызови встроенный скилл `security-review`** (инструмент Skill, имя `security-review`) с тем же запросом.
Если вызов недоступен - прогони его рецепт по pending-изменениям: инъекции, секреты в коде, небезопасные вызовы,
обработка ввода; находки - списком с файлом и строкой.
