# ТЗ кодеру: срез E аудита — единый bootstrap sys.path (кандидат 6)

Проект OmniScope, корень %USERPROFILE%\AIProjects\tools\Omniscope. TDD не нужен
(механика импорта), ничего не коммитить. Запуск ПОСЛЕ возврата кодеров срезов A и C:
этот срез правит шапки тех же файлов.

## Факты (замер 01.12.2026)

Пять копий ручного bootstrap-пути к stylekit (sys.path.insert в шапках):
- src/omniscope/skills/pptx/scripts/draw_spec.py:51-55
- src/omniscope/skills/pptx/scripts/layout_harvest2.py:44-49
- src/omniscope/skills/pptx/scripts/lint_layout.py:38-56
- src/omniscope/skills/pptx/scripts/builder.py:36-40
- src/omniscope/skills/pptx/scripts/tests/_assets.py:14-20

Класс риска: «импорт сломался после перестройки» — пять мест, которые надо править
согласованно.

## Задание

1. Один модуль-инициализатор в scripts (имя короткое, напр. _boot.py): функция
   setup_paths() — добавляет stylekit (и прочее, что сейчас в шапках) в sys.path,
   идемпотентна (повторный вызов не дублирует пути). Пути — только от корня репо
   через Path(__file__).resolve().parents[N], никаких абсолютных путей (правило
   локальных данных, стережёт хук).
2. Пять шапок переходят на него (2-3 строки: import + вызов вместо блоков).
3. tests/_assets.py — тоже на него (его sys.path-строки — реализация setup_paths
   покрывает: scripts, tests, stylekit; проверь, что ни один тест не потерял путь).
4. Если в шапках есть что-то сверх путей (env, константы) — оставь на месте, в отчёт.

## Критерии

- Полный набор scripts/tests зелёный (PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8
  python -I -X utf8 -m pytest scripts/tests -q из папки скилла — но помни про лимит
  памяти: если полный набор падает по памяти, гони партиями по 5-7 файлов);
- standalone-сборка (_copy_tree) подхватывает новый модуль — проверь, что
  build_skill_standalone/маркетплейс-копия не теряет _boot.py (посмотри, как
  устроена standalone-сборка скилла).

## Не делать

Коммиты, VERSION, перенос вызовов на geom/wcag из срезов A/B (это другие срезы).
