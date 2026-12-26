---
name: generating-practice-sheets
description: >-
  Erzeugt Übungsmaterial mit getrennter Lösungsdatei aus Übungsblättern, Altklausuren oder einem Thema,
  nie als 1:1-Kopie: Kurzblatt, vollständiges Blatt oder Probeklausur, auf Wunsch gezielt, variiert oder
  gemischt. Richtet sich nach den Kompetenzen des Lernziels und dem Lern-Log.
  Verwenden bei neuen oder ähnlichen Übungsaufgaben, z. B. „erzeug mir Übungsaufgaben zu …",
  „Übungsblatt zu …", „gib mir eine Aufgabe zu …", „gemischtes Blatt zu …", „mach mir eine Probeklausur".
argument-hint: "[Thema oder Material] [optional: kurz | voll | klausur] [optional: gezielt | variiert | gemischt] [optional: Stufe]"
allowed-tools: Read, Write, Bash(ls *), Bash(pdftotext -layout *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/md2pdf.py" *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/pruefen.py" *)
---

# Übungsmaterial erzeugen

Erzeugt aus Übungsmaterial, Altklausuren oder einem Thema neue, strukturell gleichwertige Aufgaben mit getrennter Lösung. Bearbeitet und bewertet werden sie in `/practice`. Vorhandene Übungsaufgaben und Altklausuren sind der wichtigste Maßstab für Stil, Schwierigkeit und Prüfungslogik.

**Im Modulordner mehr:** Ein Modulordner ist ein Arbeitsverzeichnis mit `CLAUDE.md` mit `## Modul-Info`. Nur dort gelten Lern-Log, Lernziele, Modulregeln, Kürzel und die Ordner `20` bis `22`. Außerhalb läuft alles andere gleich.

## Grenzen

- Immer eine Datei als Blatt, nie eine lose Aufgabe nur im Chat. Immer neue Aufgaben, keine 1:1-Kopie.
- Aufgaben und Lösungen getrennt. Auf dem Blatt stehen weder Typ, Stufe noch Kompetenz, und nichts weist auf einen Fokus hin.
- Kein Tutoring, keine Bewertung, **kein Schreiben ins Lern-Log**, in `MEMORY.md` oder in `LERNZIELE.md`.

## Dateien

Die gemeinsamen Referenzen liegen in `${CLAUDE_SKILL_DIR}/../../references/lernsystem/`, die eigenen in `${CLAUDE_SKILL_DIR}/references/`.

| Wann lesen | Datei |
|---|---|
| zu Beginn, nur im Modulordner | `${CLAUDE_SKILL_DIR}/references/themenfokus.md` und `${CLAUDE_SKILL_DIR}/../../references/lernsystem/lernlogs.md` |
| nur bei `klausur` | `${CLAUDE_SKILL_DIR}/references/probeklausur.md` |
| für die PDF-Frage in Schritt 1 und zum Bauen | `${CLAUDE_SKILL_DIR}/references/pdf-export.md` und, beim Bauen, `${CLAUDE_SKILL_DIR}/../../references/lernsystem/pdf-layout.md` |
| nur bei `gezielt`, `variiert`, `gemischt` | `${CLAUDE_SKILL_DIR}/references/uebungsarten.md` |
| nur wenn eine fremde Lösung geprüft, Wege verglichen, abwägend entschieden oder etwas entworfen werden soll (Wunsch, Vorlage oder Zielniveau `Bewerten`/`Erschaffen`), vor dieser Aufgabe | `${CLAUDE_SKILL_DIR}/references/aufgabenarten.md` |
| in Schritt 2 | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/aufgabentypen.md`, `${CLAUDE_SKILL_DIR}/references/variation.md`, `${CLAUDE_SKILL_DIR}/../../references/lernsystem/niveau-kriterien.md` |
| vor der ersten Aufgabe | `${CLAUDE_SKILL_DIR}/references/anforderungen.md` |
| vor der ersten Lösung | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/loesungsqualitaet.md` und `${CLAUDE_SKILL_DIR}/../../references/lernsystem/loesungsaufbau.md` |
| vor dem ersten Diagramm | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/diagramm-artifacts.md` |
| vor dem Schreiben | `${CLAUDE_SKILL_DIR}/references/formatierung.md` und, bei Formeln, `${CLAUDE_SKILL_DIR}/../../references/lernsystem/formeln-im-chat.md` |
| im Modulordner, wenn du das Wissensarchiv für Aufgaben nutzt | Kompetenz `wissensrecherche` laden (nicht aufrufbar: `~/.claude/skills/wissensrecherche/SKILL.md` lesen) |

`lernlog.py` meint immer genau diesen Aufruf, als einzelner Befehl:

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" <Befehl>
```

## Schritt 1 — Auftrag klären

**Modulregeln** (nur im Modulordner): Entnimm `## Modul-Info` der `CLAUDE.md` das `Kürzel`; fehlt es, frage nach. Befolge `## Modulspezifische Verhaltensregeln`, sofern dort mehr als der Platzhalter steht. `## Notationskonventionen` gelten für Lösungen, **Aufgabenstellungen** und Grafiken. Außerhalb kommen Notation und Begriffe aus dem Quellmaterial.

**Themenfilter:** Hat der Nutzer ein Thema genannt, zählen nur die Aufgaben des Materials dazu. Findest du das Thema dort nicht, frage nach, statt auszuweichen. Ohne Thema ist das ganze Material Grundlage.

**Lernziel und Themenfokus** (nur im Modulordner): Lies `LERNZIELE.md`, falls vorhanden, hol den Stand aus dem Log nach `themenfokus.md` und merk dir still, wonach du dich richtest, was in den Fokus kommt und was du weglässt.

**Umfang:** `kurz` (ein bis zwei Aufgaben; auch bei „gib mir eine Aufgabe zu …“), `voll` (Standard, ohne Nachfrage) oder `klausur` (auch wenn der Nutzer eine Probeklausur will).
- **voll:** alle passenden Aufgaben des Materials, ohne Material 4 bis 6.
- **kurz:** zuerst eine Aufgabe zu einer Fokus-Stelle, sonst die für das Thema typischste. Alle anderen Regeln gelten.
- **klausur:** `probeklausur.md` ersetzt Themenfilter und Fokus durch einen Bauplan aus allen Altklausuren. Außerhalb eines Modulordners nur mit genannten oder hochgeladenen Prüfungsvorlagen.

**Übergabe zu einer Schwierigkeit:** Nennt der Aufruf, was nicht saß, einen Versuch aus dem Lern-Log (Aufgabe oder Methode, mit Datum, bei Bedarf die Nr), hol die Zeilen samt Notiz über `lernlog.py zeilen` und richte die Aufgaben genau darauf aus. Nenne die Schwierigkeit weder im Blatt noch in deiner Antwort als Hinweis.

**Übungsart:** `gezielt`, `variiert` oder `gemischt` nach `uebungsarten.md`; ohne Angabe **normal** (nah an der Vorlage). Hältst du eine andere für passender, schlag sie vor dem Schreiben mit einem Satz vor; er entscheidet. Die Angaben zur Aufgabenzahl bei **voll** und **kurz** ersetzt dann `uebungsarten.md`. `klausur` mit einer Übungsart und `kurz` mit `gemischt` gehen nicht: sag das und frag, was er will.

**Stufe:** Nennt der Nutzer eine, geht sie vor: Die Aufgaben müssen sie wirklich verlangen. Lassen Thema oder Material sie nicht zu, sag das und frage, was er stattdessen will. Ohne Angabe richten sich die Stufen nach Material, Lernziel und Themenfokus (`themenfokus.md`).

**PDF:** Jetzt, vor dem Schreiben, nach `pdf-export.md`, „Abfrage“, klären.

## Schritt 2 — Typ und Stufe je Aufgabe

Bestimme für jede (Teil-)Aufgabe den **Typ** nach `aufgabentypen.md` (Antwortform; das Verb bestimmt die Unterform, 1a bis 5c, darunter 3a bis 3g) und die **Stufe** nach `niveau-kriterien.md`. Modultypen aus `CLAUDE.md` werden nicht verwendet. Variiert wird nach `variation.md`.

## Schritt 3 — Aufgaben erzeugen

Zu jeder ausgewählten Aufgabe eine strukturell gleiche, inhaltlich neue; ohne Material typische Prüfungsaufgaben zum Thema.

- Methodik, Struktur und Schwierigkeit bleiben am Original, außer eine Übungsart weicht ausdrücklich ab. Nie dieselbe Instanz.
- Der Themenfokus steuert die Variation; die Vorlage bleibt wichtiger, wenn beides kollidiert.
- **Wissensarchiv:** Im Modulordner darfst du es intern nutzen (Kompetenz `wissensrecherche`) als fachliche Grundlage für Aufgaben und Lösungen, für sinnvolle Variation, Transfer und, bei dokumentierten Schwierigkeiten, passende Situationen, Gegenbeispiele und Abgrenzungen. Das Wissensarchiv bestimmt nicht, welches Material gewählt wird: Niveau, Umfang, Aufbau und Prüfungslogik setzen vorhandene Blätter, Klausuren, Testate und Tests; Auftrag, Lernziel, Log und Lücken bestimmen den Übungsbedarf. Einen weiteren Stoffumfang oder **modulübergreifende** Aufgaben nur auf ausdrücklichen Wunsch (Notation und Aufgabentyp nach dem Modul). Verrate im Blatt weder frühere Fehler noch das gesuchte Verfahren.
- Rechen-, Verfahrens- und Code-Aufgaben (Typ 1 und 5) prüfst du nach `loesungsqualitaet.md`, Abschnitt 5, **bevor** sie ins Blatt kommen.
- Wahr/Falsch mit gezielten Distraktoren (`variation.md`, Typ 2).
- Diagramme als notationstreue HTML/SVG-Dateien: in der Lösung, wo `aufgabentypen.md` eines verlangt, in der Aufgabe, wo `variation.md` eines verlangt. Jedes nach „Sichtprüfung“ in `diagramm-artifacts.md` rendern, ansehen, korrigieren.
- Jede Aufgabenstellung ist eindeutig (`anforderungen.md`, Abschnitt 1), jede Lösung erfüllt den gemeinsamen Lösungsstandard.

**Vor der Ablage** zwei Durchgänge: die Lösungen nach `loesungsqualitaet.md`, Abschnitt 6, und das Blatt als Ganzes nach `anforderungen.md`, Abschnitte 2 und 3. Korrigieren, bevor du ablegst.

### Angaben je Aufgabe in der Lösungsdatei

Unter jeder `Typ:`-Zeile stehen `Niveau:`, `Kompetenz:` und `Vorlage:`, jede Zeile als eigener Absatz:

```markdown
Typ: 1a Rechnen

Niveau: Anwenden

Kompetenz: Quotientenkriterium

Vorlage: Altklausur 2024, A3, variiert (andere Reihe)
```

- **Kompetenz** nach `lernlogs.md`, „Kompetenz benennen“. Im Modulordner vorher `lernlog.py kompetenzen`; einen passenden Namen **exakt** übernehmen, einen neuen mit ` (neu)` kennzeichnen, passt keiner `–`. Außerhalb ohne Kennzeichnung.
- **Vorlage** nennt die Quelle der Aufgabe (Uni-Übungsblatt, Altklausur, Testat, Thema ohne Vorlage) und, wie sie von der Vorlage abweicht (gleich, variiert, schwerer, leichter). `/practice` übernimmt das in Gegenstand und Notiz; so bleibt die Schwierigkeit lesbar, ohne eigene Spalte.
- Lassen sich in einer Aufgabe zwei Leistungen **getrennt** beurteilen, stehen zwei Paare aus `Niveau:` und `Kompetenz:` untereinander.
- Bei Wahr/Falsch, Ankreuzen und Zuordnen gilt beides **je Aussage**, etwa als zwei Spalten der Lösungstabelle.
- Auf dem **Blatt** steht davon nichts.

## Schritt 4 — Dateien ablegen

Namen und Ablage nach `03 Studium/RULEBOOK.md` (Abschnitte 2 und 3.2).

**Stamm:** `[KÜRZEL] Übungsblatt [Thema]-[NN]` (kurz und voll gleich), bei der Probeklausur `[KÜRZEL] Probeklausur-[NN]`. `Thema` ist kurz, mit Bindestrichen; gibt es zum Thema schon ein Blatt in `20`, `21` oder `22`, übernimm **exakt** dessen Namen. Bei `gemischt` bildest du `Thema` nach `uebungsarten.md`. `NN` ist die nächste freie zweistellige Nummer über alle drei Ordner. Liste sie mit `ls` auf (macOS speichert Umlaute zerlegt, suche nicht mit ihnen im Suchmuster).

```text
20 KI-Übungsmaterial/
  [Stamm].md
  [Stamm] Aufgabe-[M].html          # falls die Aufgabenstellung ein Diagramm braucht
21 KI-Übungsmaterial Lösungen/
  [Stamm] Lösung.md
  [Stamm] Aufgabe-[M] Lösung.html
```

Fehlt `20` oder `21`, sag, dass das Modul noch nicht auf die Standardstruktur synchronisiert ist, und biete an, die Ordner anzulegen (erst nach Ja) oder `/init-modul` auszuführen. Neue Blätter landen nie in `22`; dorthin verschiebt nur `/practice`.

**Außerhalb eines Modulordners:** Stamm ohne Kürzel. Blatt, Lösung `[Stamm] Lösung.md` und Diagramme liegen nebeneinander im genannten Ordner, sonst im Arbeitsverzeichnis; keine Ordner `20` bis `22` anlegen.

Das Blatt enthält keine Lösungen. Die Lösungsdatei hat dieselbe Nummerierung und folgt `loesungsaufbau.md`, mit den Zeilen aus „Angaben je Aufgabe“.

## Schritt 5 — PDF (nur wenn gewählt)

Nach `pdf-export.md`, „Erzeugung“; die `.md` wird nicht verändert. Jeder Aufruf einzeln, genau in dieser Form:

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/md2pdf.py" "[Datei].md"
```

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/pruefen.py" "[Datei].pdf" --bogen "[Scratchpad]/bogen.png"
```

## Ausgabe im Chat

- Das Blatt vollständig, ohne Lösungen.
- Die Pfade der Dateien und ein fertiger Prompt für die nächste Sitzung (Codeblock ohne Sprachangabe, dazu der Ordner, in dem sie startet). Er beginnt mit `/practice [genauer Pfad des Blatts]`.
- Ist das Blatt aus einer Schwierigkeit entstanden, nennt der Prompt dazu **nur die Verweise** (Aufgabe oder Methode mit Datum) und bittet: die Notiz dazu über `lernlog.py zeilen` lesen, beim Begleiten und Bewerten darauf achten, vor meinem Versuch nichts daraus nennen und danach sagen, ob die Schwierigkeit wieder aufgetreten ist. Kein Thema, keine Kompetenz, keine Stufe, nichts aus den Aufgaben und keine Wörter zur Moduswahl. Bei einem gemischten Blatt und einer Probeklausur nennt er keine Verweise.
- Außer den Verweisen im Prompt **keine** Stufen, Kompetenzen, Fokus-Stellen oder Ergebnisse aus dem Log. Was du weggelassen hast, darfst du mit Grund nennen, ohne ein Verfahren zu verraten; bei „noch nichts erarbeitet“ mit `/encode`. Bei einem gemischten Blatt sagst du nie, welche Verfahren darin vorkommen; bei fremden Lösungen nie, ob oder wie viele fehlerfrei sind.
- Gegebenenfalls der Rat aus „Von heute“.
- Keine Standortbestimmung.
