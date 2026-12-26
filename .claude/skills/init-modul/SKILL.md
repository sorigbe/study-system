---
name: init-modul
description: Legt einen Modulordner in der Standardstruktur an oder zieht vorhandene Module mit sync oder sync all auf die aktuellen Vorlagen nach; eigene Inhalte bleiben unberührt.
argument-hint: "[optional: sync] [optional: all]"
disable-model-invocation: true
allowed-tools: Read, Write, Edit, Bash(ls *), Bash(diff *), Bash(date *), Bash(mkdir *), Bash(cp -n *)
---

# Skill: init-modul

Legt in einem neuen Modulordner alles an, worauf die Lern-Skills aufbauen: `CLAUDE.md` (Zweck, `## Modul-Info`, Tutor-Rolle, modulspezifische Regeln), `MODUL.md` (Aufbau, Leistungen und Prüfung, Ablauf), `MEMORY.md`, `LERN-LOG.md`, `.claude/settings.local.json` und die Pflichtordner. Danach ist der Ordner einsatzbereit. In einem vorhandenen Modul zieht er die Vorlagen nach (Sync), ohne Eigenes zu verlieren.

Wie gelernt und was festgehalten wird, steht in `03 Studium/LERNSYSTEM.md`; das Log beschreibt `${CLAUDE_SKILL_DIR}/../../references/lernsystem/lernlogs.md`, die `MEMORY.md` `${CLAUDE_SKILL_DIR}/../../references/lernsystem/modulmemory.md`.

**`LERNZIELE.md` legt dieser Skill nicht an.** Die früheren Logs (`LOG.md`, `RETRIEVE-LOG.md`, `PRACTICE-LOG.md`) und `FEHLER.md` legt er **nie** an.

## Aufruf

| Aufruf | Wirkung |
|---|---|
| `/init-modul` | der Modus ergibt sich aus dem Ordner (Schritt 0) |
| `/init-modul sync` | nur Sync dieses Ordners; ist er nicht initialisiert, stoppen, **keine** Neuanlage |
| `/init-modul sync all` oder `all` | Sync aller initialisierten Module in einem Lauf, von jedem Ordner unterhalb von `03 Studium/` (Schritt 8) |

Die Reihenfolge der Argumente ist egal; alles außer `sync` und `all` lehnst du ab und zeigst die Tabelle.

## Vorlagen

Alle liegen in `${CLAUDE_SKILL_DIR}/references/`. Ihr Text wird **unverändert** übernommen, nie aus dem Gedächtnis geschrieben.

| Datei | Wofür |
|---|---|
| `${CLAUDE_SKILL_DIR}/references/claude-md-template.md` | `CLAUDE.md` |
| `${CLAUDE_SKILL_DIR}/references/modul-md-template.md` | `MODUL.md` |
| `${CLAUDE_SKILL_DIR}/references/memory-md-template.md` | `MEMORY.md` (alle Abschnitte mit Leerstand) |
| `${CLAUDE_SKILL_DIR}/references/lern-log-template.md` | `LERN-LOG.md`; dieselbe Vorlage nutzt das Log-Skript, wenn die Datei fehlt |
| `${CLAUDE_SKILL_DIR}/references/settings-local-json-template.md` | `.claude/settings.local.json` |
| `${CLAUDE_SKILL_DIR}/references/sync-modus.md` | nur im Sync lesen |
| `${CLAUDE_SKILL_DIR}/references/versionen/` | frühere Vorlagenstände, gegen die der Sync „unverändert“ erkennt |
| `${CLAUDE_SKILL_DIR}/references/archiv-aufraeumen.md` | nur wenn der Nutzer alte Versionen aufräumen will |

Ändert sich das Format in `lernlogs.md` oder `modulmemory.md`, müssen die Vorlagen von Hand nachgezogen werden (vorher archivieren).

## Schritt 0 — Modus bestimmen

**Argumente zuerst:** `all` → nach der Archivprüfung Schritt 8. `sync` → Sync; fehlt `## Modul-Info`, stoppe: „Dieser Ordner ist noch kein initialisiertes Modul. `/init-modul` ohne Argument legt es an.“ Ohne Argument:

| Befund im Arbeitsverzeichnis | Modus | Weiter |
|---|---|---|
| keine `CLAUDE.md` oder eine ohne `## Modul-Info` | **Neuanlage** | Schritt 1 |
| `CLAUDE.md` mit `## Modul-Info` | **Sync** | Schritt 7 |

Den Modus erfragst du nie, du sagst ihn an:

> „Bestehendes Modul erkannt ([Modulname]): Sync, ich prüfe auf fehlende Ordner und fehlende oder veraltete Vorlagen-Abschnitte.“

> „Neuer Modulordner: Ich lege CLAUDE.md, MODUL.md, MEMORY.md, LERN-LOG.md, .claude/settings.local.json und die Standardordner an.“

### Vorab in jedem Lauf: Vorlagenarchiv prüfen

Vergleiche `claude-md` und `modul-md` jeweils mit der höchsten archivierten Version (`ls` zeigt sie):

```bash
diff -q "${CLAUDE_SKILL_DIR}/references/claude-md-template.md" "${CLAUDE_SKILL_DIR}/references/versionen/claude-md-v[höchste].md"
diff -q "${CLAUDE_SKILL_DIR}/references/modul-md-template.md" "${CLAUDE_SKILL_DIR}/references/versionen/modul-md-v[höchste].md"
```

Sind sie gleich, weiter. Sonst wurde die Vorlage geändert, ohne den alten Stand zu sichern, und bestehende Module hielten ihn fälschlich für eigenen Inhalt:

1. Den aktuellen Stand als neue Version `-v[N+1]` ablegen.
2. Prüfen, ob sich der vorherige Text aus einem Modul wiederherstellen lässt, das die Änderung noch nicht hat; dann als fehlende Zwischenversion ablegen.
3. Sonst **vor** dem Sync warnen, dass Abschnitte als GEÄNDERT erscheinen können und von Hand nachzuziehen sind.

Nie einen alten Stand raten oder erfinden.

## Schritt 1 — Vorhandene Dateien prüfen (nur Neuanlage)

Prüfe `CLAUDE.md`, `MODUL.md`, `MEMORY.md`, `LERN-LOG.md` und `.claude/settings.local.json`.

- Für `CLAUDE.md`, `MODUL.md` und `MEMORY.md`, die schon da sind: je Datei fragen, ob überschrieben werden soll. Vorgabe ist Nein.
- **Eine vorhandene `LERN-LOG.md` wird nie überschrieben,** auch nicht auf Nachfrage: Sie enthält Lernergebnisse.
- Gibt es schon eine `settings.local.json`, ergänzt du nur Fehlendes (Schritt 6).
- Liegen im Ordner `LOG.md`, `RETRIEVE-LOG.md` oder `PRACTICE-LOG.md`, legst du **kein** `LERN-LOG.md` an und meldest, dass zuerst die Übernahme der alten Logs laufen muss.

Fehlende Dateien legst du ohne Rückfrage an.

## Schritt 2 — Modulangaben erfragen

Übernimm bekannte Angaben aus erhaltenen Dateien. Nur für eine neue `CLAUDE.md` gilt Folgendes. Frage nach `Kürzel`, `Modulname` und `Notion-Course-URL` (Seite des Moduls in der Notion-Module-DB). Einen `Modultyp` gibt es nicht.

**Für eine neue `MODUL.md` nach Aufbau und Leistungen fragen,** nur Struktur, keine Termine.

- **Modulaufbau,** Baustein für Baustein: `Vorlesung` (was, wie oft pro Woche); `Übung oder Tutorium` (ja oder nein, wie oft, **was dort geschieht**; das ist je Modul verschieden); weitere Bausteine (etwa Zentralübung, Praktikum).
- **Leistungen und Prüfung:** `Prüfungsleistung` (was, Dauer oder Umfang, Hilfsmittel, Gewicht; jedes Modul hat eine); `Studienleistung` (keine oder welche, Voraussetzung?, Bonus); `Weitere Abgaben` (keine oder welche, freiwillig?, Bonus); `Bestehen und Note` (Note, Bestehensgrenze, Wiederholung); `Quelle` (Modulhandbuch, Prüfungsordnung, Datei in `01 Orga`).

Steht eine Angabe in `01 Orga`, schlag sie vor und lass sie bestätigen. Was ich noch nicht weiß, bleibt als `_noch nicht bekannt, muss nachgetragen werden_` stehen, und du nennst am Ende, was fehlt. Nie raten.

Den **Modulablauf** fragst du nicht ab: Den festen Wochenplan plant der Studienbegleiter in `03 Studium/` über alle Module (`${CLAUDE_SKILL_DIR}/../../references/lernsystem/wochenplanung.md`). Der Abschnitt bleibt wie in der Vorlage („Wochenplan wird nachgeliefert“); sag das im Abschluss in einem Satz.

## Schritt 3 — `CLAUDE.md` und `MODUL.md` schreiben

Nur fehlende oder zum Überschreiben bestätigte Dateien schreiben. In der Tutorvorlage `[Kürzel]`, jedes `[Modulname]` (Titel und `## Modul-Info`) und `[URL]` ersetzen. In der Modulvorlage `[Modulname]` aus der Modul-Info übernehmen. In `## Modulaufbau` und `## Leistungen und Prüfung` die Platzhalter durch die bekannten Angaben ersetzen; weitere Bausteine als eigene Zeilen, nicht vorhandene Leistungen als „keine“. Den Block `<!-- ausfuellhinweis -->` entfernst du erst, wenn die Angaben eingetragen sind.

## Schritt 4 — `MEMORY.md` schreiben

Vorlage übernehmen, `[Modulname]` ersetzen. Alle Abschnitte behalten ihren Leerstand, damit sichtbar ist, dass sie geprüft und leer sind. Nichts erfinden.

## Schritt 5 — `LERN-LOG.md` schreiben

Nur wenn die Datei fehlt und keine alten Logs im Ordner liegen (Schritt 1): Vorlage übernehmen, `[Modulname]` ersetzen. Die Tabelle bleibt leer.

## Schritt 6 — `.claude/settings.local.json`

**Fehlt sie:** `.claude/` bei Bedarf anlegen und die Vorlage 1:1 schreiben.

**Ist sie da:** aus der Vorlage nur fehlende Einträge in `permissions.allow` ergänzen und `permissions.defaultMode`, falls er fehlt. Ein anderer vorhandener Wert ist eigener Inhalt und bleibt, ebenso alles Übrige. Nur diese Datei des Moduls, nie globale Einstellungen.

## Schritt 6b — Pflichtordner (beide Modi)

1. Suche von hier aufwärts die nächste `RULEBOOK.md` mit `## 2 Standardstruktur im Modul` (im Studium `03 Studium/RULEBOOK.md`). Ordner stehen in Tabelle 2.1, Dateien in 2.2. Nichts aus dem Gedächtnis ergänzen; findest du sie nicht, melde es und lege keine Ordner an.
2. Lege jeden fehlenden Pflichtordner mit dem exakten Namen an. macOS speichert Umlaute zerlegt: erst den Ordner auflisten und normalisiert vergleichen, sonst entsteht ein zweiter gleich aussehender.
3. Ein alter Ordner `Aufgaben/` wird nur gemeldet: Die Blätter gehören nach `20` bis `22`; das ist ein eigener, bestätigter Schritt.
4. Zusätzliche Ordner bleiben unberührt.

Danach nennst du alle geschriebenen Dateien und angelegten Ordner mit vollem Pfad, Übersprungenes getrennt.

## Schritt 7 — Sync

Lies `${CLAUDE_SKILL_DIR}/references/sync-modus.md`; dort stehen Abschnittsvergleich, Zustände und Berichtsformat. Der Sync fragt nichts.

1. **`CLAUDE.md` und `MODUL.md`** zuerst nach „Modulbeschreibung übernehmen“ in `sync-modus.md` prüfen, dann je Datei abschnittsweise gegen Vorlage und `versionen/`. Ein eigener Unterabschnitt zu Ordnern oder Dateinamen in `## Modulspezifische Verhaltensregeln` bleibt, wird aber als mögliche Doppelung neben `## Ordnerstruktur & Dateinamen` gemeldet.
2. **`MEMORY.md` und `LERN-LOG.md`** nach `sync-modus.md`, Abschnitt „Lern-Log und `MEMORY.md`“. Rufe auch Schritt 5b auf.
3. **Ordner** nach Schritt 6b.
4. **`settings.local.json`** nach Schritt 6.
5. **Bericht** mit `+` ergänzt, `~` aktualisiert, `-` entfernt, `!` unberührt oder zu klären, `=` aktuell.
6. **Offen:** welche Angaben in `MODUL.md` in Modulaufbau, Leistungen und Modulablauf noch `muss nachgetragen werden` tragen. „Wochenplan wird nachgeliefert“ oder ein fehlendes `### Wochenplan` ebenfalls nennen; den Plan schreibt nie der Sync.

Abschnitte im Zustand GEÄNDERT meldest du immer. War nichts zu tun: „Bereits auf aktuellem Stand — keine Änderungen nötig.“

## Schritt 8 — Alle Module (`all`)

Keine Rückfragen, keine Neuanlage.

1. **Studienordner:** wie in Schritt 6b über die `RULEBOOK.md`; nicht gefunden: melden und aufhören.
2. **Module auflisten:** laut Abschnitt 1 der `RULEBOOK.md` jeder Ordner in `02 Bachelor/NN Semester N/` (und gegebenenfalls beim Master) außer `99 Archiv`; Archive nie betreten, Namen vor dem Vergleich normalisieren.
3. **Einteilen:** mit `## Modul-Info` wird gesynct, ohne wird übersprungen und gemeldet („nicht initialisiert“).
4. **Vorlagenarchiv** einmal vorab prüfen.
5. **Ansage:** Anzahl und Namen nennen.
6. **Sicherung:** Vor der ersten Änderung in einem Modul dessen `CLAUDE.md`, `MODUL.md`, `MEMORY.md`, `LERN-LOG.md` und `.claude/settings.local.json` (soweit vorhanden) mit `mkdir -p` und `cp -n` nach `~/.claude/backups/init-modul-sync-JJJJ-MM-TT/<Semesterordner> – <Modulordner>/` kopieren. Es gibt kein Git. Module ohne Änderung nicht sichern.
7. **Je Modul** Schritt 7 mit dessen Ordner als Bezug für alle Pfade; `sync-modus.md` nur einmal lesen. Bei einem Fehler weiter mit dem nächsten und ihn melden.
8. **Sammelbericht:**

```text
Sync aller Module — [N] gesynct, [M] übersprungen, Sicherung: [Pfad]

| Modul | Ergebnis |
|---|---|
| 03 Semester 3 / 02 Management | + 1 Abschnitt, ~ 2 gehoben |
| 04 Semester 4 / 03 Mathematik 2 | = aktuell |

! Braucht dich:   [Modul]: [GEÄNDERT / Übernahme nötig / altes Format / Fehler], mit Datei und Abschnitt
Offen:            [Modul]: [fehlende Angabe]
Übersprungen:     [Modul]: nicht initialisiert
```

Aktuelle Module stehen nur in der Tabelle. GEÄNDERT, Übernahme nötig, altes Format, Fehler und Offenes lässt du nie weg.

## Grenzen

- Nie eine Datei stillschweigend überschreiben und im Sync nie eine ganze Datei ersetzen oder einen Abschnitt mit eigenem Inhalt entfernen.
- Im Sync wird **nichts verschoben oder gelöscht.** Ordner entstehen nur nach der `RULEBOOK.md`.
- Die früheren Logs, `FEHLER.md` und alles in `99 Archiv` fasst du nicht an. Die Übernahme der alten Logs ist **nicht** Teil dieses Skills.
- In `LERN-LOG.md` schreibst du außer der leeren Vorlage und ihrem Zweck-Block nichts.
- Jede Änderung an einer Vorlage braucht vorher die Archivierung des bisherigen Stands.
