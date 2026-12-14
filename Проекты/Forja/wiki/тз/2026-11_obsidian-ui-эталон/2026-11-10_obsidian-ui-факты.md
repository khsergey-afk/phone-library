# Факты: UI Obsidian как эталон (веб-сбор 10.11.2026)

Сборка web-research по официальным источникам. Пометка «проверено» = страница открывалась. Все URL в строках.

## Компоненты и их API

- Setting — строитель строк настроек: setName/setDesc/setHeading (строка-заголовок), затем addToggle/addButton/
  addExtraButton/addDropdown/addText/addTextArea/addSearch/addSlider/addColorPicker/addProgressBar/addComponent;
  setDisabled, setTooltip; DOM: settingEl, nameEl, descEl, controlEl. https://docs.obsidian.md/Reference/TypeScript+API/Setting (проверено)
- ButtonComponent: onClick, setButtonText, setClass, setCta (primary «call to action»), setIcon, setTooltip,
  setWarning, setDisabled. https://docs.obsidian.md/Reference/TypeScript+API/ButtonComponent (проверено)
- ToggleComponent: registerOptionListener, setDisabled, setTooltip; CSS: 11 переменных --toggle-* (width, radius,
  thumb-color/height/width/radius) + малый вариант --toggle-s-*. https://docs.obsidian.md/Reference/CSS+variables/Components/Toggle (проверено)
- DropdownComponent — обёртка select: addOptions/getValue/setValue/onChange. https://docs.obsidian.md/Reference/TypeScript+API/DropdownComponent (проверено)
- ExtraButtonComponent — кнопка-иконка без текста: setIcon, setTooltip, onClick. https://docs.obsidian.md/Reference/TypeScript+API/ExtraButtonComponent (проверено)
- Notice — «Notification component… timely, high-value information» (message, duration). https://docs.obsidian.md/Reference/TypeScript+API/Notice (проверено)
- Menu (контекстное): addItem, addSeparator, showAtMouseEvent, setNoIcon, setUseNativeMenu. https://docs.obsidian.md/Reference/TypeScript+API/Menu (проверено)
- Модалы: --modal-background/width/height/max-width/border/radius; Dialog — «smaller modal… for confirmation»
  (--dialog-width/max-width/max-height). https://docs.obsidian.md/Reference/CSS+variables/Components/Modal, /Components/Dialog (проверено)
- FuzzySuggestModal/SuggestModal: getItems/getItemText/onChooseItem, setPlaceholder, setInstructions, limit,
  emptyStateText. https://docs.obsidian.md/Reference/TypeScript+API/FuzzySuggestModal (проверено)
- Иконки Lucide (800+): --icon-xs 14px / --icon-s 16px / --icon-m 18px / --icon-l 18px / --icon-xl 32px;
  обводка xs/s 2px, m/l 1.75px, xl 1.25px; --icon-color(+hover/active), --icon-opacity, --clickable-icon-radius.
  https://docs.obsidian.md/Reference/CSS+variables/Foundations/Icons (проверено)
- Вкладки: 26 переменных --tab-* (width/max-width/background-active/outline/divider/curve/radius; стек вкладок —
  вертикальные). https://docs.obsidian.md/Reference/CSS+variables/Components/Tabs (проверено)
- Чипы multi-select: 15 переменных --pill-* (color+hover+remove, background+hover, border, padding-x/y, radius, weight).
  https://docs.obsidian.md/Reference/CSS+variables/Components/Multi-select (проверено)
- Теги редактора: 14 переменных --tag-* (только default и hover). https://docs.obsidian.md/Reference/CSS+variables/Editor/Tag (проверено)
- Чекбоксы: --checkbox-size/radius/color/marker/border; задачи: --checklist-done-decoration/color.
  https://docs.obsidian.md/Reference/CSS+variables/Components/Checkbox (проверено)
- Навигация/дерево: --nav-item-size/color(hover/active/selected), --nav-item-padding/parent-padding,
  --nav-indentation-guide-width/color (линии отступов), --nav-heading-* (weight+hover).
  https://docs.obsidian.md/Reference/CSS+variables/Components/Navigation (проверено)

## Окно настроек

- Категории: Options (General, Editor, Files and links, Appearance, Hotkeys), Core plugins, Community plugins;
  открывается шестерёнкой или из палитры. https://obsidian.md/help/settings (проверено)
- Строка настройки = название + короткое описание + управление. Примеры описаний: тумблер «Confirm file deletion»
  → «Ask before deleting a file»; dropdown «Default location for new notes» (Vault folder / Same folder as current
  file / In the folder specified below); слайдеры «Font size», «Zoom level»; кнопки «Manage», «Check for updates»,
  «Rebuild», «Browse», «Activate», «Purchase»; read-only строки (версия, счётчики плагинов).
  https://obsidian.md/help/settings (проверено)
- Глобального поиска по настройкам в доках НЕТ; поиск по странице — в Hotkeys, Core/Community plugins
  (фильтр по имени + иконка-фильтр «show only…»). https://obsidian.md/help/settings (проверено)

## Горячие клавиши (образец, который мы уже перенесли)

- Settings → Hotkeys: поиск команды → «+» рядом с командой → нажать сочетание → Save; повторное «+» — второе
  сочетание; удаление — «X» рядом с сочетанием; отображение в раскладке US; в палитре сочетание рядом с командой.
  https://obsidian.md/help/hotkeys (проверено)

## Палитра и быстрый переход

- Command palette Ctrl+P: fuzzy matching («scf» находит «Save current file»); с 1.8.3 недавние команды сверху;
  закреплённые команды (Settings → Command palette → New pinned command). https://obsidian.md/help/plugins/command-palette (проверено)
- Quick switcher Ctrl+O: совпадения по буквам по порядку («dn» → «Daily notes»); Enter создаёт заметку с введённым
  именем; Ctrl+Enter — в новой вкладке; пустой запрос — недавние. https://obsidian.md/help/plugins/quick-switcher (проверено)
- Поиск Ctrl+Shift+F: операторы file:, path:, content:, tag:, line:, block:, section:, task:; регистр нечувствителен
  по умолчанию + тумблер Match case; настройки под иконкой sliders («Explain search term», «Collapse results»,
  «Show more context»). https://obsidian.md/help/plugins/search (проверено)

## Кнопки

- Единственная собственная переменная кнопок — --button-radius; цвета из Interactive: --interactive-normal/hover,
  --interactive-accent(-hover), текст на акценте --text-on-accent. Виды: Cta (primary), Warning, Icon, Text.
  https://docs.obsidian.md/Reference/CSS+variables/Components/Button, /Foundations/Colors (проверено)

## Цвета

- Шкала 00–100, пары light/dark: base-00 #ffffff/#1e1e1e(дока: 1c1c1c), base-20 #f6f6f6/#282828, base-35
  #dadada/#3f3f3f, base-100 #222222/#dadada. https://docs.obsidian.md/Reference/CSS+variables/Foundations/Colors (проверено)
- Акцент — HSL-компоненты: --accent-h 258, --accent-s 88%, --accent-l 66%; из них --color-accent, --color-accent-1/2
  (hover/active). Пользовательский пикер акцента — Settings → Appearance (с 1.0). (проверено, changelog 1.0 от 13.10.2022)
- Расширенная палитра 8 цветов, пары light/dark: red #e93147/#fb464c, orange #ec7500/#e9973f, yellow #e0ac00/#e0de71,
  green #08b94e/#44cf6e, cyan #00bfbc/#53dfdd, blue #086ddd/#027aff, purple #7852ee/#a882ff, pink #d53984/#fa99cd. (проверено)
- Статусы: --background-modifier-error(+hover)/success/message, --text-error/warning/success/accent(+hover);
  выделение --text-selection, подсветка --text-highlight-bg. Поверхности: --background-primary(-alt),
  --background-secondary(-alt), --background-modifier-border(-hover/-focus). (проверено)
- С 1.13 RGB-дубли переменных deprecated; замена — color-mix() в OKLCH («color-mix(in oklch, var(--color-red) 20%,
  transparent)»). (проверено)
- Темы: light/dark, по умолчанию «adapt to your operating system», смена в Appearance. https://obsidian.md/help/appearance (проверено)

## Типографика

- Три семейства: --font-interface-theme (UI), --font-text-theme (редактор), --font-monospace-theme. (проверено)
- Размеры UI фиксированные: --font-ui-smaller 12px, --font-ui-small 13px, --font-ui-medium 15px, --font-ui-large 20px;
  редактор --font-text-size 16px; относительные ступени 0.8/0.875/0.933em. (проверено)
- Веса: переменные 100–900; --bold-modifier (100–300), --bold-weight/color, --italic-color. (проверено)
- Интерлиньяж: --line-height-normal 1.5, --line-height-tight 1.3 («search results, tree items, tooltips… compact»).
  (проверено)
- Скругления: --radius-s 4px / m 8px / l 12px / xl 16px; рамки --border-width 1px.
  https://docs.obsidian.md/Reference/CSS+variables/Foundations/Radiuses (проверено)
- Капители как глобальной переменной в доках нет; прописными набраны только заголовки групп навигации (--nav-heading-*).

## Каркас

- Ribbon — колонка общих команд в левом сайдбаре, «remains visible even when the left Sidebar is closed»; скрытие —
  правый клик → Hide ribbon. https://obsidian.md/help/ribbon (проверено)
- Две боковые панели (левая/правая) с вкладками; заметку можно перетащить в панель рядом с редактором.
  https://obsidian.md/help/sidebar (проверено)
- Вкладки: Ctrl+T новая, Ctrl+клик — в новой вкладке, правый клик — Pin/Split right/Split down; «Stack notes» —
  вертикальный стек вкладок. https://obsidian.md/help/tabs (проверено)

## Принципы

- Сотни CSS-переменных: «enable consistently beautiful user interfaces»; плагины используют переменные, чтобы дать
  «native-looking user interfaces… compatible with community themes»; темам — переопределять переменные вместо
  сложных селекторов. https://docs.obsidian.md/Reference/CSS+variables/About+styling (проверено)
- Тема: 400+ переменных; общие стили на body, схемные в .theme-dark/.theme-light; «:root with caution».
  https://docs.obsidian.md/Themes/App+themes/Build+a+theme (проверено)
- Манифест: Yours / Durable («simple, open file formats that prevent lock-in») / Private («data… on your device») /
  Malleable («tools should adapt to your way of thinking») / Independent. https://obsidian.md/about (проверено)
- Редизайн 1.0 (13.10.2022): Frameless mode по умолчанию; Appearance «more robust, accessible, and easier to tinker
  with»; Tabs, Tab stacks. https://obsidian.md/changelog/2022-10-13-desktop-v1.0.0 (проверено)
- Философия CEO (kepano): «intuitive for beginners but have infinite depth for advanced users. Like going to the
  beach» (LinkedIn 06.2024; дословно подтверждена пересказами The Verge и Dialectic; сама страница не открылась).
- Внимание: цитата «get out of the way» в сети приписывается Obsidian ошибочно — в первоисточнике (Medium, разбор)
  она про Apple Notes; про Obsidian там «a tool you inhabit». https://medium.com/@mohameddosou/apple-notes-vs-obsidian-be9db1db24d2 (проверено)

## Не найдено (не выдумывать)

- Дефолтные значения переменных компонентов (--modal-width, --toggle-width, --pill-padding-x…) в доках не публикуются.
- Визуальное описание хоткей-чипа (kbd + «×») в доках нет — только иконки «+»/«X» и кнопка Save.
- Шрифт интерфейса по умолчанию официально не назван (changelog 0.16 не открылся).
- Официального заявления «less is more» поиском не найдено.
