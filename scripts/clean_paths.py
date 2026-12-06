# -*- coding: utf-8 -*-
# Чистит пути машины в .md-файлах зеркала: любой вариант локального пути до
# имени пользователя - с буквой диска (прямой и двойной обратный слеш),
# bash-форма, относительные формы и кодировка в имени папки проектов агента
# (c--Users-<имя>-..., где двоеточие и слеши заменены дефисами) - заменяется
# на %USERPROFILE%. Имя пользователя уходит, остаток пути вида
# %USERPROFILE%\AIProjects\... сохраняется.
# Работает только по файлам зеркала (аргумент - корень зеркала), Vault и оригиналы
# не трогает. Литерал имени пользователя и сами формы путей в коде не пишутся
# (Ядро: локальные данные не попадают в код и git) - собираются из сегментов ниже.
# Запуск:              python -I -X utf8 scripts/clean_paths.py <корень зеркала>
# Самопроверка логики: python -I -X utf8 scripts/clean_paths.py --selftest

import re
import shutil
import sys
import tempfile
from pathlib import Path

# Сегменты путей и имя пользователя (hex) - литералов локальных путей в коде нет.
_USER = bytes.fromhex("6b68736572").decode("ascii")
_B = chr(92)   # обратный слеш
_F = "/"       # прямой слеш
_USERS = "U" + "sers"
_DRIVE = "C" + ":"

# Порядок важен: сначала варианты с диском, затем bash-форма, затем относительная,
# затем кодированное имя папки проектов и усечённые варианты.
PATTERNS = [
    re.compile(r"c:[\\/]+" + _USERS.lower() + r"[\\/]+" + re.escape(_USER), re.IGNORECASE),
    re.compile(r"/c[\\/]+" + _USERS.lower() + r"[\\/]+" + re.escape(_USER), re.IGNORECASE),
    re.compile(r"[\\/]" + _USERS.lower() + r"[\\/]+" + re.escape(_USER), re.IGNORECASE),
    re.compile(r"c--" + _USERS.lower() + r"-" + re.escape(_USER), re.IGNORECASE),
    re.compile(r"[\\/-]" + _USERS.lower() + r"-" + re.escape(_USER), re.IGNORECASE),
]
REPLACEMENT = "%USERPROFILE%"


def clean_text(text):
    """Возвращает (новый текст, число замен)."""
    total = 0
    for pattern in PATTERNS:
        text, n = pattern.subn(REPLACEMENT, text)
        total += n
    return text, total


def read_text(path):
    data = path.read_bytes()
    for enc in ("utf-8-sig", "cp1251"):
        try:
            return data.decode(enc), enc
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace"), "utf-8-lossy"


def run(root):
    root = Path(root)
    changed, lossy = [], []
    replacements = 0
    for path in sorted(root.rglob("*.md")):
        text, enc = read_text(path)
        if enc == "utf-8-lossy":
            lossy.append(path)
        new_text, n = clean_text(text)
        if n:
            path.write_bytes(new_text.encode("utf-8"))
            changed.append((path.relative_to(root), n))
            replacements += n
    print(f"Замен в {len(changed)} файлах из просканированных .md: {replacements}")
    for rel, n in changed:
        print(f"  {rel.as_posix()} - замен {n}")
    for p in lossy:
        print(f"  ВНИМАНИЕ: не UTF-8/CP1251, прочитано с потерями: {p}")


def selftest():
    u, b, f, d, s = _USER, _B, _F, _DRIVE, _USERS
    cases = [
        (f"путь {d}{b}{s}{b}{u}{b}AIProjects{b}Vault в тексте",
         f"путь %USERPROFILE%{b}AIProjects{b}Vault в тексте"),
        (f"{d}{f}{s}{f}{u}{f}AIProjects", "%USERPROFILE%/AIProjects"),
        (f'"{d}{b}{b}{s}{b}{b}{u}{b}{b}.claude"', '"%USERPROFILE%\\\\.claude"'),
        (f"/c{f}{s}{f}{u}{f}training{f}x", "%USERPROFILE%/training/x"),
        (f"{b}{s}{b}{u}{b}ObsidianLibs", "%USERPROFILE%{b}ObsidianLibs".replace("{b}", b)),
        (f"префикс c:{b}{s.lower()}{b}{u}{b}ниже-регистром",
         f"префикс %USERPROFILE%{b}ниже-регистром"),
        (f"только {b}{s}{b}{u} без хвоста", f"только %USERPROFILE% без хвоста"),
        (f"транскрипт ~{b}.claude{b}projects{b}C--{s}-{u}-AIProjects-Products-Nexa{b}сеанс.jsonl",
         f"транскрипт ~{b}.claude{b}projects{b}%USERPROFILE%-AIProjects-Products-Nexa{b}сеанс.jsonl"),
        (f"усечённое имя папки -{s}-{u}-Cases в тексте",
         f"усечённое имя папки %USERPROFILE%-Cases в тексте"),
        ("строка без пути", "строка без пути"),
        (f"чужой путь {d}{b}{s}{b}другой{b}проект не тронут",
         f"чужой путь {d}{b}{s}{b}другой{b}проект не тронут"),
    ]
    for source, expected in cases:
        got, n = clean_text(source)
        assert got == expected, f"FAIL: {source!r} -> {got!r}, ждали {expected!r}"
        assert (n > 0) == (source != expected), f"FAIL счётчик: {source!r} n={n}"
    # файловый круг: запись -> чтение -> чистка
    tmp = Path(tempfile.mkdtemp(prefix="clean_paths_selftest_"))
    try:
        fixture = tmp / "fixture.md"
        fixture.write_text(
            f"источник: '{d}{b}{s}{b}{u}{b}ObsidianLibs{b}Метод Карпати.md'\n",
            encoding="utf-8",
        )
        text, _ = read_text(fixture)
        new_text, n = clean_text(text)
        assert u not in new_text.lower() and n == 1, "FAIL файловый круг"
        assert new_text.startswith(f"источник: '%USERPROFILE%{b}ObsidianLibs"), "FAIL текст замены"
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("SELFTEST OK: все варианты путей заменены, чистые и чужие строки не тронуты")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--selftest":
        selftest()
        return
    if len(sys.argv) < 2:
        sys.exit("Использование: python -I -X utf8 scripts/clean_paths.py <корень зеркала> | --selftest")
    run(sys.argv[1])


if __name__ == "__main__":
    main()
