# ТЗ кодеру: срез A аудита — слайд-метрика как модуль + словарь оформления (кандидаты 1+2)

Проект OmniScope, корень %USERPROFILE%\AIProjects\tools\Omniscope. TDD, срезами: сначала
2 (словарь оформления), потом 1 (слайд-метрика). Стиль кода проекта сохранять, служебные
ключи карточек — по-русски. Ничего не коммитить.

Важно: этот срез идёт ПОСЛЕ волны #268 v6/v7/v6b (картинки с «файл»/«порядок»/«контур»,
фон) — эти поля уже в коде, твои изменения должны их сохранить.

## Кандидат 2: словарь оформления (spec_vocab.py)

Факты: зеркальные копии — draw_spec.py:63-69 (LINE_ENDS роль→tag, ARROW_TYPES, END_SIZES,
DASH_ENUM) и layout_harvest2.py:62-75 (LINE_ENDS tag→роль, те же константы); цвет: draw_spec
resolve_color:77-105 (роль+shade/tint→RGB) против layout_harvest2 _color_entry:158-180 +
_mods_of:146-155 (XML→роль+модификаторы).

1. Новый модуль scripts/spec_vocab.py — единственный словарь «термин оформления ⇄ XML»:
   - наконечники: роль ⇄ тег (head/tail), ARROW_TYPES, END_SIZES (med подавляется, w/len
     — «стрелка_ширина/длина» — как заведено);
   - штрих: термин ⇄ MSO-enum и prstDash-значение (dash|sysDash|lgDash|lgDashDot;
     sysDot — refuse-термин, не в словаре);
   - цвет: роль+модификаторы (shade/tint/alpha) ⇄ hex+модификаторы; resolve-функция
     (роль→RGB с round_half_up и alpha→a:alpha) переезжает сюда из draw_spec, read-функция
     (XML-узел→роль+модификаторы) — из layout_harvest2;
   - оба модуля переходят на spec_vocab (их локальные копии удалить).
2. Тесты до кода: test_spec_vocab.py — roundtrip-таблица «термин → XML → термин» для
   наконечников/штриха/цвета с модами (каждое свойство в обе стороны, включая refuse-термины).

## Кандидат 1: слайд-метрика (slide_metrics.py)

Факты: обратное чтение слайда в терминах карточки существует в трёх местах —
layout_harvest2.harvest_slide:520+ (прод-код: полный ход _figure/_abs_cm/_color_entry/
_line_entry/_runs/_para_props/_bg_entry/_picture), layout_cards._shape_record:232 (лёгкая
метрика имя/текст/геом), компараторы в tests/test_draw_lib_golden.py:102-326 (_color_metric,
_pic_metric, _fill_metric, _line_metric, _runs_metric, _shape_metric, _bg_drawn_metric).
Единого модуля нет; форма (custGeom-маска картинок) не читается ничем — дефект-класс
01.12.2026 (карточка 6, диагональный клин прошёл golden).

1. Новый модуль scripts/slide_metrics.py: `measure(slide) → dict CardShape` — слайд в терминах
   карточки: список фигур (kind/форма/rot/топ/left/width/height в см; заливка: роль+модификаторы
   или hex-отказ; линия: толщина/роль/штрих/наконечники; runs с pt/b/шрифт/цвет;
   выравнивание/якорь/межстрочный/перенос; картинки: имя/порядок/файл (sha)/контур-полигон
   точками в см/rot; фон слайда: роль+модификаторы), + порядок фигур spTree.
   Чтение — через spec_vocab read. Единицы — geom-функции stylekit (если срез B уже влил geom.py;
   если нет — локальные, перевод на geom следующим срезом).
2. layout_harvest2.harvest_slide: выделить чтение в slide_metrics.measure и надстроить
   harvest-специфику (роли/слоты/кандидаты/refuse/экспорт media) — поведение harvest
   НЕ меняется. Регресс-проверка обязательна: до правки снятие карточек 6/40/34/68 слайдов
   в JSON, после правки — побайтово те же секции «оформление»/«картинки»/«фон»
   (снапшот-тест test_slide_metrics.py::test_harvest_snapshot).
3. tests/test_draw_lib_golden.py: компараторы _*_metric заменяются сравнением CardShape
   (measure на эталонном слайде vs measure на собранном); golden_draw_lib.json перегенерирует
   ОРКЕСТРАТОР после твоей работы — твои тесты на синтетике, NUMS не менять.
4. Тесты до кода: test_slide_metrics.py — синтетика: автоФигура с ролью+shade/alpha; линия
   с наконечниками w/len; картинка прямоугольная и с custGeom-полигоном (точки в см);
   фон сплошной с alpha; runs с br; абзац-свойства; порядок spTree.

## Критерии готовности

- test_spec_vocab, test_slide_metrics — зелёные; гейты: test_layout_harvest2, test_draw_spec,
  test_layout_cards, test_draw_lib_golden, test_deck_qa, test_lib_build — зелёные;
- снапшот-тест harvest (п. 2) зелёный;
- отчёт: файлы, тесты было/стало, что уехало куда (какие функции удалены из draw_spec/harvest2),
  сложные места.

## Не делать

- golden regen, VERSION, перехарвест каталога, assets — оркестратор.
- layout_cards._shape_record не трогать (лёгкая метрика validate — отдельное решение).
