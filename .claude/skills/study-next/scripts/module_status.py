#!/usr/bin/env python3
"""Summarize the learning state of all modules under `03 Studium` (read-only, JSON on stdout).

Usage:  python3 -I module_status.py [studium-folder]

Per module: abbreviation, name, Notion course URL, semester folder, last entry in the learning log, course state
(`Kursstand`: how far lecture and exercise are), exam hints (`Klausurhinweise`), learning state per lecture
open sheets, number of sheets in 20 (unworked) and 22
(done), error statistics, date of the newest lecture file, and the learning-log facts per competence (`competences`,
`without_row`) computed by `references/lernsystem/lernlog.py`. These are facts only; what is due is judged by the tutor.
The folder and file names it reads (`MEMORY.md`, `LERN-LOG.md`, `LERNZIELE.md`, `20 …`, `22 …`) are the Study
System's own.
"""
import collections, datetime, importlib.util, json, os, re, sys, unicodedata as u
from pathlib import Path

sys.dont_write_bytecode = True  # kein __pycache__ neben lernlog.py
HIER = Path(__file__).resolve()  # <Studium>/.claude/skills/<Skill>/scripts/module_status.py
_spec = importlib.util.spec_from_file_location(
    "lernlog", HIER.parents[3] / "references/lernsystem/lernlog.py")
lernlog = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lernlog)

NFC = lambda s: u.normalize("NFC", s)
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else str(HIER.parents[4])
rd = lambda p: NFC(open(p, encoding="utf-8", errors="ignore").read()) if os.path.isfile(p) else ""
today = datetime.date.today()


def table(text, heading):
    """Rows (dict per column name) of the first table under `### <heading>`."""
    m = re.search(rf"(?m)^### {re.escape(heading)}\s*\n(.*?)(?=^### |^## |\Z)", text, re.S)
    if not m:
        return []
    lines = [l for l in m.group(1).split("\n") if l.strip().startswith("|")]
    if len(lines) < 3:
        return []
    head = [c.strip() for c in lines[0].strip().strip("|").split("|")]
    rows = []
    for l in lines[2:]:
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
        rows.append(dict(zip(head, cells)))
    return rows


def folder(mod, prefix):
    for d in os.listdir(mod):
        if NFC(d).startswith(prefix) and os.path.isdir(os.path.join(mod, d)):
            return os.path.join(mod, d)
    return None


def sheets(d):
    if not d:
        return 0
    return len([f for f in os.listdir(d)
                if NFC(f).endswith(".md") and not NFC(f).endswith(" Lösung.md") and " Übungsblatt " in NFC(f)])


def lectures(d):
    """Lecture numbers and topics from the file names in `02 Vorlesung` (`KÜRZEL Vorlesung-NN Thema`)."""
    found = {}
    for f in (os.listdir(d) if d else []):
        m = re.search(r"Vorlesung-(\d+)\s*(.*?)(\.[A-Za-z0-9]+)?$", NFC(f))
        if m:
            found.setdefault(m.group(1).zfill(2), m.group(2).strip())
    return found


def day(s):
    try:
        return datetime.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def age(s):
    return (today - day(s)).days if day(s) else None


def newest(d):
    if not d:
        return None
    ts = [os.path.getmtime(os.path.join(d, f)) for f in os.listdir(d) if not f.startswith(".")]
    return datetime.date.fromtimestamp(max(ts)).isoformat() if ts else None


def log_state(mod):
    """Learning-log facts of one module. A broken log must not stop the overview of the other modules."""
    try:
        zeilen, ziele = lernlog.aktuelle_zeilen(Path(mod))
        comps, ohne = lernlog.fakten(zeilen, ziele)
        problem = None
        goals = "ok" if ziele["vorhanden"] and not ziele["meldungen"] else ("fehlerhaft" if ziele["vorhanden"] else "fehlt")
    except (lernlog.Fehler, OSError, UnicodeDecodeError) as e:
        zeilen, comps, ohne, problem, goals = [], [], [], str(e), None
    last = max((z["Datum"] for z in zeilen), default=None)
    return {
        "last_log": last,
        "days_since_log": age(last),
        "log_note": None if last else "im Log kein Eintrag",
        "log_error": problem,
        "goals_file": goals,
        "log_rows": len(zeilen),
        "competences": comps,
        "without_row": ohne,
    }


modules = []
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if not d.startswith(".") and NFC(d) != "98 Wissensarchiv"
             and len(os.path.relpath(dp, ROOT).split(os.sep)) < 3]
    if re.match(r"^\d\d Semester \d", NFC(os.path.basename(dp))):
        for d in sorted(dn):
            if NFC(d) == "99 Archiv":
                continue
            mod = os.path.join(dp, d)
            cm, mem = (rd(os.path.join(mod, f)) for f in ("CLAUDE.md", "MEMORY.md"))
            g = lambda k: (re.search(rf"(?m)^{k}:\s*(.+)$", cm) or [None, ""])[1].strip()
            open_sheets = [r for r in table(mem, "Offene Blätter") if r.get("Blatt")]
            course_state = [{"component": r.get("Baustein"), "state": r.get("Stand"), "date": r.get("Datum"),
                             "age_days": age(r.get("Datum"))} for r in table(mem, "Kursstand") if r.get("Baustein")]
            exam_hints = [{"hint": r.get("Hinweis"), "source": r.get("Quelle"), "date": r.get("Datum")}
                          for r in table(mem, "Klausurhinweise") if r.get("Hinweis")]
            log = log_state(mod)
            exam_dir = folder(mod, "04 ")
            modules.append({
                "semester_folder": NFC(os.path.basename(dp)), "folder": NFC(d), "path": mod,
                "code": g("Kürzel"), "name": g("Modulname"), "notion_url": g("Notion-Course-URL"),
                **log,
                "course_state": course_state,
                "exam_hints": exam_hints,
                "open_sheets": [{"sheet": r.get("Blatt"), "open_tasks": r.get("Offen"), "last": r.get("Zuletzt")}
                                for r in open_sheets],
                "sheets_unworked": sheets(folder(mod, "20 ")), "sheets_done": sheets(folder(mod, "22 ")),
                "newest_lecture_file": newest(folder(mod, "02 ")),
                "exam_files": len([f for f in os.listdir(exam_dir) if not f.startswith(".")]) if exam_dir else 0,
            })
print(json.dumps({"as_of": today.isoformat(), "modules": modules}, ensure_ascii=False, indent=1))
