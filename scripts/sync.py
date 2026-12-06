# -*- coding: utf-8 -*-
# Полная пересборка зеркала библиотеки из источников, идемпотентно (повторный
# запуск без изменений в источниках не меняет файлы зеркала).
# Управляемые разделы (источник -> приёмник, только .md):
#   AIProjects\Vault\{PMBoK, Академическая литература, Аналитик, LLM-Wiki,
#     ИИ и агенты} -> одноимённые разделы зеркала;
#   AIProjects\Products\Forja\wiki -> Проекты\Forja\wiki;
#   AIProjects\Products\Forja\.forja\передача.md -> Проекты\Forja\передача.md;
#   AIProjects\Tools\OmniScope\wiki -> Проекты\OmniScope\wiki;
#   AIProjects\Tools\OmniScope\docs -> Проекты\OmniScope\docs.
# База источников берётся от корня зеркала (папка на уровень выше scripts),
# литералов локальных путей в коде нет (Ядро: локальные данные не попадают в git).
# Папки _Шаблоны, .obsidian, .trash не копируются. scripts\, .git\ и README.md
# в зеркале не трогаются.
# Гейт по файлу до копирования (регистронезависимо): слова компании, фамилия и
# имя-отчество из Cases, телефон +7 -> файл не копируется, причина в отчёт.
# Имя пользователя машины - не гейт (чистится после копирования), email - не гейт.
# Финал: чистка путей (импорт из clean_paths) и проверка check_markers;
# код выхода 1, если проверка нашла что-то кроме email.
# Запуск:              python -I -X utf8 scripts/sync.py [корень зеркала]
# Самопроверка логики: python -I -X utf8 scripts/sync.py --selftest

import shutil
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_markers  # noqa: E402  (соседний скрипт: маркеры, скан, чтение)
import clean_paths  # noqa: E402  (соседний скрипт: замены путей)

SKIP_DIRS = {"_Шаблоны", ".obsidian", ".trash"}

# Гейт: маркеры check_markers без имени пользователя машины (оно чистится, а не
# запрещает файл) плюс телефон.
GATE_MARKERS = [m for m in check_markers.WORD_MARKERS if m != check_markers._USER]
PHONE_RE = check_markers.PHONE_RE


def gate_hits(text):
    """Множество сработавших гейт-маркеров текста (пусто = файл проходит)."""
    hits = set()
    for line in text.splitlines():
        low = (" " + line).lower()
        for m in GATE_MARKERS:
            if m in low:
                hits.add(m.strip() or "цпс")
        if PHONE_RE.search(line):
            hits.add("phone")
    return sorted(hits)


def make_units(base, mirror):
    """Список единиц синхронизации: (имя раздела, источник, приёмник, single).
    single - (относительное имя в приёмнике, путь к файлу-источнику)."""
    vault = base / "Vault"
    units = []
    for section in ("PMBoK", "Академическая литература", "Аналитик", "LLM-Wiki", "ИИ и агенты"):
        units.append((section, vault / section, mirror / section, None))
    units.append(("Проекты/Forja/wiki", base / "Products" / "Forja" / "wiki",
                  mirror / "Проекты" / "Forja" / "wiki", None))
    units.append(("Проекты/Forja/передача", base / "Products" / "Forja" / ".forja" / "передача.md",
                  mirror / "Проекты" / "Forja", ("передача.md", base / "Products" / "Forja" / ".forja" / "передача.md")))
    units.append(("Проекты/OmniScope/wiki", base / "Tools" / "OmniScope" / "wiki",
                  mirror / "Проекты" / "OmniScope" / "wiki", None))
    units.append(("Проекты/OmniScope/docs", base / "Tools" / "OmniScope" / "docs",
                  mirror / "Проекты" / "OmniScope" / "docs", None))
    return units


def source_files(src):
    """Все управляемые .md источника: [(путь, относительный путь)]."""
    out = []
    for path in sorted(src.rglob("*.md")):
        rel = path.relative_to(src)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        out.append((path, rel))
    return out


def sync(mirror):
    mirror = Path(mirror)
    units = make_units(mirror.parent, mirror)
    totals = defaultdict(lambda: {"copied": 0, "updated": 0, "unchanged": 0, "deleted": 0})
    excluded_all = []
    for name, src, dst, single in units:
        if not src.exists():
            print(f"ВНИМАНИЕ: источник не найден, раздел пропущен: {name}")
            continue
        allowed, gated = {}, set()
        if single:
            rel_name, src_path = single
            text = clean_paths.read_text(src_path)[0]
            hits = gate_hits(text)
            if hits:
                gated.add(Path(rel_name))
                excluded_all.append((name, Path(rel_name), hits))
            else:
                allowed[Path(rel_name)] = text
        else:
            for path, rel in source_files(src):
                text = clean_paths.read_text(path)[0]
                hits = gate_hits(text)
                if hits:
                    gated.add(rel)
                    excluded_all.append((name, rel, hits))
                else:
                    allowed[rel] = text
        # копирование/обновление (запись только при отличии текста)
        for rel, text in allowed.items():
            new_text, _ = clean_paths.clean_text(text)
            dst_file = dst / rel
            if dst_file.exists():
                old_text = clean_paths.read_text(dst_file)[0]
                if old_text != new_text:
                    dst_file.write_bytes(new_text.encode("utf-8"))
                    totals[name]["updated"] += 1
                else:
                    totals[name]["unchanged"] += 1
            else:
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                dst_file.write_bytes(new_text.encode("utf-8"))
                totals[name]["copied"] += 1
        # удаление лишнего (gated-файл в зеркале тоже лишний); single-единица
        # проверяет ровно свой файл и не трогает соседние подразделы приёмника
        if single:
            rel_name = Path(single[0])
            dst_file = dst / rel_name
            if dst_file.exists() and rel_name not in allowed:
                reason = "исключён гейтом" if rel_name in gated else "нет в источнике"
                dst_file.unlink()
                totals[name]["deleted"] += 1
                print(f"  УДАЛЕН ({reason}) {rel_name.as_posix()}")
        elif dst.exists():
            for path in sorted(dst.rglob("*.md")):
                rel = path.relative_to(dst)
                if rel.name == "README.md" or rel in allowed:
                    continue
                reason = "исключён гейтом" if rel in gated else "нет в источнике"
                path.unlink()
                totals[name]["deleted"] += 1
                print(f"  УДАЛЕН ({reason}) {rel.as_posix()}")
    print()
    for name, st in totals.items():
        print(f"=== {name}: скопировано {st['copied']}, обновлено {st['updated']}, "
              f"без изменений {st['unchanged']}, удалено {st['deleted']}, "
              f"исключено гейтом {sum(1 for u, _, _ in excluded_all if u == name)}")
        for unit, rel, hits in excluded_all:
            if unit == name:
                print(f"  ИСКЛЮЧЕН [{', '.join(hits)}] {rel.as_posix()}")
    grand = {k: sum(st[k] for st in totals.values()) for k in ("copied", "updated", "unchanged", "deleted")}
    print(f"\nИТОГО: скопировано {grand['copied']}, обновлено {grand['updated']}, "
          f"без изменений {grand['unchanged']}, удалено {grand['deleted']}, "
          f"исключено гейтом {len(excluded_all)}")
    return excluded_all


def final_check(mirror):
    """Проверка check_markers; True (код 1), если найдено что-то кроме email."""
    findings = check_markers.scan_root(mirror)
    by_marker = defaultdict(int)
    for _, _, marker, _ in findings:
        by_marker[marker] += 1
    other = [f for f in findings if f[2] != "email"]
    summary = ", ".join(f"{m}: {n}" for m, n in sorted(by_marker.items())) or "0"
    print(f"check_markers: находок {len(findings)} ({summary}); "
          f"кроме email: {len(other)}")
    for rel, i, marker, line in other[:5]:
        print(f"  {rel}:{i} [{marker}] {line.strip()[:80]}")
    return bool(other)


def selftest():
    u = clean_paths._USER
    b, d, s = clean_paths._B, clean_paths._DRIVE, clean_paths._USERS
    phone = "+7" + "912" + "345" + "67" + "89"
    tmp = Path(tempfile.mkdtemp(prefix="sync_selftest_"))
    base, mirror = tmp / "base", tmp / "base" / "mirror"
    (base / "Vault" / "PMBoK").mkdir(parents=True)
    (base / "Products" / "Forja" / ".forja").mkdir(parents=True)
    (base / "Products" / "Forja" / "wiki").mkdir(parents=True)
    (base / "Tools" / "OmniScope" / "wiki").mkdir(parents=True)
    (base / "Tools" / "OmniScope" / "docs").mkdir(parents=True)
    (mirror / "scripts").mkdir(parents=True)
    files = {
        base / "Vault" / "PMBoK" / "чистый.md": "Учебный текст без запрещённых слов",
        base / "Vault" / "PMBoK" / "маркер.md": "Отчёт ОАО «Газпром» за квартал",
        base / "Vault" / "PMBoK" / "путь.md": f"источник: {d}{b}{s}{b}{u}{b}проект",
        base / "Vault" / "PMBoK" / "телефон.md": f"Контакты: {phone}",
        base / "Products" / "Forja" / ".forja" / "передача.md": "Проект ЕЦРК: на чём остановились",
        base / "Products" / "Forja" / "wiki" / "заметка.md": "План работ без маркеров",
        base / "Tools" / "OmniScope" / "wiki" / "весь.md": "Архитектура плагина",
        base / "Tools" / "OmniScope" / "docs" / "тизер.md": "Тизер документа",
    }
    for path, text in files.items():
        path.write_text(text + "\n", encoding="utf-8")
    try:
        excluded = sync(mirror)
        ex_rels = {rel.as_posix() for _, rel, _ in excluded}
        assert "маркер.md" in ex_rels and "телефон.md" in ex_rels, "FAIL гейт не сработал"
        assert "передача.md" in ex_rels, "FAIL single-файл не отфильтрован"
        m = mirror / "PMBoK" / "чистый.md"
        assert m.exists(), "FAIL чистый не скопирован"
        p = mirror / "PMBoK" / "путь.md"
        assert p.exists() and u not in p.read_text(encoding="utf-8").lower(), "FAIL путь не вычищен"
        assert (mirror / "Проекты" / "Forja" / "wiki" / "заметка.md").exists(), "FAIL wiki не скопирован"
        assert not (mirror / "Проекты" / "Forja" / "передача.md").exists(), "FAIL gated single скопирован"
        assert (mirror / "Проекты" / "OmniScope" / "wiki" / "весь.md").exists(), "FAIL OmniScope wiki"
        assert (mirror / "Проекты" / "OmniScope" / "docs" / "тизер.md").exists(), "FAIL OmniScope docs"
        # идемпотентность: повтор без изменений (гейт-исключения повторяются в
        # отчёте каждый запуск - это решения, а не правки файлов)
        before = {f: f.read_bytes() for f in mirror.rglob("*.md")}
        excluded2 = sync(mirror)
        after = {f: f.read_bytes() for f in mirror.rglob("*.md")}
        assert before == after, "FAIL повторный запуск меняет файлы"
        assert {r.as_posix() for _, r, _ in excluded2} == ex_rels, "FAIL отчёт об исключениях нестабилен"
        # удаление лишнего из зеркала
        stray = mirror / "PMBoK" / "мусор.md"
        stray.write_text("лишнее", encoding="utf-8")
        sync(mirror)
        assert not stray.exists(), "FAIL лишний файл не удалён"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("SELFTEST OK: гейт, single-файл, чистка путей, идемпотентность, удаление лишнего")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        selftest()
        return
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    sync(root)
    if final_check(root):
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
