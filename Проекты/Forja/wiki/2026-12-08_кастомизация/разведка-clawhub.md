# Разведка: ClawHub как источник каталога навыков

> Дата: 08.12.2026. Все проверки выполнены в этот день напрямую (запросы к сайту и API, скачивание архива навыка).
> Цитаты источников оставлены на английском, без перевода.

## Вывод

1. Каталог жив: **https://clawhub.ai** — публичный реестр навыков и плагинов OpenClaw (© 2026 OpenClaw Foundation).
   Домен clawhub.com существует и отдаёт 307-редирект на clawhub.ai; clawhub.io и clawhub.dev не ответили.
2. Публичный REST API без регистрации и ключа: поиск (`/api/v1/search`), каталог (`/api/v1/skills`), карточка навыка
   (`/api/v1/skills/{slug}`), скачивание ZIP навыка (`/api/v1/download`), OpenAPI-схема (`/api/v1/openapi.json`, 32 пути).
   Есть npm-CLI `clawhub` (search/install/update/publish), но для подключения каталога к приложению он не нужен.
3. Совместимость с Claude Code: формат тот же — папка со `SKILL.md` и YAML-фронтматтером `name`/`description` (стандарт
   Agent Skills); OpenClaw добавляет необязательный блок `metadata.openclaw`, а Claude Code незнакомые поля
   фронтматтера игнорирует без ошибки. Папку из архива можно ставить в `~/.claude/skills` как есть.
4. Без ключа: поиск, просмотр и скачивание ZIP работают анонимно (проверено запросами). Токен `clh_...` нужен только
   публикации, отчётам модерации и массовому экспорту. Лицензия всех навыков — MIT-0 (коммерческое использование
   разрешено, атрибуция не обязательна); платных навыков на ClawHub нет.
5. Ловушка на этой машине: прямые запросы падают с «000», потому что curl/schannel не может проверить отзыв
   сертификата (`CRYPT_E_NO_REVOCATION_CHECK`); лечится флагом `curl --ssl-no-revoke` (или эквивалентом в клиенте).

## 1. Домен и сайт

- Живой домен: **clawhub.ai**. Проверка: главная отвечает 200; на странице — «Tools for your agents. Discover skills
  and plugins from top creators», «Skills and plugins for OpenClaw agents. Part of the wider OpenClaw ecosystem.»,
  «© 2026 OpenClaw Foundation», «Deployed on Vercel · Powered by Convex».
  Источник: https://clawhub.ai (обращение 08.12.2026).
- clawhub.com: HTTP 307 → `https://clawhub.ai/` (проверено 08.12.2026). clawhub.io, clawhub.dev: ответа нет (000
  даже с отключённой проверкой отзыва сертификата) — существование не подтверждено.
- Официальный статус в документации OpenClaw: «ClawHub is the public registry for OpenClaw skills and plugins…»,
  «Site: clawhub.ai» — https://docs.openclaw.ai/clawhub (обращение 08.12.2026).
- Репозиторий реестра открыт: «ClawHub is the **public skill registry for OpenClaw**: publish, version, and search
  text-based agent skills (a `SKILL.md` plus supporting files). It's designed for fast browsing + a CLI-friendly API,
  with moderation hooks and vector search.» — https://github.com/openclaw/clawhub (обращение 08.12.2026).
- Технически: «Web app: TanStack Start (React, Vite/Nitro). Backend: Convex (DB + file storage + HTTP actions) +
  Convex Auth (GitHub OAuth). Search: OpenAI embeddings (`text-embedding-3-small`) + Convex vector search.» — тот же README.

## 2. API и CLI

**Базовые адреса** (проверены запросами 08.12.2026):

- `https://clawhub.ai` — базовый URL; все пути v1 под `/api/v1/...`; legacy `/api/...` и `/api/cli/...` держат для
  совместимости. «OpenAPI: `/api/v1/openapi.json`» — схема отвечает 200 и содержит 32 пути
  (https://github.com/openclaw/clawhub/blob/main/docs/http-api.md).
- Обнаружение реестра: `/.well-known/clawhub.json` → фактический ответ:
  `{"apiBase":"https://clawhub.ai","authBase":"https://clawhub.ai","minCliVersion":"0.1.0","registry":"https://clawhub.ai"}`.
- Документация API в репозитории: docs/http-api.md («HTTP API reference (public + CLI endpoints + auth)»).

**Публичные эндпоинты (без ключа)** — по http-api.md, раздел «Public endpoints (no auth)», поведение проверено запросами:

| Эндпоинт | Назначение | Проверка |
|---|---|---|
| `GET /api/v1/search?q=<строка>&limit=` | Поиск по эмбеддингам + точные совпадения | Запрос `q=excel`: вернул excel-xlsx (85 644 скачивания, 2 745 установок, 299 звёзд), с полями score, slug, displayName, summary, ownerHandle, categories, canonicalUrl, trust, install.reference |
| `GET /api/v1/skills?limit=1–200&cursor=&sort=updated\|recommended\|createdAt\|downloads\|stars\|trending` | Каталог с пагинацией курсором | Обход `sort=downloads&limit=200`: страницы по ~200 записей |
| `GET /api/v1/skills/{slug}` (+ `ownerHandle=` при коллизии) | Карточка навыка: stats, latestVersion, metadata, owner | gifgrep: 23 063 скачивания; коллизия слага вернула `AMBIGUOUS_SKILL_SLUG` со списком из трёх владельцев |
| `GET /api/v1/skills/{slug}/versions`, `/versions/{version}` | История версий | Ответ содержит version, createdAt, changelog, changelogSource |
| `GET /api/v1/download?slug=&ownerHandle=&version=\|tag=` | ZIP навыка или JSON-руководство к GitHub-репозиторию | gifgrep (steipete) → HTTP 200, `application/zip`, 2,5 КБ |
| `GET /api/v1/skills/{slug}/file?path=SKILL.md&preview=1` | Отдельный файл навыка | По документации; сырьё до 10 МБ, текст-превью до 200 КБ |
| `GET /api/v1/skills/{slug}/verify`, `/scan`, `/moderation` | Верификация и скан-статус | По документации |

**Поля записи навыка** в `/api/v1/skills` (видно в фактическом ответе): `ownerHandle`, `slug`, `displayName`, `summary`,
`categories`, `topics`, `tags` (с версиями), `stats` {downloads, installs, stars, versions, comments}, `createdAt`,
`updatedAt`, `latestVersion` {version, changangelog, **license**}, `metadata` {setup, os, systems}. Автор в карточке —
с GitHub-аватаром (gifgrep: «owner: {handle: steipete, displayName: Peter Steinberger}»).

**Лимиты** (http-api.md): чтение 3000/мин на IP и 12 000/мин на ключ; скачивание 1200/мин на IP и 6000/мин на ключ;
при превышении — `429` с `Retry-After`. Анонимные запросы считаются по IP.

**npm-CLI `clawhub`** (проверено через registry.npmjs.org 08.12.2026):

- Версия 0.27.0, лицензия MIT, «description: ClawHub CLI — install, update, search, and publish skills plus OpenClaw
  packages», движки Node `^22.13.0 || >=24`. Страница: https://www.npmjs.com/package/clawhub
- Команды из README: `clawhub search "postgres backups"`, `clawhub install @openclaw/demo`, `clawhub update --all`,
  `clawhub pin/unpin`, `clawhub list`, `clawhub inspect`, `clawhub skill publish ./my-skill-pack --slug ...`,
  `clawhub package explore/inspect/download/verify/validate`, `clawhub sync --all`.
- Куда ставит: «Those commands install skills into `./skills` under the current working directory and record installed
  versions in `.clawhub/lock.json`» (https://docs.openclaw.ai/clawhub).
- Регистрация нужна только для публикации: «Install the ClawHub CLI when you want registry-authenticated workflows
  such as publish or delete/undelete»; телеметрия установки шлётся только при залогиненности, гасится
  `CLAWHUB_DISABLE_TELEMETRY=1`.

## 3. Объём, лицензии, скачивание без ключа

- **Объём**: обход каталога через API 08.12.2026 (`sort=downloads&limit=200`, 160 страниц курсором) прошёл
  **31 893 навыка, и курсор не кончился** — это нижняя граница, обход остановлен лимитом страниц, не исчерпан каталог.
  Сторонняя оценка: «The official ClawHub registry lists 13,729 community-built skills as of February 28, 2026»
  (https://sfailabs.com/guides/awesome-openclaw-skills; обращение 08.12.2026) — цифры согласуются по порядку роста.
- **Лицензии** — единая для всего каталога: «License: All skills published on ClawHub are licensed under MIT-0. Anyone
  may use, modify, and redistribute published skills, including commercially. Attribution is not required. Do not add
  conflicting license terms in SKILL.md; ClawHub does not support per-skill license overrides.»
  (https://docs.openclaw.ai/clawhub/skill-format). Поле `license` видно и в API (`latestVersion.license` — пример
  «MIT-0» у навыка dance-music-performance-reel-editor). Отдельные поля лицензии в SKILL.md переопределять нельзя.
- **Платных навыков нет**: «ClawHub does not support paid skills, per-skill pricing, paywalls, or revenue sharing.»
  (там же, раздел Paid skills).
- **Скачивание без регистрации** — проверено: `GET /api/v1/download?slug=gifgrep&ownerHandle=steipete&tag=latest`
  → 200 `application/zip`; внутри архива `SKILL.md`, `skill-card.md`, `_meta.json` (`_meta.json`: ownerId, slug,
  version, publishedAt). Ключ не запрашивался.
- Для навыков, живущих только на GitHub, скачивание отдаёт JSON-руководство: «The JSON response includes
  `sourceRef: "public-github"`, `repo`, `commit`, `path`, `contentHash`, and `archiveUrl`» (http-api.md) — то есть
  прямой git/архив-URL репозитория, без зеркалирования байтов.

**Правила для сторонних каталогов** (прямо относится к подключению в приложение, http-api.md, «Public catalog reuse»):
«Third-party directories may use the public read endpoints to list or search ClawHub skills. Please cache results,
honor `429`/`Retry-After`, link users back to the canonical ClawHub listing
(`https://clawhub.ai/<owner>/skills/<slug>`), and avoid implying ClawHub endorsement of the third-party site. Do not
attempt to mirror hidden, private, or moderation-blocked content outside the public API surface.»

## 4. Совместимость с Claude Code / Agent Skills

- **Формат тот же**: навык — папка с `SKILL.md` («A skill is a folder. Required: SKILL.md»), фронтматтер с `name` и
  `description`; «description is used as the skill summary in the UI/search. For portable Agent Skills, name should
  match the parent directory and use 1–64 lowercase letters, numbers, or hyphens»
  (https://docs.openclaw.ai/clawhub/skill-format). Терминология «portable Agent Skills» — та же, что у стандарта
  Agent Skills Claude.
- **Расширение OpenClaw необязательно**: «Declare your skill's runtime requirements under `metadata.openclaw`
  (aliases: `metadata.clawdbot`, `metadata.clawdis`)» — требуемые env-переменные, бинарники, установщики. В реальном
  навыке gifgrep из архива фронтматтер: `name`, `description`, `homepage`, `metadata.clawdbot` — расширяющий блок
  поверх базовых Agent Skills.
- **Claude Code такой фронтматтер принимает**: «All fields are optional. Only description is recommended…» и
  «Claude Code ignores a field it doesn't recognize without reporting an error»
  (https://code.claude.com/docs/en/skills, обращение 08.12.2026). То есть папка из архива ClawHub ставится в
  `~/.claude/skills` без переработки; `metadata.openclaw` Claude Code просто проигнорирует.
- **Официальная механика у OpenClaw для Claude-бэкенда**: «For the bundled `claude-cli` backend, sessions without
  library selections materialize eligible skills as a temporary Claude Code plugin, passed via `--plugin-dir`»
  (https://docs.openclaw.ai/tools/skills).
- Явной пометки «compatible with Claude Code» на ClawHub не нашли. Сторонний разбор: «Many community skills in the
  ecosystem are cross-compatible because the SKILL.md standard is shared», но без гарантий, а официальные навыки
  OpenClaw могут опираться на его функции (https://sfailabs.com/guides/awesome-openclaw-skills).

## Не проверено

- Полный размер каталога: обход остановлен лимитом 160 страниц на отметке 31 893, курсор продолжается — точное число
  не снято (для решения о подключении достаточно «несколько десятков тысяч»).
- clawhub.io и clawhub.dev: ответа нет ни с одного клиента; неясно, существуют ли домены вообще.
- Поведение веб-интерфейса без входа (кнопка Download в UI) не проверялось — проверялись только API-запросы.
- Толерантность Claude Code к дополнительным полям подтверждена документацией («ignores a field it doesn't
  recognize»), но установка конкретного навыка ClawHub в `~/.claude/skills` на этой машине не прогонялась.
- Скачивание «GitHub-навыков» без хостед-версии возвращает JSON-руководство, а не архив; конкретный такой навык не
  тестировался.

## Источники

- https://clawhub.ai — главная каталога (обращение 08.12.2026)
- https://clawhub.ai/api/v1/skills?limit=3, /api/v1/search?q=excel, /api/v1/skills/gifgrep,
  /api/v1/download?slug=gifgrep&ownerHandle=steipete&tag=latest, /.well-known/clawhub.json, /api/v1/openapi.json —
  живые запросы API (08.12.2026)
- https://docs.openclaw.ai/clawhub — обзор ClawHub (08.12.2026)
- https://docs.openclaw.ai/clawhub/skill-format — формат навыка, License, Paid skills (08.12.2026)
- https://docs.openclaw.ai/tools/skills — навыки OpenClaw и claude-cli backend (08.12.2026)
- https://github.com/openclaw/clawhub — репозиторий реестра, README (08.12.2026)
- https://github.com/openclaw/clawhub/blob/main/docs/http-api.md — справочник HTTP API (08.12.2026)
- https://www.npmjs.com/package/clawhub — npm-пакет (метаданные через registry.npmjs.org, 08.12.2026)
- https://code.claude.com/docs/en/skills — справочник фронтматтера Claude Code (08.12.2026)
- https://sfailabs.com/guides/awesome-openclaw-skills — сторонняя оценка числа навыков (08.12.2026)
