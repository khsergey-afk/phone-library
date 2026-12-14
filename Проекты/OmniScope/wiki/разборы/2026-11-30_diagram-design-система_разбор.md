---
тип: разбор
вопрос: "Как устроена система diagram-design v2.6.181 и что из её организации переносить в OmniScope"
дата: 2026-11-30
проект: OmniScope
направление: скиллы diagram и pptx
статус: действует
---

# diagram-design v2.6.181: система из справочников, проверок и процесса — что переносить в OmniScope

**Вывод.** diagram-design — не «скилл с инструкцией», а конвейер: тонкий роутер (SKILL.md, 387 строк) + 71 справочник
с условиями загрузки + 216 скриптов, из которых 42 верификатора и 56 adversarial-тестов держат правила кода, а не
красноречие. Главная идея для нас: каждое правило, которое можно проверить скриптом, живёт как проверка; справочник
только направляет загрузку и объясняет смысл. Переносить в OmniScope в порядке приоритета: (1) верификатор
геометрии HTML-диаграмм с adversarial-тестами — у нас его нет совсем; (2) условия загрузки «когда НЕ грузить» в каждом
справочнике; (3) секции «Самопроверка» и параметрический контракт в шаблоне-типа; (4) ADR-реестр для архитектурных
решений плагина; (5) docs-sync-сверку «описание называет каждый тип». Не переносить: мультиплатформенные манифесты,
animation, URL-onboarding, авто-версии, маркетинговые ассеты.

Ниже пути от корня клона (`tmp/2026-11-30_diagram-design-разбор/diagram-design/`, дальше — `клон/`) и от корня репо
OmniScope (`src/omniscope/...`).

---

## 1. Сводка: что за система и её масштаб

**Что это.** Плагин-скилл Cathryn Lavery (MIT, © 2025): рисует 52 типа диаграмм как один сам-contained HTML + inline SVG
«в вашем бренде», с импортом draw.io / Mermaid / Excalidraw / PlantUML и экспортом PNG / SVG / PDF. Не Mermaid и не
chart-библиотека: каждое изображение — рукописный SVG по справочнику типа, агент только следует контракту.
README:1: «An agent skill that draws diagrams as one self-contained HTML + SVG file, in your brand. 52 diagram types.
No shadows. No Mermaid slop».

**Версия и срез.** v2.6.181, во всех пяти манифестах (`.claude-plugin/plugin.json` и остальных); единственный коммит
клона — `795eec4 chore(release): bump plugin manifests to 2.6.181` (история срезана, датировать отдельные изменения
по git log нельзя — только по CHANGELOG). Наша адаптация сделана с v2.6.74 (методика.md:3), то есть отстаёт на
107 патчей.

**Масштаб по слоям** (791 файл без `.git`, подсчёт `find`):

| Слой | Файлов | Что внутри |
|---|---|---|
| `skills/diagram-design/references/` | 71 | 52 `type-*.md` + 19 сквозных (layout-budget, output-spec, style-guide, profiles, onboarding, doctor, animation, primitives-core, import/export, semantic-patterns); 10 657 строк суммарно |
| `skills/diagram-design/assets/` | 245 | 238 `example-*.html` (по 3 варианта на тип: light/dark/full) + 5 шаблонов + галерея `index.html` |
| `skills/diagram-design/scripts/` | 9 | 9 768 строк: 4 экстрактора импорта (drawio 995, mermaid 2073, plantuml 2118, excalidraw 736), 3 экспортёра (svg 1624, pdf 256, png 93), `self_check.py` 1177, `verify_geometry.py` 696 |
| корневой `scripts/` | 216 | 42 `verify-*.py`, 56 `test-*.py`, 6 `build-*.py`, 11 утилит, `fixtures/` 13, `vendor/icons/` |
| `prompts/` | 6 | Pi-промпты (doctor, export-diagram, import-*, profile) |
| `commands/` | 7 | Claude-команды (slash) на те же сценарии |
| `docs/` | 163 | adr 21, screenshots 109, pr-previews 25, hero 5, superpowers 2, cookbook 1 |
| `.github/` | 50 | 4 workflow (ci, auto-bump, pages, ci-configuration) |
| платформенные манифесты | 7 | `.claude-plugin` (2), `.codex-plugin`, `.factory-plugin` (2), `.qoder-plugin`, `.agents/plugins` |
| корневые документы | 13 | README 59 КБ, CONTRIBUTING 51 КБ, CHANGELOG 12 КБ, LICENSE, THIRD_PARTY_LICENSES, AGENTS.md/CLAUDE.md, PRIVACY, SECURITY, `.maintainer-policy.json` 8 КБ |

Соотношение, которое стоит запомнить: на один справочник типа в среднем приходится ~1,4 проверяющего скрипта
(42 корневых verify + 2 в скилле на 52 типа — многие verify типоспецифичны: verify-polar, verify-sankey,
verify-waterfall, verify-sbgn и т.д.), и на каждый верификатор — adversarial-тест (56 `test-verify-*`).

**Главный вывод для OmniScope — семь пунктов:**

1. **Роутер тонкий, знания — в справочниках, правила — в скриптах.** SKILL.md держит только маршрутизацию и
   универсальные лимиты (9 узлов / 12 стрелок / 2 акцента, SKILL.md:243-250); всё остальное грузится по ссылке.
   ADR 0004 зафиксировал это как принцип: «SKILL.md is a router; detail loads from two routed references».
2. **У каждого справочника — условие загрузки, включая «когда НЕ грузить».** animation.md:3: «Load this reference only
   when motion is explicitly requested or materially clarifies order...». Это экономит контекст агента.
3. **Правило считается правилом, только если его проверяет скрипт.** Шесть коннекторных правил SKILL.md §6
   сопровождаются `verify_geometry.py` (маски, ортогональность, порты, транзит за чужим боксом), а к верификатору
   идёт adversarial-тест, который мутирует эталон и требует конкретное сообщение об ошибке.
4. **Контракты кода в прозе дословны.** Справочник называет точную команду, точный атрибут и точное поведение
   проверки: type-architecture.md:93 «`scripts/verify-architecture-containment.py` fails a `managed` node whose bounds
   fall inside any `traffic` scope, and an `endpoint` that is not inside one».
5. **Кожа (skin) отделена от грамматики.** Цвета живут ролями в style-guide.md, с контрастным контрактом WCAG,
   который тоже проверяется скриптом (`verify-contrast.py`); типосправочники не знают hex-значений. Это наш же
   принцип Stylekit — у них он доведён до CI-гейта.
6. **Процесс — часть системы:** 21 ADR, CHANGELOG по Keep a Changelog, версии бампятся автоматически после merge
   (ADR 0009), мультиплатформенность — один корень, пять манифестов (ADR 0008), 109 локальных гейтов в
   `.maintainer-policy.json`, которые CI сверяет с самим файлом политики.
7. **Документация и маркетинг разделены со справочниками:** картинки — в docs/ (hero, screenshots, pr-previews),
   в references/ — только текст и код. Ни одной картинки в справочнике.

---

## 2. Слой «Справочники references\» (71 файл)

### Группировка

- **52 `type-*.md`** — по одному на визуальный тип: раскладка, разметка, лимиты, анти-паттерны, примеры. От 20
  (type-timeline; type-venn — 26) до 490 строк (type-process); медиана 80. Замер 01.12.2026 (было ошибочно
  «от 100, медиана ~180» — исправлено по аудиту).
- **4 `import-*.md`** (drawio 181, mermaid 150, excalidraw, plantuml) + **`export.md`** (394) +
  **`export-registry.md`** — процедуры импорта/экспорта; каждый маршрут начинается с вызова экстрактора из `scripts/` скилла.
- **5 `primitive-*.md`** — строительные блоки: primitives-core (146 — маркеры, нода, легенда, полный текст шести
  правил коннекторов), annotation, icons (827 — каталог иконок с категориями), sketchy, terminal.
- **Сквозные:** layout-budget (105), output-spec (278), style-guide (232), profiles (183), onboarding (368),
  doctor, semantic-patterns (154), animation (146).

### Анатомия типового справочника

**animation.md (146 строк) — эталон «условий загрузки».** Строка 3: «Load this reference only when motion is
explicitly requested or materially clarifies order, accumulation, evaluation, containment, or propagation. Otherwise
use mode `none` and ship static HTML». Дальше — восемь пунктов «static-first enhancement contract» с числами
(«`--motion-total` ≤ `8000ms`», «≤8 steps, 12 items», animation.md:105), таблица семантических примитивов с лимитами
и статическим фолбэком для каждого, готовый CSS-блок с `prefers-reduced-motion` и print, и раздел «Export and
verification» с тремя дословными командами (animation.md:119-123) и списком из шести браузерных проверок.

**type-architecture.md (118 строк) — эталон типосправочника.** Секции: Best for → Layout conventions → Connector
style (с SVG-сниппетами elbow-путей) → Crossing arrows (мостик `a 8,8 0 0,1 16,0` с разбором синтаксиса) → Zone
grouping (правило «Zone label: `soft`, never ink at an opacity» с обоснованием контраста) → Containment (машинно-
читаемая грамматика `data-grammar`, `data-scope-kind`, `data-parent` + контракт верификатора) → Anti-patterns →
Examples (5 файлов с вариантами). Ключевое: раздел Containment описывает данные-атрибуты, которые читает
`scripts/verify-architecture-containment.py`, — справочник и скрипт ссылаются друг на друга по имени.

**type-loop.md (223 строка) — эталон «параметрического типа».** Строка 7: «This type is **parametric**. The inputs
in §1 determine station count, angles, edge intersections, connector paths, and viewBox bounds. Identical inputs
should produce identical geometry». Вход — YAML-контракт (станции, хаб, радиус); §2 — детерминированная геометрия
с формулами (пересечение окружности с боксами, компенсация наконечника стрелки `marker_overhang = 1.2`), §4 —
исключения из универсальных правил с ссылкой на прецедент («following the same precedent as Medallion's promotion
arcs», type-loop.md:101), §6 — воспроизводимость чеклистом из 9 пунктов. Это самый близкий к «методу» из нашего
словаря pptx: не картинка, а вычислимый контракт.

**layout-budget.md (105 строк) — бюджет вместо «компактности».** Таблица 4px-сетки (допустимые ширины узлов
80/96/112/120/128/140/144/160/180/200/240/320, зазоры 20-48, паддинги 8/12/16, радиусы 4/6/8), затем ~50 строк
подетальных лимитов: «Max lifelines (sequence) 5», «Max lanes / commits / coral (git graph) 5 / 16 / 2»,
«Max stages / commands / events / read models (event modeling) 6 / 1 / 1 / 1, 2 accent uses» (layout-budget.md:26-73).
Иерархия бюджетов закреплена строкой 20: паттерн может только ужесточать тип, тип — только ужесточать универсальный
бюджет; единственное исключение (SBGN) оговорено явно и «no other type may exceed 9 nodes or 12 arrows by analogy».

### Как справочники ссылаются друг на друга и на скрипты

- SKILL.md даёт короткую версию + обязательную ссылку: «Always load the chosen type reference linked in the guide
  before drawing» (SKILL.md:146); «Full text and edge cases: primitives-core.md § Mandatory connector rules»
  (SKILL.md:226).
- Ссылки идут с якорями на секции: `[style-guide.md § Node type → treatment](style-guide.md#node-type--treatment)`
  (SKILL.md:199). Вершинный docs-sync-верификатор проверяет, что каждый якорь существует (verify-docs-sync.py,
  класс дрейфа 4: «a link into a style-guide.md section must name one of its headings»).
- Скрипты называются по точному пути и режиму запуска: «From the installed skill directory, verify with
  `python3 scripts/verify_geometry.py <file>`» (SKILL.md:233); «From a repository checkout, also run
  `python3 <repo-root>/scripts/verify-motion.py`» (SKILL.md:297) — различены два контекста установки.
- Термины «reference» (справочник) и «rules» (правила) разведены по слоям: reference — файл, который агент грузит
  по условию; rules — нормативное содержимое («Mandatory connector rules» живут в SKILL.md одной строкой каждое,
  полный текст — в primitives-core). «Gate» — то, что блокирует выпуск (§9 Taste Gate, CI-gates).

### Чем их система глубже нашей адаптации

Наш путь (`src/omniscope/skills/diagram/references/аналитические/`): 31 тип из их 52, адаптация с v2.6.74,
методика.md на 98 строк вместо 19 сквозных справочников на ~2 400 строк. Конкретные пробелы:

1. **21 тип не перенесен:** sequence, state, ER (er), db-schema, steps, git-graph, swimlane, org-chart, exploded,
   axonometric-plan, wardley, service-blueprint, dependency (arc-диаграмма), uml-class, sbgn,
   requirement-traceability, event-modeling, unit-grid, schedule-network, medallion, process. Часть покрыта
   Visio-путём (flowchart→flow, org-chart→org, swimlane/process→BPMN), но sequence, state, ER, UML, schedule-network,
   requirement-traceability не покрыты нигде — а для наших ТЗ и протоколов это ходовые типы.
2. **Нет слоя примитивов:** у нас нет аналога primitives-core (маркеры стрелок, маски подписей, легенда) — общая
   механика размазана по методике.md в 5 строк.
3. **Нет import/export-справочников** — нам пока не нужно (нет запроса на импорт Mermaid), фиксирую как осознанный
   разрыв, не долг.
4. **Нет профилей кожи:** их profiles.md (маркер `.diagram-design` в проекте, библиотека
   `~/.diagram-design/profiles/<slug>.md`, грамматика slug `[a-z0-9][a-z0-9-]{0,63}`) решает задачу «один скилл —
   несколько клиентов». У нас эту роль играет Stylekit с профилями стилей, но «маркер проекта → профиль» механики нет.
5. **Нет doctor-справочника** — диагностика среды (какой python3, на месте ли Playwright) у нас размазана по
   сообщениям скриптов.

**Оценка.** Сильно: условия загрузки, числа в каждом лимите, взаимные ссылки справочник↔скрипт, иерархия бюджетов
«только ужесточение». Слабо: объём стал самоцелью местами (primitive-icons.md на 827 строк — это каталог данных,
который просится в JSON; часть type-справочников повторяет одни и те же советы про coral). Их типовой справочник
по объёму сопоставим с нашим («20-140 строк»): медиана 80, у 40 из 52 — до 150 строк; компактность нашего формата
держится на хвосте распределения — 12 файлов-гигантов (>150 строк, до 490) тянут 60 % их объёма
(замер 01.12.2026; прежняя формулировка «формат компактнее» опиралась на ошибочную медиану ~180 — исправлено
по аудиту). Для нашей команды наш формат читаемее — но выигрывает только при наличии верификатора (см. §3).

**Переносить:** условия загрузки в шапку каждого справочника (у нас их нет ни в методике, ни в типах);
параметрический контракт + чеклист воспроизводимости в шаблон-типа; иерархию бюджетов — уже есть
(методика.md:35-37), усилить формулировкой про исключения («единственный тип-исключение называется явно»);
закрыть 21 неперенесённый тип выборочно по спросу (первые кандидаты: sequence, schedule-network,
requirement-traceability — см. §8).

---

## 3. Слой «Скрипты scripts\» (216)

### Группы корневых скриптов

| Группа | Число | Назначение | Примеры |
|---|---|---|---|
| `verify-<тип>.py` | 42 | типоспецифичные верификаторы: пересчитывают геометрию/данные эталонных диаграмм и падают при дрейфе | verify-polar (радиусы/углы), verify-waterfall («conservation verifier» — суммы сохраняются), verify-sankey (баланс потоков), verify-treemap (площади = значения), verify-heatmap (монотонный рампы прозрачности), verify-sbgn (двудольность), verify-git-graph |
| `test-verify-*.py` | 56 | adversarial-тесты самих верификаторов | test-verify-motion, test-verify-geometry, test-verify-polar… |
| `verify-<процесс>.py` | (входит в 42) | верификаторы процесса и упаковки | verify-plugin-package (манифесты синхронны, версия не тронута в PR), verify-docs-sync (17 классов дрейфа доков), verify-screenshot-freshness (PNG соответствует HTML-источнику по sha256), verify-contrast (WCAG по всем токенам), verify-doctor |
| `build-*.py` | 6 | генераторы артефактов | build-icons (иконки из vendor → icons.html + primitive-icons.md), build-readme-thumbs, build-claude-skill-zip, build-openai-plugin-zip, build-exploded-examples, build-axonometric-plan-examples |
| линтеры | 2 | lint-skin.py (790 строк — кожа, шрифты, a11y, «no shadows», контроллер дословно по SHA-256), lint-render.py (рендер каждого примера в Chromium) | |
| утилиты | 11 | аксонометрия, bump-plugin-version, mojibake-фиксер, html_comments (общая база парсера), screenshot_catalog | |

Плюс `fixtures/` — 13 эталонных входов для импорт-проверок, включая заведомо враждебные: `sample-adversarial.mmd`,
`sample-adversarial.puml`, `sample-adversarial.excalidraw`, `waterfall-plausible-wrong.html` (диаграмма, которая
выглядит правильно, но суммы не сходятся — корм для verify-waterfall).

### Какие правила формализованы проверками

Практически все правила из §4-§9 SKILL.md имеют скрипт-двойник: шесть коннекторных правил → verify_geometry.py
(маска не перекрыта поздней нодой, ортогональность, порты ≥12px, не по границе ноды, не в углу); доступность SVG →
self_check.py + test-lint-a11y; кожа → lint-skin.py (включая «контроллер motion-анимации скопирован дословно,
SHA-256»); контраст → verify-contrast.py; бюджеты сложности → верификаторы типов; синхронность пяти манифестов →
verify-plugin-package.py; свежесть скриншотов README → verify-screenshot-freshness.py (хаши PNG в манифесте).
Правила без скрипта в системе почти не остаются — и это заявлено: ADR 0001 (controller byte-match «enforced twice:
SHA-256 in lint-skin.py and string equality in verify-motion.py»).

### Adversarial-тесты: как устроены

test-verify-motion.py — образец. Берётся канонический шаблон (`assets/template-motion.html`), к нему применяется
точечная мутация через `source.replace(...)`, и проверяется, что верификатор выдал конкретное сообщение:
`check("too-many-steps", source.replace('data-step-count="5"', 'data-step-count="9"', 1), "semantic step count must
be 1..8")`; `check("bad-mode", ..., 'data-motion-mode="cinematic"', "data-motion-mode must be one of")`
(test-verify-motion.py:145-160). Плюс позитивные случаи (канонический шаблон проходит; decorative-иконка со
спрятанной доступностью не ломает проверку) и инвентарная проверка («required shipped motion inventory is parsed
and complete»). То есть тест доказывает, что верификатор ловит именно этот класс ошибки, а не просто «что-то ловит».

Верификатор геометрии (в скилле, `verify_geometry.py`, 696 строк) в докстринге объясняет эвристики и их границы:
«A node is a `<rect>` at least 60x40... A label mask is a `<rect>` 20-200 wide and 8-14 tall... A mask fully
contained in a node is a badge chip (`EXT`, `EDGE`, `ORIG`) and is legal» — и пять классов дефектов коннекторов,
которые он репортит. Это готовая спека для аналога у нас.

### Сравнение с нашими проверками

| | diagram-design | OmniScope pptx | OmniScope diagram |
|---|---|---|---|
| Статический линт | lint-skin.py 790 строк, lint-render.py, verify-contrast | lint_layout.py (текст в рамке, выход за слайд, контраст WCAG 2.1), lint_spec.py (слог), deck_audit.py | self_check.py 392 строки: доступность SVG, один файл, полнота, viewBox (допуск 2px), токен-архитектура (hex только в `:root`), без скриптов — 7 групп |
| Геометрия коннекторов/масок | verify_geometry.py 696 строк + test-verify-geometry | не нужна (нативные фигуры PowerPoint, переносит сам PowerPoint) | **нет** — render-and-look глазами по PNG (методика.md:27-29) |
| Типоспецифичные верификаторы | 42 | тесты вёрстки по типам в scripts/tests (39 файлов, 36 test_*.py) | **нет** — только test_analytic_refs.py (консистентность справочников) |
| Adversarial-тесты линтеров | 56 | частично (тесты builder/линтеров есть, мутационной схемы на эталонах нет как системы) | test_self_check.py есть |
| Свежесть эталонов/скриншотов | verify-screenshot-freshness (sha256) | нет (проверяем на выходе колоды) | нет (эталоны HTML статичны, но их дрейф с справочниками не проверяется) |

**Оценка.** Сильно: мутационная схема тестов, «правило живёт в скрипте», фиксация хэшей эталонов. Слабо: 216 скриптов
без общего тест-раннера (не pytest — каждый test-*.py сам себе main), порог входа для контрибьютора высокий;
verify-screenshot-freshness привязывает docs к артефактам жёстко и падает от любого косметического изменения.
У нас тесты унифицированы pytest'ом — это наше преимущество, которое стоит сохранить при заимствовании схемы.

**Переносить:** (1) `verify_geometry.py`-аналог для наших HTML-диаграмм (маски, перекрытия, выход за viewBox —
последнее у нас уже есть в self_check, добавить коннекторную геометрию и перекрытия текст/нода); (2) схему
adversarial-теста: один канонический эталон на тип + таблица мутаций с ожидаемыми сообщениями — встроить в
существующий pytest, а не копировать их «сам себе main»; (3) фиксацию дрейфа «эталон ↔ справочник» — лёгкий вариант
их verify-docs-sync для нашего _индекс.md (число типов в SKILL.md description = числу строк индекса).

---

## 4. Слой «Промпты и команды»

**SKILL.md (387 строк, ~29 КБ при cap 40 000).** Модель загрузки: §0 гейт стиля при первом запуске («Do not silently
ship default-skinned diagrams into a branded project», SKILL.md:21) → §1 философия («The highest-quality move is
usually deletion», SKILL.md:37; «Target density: 4/10», SKILL.md:46) → §2 «когда НЕ использовать скилл» (список из
четырёх случаев, SKILL.md:54-59) → §3 две таблицы маршрутизации (семантический паттерн → тип; «если показываешь…» →
тип → справочник) → §4 универсальные анти-паттерны (13 строк) → §5 дизайн-система ролями → §6 шесть коннекторных
правил по строке → §7 сетка и бюджет → §8 карточки → §9 чеклист перед выдачей (Taste Gate, ~25 пунктов) → §10
шаблоны и процедура «создать диаграмму» с render-and-look → §11 импорт → §12 вывод и доступность.

Два приёма, которых нет у нас:

- **«Confirm before drawing»** (SKILL.md:148-151): перед рендером агент обязан назвать план одним сообщением — тип,
  пресет размера, что срежет бюджет; пауза пропускается только если запрос уже зафиксировал всё. У нас это есть в
  методика.md:19-21 («План в одном сообщении») — совпадение подтверждает правило.
- **Render-and-look с нормой дефектов** (SKILL.md:329): «Name at least one defect, or say for each item why it does
  not apply; anything you would have to explain apologetically is a defect. Fix by restructuring before nudging
  coordinates... at most twice; when the image is ambiguous about geometry, trust `scripts/verify_geometry.py` over
  your eyes» — и честная деградация: «If Playwright or its browser is missing, skip the step and write
  "automated checks passed; not visually reviewed" in your report». У нас норма «назвать ≥1 дефект» есть
  (методика.md:28-29), доверие скрипту над глазами — нет (скрипта нет).

**prompts/ (6) и commands/ (7).** Одни и те же сценарии в двух форматах: Pi-промпты и Claude slash-команды
(doctor, export-diagram, import-*, profile). Ключевой паттерн — команда не дублирует логику, а делегирует
справочнику: commands/doctor.md:8-9 «Run environment diagnostics... by following
[`skills/diagram-design/references/doctor.md`](...). Treat that reference as the source of truth and do not
reimplement its logic here». В команде — только allowed-tools (Read, Bash, Glob), мандат read-only и контракт отчёта.

**Корневые AGENTS.md/CLAUDE.md.** CLAUDE.md — одна строка `@AGENTS.md` (та же конвенция, что у нас). AGENTS.md —
«Notes for coding agents»: что агенты забывают при добавлении типа (галерея, счётчик `VISUAL_TYPE_COUNT` в трёх
скриптах + пять мест в доках + поправка ADR 0002, манифесты), разделено «The suite fails until these are done» /
«Nothing checks these, so do them in the same PR» — честное разделение автоматических и ручных гейтов.

**Мультиплатформенная упаковка (5 платформ).** ADR 0008: Claude, Codex, Factory, Qoder получают «the smallest
native manifest» каждый, но «Every marketplace resolves to the repository root, where all three hosts reuse
`skills/diagram-design/` and `commands/` without duplication». Пять файлов `plugin.json`/`marketplace.json` несут
идентичные description/version/keywords; дрейф отвергается `verify-plugin-package.py`. Pi получает prompts/.
Итого: один источник истины, ~7 маленьких манифестов, ноль копий скилла.

**Оценка.** Сильно: команда-как-делегат (ноль дублированной логики), явные «when NOT to use», cap на байты SKILL.md
как гейт против распухания роутера. Слабо: five-платформенность — это поддержка сообщества с открытым исходным кодом,
нам не нужно; их SKILL.md description на 1700+ символов перечисляет все 52 типа — для триггеров это плюс, но наш
description короче и точнее адресует задачи клиента.

**Переносить:** паттерн «команда/подкоманда только делегирует справочнику» — проверить наши будущие команды на это;
раздел «когда НЕ использовать» у нашего pptx SKILL.md есть, у diagram — частично (методика.md:8-14), добавить
«одну строку против» в SKILL.md diagram; cap на размер SKILL.md как правило разработки (у нас его нет; SKILL.md
pptx уже 345 строк — рубеж уже близко).

---

## 5. Слой «Процесс и журналы»

**docs/adr/ — 21 файл, 19 номеров** (два номера имеют по два файла: 0015 и 0016 — «state-note-termination» и
«sbgn-is-a-bipartite-process-grammar» делят номер с базовыми ADR). Формат жёсткий и короткий: **Context → Decision →
Consequences**, статус с версией принятия («accepted (v2.3)»), поправки дописываются в тот же файл с датой —
см. ADR 0004, где две амандумы (2026-09-27 «SKILL.md is a router», 2026-11-09 «plugin descriptions summarize»)
рассказывают всю эволюцию одного решения. ADR обязательны: AGENTS.md требует «plus a new amendment in ADR 0002»
при добавлении типа. Это реестр архитектурных решений в чистом виде.

**docs/superpowers/ — планы и спецификации работ.** Два файла на фичу «polar chart»: spec (дизайн-решение: что
входит/не входит в v1, инварианты «radius encodes magnitude linearly», запреты «No filled quantitative wedges,
donut hub, gradients...») и plan (задачи с чекбоксами, каждая задача — Files / Interfaces / шаги; «Step 1: Write the
failing verifier tests» — верификатор пишется раньше эталонов). Планы адресованы «agentic workers» и ссылаются на
суб-скилл исполнения.

**CHANGELOG** — Keep a Changelog + SemVer, 8 групп версий (Unreleased, 2.6…2.0); версии бампит workflow после
merge (ADR 0009: «pull requests do not edit the plugin version» — CI отвергает изменение версии в PR). Каждый
релиз с номером issue.

**.maintainer-policy.json** — политика обслуживания как код: 109 локальных команд-гейтов, versioning (какой
манифест, какой json_pointer), pr_policy, human_gates (шесть ситуаций, требующих человека: product_priority,
security_disclosure, merge_authorization...). CI-гейт `test-maintainer-policy.py` сверяет, что политика совпадает
с реальными workflow — политика не может разойтись с практикой.

**docs/pr-previews/ (25)** — папки-превью фич (arc-diagram, sbgn, waterfall...) для ревью до merge.

**Сопоставление с нашим контуром:**

| У них | У нас | Оценка |
|---|---|---|
| ADR (Context/Decision/Consequences, обязателен при новом типе) | `wiki/log-omniscope.md` (журнал: дата, что, основание) + ТЗ-версии | Наши решения живут в журнале вперемешку с ходом работ; «решение + последствия + статус» не выделены. ADR-слой для архитектурных решений плагина (токен-архитектура, профили, методы) полезен |
| superpowers plans/specs | Forja (задачи, срезы) + `wiki/<работа>/` исследования | Эквивалентно по функции; их «верификатор раньше эталона» — приём, который стоит перенести в конвейер доработок |
| CHANGELOG + авто-версии | VERSION в build_plugin.py + запись в журнал при выпуске | Нам достаточно; авто-бамп не нужен (у нас ручной выпуск и один хост) |
| maintainer-policy как код + CI-сверка | run-settings.json прогонов, скрипты `--check` (build_plugin, build_templates, build_library) | Идея «политика проверяется на совпадение с практикой» у нас частично в `--check`-режимах — развить |
| PR-previews | скриншоты в tmp + показ заказчику | Аналог есть, формализации нет — не критично |

**Переносить:** завести `wiki/adr/` (или раздел в journal) с форматом Context/Decision/Consequences для решений
уровня «меняет несколько скиллов»; правило «верификатор пишется раньше эталонов» в конвейер доработок диаграммных
типов. Не переносить: авто-версии, pr-previews как отдельный контур.

---

## 6. Слой «Ассеты»

**skills/diagram-design/assets/ (245)** — не картинки, а работающие HTML: 238 example-файлов (52 типа × до
3 вариантов: light/dark/full + спецварианты вроде example-quadrant-consultant.html) и 5 шаблонов
(template.html, template-dark.html, template-full.html, template-motion.html, template-terminal.html).
Это одновременно: галерея для человека (`index.html` публикуется на GitHub Pages), эталоны для верификаторов
(`--all`-режимы прогоняют все примеры), источник скриншотов README и копипаст-база для агента («Copy the variant
closest to what you want», SKILL.md:325).

**Корневой assets/ (3)** — только логотипы плагина (logo.svg/png, composer-icon.png). **docs/hero/ (5)** — баннер
README с тёмным/светлым режимом и два demo.gif. **docs/screenshots/ (109)** — канонические PNG всех типов для README,
свежесть которых проверяет verify-screenshot-freshness.py по sha256-манифесту. **docs/pr-previews/ (25)** — превью
фич для ревью.

**Где картинки уместны, а где их сознательно нет.** Во всех 71 справочниках references/ — ноль изображений: только
текст, таблицы, SVG-разметка как код и команды. Картинки живут в маркетинге (hero), каталоге для человека
(gallery/screenshots) и процессе ревью (pr-previews). Логика прозрачна: справочник читает агент, и агенту нужна
исполняемая разметка, а не растровая ссылка, которую он всё равно не сравнит с кодом.

**Соотнесение с нашим правилом «не картинки в лоб».** У нас та же линия: эталоны HTML в
`references/аналитические/эталоны/` — код, не скриншоты; PNG — только просмотровая копия в tmp, в результат не идёт
(методика.md:30-31); в pptx визуальный осмотр PNG — отдельный вызов модели со зрением, автор сборки картинку не
открывает (AGENTS.md проекта). Расхождение одно: у них канонические PNG зафиксированы хэшами и проверяются в CI,
у нас просмотровые копии эфемерны. Для эталонов диаграмм это допустимо (эталон — HTML, он и есть источник), но если
заведём README-галерею или показательные материалы — их свежесть надо будет проверять их же верификатором
(их verify-screenshot-freshness-подход).

**Переносить:** ничего из маркетингового слоя; принцип «эталон = исполняемый файл, а не скриншот» уже наш —
зафиксировать его и для новых типов (шаблон-типа.md уже требует «эталон отрисован в PNG и осмотрен», этого
достаточно).

---

## 7. Сравнение с OmniScope по слоям

Таблица: «у них → у нас → разрыв → переносить? (приоритет, труд, эффект)». Труд: S < день, M = дни, L = неделя+.

| Слой | У них | У нас | Разрыв | Перенос? |
|---|---|---|---|---|
| Роутер SKILL.md | 387 строк, cap 40 КБ (гейт), «когда НЕ использовать», confirm-before-draw | diagram 128 строк, pptx 345 строк; план-в-одном-сообщении есть (методика.md:19) | нет cap-гейта на размер; в diagram нет явного «не этот скилл» | да, S: правило «SKILL.md ≤ N строк» в конвейер + строка «когда не использовать» в diagram |
| Справочники типов | 52 типа, параметры+формулы, условия загрузки, ссылки на скрипты | 31 тип (v2.6.74), 20-140 строк, источники правил указаны | 21 тип; нет условий загрузки; нет параметрических контрактов | частично, M: закрыть по спросу sequence/schedule-network/requirement-traceability; условия загрузки — S |
| Сквозные справочники | 19 файлов ~2 400 строк (layout-budget, output-spec, style-guide, profiles, doctor...) | методика.md 98 строк | глубина: сетка-таблица, per-type бюджеты, контракт шрифтов под носитель | частично, S-M: перенести таблицу допустимых размеров сетки и расширенный набор пресетов (у нас 5 пресетов против их 10 — print-a3, social-*, fit отсутствуют) |
| Верификация геометрии | verify_geometry.py 696 строк + adversarial | только viewBox/токены в self_check.py; геометрия — глазами по PNG | главный разрыв: коннекторы, маски, перекрытия текст-нода не проверяются кодом | **да, приоритет 1, M**: верификатор HTML-диаграмм + мутационные тесты на эталоне |
| Типоспецифичные верификаторы | 42 (polar, waterfall-консервация, sankey-баланс...) | нет | честность данных (суммы waterfall, площади treemap) держится на справочнике | да, приоритет 2, M-L: начать с waterfall и sankey (данные в HTML, парсится тривиально) |
| Adversarial-тесты | 56, схема «мутация эталона → ожидаемое сообщение» | pytest-тесты есть, мутационной схемы нет | методика проверки самих проверок | да, S на каждый новый верификатор (схема копируется в pytest) |
| Синхронизация доков | verify-docs-sync.py, 17 классов дрейфа | build_plugin --check, build_templates --check, build_library --check | у нас сверяются сборки, но не «описание называет каждый тип» и не ссылки-якоря | да, S-M: расширить check-скрипт скилла diagram |
| Процесс решений | ADR 21, superpowers plans, maintainer-policy 109 гейтов | журнал, Forja, ТЗ, run-settings | решения не выделены из хода работ | да, S: wiki/adr/ + правило «верификатор раньше эталона» |
| Мультиплатформенность | 5 манифестов, один корень (ADR 0008) | один плагин Claude Code | — | **нет**: один хост, копирование манифестов — чистые издержки |
| Анимация | animation.md + template-motion + verify-motion (530 строк) | JS запрещён нашей архитектурой (методика.md:83) | осознанный разрыв | **нет**: статичный HTML — наше архитектурное решение, SVG для документов и слайдов анимации не требует |
| Онбординг кожи по URL | onboarding.md (fetch сайта → токены) | Stylekit: corp/brand из ассетов, env | у нас нет URL-флоу | **нет** (внешние запросы из скилла — против нашего контура; стиль задаётся владельцем через ассеты) |
| Ассеты | 238 эталонов-примеров, 109 скриншотов CI-guarded | 31 эталон HTML, просмотровые PNG в tmp | эталонов на тип 1 против их 3 (light/dark/full) | частично, S: тёмный/полный вариант только там, где задача реально требует (доклады тёмные) |

**Отдельно по четырём кандидатам в задачи:**

1. **Верификатор HTML-диаграмм** — у нас его нет. Что взять: концепцию verify_geometry.py (эвристики «нода = rect
   ≥60×40», «маска = rect 20-200×8-14», классы дефектов), их докстринг как спеку; реализацию писать свою под наши
   токен-эталоны. Труд M, эффект: уход от «осмотра глазами» как единственной проверки геометрии; сейчас PNG-осмотр
   ловит дефекты поздно и зависит от внимательности модели.
2. **Усиление шаблона-типа** — добавить секции «Самопроверка» (какие проверки self_check/verify_geometry должны
   пройти на эталоне этого типа) и «Параметры» (входные величины, если тип вычислимый — как type-loop §1);
   «дословные контракты кода» — упоминание точной команды проверки в справочнике типа. Труд S, эффект: справочник
   перестаёт быть только прозой.
3. **Условия загрузки справочников** — первая строка каждого справочника: «грузи, когда X; не грузи, когда Y».
   Труд S, эффект: экономия контекста, предсказуемость поведения агента.
4. **ADR-практика** — `wiki/adr/NNNN-<решение>.md`, Context/Decision/Consequences, амандумы с датой в тот же файл;
   обязательный при изменении контракта между скиллом и скриптами. Труд S, эффект: решения перестают быть
   археологией журнала.

---

## 8. Выводы

### Приоритетный список переносов (топ-5)

| # | Перенос | Труд | Эффект | Куда |
|---|---|---|---|---|
| 1 | Верификатор геометрии HTML-диаграмм (маски/перекрытия/коннекторы) + мутационные pytest-тесты на эталоне | M | геометрия проверяется кодом, а не только глазами; PNG-осмотр становится второй линией | `src/omniscope/skills/diagram/scripts/`, задача в Forja |
| 2 | Условия загрузки («когда НЕ грузить») в шапки справочников методики и типов | S | контекст агента и предсказуемость | `references/аналитические/` |
| 3 | Секция «Самопроверка» + параметрический контракт в шаблоне-типа.md; упоминание команды проверки в каждом типе | S | справочник и проверка сцеплены; новый тип сразу проверяем | `шаблон-типа.md` + `типы/*.md` |
| 4 | docs-sync-сверка скилла diagram: число типов в description/SKILL.md = числу строк _индекс.md, ссылки-якоря существуют, эталоны на месте | S-M | дрейф справочников ловится до сборки плагина | расширение `scripts/tests/test_analytic_refs.py` |
| 5 | ADR-реестр `wiki/adr/` + правило «верификатор раньше эталонов» в конвейере типов | S | решения и их последствия адресуемы; новые типы рождаются проверяемыми | `wiki/adr/`, конвейер доработок |

Дальше по спросу: закрытие типов sequence / schedule-network / requirement-traceability (по одному, с верификатором
каждого — по их схеме), типоспецифичные верификаторы честности данных (waterfall, sankey).

### Что НЕ переносить и почему

- **Мультиплатформенные манифесты** (ADR 0008) — у нас один хост Claude Code; пять манифестов — чистые издержки
  и пять мест для дрейфа.
- **Animation / template-motion / verify-motion** — наша архитектура статичного HTML без JS (методика.md:83);
  их собственная философия «motion never supplies missing meaning» подтверждает, что нам ничего не теряем.
- **URL-onboarding скина** — внешний fetch из скилла против нашего контура данных; стиль у владельца через
  Stylekit-ассеты.
- **Авто-бамп версий и maintainer-policy как код** — у нас ручной выпуск плагина и один контрибьютор; журнал
  справляется. Вернуться, если появятся внешние контрибьюторы.
- **Каталог иконок с брендами (Tabler/Simple Icons/Devicon, 827 строк)** — лицензионно чисто, но нам не нужно:
  наши диаграммы обходятся ролями и геометрией, эмблема организации — из ассетов Stylekit.
- **Скриншот-каталог README с sha256-манифестом** — у нас нет публичной галереи; сопровождающие расходы не окупятся.

### Лицензионная чистота

Их LICENSE — MIT © 2025 Cathryn Lavery; THIRD_PARTY_LICENSES.md перечисляет вкладываемое: Tabler Icons (MIT),
Simple Icons (CC0), log-z/logos (MIT), Devicon (MIT), Instrument Serif (OFL 1.1, только контур буквы в логотипе),
плюс раздел Trademarks (бренд-знаки — товарные знаки владельцев, «for documentation and illustrative use only»).

Наш действующий режим (методика.md:3-5 и шаблон-типа.md): источник правил указывается строкой «diagram-design
vX.Y.Z (MIT, © 2025 Cathryn Lavery), адаптация от ДД.ММ.ГГГГ», прозу пересказываем своими словами, плагин-эталон —
не зависимость. **Подтверждаю режим и уточняю границу:** MIT юридически разрешает и дословное копирование текстов с
сохранением копирайт-уведомления, но наш выбор — пересказ прозы — правильный: справочники у нас короче, русскоязычны
и сцеплены с Stylekit, а дословные цитаты остаются только для контрактов кода (команды, атрибуты, формулы), где
точность важнее стиля. Код (Python-алгоритмы проверок) допустимо переносить дословно с атрибуцией в докстринге —
образец уже есть: наш self_check.py: «Идеи проверок - плагин diagram-design v2.6.181 (MIT, © 2025 Cathryn Lavery),
реализация своя». Если когда-нибудь возьмём их код целиком (например, алгоритм пересечения окружность-бокс), в
файл добавляется строка-уведомление MIT-лицензии — единственное условие лицензии. Иконки и шрифты из их
THIRD_PARTY — только через собственную запись в нашем реестре лицензий, если понадобятся.

---

## Основания

| Утверждение / цифра | Основание |
|---|---|
| Версия 2.6.181, пять манифестов | `клон/.claude-plugin/plugin.json` (version), `.codex-plugin/`, `.factory-plugin/`, `.qoder-plugin/`, `.agents/plugins/marketplace.json`; коммит `795eec4` |
| 791 файл; ссылки на слои (71/245/9/216/163/6/7/50) | подсчёт `find` по клону без `.git`, 30.11.2026 |
| 52 типа; 52 `type-*.md`; 19 сквозных справочников | `ls clone/skills/diagram-design/references/`; «Fifty-two visual types» SKILL.md:13; verify-screenshot-freshness.py:24 «expected 52 unique canonical types» |
| 10 657 строк references; крупнейшие файлы | `wc -l` по references/*.md |
| Шесть коннекторных правил; бюджет 9/12/2; confirm-before-draw; render-and-look | SKILL.md:224-233, 241-253, 148-151, 329 |
| «The highest-quality move is usually deletion»; «Target density: 4/10» | SKILL.md:37, 46 |
| Условие загрузки animation | animation.md:3 |
| Иерархия бюджетов «только ужесточение», исключение SBGN | layout-budget.md:18-21 |
| Параметрический тип loop, marker_overhang 1.2 | type-loop.md:7, 88-99 |
| Контракт verify-architecture-containment в прозе справочника | type-architecture.md:93, 99-101 |
| 42 verify / 56 test / 6 build в корневом scripts; 9 скриптов скилла на 9 768 строк | `ls` + `wc -l` по scripts |
| Схема adversarial-теста (мутация → ожидаемое сообщение) | test-verify-motion.py:80-160 (check(), too-many-steps, bad-mode) |
| Эвристики verify_geometry (нода ≥60×40, маска 20-200×8-14) | `clone/skills/diagram-design/scripts/verify_geometry.py`, докстринг |
| ADR 0001 static-by-default, двойное закрепление контроллера | docs/adr/0001-static-by-default-single-pinned-controller.md |
| ADR 0004: cap 40 000 байт, роутер, описание с хуками всех типов | docs/adr/0004-skill-md-byte-cap-and-trigger-rich-description.md (амандумы 2026-09-27, 2026-11-09) |
| ADR 0008: один корень, нативные манифесты, Qoder амандума 2026-10-17 | docs/adr/0008-native-host-manifests-share-one-plugin-root.md |
| 109 локальных гейтов; human_gates | `.maintainer-policy.json` → gates.local_commands (подсчёт), human_gates |
| 17 классов дрейфа доков | verify-docs-sync.py:3-4 |
| Свежесть скриншотов по sha256; 109 скриншотов; 25 pr-previews; 21 ADR; 2 superpowers | verify-screenshot-freshness.py; подсчёт файлов docs/ |
| CHANGELOG: Keep a Changelog, SemVer, версии не правятся в PR (ADR 0009), 8 групп версий | CHANGELOG.md:3-5, 27-29; CONTRIBUTING.md:31 |
| Команда делегирует справочнику | commands/doctor.md:8-9 |
| Лицензии: MIT © 2025 Cathryn Lavery; Tabler MIT, Simple Icons CC0, Devicon MIT, Instrument Serif OFL | LICENSE; THIRD_PARTY_LICENSES.md |
| Наши 31 тип, адаптация с v2.6.74 от 28.11.2026, тексты не копируем | src/omniscope/skills/diagram/references/аналитические/методика.md:3-5; _индекс.md (31 строка «действует») |
| Наш self_check: 392 строки, 7 групп проверок, атрибуция идей | src/omniscope/skills/diagram/scripts/self_check.py (докстринг) |
| Наши методы 69, карточки макетов 196, индекс 513 раскладок, тесты pptx 36 | `references/методы/_словарь.json`; `ls references/макеты/карточки`; `wc -l раскладки-индекс.csv`; `ls scripts/tests/test_*.py` |
| Названия и версии сторонних скриптов (lint-skin 790 строк и т.д.) | `wc -l` по scripts клонов |

## Допущения и что открыто

- Допущение: счёт слоёв клона (references 71, scripts 216 и т.д.) снят одним срезом `find` 30.11.2026; в живом
  репозитории числа плывут — проверять `git ls-files | wc -l` по маске.
- Допущение: «21 неперенесённый тип» посчитан по спискам type-*.md (52) против _индекс.md (31) с ручной сверкой
  соответствий Visio-пути; перед заводом задач по конкретному типу сверить ещё раз — часть типов у них появилась
  после v2.6.74 и в нашем источнике адаптации отсутствовала.
- Открыто: датировка изменений между v2.6.74 и v2.6.181 — клон shallow (один коммит), CHANGELOG группирует по
  минорным версиям без патч-деталей; если понадобится точная история (например, когда появился их doctor),
  поднять полный клон с историей.
- Открыто: трудоёмкость переносов (S/M/L) — экспертная оценка без декомпозиции; перед задачей на верификатор
  геометрии сделать отдельную мини-спеку по докстрингу их verify_geometry.py.
- Открыто: влияние cap-правила на наш SKILL.md pptx (345 строк) не проверялось байтово — посчитать фактический
  размер перед вводом правила.

---

## Что переносим при вырезании HTML-аналитики (14.12.2026)

Дополнение фиксируется до удаления кода. HTML-аналитика вырезается из скилла diagram, вместе с ней уходят
self_check.py и test_self_check.py. Ниже — что переносим в мир Visio (.vsdx) и draw.io (.drawio), номера строк даны
по текущим файлам.

### 1. Проверки self_check.py, которые стоит переложить на Visio/draw.io

Восемь групп проверок перечислены в кортеже CHECKS (self_check.py:28-29), ниже каждая одной позицией.

- **Границы холста (сейчас viewBox).** Габариты каждого нарисованного элемента считаются по атрибутам или по командам
  path и сравниваются с холстом с допуском 2px (self_check.py:25, 259-328). В .vsdx и .drawio у фигур числовые
  координаты и размеры относительно страницы, поэтому выход фигуры за холст проверяется прямым сравнением чисел без
  эвристик разметки. Это главная переносимая проверка: обрезанную на границе фигуру сейчас ловят только глаза.
- **Оценка ширины текста.** Ширина text считается по средней ширине глифа (0.60 для обычного шрифта, 0.62 для
  моноширинного) с учетом точки привязки (self_check.py:26-27, 240-255). Идея переносится как проверка «подпись не
  вылезает за фигуру»: длина строки против ширины плашки, точности в 0.6 em для гейта достаточно.
- **Координаты ребенка в системе родителя.** Сдвиг открытых групп снимается стеком при обходе, границы ребенка
  считаются вместе с позицией предка (self_check.py:270-308). В обоих форматах вложенные фигуры живут в системе
  координат родителя, без снятия сдвига проверка границ сыпала бы ложными провалами.
- **Самодостаточность файла (сейчас «один файл»).** Запрещены внешние ссылки в href/src, внешний url() в CSS и
  @import (self_check.py:93-109). Для эталонов .vsdx это запрет внешних подключений данных и картинок, для .drawio —
  ссылок на внешние образцы. Эталон, который целиком открывается только у автора, ловится до выдачи.
- **Цвета только из токенов.** hex-литералы легальны только в :root первого `<style>`, ссылки url(#id) и id
  маскируются как не-цвета, провал называет строку и контекст (self_check.py:42-45, 351-361). В .vsdx требование
  переносится как «фигуры красятся из темы документа», в .drawio — из именованных стилей. Это наш принцип Stylekit,
  доведенный до проверяемого правила.
- **Шрифты из реестра.** Источник @font-face — только file: или относительный путь, моноширинный стек JetBrains Mono
  требует локального подключения в самом файле (self_check.py:112-131). В .vsdx шрифты не встраиваются, поэтому
  проверяется имя шрифта: семейство вне реестра плагина — провал до того, как файл уедет на машину без этого шрифта.
- **Полнота и кодировка.** Файл обязан завершаться на `</html>`, символ U+FFFD ловится по всему тексту
  (self_check.py:152-159). Для .vsdx аналог — целостность ZIP-контейнера и XML-частей плюс поиск U+FFFD в текстах
  фигур: битый файл виден до передачи в Visio.
- **Доступность.** У каждого svg заданы role="img" и aria-labelledby, title идет первым ребенком, desc вторым
  (self_check.py:134-149). В Visio аналог — заполненный альтернативный текст фигуры и страницы, для эталонов
  требование записывается так же.
- **Без кода и анимации.** Тег script и CSS-анимация (animation, transition) запрещены и в `<style>`, и в инлайн
  атрибутах (self_check.py:364-377). В Visio это переносится как запрет макросного формата .vsdm: эталонная схема
  хранится без кода.
- **Каркас OK/FAIL/NOTE.** Неподвластное (масштаб в transform, use, относительный path) печатается строкой NOTE с
  причиной, не считается успехом и не портит код возврата (self_check.py:5-9, 414-423). Это условие честности
  верификатора: формула таблицы фигуры или составная геометрия, которые скрипт не разбирает, обязаны заявить себя
  NOTE, а не молчанием.
- **Не переносится: атрибуция.** Проверка требует строк лицензии и имени автора источника в первых 20 строках файла
  (self_check.py:24, 83-90). Она нужна, пока генерируются файлы по правилам внешнего источника с обязательной
  атрибуцией, для собственных эталонов Visio основания нет.

Допущение: свойства форматов .vsdx (ZIP с XML-частями, числовые координаты фигур) и .drawio (XML-модель) названы по
общему знанию, по спецификациям не сверялись — сверить при написании первого верификатора.

### 2. Adversarial-паттерн для наших верификаторов

Как устроен в test_self_check.py. Эталон timeline.html обязан пройти без провалов и без NOTE, это защита от
верификатора, который ругается на правильный файл (test_self_check.py:55-59). Дальше каждая проверка ловится на своей
ловушке. В минимальный валидный документ вставляется точечный дефект, и тест ждет имя проверки в провале: hex вне
:root дает «токены», тег script дает «без скриптов», обрыв файла дает «полнота» (test_self_check.py:62-64, 67-68,
108-110).

Вторая половина паттерна — ловушки против ложных срабатываний и молчания. Легальные конструкции обязаны проходить:
дуга A с семью аргументами, команды H/V, сдвиг предка, url(#id) вместо цвета (test_self_check.py:137-151, 161-167,
210-214). Неподвластное обязано заявлять себя NOTE: относительный path, масштаб, use (test_self_check.py:154-183).
Проверяется и точность сообщений: провал «токены» называет конкретный литерал и не трогает легальный, номер строки
указывает на фигуру, а не съезжает из-за большого defs (test_self_check.py:198-207, 223-230).

Как применить к будущим верификаторам схем и карточкам. На каждый тип схемы один канонический эталон .vsdx или
.drawio с чистым прогоном. В копию эталона вносится точечная мутация распакованного XML (фигура сдвинута за страницу,
цвет мимо темы, шрифт не из реестра), и тест ожидает конкретное имя проверки в провале. Формулы таблиц фигур и
составная геометрия покрываются NOTE-ловушками, чтобы честное «не считаю» не превратилось в тихий пропуск. Для
карточек методов, типов и заметок методологии схема та же: каноническая карточка проходит, мутация слота или битой
ссылки дает конкретное сообщение, образец сверки у нас уже есть — check_types.py в скилле pptx.

### 3. Что уже перекочевало и остается

Контраст и доступность живут не в self_check, а в stylekit и не удаляются вместе с HTML-аналитикой: tokens.py и
wcag.py остаются в коде (названы заданием от 14.12.2026, содержимое в этом разборе не сверялось). Check-сверка
закрепилась как паттерн — check_types.py работает по образцу pptx-сверки. Структура карточки типа с зонами и
сигналами остается опорой для будущих карточек схем по концепции Forja #383. Сам разбор сохраняется как
методологическая опора: перечень проверок и adversarial-паттерн выше остаются источником после того, как self_check.py
и test_self_check.py уйдут из репозитория.
