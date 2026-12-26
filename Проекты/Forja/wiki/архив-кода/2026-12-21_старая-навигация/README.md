# Снос старой навигации (21.12.2026, срез 8 #491)

Основание: проект «Единый модуль навигации» §7–§8, решение владельца 21.12.2026 — после переезда входов на
`open(адрес)`, `back`/`forward` и `tab(action)` прежние файлы правил вкладок и истории по поверхностям удалены.
Файлы — дословные исходники на момент сноса (путь сохранён относительно `app/`):

| Файл | Что это |
|---|---|
| `app/src/lib/shell/tabHistory.ts` | история экранов по вкладкам и слотам (заменена единым журналом `navigator.ts`) |
| `app/src/lib/shell/tabOpen.ts` | `openInTab` / `closeInTab` — прежнее общее правило вкладок |
| `app/src/lib/shell/viewTabs.ts` | `openViewTab`, `viewTabOf`, `viewTitle`, `parseViewRef` (подписи и разбор вида переехали в `navigator.ts`) |
| `app/src/lib/shell/docTabs.ts` | `openDocTab`, `retitleDocs` — прежние вкладки документов |
| `app/src/lib/shell/nav.ts` | снимок до уборки: удалены `NavScreen`/`NavPoint`/`NavHist`/`HIST_MAX`/`histInit`/`histPush`/`histCan`/`histStep` и `openTabLike`/`TabLikeCard`; утилиты меню и проектов остались живыми |

Вместе с ними снесены старые тесты `tabHistory.test.ts`, `tabOpen.test.ts`, `viewTabs.test.ts`, `docTabs.test.ts`
и устаревшие части `nav.test.ts` (сценарии перенесены в `navigator.test.ts` и `storeNav.test.ts` срезами 2–5),
строки этих файлов в `app/arch.json`, поля `slot`/`sec` типов вкладок store и проекции `forStore`.

Вернуть — `git revert` коммита среза или взять исходники отсюда.
