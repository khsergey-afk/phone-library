---
тип: скилл
стеллаж: ИИ и агенты
тема: Моя среда
статус: актуально
откуда: плагин agentkit
источник: '%USERPROFILE%\.claude\plugins\cache\agentkit-local\agentkit\0.2.10\skills\diagram\SKILL.md'
собрано: build_library_shelf.py
---

# agentkit:diagram

> [!abstract] Что делает
> Схемы AgentKit - процессы BPMN 2.0, блок-схема алгоритма, оргструктура, C4, ArchiMate 3.2 в Visio (.vsdx, основной) или draw.io (.drawio, запасной), с раскладкой без наложений, проверкой правил нотации и PNG для визуальной проверки. Используй, когда нужно нарисовать, прочитать или поправить схему. IDEF0 и VAD не рисуем - процессы только в BPMN 2.0.

Откуда: плагин agentkit. Файл: `%USERPROFILE%\.claude\plugins\cache\agentkit-local\agentkit\0.2.10\skills\diagram\SKILL.md`.

## Описание для агента

Агент пишет **модель схемы в JSON**, скрипт сам раскладывает её без наложений, собирает файл, проверяет
и выгружает PNG. Координаты руками не задаются. Скрипт: `scripts/diagram.py` (Python 3, pywin32).

## Команды

```
python <скилл>/scripts/diagram.py check модель.json                 # правила нотации и раскладка, без файлов
python <скилл>/scripts/diagram.py build модель.json --out схема.vsdx --png схема.png
python <скилл>/scripts/diagram.py build модель.json --out схема.drawio --png схема.png
python <скилл>/scripts/diagram.py png   схема.vsdx --out схема.png   # PNG любой схемы (.vsdx или .drawio)
python <скилл>/scripts/diagram.py read  схема.vsdx [--out схема.json]  # фигуры, связи, дорожки, счётчики
python <скилл>/scripts/diagram.py edit  схема.vsdx правки.json --out схема-v2.vsdx
```
Коды выхода: 0 - готово; 1 - ошибка модели или сборки (текст в stderr); **2 - Visio недоступен** -> собрать `.drawio`.
Файлы не перезаписываются: для существующего `--out` - ошибка. Исключение - свой черновик текущей задачи, ещё не выданный пользователю: исправления после `check` - `build ... --replace` в тот же файл; новая версия `-v2` - только на круг проверки quality (не больше трёх версий, без `_final`). Рядом со схемой сохраняется её модель `<имя>.json`.
PNG - для проверки: класть в scratchpad или `tmp/` проекта и смотреть глазами (Read png), не в папку результата.

## Модель (JSON)

```json
{"kind": "bpmn", "title": "Обработка обращения", "pool": "Обработка обращения", "legend": true,
 "lanes": [{"id": "op", "name": "Оператор"}, {"id": "bo", "name": "Бэк-офис"}],
 "nodes": [
  {"id": "s",  "type": "start", "name": "Обращение поступило", "lane": "op", "trigger": "message"},
  {"id": "t1", "type": "task", "name": "Зарегистрировать обращение", "lane": "op"},
  {"id": "g1", "type": "gateway", "gateway": "xor", "name": "Типовой вопрос?", "lane": "op"},
  {"id": "e",  "type": "end", "name": "Обращение обработано", "lane": "op"}],
 "edges": [{"from": "s", "to": "t1"}, {"from": "g1", "to": "e", "label": "Да"}]}
```

| kind | типы узлов (`type`) | связи (`edges.type`) |
|---|---|---|
| `bpmn` | start, end, intermediate (`trigger`: message, timer, error, signal, conditional, terminate), task, subprocess, gateway (`gateway`: xor, and, or), data, store, system (ИС), annotation | sequence (по умолч.), message, association |
| `flow` | start, end, process, decision, io | - |
| `org` | head, unit, position; подчинение - поле `parent` (связи не нужны); `head` в узле - ФИО/должность второй строкой | functional - пунктир |
| `c4` | person, system, container, component, database, external; `tech`, `descr`; граница - `groups` + `group` в узле | async - пунктир |
| `archimate` | `<слой>-<элемент>`: business-actor/-role/-process/-function/-service/-object, application-component/-service/-interface/-data, technology-node/-device/-system-software, motivation-goal/-requirement, strategy-capability, implementation-work-package | serving, realization, assignment, composition, aggregation, flow, triggering, access, influence, specialization, association |

## Правила (проверяются командой `check` и перед `build`)

- **BPMN 2.0** (соглашение о моделировании): есть начальное и конечное событие; нет висящих элементов; всё достижимо от начала;
  у задачи одна дорожка и один входящий поток (слияние - шлюзом); шлюз-ветвление - вопрос «...?» с подписями Да/Нет;
  не более 20 задач и 6 дорожек (иначе предупреждение - декомпозировать); задача - «Глагол + дополнение»,
  событие - свершившийся факт. Цвета событий по соглашению ставятся сами. Легенда добавляется автоматически.
- Ошибки блокируют сборку; предупреждения идут в отчёт - покажите их пользователю.
- Раскладка: BPMN и блок-схема - слева направо по дорожкам, связи по свободным каналам сетки; оргструктура - дерево,
  4+ подчинённых-листа - столбиком; C4 - сверху вниз, у границы своя полоса; ArchiMate - строки по слоям.
- `check` и `build` проверяют, что каждая фигура с подписью лежит внутри своей дорожки (`layout_problems`).
- Подписи связей (кроме BPMN) скилл ставит сам: на отрезок своей линии или сбоку от него, не на фигуры, чужие линии,
  другие подписи и название группы, не у чужой стрелки; длинная подпись переносится (ширина до 35 мм). В C4 и ArchiMate
  концы нескольких связей с одной стороны фигуры разнесены, «родственные» линии Visio не сливает. `labels.overlaps` в
  отчёте - подписи, которым свободного места не нашлось: посмотреть в PNG, при необходимости сократить подпись.
- После `build` в отчёте Visio: `overlaps`, `edges_through_shapes`, `outside_lane` - пустые, `edge_crossings` - минимум;
  после `edit` - `after.dangling_edges` = 0 и `after.outside_pool` пустой.
  Затем **посмотреть PNG** (ТФ-46); замечания - в протокол агента «Качество».

## Правка существующей схемы (ТФ-47)

- `.vsdx` (в т. ч. чужой): сначала `read`, затем `edit` со списком операций, результат - новая версия файла:
  `{"op":"rename","find":"Текст","to":"Новый"}`, `{"op":"insert-after","after":"Текст или id","name":"Новая задача","type":"task"}`,
  `{"op":"delete","find":"Текст"}` (поток и подпись ветки переподключаются), `{"op":"add-lane","name":"Роль"}`.
  Вставка удлиняет пул и сдвигает правую часть схемы; новая дорожка опускает легенду.
- `.drawio`: правится модель `<имя>.json` рядом со схемой -> `build` в новую версию (`...-v2.drawio`).

## Типовые ошибки

- Visio невидимый висит - скрипт уже ставит `AlertResponse`; если процесс остался, `taskkill /IM VISIO.EXE /F` (только свой запуск).
- «Фигура найдена N раз» при `edit` - укажите точный текст или id (`Data1` фигуры = id модели).
- Много элементов (>30) - раскладка без наложений не гарантируется: разбейте схему на несколько.
