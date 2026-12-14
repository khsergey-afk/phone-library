---
тип: архитектурное предложение (без кода)
раздел: архитектура
дата: 2026-12-02
статус: на согласовании (ресерчер → владелец)
связано: 2026-11-30_карта-доменов_план.md (разделы 5–6, решения 30.11); app/ARCHITECTURE.md; app/arch.json; .forja/ночь-вопросы.md (вопрос 1)
---

# memory: разрыв нитей store — не «перенос долга», а четыре точечных шва; нить store→memory не трогаем

**Вывод.** Домен memory тянет store по двум файлам (memory.ts, workdir.ts), и это единственный из трёх
существующих циклов «store ↔ домен», чьи нити инфраструктурные, а не оркестраторские: путь (home/homePath),
тип (Term), две настройки (s.root, s.termDir) и один справочник (s.profiles). Разрыв дешёвый — около 11 файлов
и 30–40 строк — и закрывает цикл целиком. Предложение ночи верно по направлению, но с двумя поправками:
home/homePath кладём не в env (там предмет — среда ~/.claude, а не домашняя папка Windows), а в paths.ts;
вызов logSession из store.ts:967 вообще не разрываем — с уходом статических нитей memory→store он становится
легальной однонаправленной нитью вниз, как соседние permLive/agent/today (store.ts:964–969).

## 1. Карта нитей store ↔ memory (по текущему коду)

| # | Направление | Где | Что тянет | Как используется | Статус |
|---|---|---|---|---|---|
| 1 | memory → store | app/src/lib/memory/memory.ts:5 | `home`, `homePath`, `useApp`, `type Term` (статический импорт) | `home`/`homePath` — раскрытие «~» в rootDir (14–15) и forjaHome (23); `useApp.getState` — s.root, s.termDir (14, 23), s.profiles (145); `useApp.subscribe` на `rev` — startMemorySync (131); `Term` — параметр logSession (136) | долг `domainUpImports` (arch.json) |
| 2 | memory → store | app/src/lib/memory/workdir.ts:5 | `homePath` (статический импорт) | осмысленность папки: meaningfulDir(cwd, homePath()) (21) | долг `domainUpImports` |
| 3 | store → memory | app/src/store.ts:967 | `logSession` (динамический `import("./lib/memory/index.ts")` в closeTerm) | строка в .forja\сеансы.md при закрытии сеанса | легальная нить вниз, циклом становится из-за №1 |

Определения, ради которых memory ходит в store: `HOME`/`homePath`/`home` — app/src/store.ts:142–145,
инициализация из Tauri `homeDir()` — store.ts:1037 (там же раскрытие «~» в настройках через withHome,
store.ts:146–150); `type Term` — store.ts:189. `HOME` — не состояние окна, а кеш среды, который оказался
в store вместе с настройками.

Кто ещё держит те же символы (поле зрения разрыва): `homePath`/`home` из store тянут 5 файлов окна —
app/src/components/AgentFoot.tsx:29, app/src/components/FolderLink.tsx:5, app/src/components/Setup.tsx:45,
app/src/settings/parts.tsx:4, app/src/views/Files.tsx:10.

Контекст: цикл «store ↔ домен» не один. Такие же есть у assign (store.ts:924, 930 → runAgent; actions.ts:4,
assignRun.ts:6 тянут store) и agent (store.ts:965–966 → dropLive/sessionState; launch.ts:4, launchRun.ts:4
тянут store). today чист — разорван швом setNotifyApi (App.tsx:260, today/notify.ts:41). Всего в
`domainUpImports` — 16 записей, из них 15 файлов тянут store; `flatStoreCycles` — 2 записи
(assign/actions → viewer, inboxFs → commands), пар с memory там больше нет: закрыты волной 2 (note в arch.json).

## 2. Варианты

| Критерий | (б) Долг как есть (текущее состояние) | (а) Предложение ночи: home/homePath в env + init-хук | (в) Уточнённый разрыв: paths.ts + срез типа + хук-геттер настроек (рекомендую) |
|---|---|---|---|
| Суть | memory.ts и workdir.ts остаются в `domainUpImports`; цикл store↔memory живёт | home/homePath переезжают в домен env; memory получает нужное параметром; startMemorySync и logSession — колбэк/init-хук по образцу setFileHooks | то же направление, четыре поправки: (1) home/homePath → paths.ts, не env; (2) Term → структурный срез в memory; (3) s.root/s.termDir — хук-геттер по образцу setFileHooks, s.profiles — параметром вызова; (4) store.ts:967 не трогаем |
| Кто кого импортирует после | memory → store (цикл со store → memory) | memory → env (домен в домен — легально), окна → env; цикл закрыт | memory → paths.ts, db.ts (домен в плоскую инфраструктуру — прецедент: memory.ts:6 уже тянет db.ts, workdir.ts:7 — paths.ts); окна → paths.ts; цикл закрыт |
| Трогается ли store.ts | нет | да: вырезание home/homePath + перевод logSession на колбэк | да, но минимально: −4 строки определений (142–145), +1 импорт, store.ts:1037 пишет через setHome; строка 967 получает второй аргумент. Это шов, не разборка (карта, раздел 6: «разбирает импорты в него, не меняя сам store» — перенос инфраструктурных строк под неё не подпадает, п. 4 ниже на утверждение) |
| Стоимость | 0 сейчас | ~12–14 файлов: env + 5 окон + memory×2 + App + store + правка сигнатур forjaHome/rootDir у 6 внешних точек (NewProject.tsx:52, inbox/inboxFs.ts:28, views/TaskPage.tsx:163/287/289/363, agent/launchRun.ts:40, assign/assignRun.ts:184, assign/docExportRun.ts:44) | ~11 файлов, 30–40 строк: paths.ts +6, store.ts ±7, memory.ts ~15, workdir.ts 1, App.tsx 2, store.ts:967 — 1, пять окон по 1 строке импорта, arch.json −2 строки долга. Сигнатуры публичных функций не меняются — внешние вызовы (forjaHome, ensureTaskDir) не трогаем |
| Риски | правило «домен не импортирует store» (ARCHITECTURE.md, решение владельца №2 от 30.11) остаётся исключением; useApp.subscribe внутри домена — живая связь с окном (HMR может дублировать подписку); каждый новый потребитель memory наследует цикл; note `domainUpImports` («снимается волной 3») уже неточен — волна 3 закрыта, список не сократился | env получает чужой предмет: по карте env — «среда ~/.claude и её раздача» (карта, строка 49), домашняя папка Windows — не его; смена сигнатур у 6 точек, три из которых — чужие домены со своим store-долгом; дифф шире при той же цели | «до установки хука — тихие пустые» (как files.ts:7): forjaHome/rootDir до маунта App вернут пусто — вызовов до маунта не найдено (Setup зовёт ensureProject — уже параметрический), поведение совпадает с «настройка не задана»; HMR-риск обычный для правок lib (проверка окна скриптом; правки не в живом сеансе) |
| Согласованность с прецедентами | прецедент есть (15 файлов в долге), но сегодняшние швы сделаны в обратную сторону — разрывом | setFileHooks (files.ts:15, App.tsx:259), setNotifyApi (notify.ts:41, App.tsx:260) — образец взят верно; адрес env и смена сигнатур — без прецедента | каждый шов имеет прецедент один-в-один: хук-геттер настройки = setFileHooks `storages: () => useApp.getState().s.storages` (та же природа — срез настроек); структурный срез типа = `AgentProfile` в models/agentModel.ts:11–12 («TermProfile из store без импорта»); данные параметром = availableModels(cloud) (models/models.ts:95); нить вниз динамическим импортом = permLive/agent/today (store.ts:964–969) |
| Правило «домен не знает про окно» | нарушено (подписка на rev внутри домена) | выполняется | выполняется |
| inboxFs, docExportRun | не разблокированы — но они и не заблокированы: оба уже в доменах (inbox/inboxFs.ts, assign/docExportRun.ts), их тормоз — собственные useApp-импорты, а не memory | их вызовы forjaHome/ensureTaskDir меняют сигнатуры — лишний раз дёргает чужие домены в нашем разрыве | их вызовы не меняются вовсе; собственный долг этих файлов — вне этого разбора |

Рассмотрен и отклонён: (г) «logSession по событию» (общая шина/Tauri event вместо прямого вызова из store) —
второй механизм ради одного вызова при живом прецеденте динамического импорта; против «готовое — прежде нового».

## 3. Рекомендация и цена

**Вариант (в).** Разорвать, четырьмя швами, в один коммит волны-доводки:

1. `home`/`homePath` → app/src/lib/paths.ts (+ `setHome`, ~6 строк; paths остаётся без Tauri —
   инициализация homeDir() остаётся в store.ts:1037 и зовёт setHome). Store.ts теряет строки 142–145,
   импортирует home из paths для withHome — те же 5 окон переводятся на импорт из paths.ts.
   Адрес — не env: paths по карте навсегда плоский (раздел 3: «нормализация путей — утилита без предмета»),
   и домен уже тянет его легально.
2. `Term` → в memory структурный срез `SessionFact` (kind, agent?, cwd, taskId?, id, title, env?) —
   по прецеденту AgentProfile; store.ts:967 передаёт `gone` без изменений типа.
3. s.root/s.termDir → хук-геттер `setMemoryEnv(() => ({ root, termDir }))`, ставит App.tsx рядом с
   setFileHooks (App.tsx:259); до установки — тихие пустые. Публичные сигнатуры forjaHome/rootDir/
   ensureTaskDir/ensureTasksDir не меняются — внешние потребители (включая домены inbox, assign, agent)
   не трогаются.
4. s.profiles → параметр `logSession(fact, profiles: AgentProfile[])`; startMemorySync получает функцию
   подписки параметром: `startMemorySync(sub => useApp.subscribe(sub))` — домен сохраняет debounce-логику
   «пачка правок — одна запись», не зная окна.

Нить store.ts:967 остаётся динамическим импортом — после ухода нитей 1–2 она однонаправленная вниз.
Цена: ~11 файлов, 30–40 строк, минус 2 записи `domainUpImports`; проверка — tsc, node --test,
check:arch (долг сократился), окно скриптом (check_window.mjs). Дороже (б) на полдня работы — и это та
цена «делать правильно»: долг memory — не оркестраторский, и если уж его не рвать, то не рвать ничей
(у agent и assign нити глубже — там нужен свой разбор).

Почему не «резать всё сейчас»: циклы store↔assign и store↔agent остаются (оркестраторские useApp-нити
запуска агента) — их разрыв отдельные предложения, не этого документа. Memory закрывает один из трёх
циклов и первый снимок шаблона «срез + хук» для будущих.

## 4. Что утверждается (решения владельца)

1. Разрыв memory → store по варианту (в) — четыре шва из п. 3, один коммит.
2. Адрес home/homePath — paths.ts (отклонение адреса «env» из предложения ночи: чужой предмет по карте).
3. Правка store.ts (−4/+3 строки, перенос home/homePath, второй аргумент logSession) — признаётся швом,
   не разборкой: запрет карты (раздел 6) касается разборки store, а не переноса инфраструктурных строк.
4. store.ts:967 остаётся динамическим импортом (отказ от колбэка/init-хука для logSession из предложения
   ночи): легальная нить вниз по прецеденту store.ts:964–966.
5. Обновить note `domainUpImports` в arch.json: «снимается волной 3» не случилось — сформулировать
   «снимается по мере разрывов; memory закрыт 02.12.2026» (механика, не утверждение).
6. Зафиксировать: циклы store↔assign и store↔agent остаются долом до отдельных разборов.

## 5. Допущения

- Оценка строк — по чтению кода, не по замеру диффа; проверится на прогоне.
- «Вызовов памяти до маунта App нет» — по поиску потребителей (Setup зовёт параметрический ensureProject);
  если появится — пустое значение хука ведёт себя как незаданная настройка, не ошибка.
- Гейт учитывает type-only импорты store из домена — вывод из пары agent/launch.ts → store (там импорт
  только типа TermProfile); сам скрипт check:arch дословно не читался, проверится первым прогоном.
- Срез s.profiles структурно совместим с AgentProfile (models/agentModel.ts:12: name, run, env, agent?,
  model? — подсумма полей TermProfile, store.ts:191) — Typescript примет TermProfile[] без правки store;
  проверяется tsc.
