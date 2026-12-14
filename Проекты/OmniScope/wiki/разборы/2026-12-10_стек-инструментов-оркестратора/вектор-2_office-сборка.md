# Вектор 2 — стеки генерации Office-артефактов (pptx, xlsx, docx, vsdx, mpp)

## Вопрос

Какими стеками зрелые проекты и компании генерируют Office-артефакты — PowerPoint (pptx), Excel (xlsx), Word (docx), Visio (vsdx), MS Project (mpp) — и чем обоснован выбор. Текущий стек OmniScope: Python (python-pptx, openpyxl, python-docx) плюс COM-автоматизация (pywin32) для Visio, MS Project и пересчёта Excel.

## Рамка

- Дата обращения ко всем источникам: 10.12.2026. Цитаты дословные, на языке оригинала (не переводим).
- Сверяли: документацию python-pptx, openpyxl, python-docx, XlsxWriter; альтернативы pptxgenjs, docx.js (Node), LibreOffice headless (unoserver, JODConverter, Gotenberg), OnlyOffice, Aspose; позицию Microsoft по COM и формату Visio; зрелые open-source проекты (Quarto, MPXJ, Gotenberg, JODConverter, unoserver, XlsxWriter).
- У каждого факта: URL, дословная цитата, пометка checked (страница открыта и цитата сверена дословно / взята из выдачи поиска без открытия).

## Факты

### Python-стек: python-pptx

1. python-pptx создаёт нативные диаграммы PowerPoint: заявлена поддержка всех типов кроме 3D.
   Цитата: «python-pptx supports adding charts and modifying existing ones. Most chart types other than 3D types are supported.»
   URL: https://python-pptx.readthedocs.io/en/latest/user/charts.html — checked: да
2. Данные диаграммы живут в диапазоне категорий/серий; типы XY (scatter) и bubble имеют отдельные объекты данных XyChartData и BubbleChartData.
   Цитата: «This requires a somewhat different data structure and that is provided for by distinct XyChartData and BubbleChartData objects used to specify the data behind charts of these types»
   URL: https://python-pptx.readthedocs.io/en/latest/user/charts.html — checked: да
3. python-pptx работает без установленного PowerPoint.
   Цитата: «It runs on any Python capable platform, including macOS and Linux, and does not require the PowerPoint application to be installed or licensed.»
   URL: https://raw.githubusercontent.com/scanny/python-pptx/master/README.rst — checked: да
4. Колонтитулы и номера слайдов в python-pptx полноценного API не имеют: заголовок валиден только на мастерах заметок и раздач, а футер и номер слайда «не ведут себя как ожидают пользователи».
   Цитата: «Date, Footer, Slide Number — These three appear on most slide masters and slide layouts, but do not behave as most users would expect. … Header — Only valid on the Notes Master and Handout Master.»
   URL: https://github.com/scanny/python-pptx/blob/master/docs/user/placeholders-understanding.rst — checked: да
5. Запросы на поддержку нумерации страниц и футера в python-pptx живут как открытые задачи: issue №201 «Add page numbering ppt features» и issue №64 «I would like to be able to include a standard footer in the slides».
   URL: https://github.com/scanny/python-pptx/issues/201 ; https://github.com/scanny/python-pptx/issues/64 — checked: нет (заголовки и суть — из поисковой выдачи)
6. python-pptx: лицензия MIT, актуальная версия на PyPI 1.0.2.
   Цитата (PyPI JSON API): «"license": "MIT"», «"version": "1.0.2"», summary: «Create, read, and update PowerPoint 2007+ (.pptx) files.»
   URL: https://pypi.org/pypi/python-pptx/json — checked: да

### Python-стек: openpyxl

7. openpyxl умеет строить нативные Excel-диаграммы со ссылками на диапазоны ячеек (Reference): area (2D/3D), bar/column (включая stacked и 3D), bubble, line (2D/3D), scatter, pie (включая projected, 3D, gradient), doughnut, radar, stock, surface.
   Цитата: «The following charts are available: Area Charts … Bar and Column Charts … Bubble Charts … Line Charts … Scatter Charts … Pie Charts … Doughnut Charts … Radar Charts … Stock Charts … Surface charts» + «Series themselves are comprised of references to cell ranges.»
   URL: https://openpyxl.readthedocs.io/en/stable/charts/introduction.html — checked: да
8. openpyxl записывает формулы, но не вычисляет их — вычисление остаётся Excel при открытии файла (у OmniScope это закрывается пересчётом через COM).
   Цитата: «openpyxl never evaluates formula but it is possible to check the name of a formula» + «NB you must use the English name for a function and function arguments must be separated by commas and not other punctuation such as semi-colons.»
   URL: https://openpyxl.readthedocs.io/en/3.1/simple_formulae.html — checked: да
9. Колонтитулы листа Excel openpyxl пишет полностью, читает частично.
   Цитата: «Headers and footers use their own formatting language. This is fully supported when writing them but, due to the complexity and the possibility of nesting, only partially when reading them.»
   URL: https://openpyxl.readthedocs.io/en/stable/print_settings.html — checked: да
10. Память openpyxl в обычном режиме — примерно 50-кратный размер файла.
    Цитата: «Memory use is fairly high in comparison with other libraries and applications and is approximately 50 times the original file size, e.g. 2.5 GB for a 50 MB Excel file.»
    URL: https://openpyxl.readthedocs.io/en/stable/performance.html — checked: да
11. Режим write-only openpyxl держит память ниже 10 МБ, но книгу можно сохранить только один раз; для скорости требуется lxml.
    Цитата: «It is able to export unlimited amount of data (even more than Excel can handle actually), while keeping memory usage under 10Mb. A write-only workbook can only be saved once.» + «When you want to dump large amounts of data make sure you have lxml installed.»
    URL: https://openpyxl.readthedocs.io/en/stable/optimized.html — checked: да
12. Собственный бенчмарк openpyxl против XlsxWriter (1000 строк x 50 столбцов, 10 % текста): xlsxwriter 0,54–0,65 с против openpyxl 0,70–1,10 с на разных версиях Python 3.6–3.8 (openpyxl 3.0.1, xlsxwriter 1.2.5).
    Цитата: «Times : xlsxwriter : 0.59 … openpyxl : 0.73» (python 3.6.9); «xlsxwriter : 0.54 … openpyxl : 1.10» (python 3.8.0)
    URL: https://openpyxl.readthedocs.io/en/stable/performance.html — checked: да
13. openpyxl: лицензия MIT, актуальная версия на PyPI 3.1.5.
    Цитата (PyPI JSON API): «"license": "MIT"», «"version": "3.1.5"», summary: «A Python library to read/write Excel 2010 xlsx/xlsm files»
    URL: https://pypi.org/pypi/openpyxl/json — checked: да

### Python-стек: python-docx

14. python-docx поддерживает колонтитулы на уровне секций, включая наследование «как в предыдущей».
    Цитата: «Each section object has a .header property providing access to a _Header object for that section» + «A value of True indicates the _Header object contains no header definition and the section will display the same header as the previous section.»
    URL: https://python-docx.readthedocs.io/en/latest/user/hdrftr.html — checked: да

### Python-стек: XlsxWriter (альтернатива openpyxl на запись)

15. XlsxWriter заявляет самое широкое покрытие возможностей Excel и 100 % эквивалент файлов Excel.
    Цитата: «It supports more Excel features than any of the alternative modules. It has a high degree of fidelity with files produced by Excel. In most cases the files produced are 100% equivalent to files produced by Excel. … It is fast and can be configured to use very little memory even for very large output files.»
    URL: https://xlsxwriter.readthedocs.io/introduction.html — checked: да
16. Числовые бенчмарки XlsxWriter (лист N строк x 50 столбцов, 50/50 строки-числа): обычный режим 12 800 строк — 27,60 с и 128 851 880 байт памяти; режим constant_memory — 23,63 с и постоянные 62 208 байт; в constant_memory не работает add_table(), merge_range() и set_row() только для текущей строки, данные пишутся строго по порядку строк.
    Цитата: «In constant_memory mode the performance should be approximately the same as normal mode.» + «Currently the add_table() method doesn't work in this mode and merge_range() and set_row() only work for the current row.»
    URL: https://xlsxwriter.readthedocs.io/working_with_memory.html — checked: да
17. XlsxWriter: лицензия BSD-2-Clause, версия на PyPI 3.3.5 (поле license-expression).
    URL: https://pypi.org/pypi/XlsxWriter/json — checked: да (license-expression «BSD-2-Clause» извлечён из JSON)

### Альтернативы: Node.js

18. pptxgenjs строит нативные диаграммы pptx: area, bar, bar3d, bubble, bubble3d, doughnut, line, pie, radar, scatter, плюс комбинированные диаграммы.
    Цитата: «Currently: pptx.ChartType.area , pptx.ChartType.bar , pptx.ChartType.bar3d , pptx.ChartType.bubble , pptx.ChartType.bubble3d , pptx.ChartType.doughnut , pptx.ChartType.line , pptx.ChartType.pie , pptx.ChartType.radar , pptx.ChartType.scatter» + «Chart types can be any one of pptx.ChartType , although pptx.ChartType.area , pptx.ChartType.bar , and pptx.ChartType.line will give the best results.» (про combo)
    URL: https://gitbrent.github.io/PptxGenJS/docs/api-charts/ — checked: да
19. pptxgenjs: лицензия MIT (package.json репозитория gitbrent/PptxGenJS).
    URL: https://raw.githubusercontent.com/gitbrent/PptxGenJS/master/package.json — checked: да
20. docx (dolanmiu/docx): генерация docx на JS/TS, работает в Node и в браузере.
    Цитата: «Easily generate and modify .docx files with JS/TS. Works for Node and on the Browser.»
    URL: https://raw.githubusercontent.com/dolanmiu/docx/master/README.md — checked: да
21. docx: лицензия MIT (package.json); колонтитулы и водяные знаки есть среди возможностей (демо headers-and-footers, TextWatermark).
    Цитата (README): «`demo/headers-and-footers/header-and-footer.ts` - Header and Footer»
    URL: https://raw.githubusercontent.com/dolanmiu/docx/master/package.json ; README.md — checked: да

### Альтернативы: LibreOffice headless

22. unoserver (обёртка LibreOffice как сервиса конвертации): режим слушателя снижает нагрузку CPU на 50–75 % против перезапуска soffice на каждый файл — в то же время конвертируется в 2–4 раза больше документов.
    Цитата: «This lowers the CPU load when converting many documents with somewhere between 50% and 75%, meaning you can convert somewhere between two and four times as many documents in the same time using a listener.»
    URL: https://raw.githubusercontent.com/unoconv/unoserver/master/README.md — checked: да
23. unoserver: поддержка Windows и Mac не проверена автором.
    Цитата: «NB! Windows and Mac support is as of yet untested.»
    URL: https://raw.githubusercontent.com/unoconv/unoserver/master/README.md — checked: да
24. JODConverter (Java, Apache-2.0): конвертация «whatever that office converts» — гоняет LibreOffice/OpenOffice как движок; используется библиотекой, Spring Boot-стартером и CLI.
    Цитата: «It drives a LibreOffice or Apache OpenOffice installation, so it converts whatever that office converts.»
    URL: https://raw.githubusercontent.com/jodconverter/jodconverter/master/README.md (получено через GitHub API, Accept: raw) — checked: да
25. Gotenberg (Docker-API для PDF, зрелый open-source): офисные документы в PDF — через LibreOffice, больше 100 форматов.
    Цитата: «Office documents to PDF via LibreOffice (100+ formats)» + «No need to manage Chromium, LibreOffice, or fonts yourself.»
    URL: https://raw.githubusercontent.com/gotenberg/gotenberg/main/README.md (получено через GitHub API) — checked: да

### Альтернативы: OnlyOffice и Aspose

26. OnlyOffice Docs: лицензия GNU AGPL v3, заявлена полная совместимость с OOXML.
    Цитата: «It is fully compatible with Office Open XML formats (.docx, .xlsx, .pptx) and Adobe PDF, including fillable PDF forms, and enables collaborative editing in real time.» + бейдж «License: GNU AGPL V3».
    URL: https://raw.githubusercontent.com/ONLYOFFICE/DocumentServer/master/README.md (получено через GitHub API) — checked: да
27. Aspose выпустила бесплатную линейку Aspose.Slides FOSS (MIT): создание, чтение, редактирование pptx без Microsoft Office; в заявленных возможностях фигурируют слайды, фигуры, таблицы, коннекторы, текстовые эффекты — нативные диаграммы в списке не названы.
    Цитата: «Aspose.Slides FOSS is a suite of free, MIT-licensed open-source libraries for creating, reading, and editing PowerPoint presentations, with no Microsoft Office dependency and no native extensions. Each edition works with PPTX files and supports adding slides, inserting shapes, tables, and connectors, formatting text at character level, applying visual effects (shadow, glow, blur, reflection), and round-tripping files safely without losing unknown XML content.»
    URL: https://products.aspose.org/slides/ — checked: да
28. Цены Aspose.Slides for Python via .NET (коммерческая линейка): Developer Small Business (1 разработчик, 1 размещение) — US$999; Developer OEM (1 разработчик, безлимит размещений) — US$2,997; Developer SDK (1 разработчик, 50 коммерческих развёртываний) — US$19,980; Site Small Business (до 10 разработчиков, до 10 размещений) — US$4,995; платная поддержка от US$399/год; консалтинг +US$5,999 за разработчика в месяц; продление подписки со скидкой 50 %.
    Цитата: «Developer Small Business 1 Developer And 1 Deployment Location … US$999 … Developer OEM 1 Developer And Unlimited Deployment Locations … US$2,997 … Developer SDK 1 Developer And 50 Commercial Deployments … US$19,980 … Site Small Business Up To 10 Developers And Up To 10 Deployment Locations … US$4,995»
    URL: https://purchase.aspose.com/pricing/slides/python-net — checked: да
29. Aspose.Diagram for Python via .NET: создание и правка Visio-форматов, включая VSDX, без установленного Visio — коммерческая альтернатива COM для vsdx.
    Цитата: «Create, Read, Write and Export Microsoft Visio Formats including VSDX, VDX, VSX, VTX and more formats using Python API» + «Aspose.Diagram for Python via .Net is a standalone API and does not require Microsoft Visio or any other software installation. Moreover, few tasks that one can perform easily like create diagrams from scratch»
    URL: https://products.aspose.com/diagram/python-net/ — checked: да
30. Aspose.Tasks for Python via .NET: создание файлов MS Project с нуля, форматы MPP/MPT/MPX/XML на вход и выход, без установленного MS Project — коммерческая альтернатива COM для mpp.
    Цитата: «Create, Read, Edit, Convert and Manipulate Microsoft Project files without any Microsoft Project dependencies» + «Create MS Project and Oracle Primavera files from scratch» + «Input/Output Microso[ft] Project: MPP, MPT, MPX, XML»
    URL: https://products.aspose.com/tasks/python-net/ — checked: да

### COM-автоматизация: позиция Microsoft

31. Microsoft прямо не рекомендует и не поддерживает COM-автоматизацию Office из неотслеживаемых неинтерактивных приложений.
    Цитата: «Microsoft does not currently recommend, and does not support, Automation of Microsoft Office applications from any unattended, non-interactive client application or component (including ASP, ASP.NET, DCOM, and NT Services), because Office may exhibit unstable behavior and/or deadlock when Office is run in this environment.»
    URL: https://support.microsoft.com/en-us/visio/considerations-for-server-side-automation-of-office — checked: да
32. Основание запрета: Office спроектирован как продукт для интерактивного рабочего стола.
    Цитата: «All current versions of Microsoft Office were designed, tested, and configured to run as end-user products on a client workstation. They assume an interactive desktop and user profile. They do not provide the level of reentrancy or security that is necessary to meet the needs of server-side components that are designed to run unattended.»
    URL: https://support.microsoft.com/en-us/visio/considerations-for-server-side-automation-of-office — checked: да
33. Конкретный механизм зависания: модальный диалог на неинтерактивном десктопе нечем закрыть, поток виснет бесконечно.
    Цитата: «A modal dialog box on a non-interactive desktop cannot be dismissed. Therefore, that thread stops responding (hangs) indefinitely. Although certain coding practices can help reduce the likelihood of this issue, these practices cannot prevent the issue entirely. This fact alone makes running Office Applications from a server-side environment risky and unsupported.»
    URL: https://support.microsoft.com/en-us/visio/considerations-for-server-side-automation-of-office — checked: да
34. Рекомендованная Microsoft альтернатива — Open XML: файлы правятся на сервере без клиентских приложений, это «рекомендованный и поддерживаемый метод» для сервисов.
    Цитата: «These file formats use the System.IO.Package.IO namespace … to edit Office files without using the Office client applications themselves. This is the recommended and supported method for handling changes to Office files from a service.»
    URL: https://support.microsoft.com/en-us/visio/considerations-for-server-side-automation-of-office — checked: да
35. pywin32 — мост Python к Windows API и COM (лицензия PSF-2.0); сам Microsoft ограничение выше не снимает.
    Цитата: «This is the readme for the Python for Win32 (pywin32) extensions, which provides access to many of the Windows APIs from Python, including COM support.»
    URL: https://raw.githubusercontent.com/mhammond/pywin32/main/README.md — checked: да

### Visio (vsdx) и MS Project (mpp): форматы и стеки

36. Формат .vsdx — открытый: ZIP-контейнер по Open Packaging Conventions с XML-частями (Visio 2013+), заменил бинарный .vsd и XML-формат .vdx; файл переименовывается в .zip и открывается как папка.
    Цитата: «Visio 2013 introduces a new file format (.vsdx) for Visio that replaces the Visio binary file format (.vsd) and Visio XML Drawing file format (.vdx). Because the Visio 2013 file format is based upon Open Packaging Conventions and XML, developers who are familiar with these technologies can quickly learn how to work with Visio 2013 files programmatically.»
    URL: https://learn.microsoft.com/en-us/office/client-developer/visio/introduction-to-the-visio-file-formatvsdx — checked: да
37. MPXJ — зрелая open-source библиотека (Java; .NET через IKVM; есть Ruby gem и Python-пакет): MPP читает (Project 98–2019), но НЕ пишет — запись только в MPX, MSPDI, PMXML, XER, Planner, SDEF.
    Цитата: «MPXJ supports read only access to MPP files produced by Microsoft Project from Microsoft Project 98 onwards» + «Finally, MPXJ can also write schedule data as MPX, MSPDI, PMXML, XER, Planner and SDEF files.» + «a Python package which wraps the Java library to provide full read/write access to schedule files»
    URL: https://raw.githubusercontent.com/joniles/mpxj/master/README.md ; https://mpxj.org/supported-formats/ — checked: да
38. Ни одна из проверенных открытых библиотек (python-pptx, openpyxl, python-docx, pptxgenjs, docx.js, XlsxWriter) не заявляет поддержку vsdx или mpp; в коммерческом сегменте vsdx закрывает Aspose.Diagram, mpp — Aspose.Tasks, в open-source — чтение mpp через MPXJ и обёртка COM.

### Зрелые open-source проекты: что выбрали и как обосновали

39. Quarto (Posit, зрелый конвейер документов) генерирует pptx через Pandoc: поддержка «основных» функций презентаций + кастомные шаблоны через reference-doc; шаблон обязан содержать наборы раскладок с конкретными именами, отсутствующее имя — предупреждение и откат к дефолтной раскладке.
    Цитата: «PowerPoint presentations support core presentation features like incremental bullets, 2-column layouts, and speaker notes, and can also be rendered using custom [PowerPoint templates].» + «The specific requirement is that the template should contain layouts with the following names (as seen within PowerPoint, click on `Layout` under the `Home` menu to check): — Title Slide, Title and Content, Section Header, Two Content, Comparison …» + «If no layout is found with one of the names, Pandoc will output a warning and use the layout with that name from the default reference-doc instead.»
    URL: https://quarto.org/docs/presentations/pptx.html (исходник https://raw.githubusercontent.com/quarto-dev/quarto-web/main/docs/presentations/powerpoint.qmd) — checked: да
40. Зрелые конвейеры конвертации офисных документов в PDF (Gotenberg, JODConverter, unoserver) независимо выбрали LibreOffice как движок: Gotenberg берёт его в Docker-образ, JODConverter управляет процессом LibreOffice через API, unoserver держит слушателя UNO — все три не используют COM Office.

## Пустоты

- Страница Conversion API OnlyOffice (api.onlyoffice.com) не отдалась на прямой запрос (0 байт, сайт требует JS/защиту) — детали конвертационного API не проверены; лицензия (AGPL v3) и совместимость с OOXML подтверждены по README репозитория.
- Цены Aspose.Diagram и Aspose.Tasks не снимались (открыта только страница pricing Aspose.Slides python-net); у Diagram и Tasks свой прайс.
- Официальная позиция The Document Foundation о применении LibreOffice на сервере (рекомендации/ограничения) на официальном сайте не найдена — факты о практике приведены по документации unoserver, JODConverter, Gotenberg.
- Количественных данных о fidelity рендеринга сложного pptx/xlsx в LibreOffice (насколько конвертация искажает оформление) не нашёл в проверенных источниках.
- PyPI-страница python-библиотеки vsdx закрыта антиботом («Client Challenge») — реальное состояние этой библиотеки (статус, возможности) не проверено; в выписке vsdx закрыт по документам Microsoft (формат открыт) и Aspose.Diagram.
- Лицензия Gotenberg (в README не процитирована) не проверена открытием файла LICENSE; бейдж Apache-2.0 JODConverter взян из README.
- Запросы python-pptx issues №201 и №64 открыты только по поисковой выдаче — формулировки статусов (open/closed) не сверены на странице issue.
