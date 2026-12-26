---
name: loesung
description: Erstellt zu vorhandenen Aufgaben (Uni-Blatt, Altklausur, einzelne Aufgabe) eine vollständige Musterlösung als Datei neben der Quelle; mit „verdeckt“ wird sie nur abgelegt, etwa vor /practice. Erfindet keine Aufgaben.
argument-hint: "[Dateipfad oder Upload] [optional: Aufgabe N | ganzes Blatt] [optional: verdeckt]"
disable-model-invocation: true
allowed-tools: Read, Write, Edit, Bash(ls *), Bash(pdftotext -layout *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/md2pdf.py" *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/pruefen.py" *)
---

# Skill: loesung

Erzeugt zu vorhandenem Aufgabenmaterial eine vollständige Musterlösung mit Ansatz, begründeten Schritten und Stolperfallen. Du löst **genau die vorgelegte** Aufgabe; neue Aufgaben erzeugt `generating-practice-sheets`.

Eingabe: `$ARGUMENTS` oder die Nachricht davor.

**Verdeckt:** Steht `verdeckt` im Aufruf oder sagt der Nutzer, dass er das Blatt erst selbst bearbeiten will (typisch vor `/practice`), erzeugst und speicherst du die Lösung vollständig, zeigst aber im Chat **nichts** von ihrem Inhalt.

## Grenzen

- Die Aufgabe kommt immer von außen; du erfindest keine.
- Jede angefragte Teilaufgabe wird beantwortet, keine Behauptung ohne Herleitung.
- Die Quelle wird nie verschoben, befüllt oder überschrieben.
- Kein Tutoring, keine Gegenfragen, keine Bewertung von Antworten (`/practice`).
- **Kein Schreiben ins Lern-Log** und in `MEMORY.md`, kein Notion.
- Die Lösung bekommt `Typ:`-Zeilen, aber **keine** Zeilen `Niveau:`, `Kompetenz:` oder `Vorlage:`.

## Dateien

Die gemeinsamen Referenzen liegen in `${CLAUDE_SKILL_DIR}/../../references/lernsystem/`, die eigenen in `${CLAUDE_SKILL_DIR}/references/`.

| Wann lesen | Datei |
|---|---|
| in Schritt 4 | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/aufgabentypen.md` |
| vor der ersten Lösung | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/loesungsqualitaet.md`, `${CLAUDE_SKILL_DIR}/../../references/lernsystem/loesungsaufbau.md`, `${CLAUDE_SKILL_DIR}/references/fremde-aufgaben.md` |
| vor dem ersten Diagramm | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/diagramm-artifacts.md` |
| vor dem Schreiben | `${CLAUDE_SKILL_DIR}/references/formatierung.md` |
| nur, wenn ein PDF verlangt ist | `${CLAUDE_SKILL_DIR}/references/pdf-export.md` und `${CLAUDE_SKILL_DIR}/../../references/lernsystem/pdf-layout.md` |

`lernlog.py` meint immer genau diesen Aufruf, als einzelner Befehl:

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" <Befehl>
```

## Schritt 1 — Quelle bestimmen

Mögliche Quellen: Upload (PDF, Bild, Text), Dateipfad im Modul (typisch `03 Übung`, `04 Klausur`, `20 KI-Übungsmaterial`) oder ein erzeugtes Blatt. Fehlt sie:

> „Ich brauche die Aufgabenstellung. Lade sie hoch oder nenne mir den Pfad zur Datei.“

Enthält eine Datei mehrere Aufgaben und ist der Umfang nicht genannt, frage, ob das ganze Blatt oder nur bestimmte Aufgaben gelöst werden sollen.

Lies die Quelle **vollständig**, auch die Hinweisseiten am Anfang: Dort stehen oft bindende Vorgaben (Hilfsmittel, Darstellungsform, Rundung).

## Schritt 2 — Offizielle Musterlösung suchen

Liste den Ordner der Quelle mit `ls` auf und suche nach einer Datei zur Quelle mit Lösungsmarker (Lösung, Beispiellösung, Musterlösung, solution). **Nie mit Umlauten im Suchmuster suchen:** macOS speichert sie zerlegt, eine vorhandene Datei bliebe unsichtbar.

Gibt es eine, lies sie. Wie du mit ihr umgehst (maßgeblich für Konventionen, aber geprüft), steht in `fremde-aufgaben.md`, Abschnitt 2. Sonst leitest du alles selbst her.

## Schritt 3 — Modul und Lern-Log

Nur wenn die `CLAUDE.md` im Arbeitsverzeichnis `## Modul-Info` hat; sonst überspringen, ohne nachzufragen. Entnimm `Kürzel` und `Modulname`. Befolge `## Modulspezifische Verhaltensregeln`, sofern dort mehr als der Platzhalter steht. `## Notationskonventionen` liest du vollständig; sie haben Vorrang vor allem anderen (`loesungsqualitaet.md`, Abschnitt 4).

Hol bei Bedarf den Stand mit `lernlog.py zeilen --kompetenz "[Kompetenz]"` (Namen: `lernlog.py kompetenzen`). War der letzte Versuch zu einer Kompetenz der Aufgabe nicht richtig, steht **der letzte Fehler dazu** (Fehlerart und Notiz der jüngsten Zeile) als erster Punkt in den Stolperfallen dieser Aufgabe, als sachlicher Hinweis ohne Datum oder Wertung. Sonst ändert der Stand nichts an der Lösung. Im Chat erscheint nichts davon.

## Schritt 4 — Aufgabentyp

Bestimme je (Teil-)Aufgabe den Typ nach `aufgabentypen.md` (Antwortform; das Verb bestimmt die Unterform, 1a bis 5c, darunter 3a bis 3g). Er bestimmt, was die Lösung liefern muss, auch ob ein Diagramm Pflicht ist, und steht als Zeile `Typ:` bei jeder Teilaufgabe (Format: `loesungsaufbau.md`).

## Schritt 5 — Lösen

Die Lösung ist eine vollständige, in jedem Schritt begründete Erklärung, die auch jemand nachvollzieht, der den Weg nicht kennt: erst der Ansatz, dann nummerierte Schritte mit Was, Warum und Ergebnis.

- **Textaufgaben und Modelle:** Geh den Aufgabentext **Satz für Satz** durch und ordne jedem Satz sein Lösungselement zu, bevor du das Gesamtbild baust. Ein Satz ohne Entsprechung ist ein Warnsignal; ist er wirklich irrelevant, halte kurz fest, warum. Jedes Strukturmerkmal eines Modells (Kardinalität, Multiplizität, Bedingung) belegst du einzeln aus dem Text.
- **Verifikation** nach `loesungsqualitaet.md`, Abschnitt 5; sie bleibt intern.
- **Annahmen statt Rückfragen:** Bei mehrdeutiger oder fehlerhafter Angabe die naheliegendste Lesart wählen, vollständig lösen und die Annahme kennzeichnen (`fremde-aufgaben.md`, Abschnitt 1).
- **Widerspruch zur offiziellen Lösung:** erst die eigene Herleitung neu prüfen, dann nach `fremde-aufgaben.md`, Abschnitt 2.

## Schritt 6 — Diagramme (nur bei grafischer Lösung)

Gilt für 4a, 4d, 4c mit grafischem Ziel und 1b mit grafischer Antwort; 4b und 4c mit Tabellen- oder Schemaziel brauchen keines. Je Aufgabe eine eigenständige HTML-Datei mit SVG, `[Name der Quelle] Aufgabe-[N] Lösung.html`; mehrere Teilmodelle dürfen mit eigenen Überschriften darin stehen. **Pflicht:** nach „Sichtprüfung“ in `diagramm-artifacts.md` rendern, ansehen und korrigieren, bis es sauber ist. Text allein genügt nicht.

## Schritt 7 — Ablage

Namen und Ablage nach `03 Studium/RULEBOOK.md` (Abschnitt 3.3). **Die Lösung liegt als Datei im Ordner der Quelle.**

- **Name:** Name der Quelle ohne Endung plus ` Lösung.md`, etwa `ISG Übung-05 Übungsblatt Lösung.md`; Diagramme wie in Schritt 6 daneben.
- **Quelle ist ein KI-Übungsblatt** (in `20 KI-Übungsmaterial`): Die Lösung gehört mit dem Stamm des Blatts in `21 KI-Übungsmaterial Lösungen`.
- **Quelle nur als Upload:** Name nach `KÜRZEL Typ-Nr Thema Lösung.md` aus dem Inhalt; im Zweifel fragen, ob die Datei nach `03 Übung` oder `04 Klausur` gehört, und im Kopf vermerken, dass die Quelle ein Upload war. Außerhalb eines Modulordners ohne Kürzel ins Arbeitsverzeichnis oder in den genannten Ordner.
- Existiert die Datei schon, überschreib nichts, sondern melde den Konflikt. Prüfe das durch Auflisten mit `ls`.
- Andere Dateien derselben Übung bleiben unberührt.

## Schritt 8 — PDF (nur auf Wunsch)

Frag nicht danach; Standard ist Markdown. Verlangt der Nutzer ein PDF, folge `pdf-export.md`. Jeder Aufruf einzeln, genau in dieser Form:

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/md2pdf.py" "[Datei].md"
```

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/pdf/pruefen.py" "[Datei].pdf" --bogen "[Scratchpad]/bogen.png"
```

## Schritt 9 — Selbstprüfung

Geh vor der Ausgabe `loesungsqualitaet.md`, Abschnitt 6, durch. Zusätzlich: Sind alle Annahmen gekennzeichnet, und ist eine Abweichung von der offiziellen Lösung begründet? Korrigiere, bevor du ausgibst.

## Ausgabe im Chat

**Verdeckt:** nur die Pfade und gegebenenfalls „Die Lösung enthält Annahmen zu Aufgabe [N]“ ohne Inhalt. Keine Ergebnisse, Kernentscheidungen oder Stolperfallen. Danach: „Starte jetzt `/practice [Pfad des Blatts]`.“

**Offen** (ohne `verdeckt`):
- Die Pfade der Dateien.
- Die zwei bis vier Stellen, an denen die Aufgabe tatsächlich hängt; die Datei nicht in den Chat spiegeln.
- Annahmen, Mehrdeutigkeiten und begründete Abweichungen von einer offiziellen Lösung.
- Immer der Satz: „Übst du dieses Blatt später, sag dazu, dass du die Lösung gesehen hast.“
- Am Ende: „Sag Bescheid, wenn du das zusätzlich als PDF willst.“
