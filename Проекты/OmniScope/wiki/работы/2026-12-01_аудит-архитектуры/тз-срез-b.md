# ТЗ кодеру: срез B аудита — единые WCAG и единицы (кандидат 3)

Проект OmniScope, корень %USERPROFILE%\AIProjects\tools\Omniscope. TDD: тесты до кода.
НЕ трогать: draw_spec.py, layout_harvest2.py, builder.py, slide_transfer.py, tests/test_draw_spec.py,
tests/test_layout_harvest2.py — там параллельно работает другой кодер.

## Факты (замер 01.12.2026)

- WCAG задвоена с РАЗНЫМ порогом: lint_layout._lum:309-317/_ratio:536-541 (порог линейзации
  0.03928) против stylekit/tokens.py _lum:126-130/ratio:133-136 (0.04045) — один и тот же текст
  может получить разные вердикты в lint и tokens. Правильный порог WCAG 2.x — 0.04045
  (c <= 0.04045: c/12.92, иначе ((c+0.055)/1.055)^2.4).
- alpha-композит есть только в tokens.composite:139-150.
- Единицы размазаны: layout_harvest2._abs_cm:428 (ручное деление EMU_CM 61), layout_cards._cm:227
  (pptx Emu), lint_layout работает в дюймах, pp_com.measure в пунктах, builder.text_height:187 —
  дюймы по знакам. В этом срезе НЕ переносить вызовы — только создать единые функции и перевести
  lint_layout + tokens (вызовы harvest2/draw_spec/builder — следующие срезы).

## Задание

1. stylekit/src/stylekit/wcag.py — новый модуль: `linearize(c)`, `luminance(rgb)`, `contrast(fg, bg)`,
   `ratio_over(fg, bg, limit)` (bool), alpha-композит `composite_over(fg, bg, alpha)` — перенести из
   tokens.composite. Порог 0.04045 один. Тесты до кода: tests нового файла stylekit (тесты stylekit
   лежат в src/omniscope/lib/stylekit/tests — посмотри, как там устроено, в том же стиле).
2. stylekit/src/stylekit/geom.py — новый модуль: `emu_cm`, `cm_emu`, `in_emu`, `pt_emu`, `in_cm`,
   `round_half_up(x, nd)` (перенос логики draw_spec._half_up:72-74 — но сам draw_spec не править!
   функция нужна для следующих срезов). Тесты до кода там же.
3. tokens.py: _lum/ratio/composite — делегаты на wcag (публичный API tokens сохранить: css_vars,
   contrast_failures работают как раньше; это фолбэк-правило не нарушает — внутри один код).
4. lint_layout.py: _lum/_ratio — делегаты на stylekit wcag (импорт через существующий bootstrap;
   порог теперь единый 0.04045 — прогнать contrast-тесты: если вердикты сдвинулись на пограничных
   случаях, тесты править не молча, а перечислить случаи в отчёте).
5. Тесты test_contrast.py (_ratio:75-78 — внутренности), test_title_bg.py (_lum:89-92) — перевести
   на публичный интерфейс wcag, где правка механическая; что не ложится — перечислить в отчёте,
   не ломать зелёный набор силой.

## Критерии

- pytest stylekit-тестов + test_contrast + test_title_bg + test_lint_canon + test_lint_overflow — зелёные;
- команды: PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 python -m pytest ... -q из корня;
- отчёт: файлы, тесты было/стало, случаи сдвига порога (если есть), что осталось на следующие срезы.
