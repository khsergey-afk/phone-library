---
область: Презентации
тип: конспект книги
en: "The Visual Display of Quantitative Information"
автор: Edward R. Tufte
издание: "2-е изд., 2001 (1-е изд. — 1983)"
издатель: Graphics Press, Cheshire, Connecticut
источник: "[[Академическая литература/Презентации/оригиналы/tufte_visual_display_2001.pdf]]; полный текст — Академическая литература/Презентации/_текст/tufte_visual_display_2001_ocr.txt"
лицензия: "платная книга; личный экземпляр владельца"
статус_лицензии: "личный экземпляр, за пределы библиотеки не выносить"
версия: "текст OCR 21.11.2026"
теги:
  - академическая-база/презентации
  - академическая-база/визуализация
  - статистическая-графика
  - data-ink
  - chartjunk
синонимы: tufte, тафте, visual display, data-ink, chartjunk, lie factor, small multiples, data density
связи:
  - "[[Duarte — Slide-ology]] — основа: принципы графики перешли в визуальную иерархию слайда"
  - "[[Абела — Chart Chooser и S.Co.R.E]] — инструмент: Lie factor и data-ink как линт собранного слайда"
  - "[[Kangas — рецензия на Tufte]] — критика: где аргумент сильнее формы, чем содержания"
  - "[[Cleveland и McGill — Graphical Perception]] — уточняет: перцептивная база под правилами Туфте"

---

# Tufte — The Visual Display of Quantitative Information

> [!abstract] Суть
> Классическая теория статистической графики: графика — инструмент мышления, а не украшение
> чисел. Хорошая картинка плотно несёт данные и не врёт; плохая занята внутренним оформлением.
> Книга даёт четыре счётные конструкции — data-ink ratio, Lie Factor, data density, small
> multiples — и три вида мусора (chartjunk): муар, сетку и «утку». Для линт-правил здесь есть
> формулы и пороги; для вкуса — список качеств, которые не считаются.

## Ключевые конструкции

### Graphical excellence (с. 50–52)

Дословно (с. 51): «Graphical excellence is the well-designed presentation of interesting data—a matter of substance, of statistics, and of design»; «is that which gives to the viewer the greatest number of ideas in the shortest time with the least ink in the smallest space»; «is nearly always multivariate»; «requires telling the truth about the data». Элеганция — не упрощение данных: «Graphical elegance is often found in simplicity of design and complexity of data» (с. 177).

### Data-ink (с. 92–106)

Дословно (с. 93): «Data-ink is the non-erasable core of a graphic, the non-redundant ink arranged in response to variation in the numbers represented».

| Формула | Запись | Пояснение |
|---|---|---|
| Data-ink ratio | `data-ink / total ink used to print the graphic` | доля «чернил», несущих данные = `1.0 − доля, стираемая без потери информации` (с. 93) |

Пять принципов теории, дословно (с. 105–106): «Above all else show the data. Maximize the data-ink ratio. Erase non-data-ink. Erase redundant data-ink. Revise and edit». Слова на графике — тоже data-ink: «Words on graphics are data-ink» (с. 180).

### Chartjunk (гл. 4, с. 107–121)

Дословно (с. 107): «The interior decoration of graphics generates a lot of ink that does not tell the viewer anything new». Три вида: «unintentional optical art, the dreaded grid, and the self-promoting graphical duck».

| Вид | Определение (дословно, с сокращениями) | Стр. | Лечение |
|---|---|---|---|
| Moiré (вибрация) | «moire effects, in which the design interacts with the physiological tremor of the eye to produce the distracting appearance of vibration and movement»; «probably the most common form of graphical clutter» | 107–108 | штриховку заменить серыми тонами (с. 111) |
| Grid (сетка) | «should usually be muted or completely suppressed… lest it compete with the data»; «Dark grid lines are chartjunk» | 112–113 | «A gray grid works well» (с. 114) |
| Duck («утка») | «When a graphic is taken over by decorative forms or computer debris… the overall design purveys Graphical Style rather than quantitative information… that graphic may be called a duck» | 116–117 | вернуть данные в центр |

Муар массово принесли компьютерные графики: 68% графиков в руководстве SAS/GRAPH (1980) против 12% у Brinton 1914 (с. 112); сюда же фейковая 3D-перспектива, «Boutique Data Graphics» (с. 118).

### Lie Factor (с. 57–58, 69–72)

Дословно (с. 57):

`Lie Factor = size of effect shown in graphic / size of effect in data`

| Элемент | Значение | Стр. |
|---|---|---|
| Норма | LF = 1 — «the graphic might be doing a reasonable job» | 57 |
| Порог | «Lie Factors greater than 1.05 or less than .95 indicate substantial distortion» | 57 |
| Направление | log LF > 0 — преувеличение, < 0 — преуменьшение; «Lie Factors of two to five are not uncommon» | 57 |
| Примеры | рост 53% показан линиями +783% → LF = 14.8; shrinking doctor 2.8; «бочки»: по площади 9.4, по объёму 59.4 («a record») | 57–58, 69, 71 |

Вывод (с. 71–72): «The use of two (or three) varying dimensions to show one-dimensional data is a weak and inefficient technique»; числа на поверхности графика — прямо пропорционально величинам, подписи подробные и на самом графике (с. 56).

### Data density и small multiples (гл. 6, с. 161–175)

| Формула | Запись | Пояснение |
|---|---|---|
| Data density | `number of entries in data matrix / area of data graphic` | чисел на единицу площади; антипример: 4 числа на 171 см² → «.15 numbers per square inch… thin indeed» (с. 162) |

Принцип (с. 168–169): «Maximize data density and the size of the data matrix, within reason»; Shrink Principle (с. 169): «Graphics can be shrunk way down» — вдвое без потери читаемости. Small multiples, дословно (с. 170): «Small multiples resemble the frames of a movie: a series of graphics, showing the same combination of variables, indexed by changes in another variable»; ключ — «The design remains constant through all the frames, so that attention is devoted entirely to shifts in the data». Афоризм (с. 175): «For non-data-ink, less is more. For data-ink, less is a bore».

### Таблицы против графиков (с. 55–56, 178, 181)

- «Tables usually outperform graphics in reporting on small data sets of 20 numbers or less» (с. 55–56); «Tables are clearly the best way to show exact numerical values» (с. 178).
- Формы подачи по возрастанию: предложение → текст-таблица → таблица → полуграфика → графика; часто комбинировать 2–3; сортировать по значениям, не по алфавиту (с. 178).
- «A table is nearly always better than a dumb pie chart»; «pie charts should never be used» (с. 178). «Data graphics are paragraphs about data and should be treated as such» (с. 181).

### Эстетика и техника (гл. 7, с. 177–191)

Качества хороших графиков (с. 177): верный формат; слова + числа + рисунок вместе; чувство масштаба; «display an accessible complexity of detail»; нарративность; «avoid content-free decoration, including chartjunk». Если данные не диктуют форму — горизонтальные графики ~50% шире высоты (с. 190–191). Эпилог, дословно (с. 191): «Design is choice»; «it is better to violate any principle than to place graceless or inelegant marks on paper»; цель — «the revelation of the complex».

## Что берём в методологию

| Элемент | Куда идёт |
|---|---|
| Lie Factor как число | линт-правило с порогом 0.95–1.05: сравнить относительное изменение визуального размера с изменением данных; сюда же запрет показывать одномерные величины площадью/объёмом (с. 71–72) |
| Data-ink ratio как доля | линт-метрика: доля элементов с данными против всей заливки; слова-подписи — data-ink (с. 180), сетки и декор — нет |
| Chartjunk как признак | бинарный чек-лист: муар-текстуры, тёмная сетка, фейковая 3D, декор не про данные («утка») |
| Small multiples | макет для `realization`: одна комбинация переменных сравнивается по третьей, дизайн панелей постоянен |
| Data density | расчёт для `capacity`: чисел на единицу площади; «thin indeed» — признак пустого слайда |
| Small data → таблица | выбор `realization`: до ~20 чисел — таблица/текст-таблица (для слайда порог ниже — проекция) |
| Подписи = data-ink | плашки-выводы: подпись на поле — самый дешёвый носитель смысла (с. 180) |
| «Pie charts should never be used» + «better to violate any principle» | фильтр Stylekit против круговых; рамка линта: пороги с обоснованным исключением (с. 178, 191) |

## Где расходится с нашей практикой

- **Печать против проекции.** «Наибольшее число идей… с минимумом чернил» выведено для страницы в руках читателя; слайд читается с 5–10 метров, и плотность, которую хвалит Тафте, на проекции становится шумом. Его максимумы — для печатного дубликата; на слайде — сжатая версия (плашка-вывод + опорные числа).
- **Критерии без процедуры.** Алгоритма сборки книга не даёт: выбор формы — список случаев. `realization` и профили из неё не выводятся — только пороги для проверки готового слайда.
- **«Утка» и брендбук.** Стиль владельца на слайдах — по определению с. 116–117 риск «purveys Graphical Style». Развести: рамка (шрифт, палитра) допустима, «утка» — декор, претендующий на место данных.

## Что не подтверждено / ограничения OCR

- **Sparklines / datawords в этом издании нет** — слова «sparkline» в тексте нет (проверено поиском); это Beautiful Evidence (2006). Ближайшее здесь — Shrink Principle (с. 169).
- Фраза «the complexity of the data, not the complexity of the design» не найдена дословно; цитировать как туфтовскую нельзя — замена на с. 177 и 191.
- Печатные страницы — по колонтитулам OCR («DATA-INK 93», «CHARTJUNK 117»); сдвиг OCR-страницы к печатной неоднороден (+3…+7), номера без прямого колонтитула могут отличаться на единицу — спорные даны диапазоном.
- OCR портит цифры в дробях («1.os» = 1.05, «.9s» = 0.95); цитаты выверены по читаемым фрагментам. Примеры Lie Factor (14.8; 2.8; 9.4; 59.4) прочитаны целиком с исходными расчётами.

## Связанные

[[Tufte — The Cognitive Style of PowerPoint]] · [[Kangas — рецензия на Tufte]] · [[Cleveland и McGill — Graphical Perception]] · [[Абела — Chart Chooser и S.Co.R.E]] · [[Желязны — Говори на языке диаграмм]]
