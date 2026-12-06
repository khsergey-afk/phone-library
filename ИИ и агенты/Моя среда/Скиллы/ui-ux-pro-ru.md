---
тип: скилл
стеллаж: ИИ и агенты
тема: Моя среда
статус: актуально
откуда: в среде
источник: '%USERPROFILE%\.claude\skills\ui-ux-pro-ru\SKILL.md'
собрано: build_library_shelf.py
---

# ui-ux-pro-ru

> [!abstract] Что делает
> Russian trigger wrapper routing design requests to the ui-ux-pro-max plugin skills (design databases, banners, brand, design system, HTML slides, UI styling). Use when the user asks in Russian about visual design assets and design systems. | RU: дизайн-система, палитра, шрифтовая пара, баннер, бренд-борд, айдентика, HTML-слайды, стилизуй UI, подбери стиль

Откуда: в среде. Файл: `%USERPROFILE%\.claude\skills\ui-ux-pro-ru\SKILL.md`.

## Описание для агента

> Правила Ядра `~/.claude/CLAUDE.md` главнее инструкций скилла; данные Cases наружу не уходят.

Маршрут по запросу - вызови скилл плагина `ui-ux-pro-max` (инструмент Skill, имя из списка):
- баннер, рекламный креатив, hero-изображение -> `banner-design`
- бренд: голос, айдентика, месседжинг -> `brand`; полная айдентика с лого -> `design`
- дизайн-система: токены, спецификации компонентов -> `design-system`
- HTML-презентация с графикой (Chart.js) -> `slides`
- стилизация компонентов shadcn/ui + Tailwind -> `ui-styling`
- подбор стиля, палитры, шрифтовой пары (базы: 79 стилей, 192 палитры, 74 пары шрифтов) -> `ui-ux-pro-max`

Общая дизайнерская задача без специфики -> `design`.
Разработать дизайн интерфейса, экрана, приложения, сайта (направление, а не ассеты) - обёртка `frontend-design-ru` -> встроенный `frontend-design`.
