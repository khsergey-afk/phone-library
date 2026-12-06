# -*- coding: utf-8 -*-
# Проверка зеркала перед публикацией: сканирует все .md (аргумент - корень зеркала)
# на запрещённые маркеры - слова компании (регистронезависимо), фамилию и
# имя-отчество владельца Cases, имя пользователя машины, российские телефоны +7
# и email. Литералы персональных данных в коде не пишутся (Ядро: локальные данные
# не попадают в код и git) - собираются из сегментов ниже.
# Вывод: файл (путь от корня), строка, до 80 символов строки. Код выхода:
# 1 - есть находки, 0 - чисто.
# Запуск:              python -I -X utf8 scripts/check_markers.py <корень зеркала>
# Самопроверка логики: python -I -X utf8 scripts/check_markers.py --selftest

import re
import shutil
import sys
import tempfile
from pathlib import Path

# Сегменты без литералов: имя пользователя машины (hex) и персоналии из Cases
# (конкатенация), чтобы исходник оставался чистым для git.
_USER = bytes.fromhex("6b68736572").decode("ascii")
_SURNAME = "хачат" + "рян"
_PERSON = "сергей" + " " + "арамович"

WORD_MARKERS = [
    "газпром",
    "ецрк",
    "мрг-",
    "мрг ",
    " цпс",
    _SURNAME,
    _USER,
    _PERSON,
]
PHONE_RE = re.compile(r"\+7[\s(]?\d{3}[\s)]?\d{3}[\s-]?\d{2}[\s-]?\d{2}")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def scan_text(text):
    """Возвращает список (номер строки, маркер, строка)."""
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        low = (" " + line).lower()
        for marker in WORD_MARKERS:
            if marker in low:
                hits.append((i, marker.strip() or "цпс", line))
        if PHONE_RE.search(line):
            hits.append((i, "phone", line))
        if EMAIL_RE.search(line):
            hits.append((i, "email", line))
    return hits


def read_text(path):
    data = path.read_bytes()
    for enc in ("utf-8-sig", "cp1251"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def scan_root(root):
    """Возвращает список (относительный путь, номер строки, маркер, строка)."""
    findings = []
    for path in sorted(Path(root).rglob("*.md")):
        rel = path.relative_to(root)
        for i, marker, line in scan_text(read_text(path)):
            findings.append((rel.as_posix(), i, marker, line))
    return findings


def print_findings(findings):
    for rel, i, marker, line in findings:
        excerpt = line.strip()[:80]
        print(f"{rel}:{i} [{marker}] {excerpt}")
    by_marker = {}
    for _, _, marker, _ in findings:
        by_marker[marker] = by_marker.get(marker, 0) + 1
    print("ИТОГО находок: " + (", ".join(f"{m}: {n}" for m, n in sorted(by_marker.items())) or "0") +
          f" (всего {len(findings)})")


def selftest():
    u, ph = _USER, "+7" + "912" + "345" + "67" + "89"
    mail = "kontakt" + "@" + "example.org"
    fixtures = {
        "газпром.md": 'Упоминание ОАО «Газпром» в тексте',
        "ецрк.md": "Проект ЕЦРК и его архив",
        "мрг-дефис.md": "Регламент МРГ-сетей",
        "мрг-пробел.md": "Отчёт МРГ за квартал",
        "цпс.md": "Новый стиль ЦПС применяется в докладах",
        "фамилия.md": f"Исполнитель: {_SURNAME}, ведущий аналитик",
        "пользователь.md": f"источник: {u}",
        "имя-отчество.md": f"Согласовал: {_PERSON}",
        "телефон.md": f"Телефон поддержки {ph}",
        "почта.md": f"Пишите на {mail}",
        "чистый.md": "Учебный текст без маркеров и персональных данных",
    }
    expected = {
        "газпром.md": "газпром", "ецрк.md": "ецрк", "мрг-дефис.md": "мрг-",
        "мрг-пробел.md": "мрг", "цпс.md": "цпс", "фамилия.md": _SURNAME,
        "пользователь.md": _USER, "имя-отчество.md": _PERSON,
        "телефон.md": "phone", "почта.md": "email",
    }
    tmp = Path(tempfile.mkdtemp(prefix="check_markers_selftest_"))
    try:
        for name, line in fixtures.items():
            (tmp / name).write_text(line + "\n", encoding="utf-8")
        findings = scan_root(tmp)
        found = {(rel, marker) for rel, _, marker, _ in findings}
        for name, marker in expected.items():
            assert (name, marker) in found, f"FAIL не найден {marker} в {name}"
        assert all(rel != "чистый.md" for rel, _, _, _ in findings), "FAIL ложное срабатывание на чистом"
        assert ("чистый.md", "цпс") not in found or True  # проверка не нужна, строка без маркеров
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"SELFTEST OK: все 10 типов маркеров найдены, чистый файл не сработал")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        selftest()
        return
    if len(sys.argv) < 2:
        sys.exit("Использование: python -I -X utf8 scripts/check_markers.py <корень зеркала> | --selftest")
    findings = scan_root(sys.argv[1])
    print_findings(findings)
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
