---
тип: скилл
стеллаж: ИИ и агенты
тема: Моя среда
статус: актуально
откуда: в среде
источник: '%USERPROFILE%\.claude\skills\omniscope-ru\SKILL.md'
собрано: build_library_shelf.py
---

# omniscope-ru

> [!abstract] Что делает
> Russian trigger wrapper for the OmniScope plugin orchestrator. Use when the user says «омнископ» or its misspellings «оминископ», «омнископе», «омнископом», «омни», or asks in Russian to do a management deliverable through OmniScope: презентация, презу, колода, слайды, pptx, питч, доклад, концепция, ТЗ, справка, письмо, протокол, план-график, расчёт книгой Excel, схема процесса. | RU: омнископ, оминископ, омни, омнископе, омнископом, плагин омнископ, оркестратор омнископ, через омнископ, со всеми агентами, цикл проверки, OmniScope, презентация, презу, колода, слайды, pptx, питч

Откуда: в среде. Файл: `%USERPROFILE%\.claude\skills\omniscope-ru\SKILL.md`.

## Описание для агента

> Правила Ядра `~/.claude/CLAUDE.md` главнее инструкций скилла; данные Cases наружу не уходят.

Русское слово пользователя приходит сюда. Действие одно: **вызови скилл плагина `omniscope`** (инструмент Skill,
имя ровно `omniscope`) с тем же заданием, без пересказа и без сокращений. Он поднимает оркестратора: разбор задачи,
маршрутизация по типу файла-результата, субагенты `omniscope:business`, `omniscope:architect`, `omniscope:data`,
`omniscope:pm`, `omniscope:presentation`, `omniscope:quality`, сборка скиллами `omniscope:pptx`, `omniscope:word`, `omniscope:excel`,
`omniscope:diagram`, `omniscope:project`, `omniscope:ingest`, `omniscope:library`.

Задача про презентацию, доклад или колоду приходит сюда первой. `omniscope:pptx` - инструмент ведущего агента,
а не самостоятельный сборщик: профиль, тексты слайдов и проверка качества - в оркестраторе.

Дальше работают его правила, не эти:

- файл-результат собирает агент плагина (`Agent(subagent_type: "omniscope:…")`), проверяет `omniscope:quality`
  последним перед выдачей; главный контекст не собирает `.pptx`/`.docx`/`.xlsx` сам (Ядро п. 3, А-16; шлюз —
  `hooks/model-router.js`, ветка `Skill omniscope*`);
- результат - файлом в рабочем формате, без PDF-дублей; 3-5 строк итога, основания у каждой цифры.

Если вызов скилла `omniscope` недоступен (плагин не загрузился) - скажи об этом одной строкой и работай по тому же
рецепту вручную: тип результата -> ведущий агент -> проверка; либо предложи проверить `plugins/installed_plugins.json`.
