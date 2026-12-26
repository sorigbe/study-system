# Sync-Modus — bestehende Modulordner nachziehen

Gilt, wenn `/init-modul` in einem Ordner läuft, der **bereits initialisiert** ist. Ziel: Änderungen an den Vorlagen in bestehende Module bringen, **ohne** eigene Inhalte zu zerstören.

Gegenstück zur Neuanlage: dort wird geschrieben, hier wird abgeglichen.

---

## Grundregel

> **Was der Nutzer angefasst hat, wird nie überschrieben. Was nachweislich unverändert aus einer alten Vorlage stammt, wird gehoben. Was fehlt, wird ergänzt.**

„Nachweislich unverändert" heißt: **byte-exakter** Vergleich gegen eine archivierte Vorlagenversion in `references/versionen/`, nach Normalisierung der Platzhalter (siehe unten). Im Zweifel gilt ein Abschnitt als geändert — die Regel ist bewusst konservativ.

---

## Modulbeschreibung übernehmen

Vor dem Abschnittsvergleich prüfen, auch beim Einzel-Sync. Bei alten Modulen zuerst `CLAUDE.md` und eine vorhandene `MODUL.md` im Sicherungsordner gemäß Schritt 8 sichern. Bei fehlgeschlagener Sicherung dieses Modul überspringen.

- Übertrage `## Modulaufbau`, `## Leistungen und Prüfung` und `## Modulablauf` samt allen Unterabschnitten aus `CLAUDE.md` vollständig nach `MODUL.md`. Übernimm den Titel aus der Modulvorlage mit dem vorhandenen Modulnamen. Ergänze nur fehlende Abschnitte aus der Vorlage.
- Bestehende Zielabschnitte bewahren. Bei abweichenden Doppelungen oder unklarer Zuordnung beide Dateien unverändert lassen und Konflikt melden. Entferne übertragene Abschnitte aus der Quelldatei erst nach erneutem Lesen und zeichengetreuem Vergleich. Das ist die einzige Ausnahme vom Entfernungsschutz für Eigeninhalt.
- Ohne Altabschnitte und ohne `MODUL.md` die Modulvorlage mit Modulnamen anlegen. Bei bereits getrennten Dateien keine erneute Übernahme. Befüllte Tabellen und Wochenpläne erhalten.
- Vergleiche jede Datei nur mit ihren eigenen Versionen. Beim Kopf vor dem ersten `## ` gelten dieselben Schutzregeln. Normalisierte Angaben beim Schreiben wieder einsetzen.

## Ablauf pro Datei

### 1. Abschnitte zerlegen

Die vorhandene Datei und die aktuelle Vorlage jeweils an `## `-Überschriften in Abschnitte zerlegen. Verglichen und ergänzt wird **abschnittsweise**, nie als ganze Datei.

### 2. Platzhalter normalisieren

Vor jedem Vergleich in **beiden** Texten neutralisieren, sonst zählt jeder Modulname als Änderung:

- `Kürzel: …` → `Kürzel: [X]`
- `Modulname: …` → `Modulname: [X]`
- `Notion-Course-URL: …` → `Notion-Course-URL: [X]`
- H1-Zeile `# <Modulname> — …` → `# [X] — …`

Führende/abschließende Leerzeilen abschneiden. Sonst nichts verändern — kein Trimmen einzelner Zeilen, keine Whitespace-Toleranz innerhalb des Textes.

### 3. Je Abschnitt entscheiden

| Fall | Bedingung | Aktion |
|---|---|---|
| **FEHLT** | Abschnitt existiert in der aktuellen Vorlage, aber nicht in der Datei | einfügen, an der Position, die er in der Vorlage hat (relativ zu den Abschnitten, die es schon gibt) |
| **UNVERÄNDERT** | Abschnittstext ist byte-identisch zu **irgendeiner** archivierten Version in `references/versionen/` | auf den Text der aktuellen Vorlage heben |
| **AKTUELL** | Abschnittstext ist bereits byte-identisch zur aktuellen Vorlage | nichts tun |
| **GEÄNDERT** | Abschnittstext passt zu keiner archivierten Version und nicht zur aktuellen | **unberührt lassen** und im Bericht melden |
| **VERALTET** | Abschnitt existiert in der Datei, steht in der aktuellen Vorlage nicht mehr, ist aber byte-identisch zu einer archivierten Version | **entfernen** und im Bericht melden (`-`): es ist nur überholter Vorlagentext, kein Eigeninhalt |
| **ZUSÄTZLICH** | Abschnitt existiert in der Datei, aber in keiner Vorlage und in keiner archivierten Version | **unberührt lassen**, nie entfernen — das ist bewusst ergänzter Eigeninhalt |

**Wichtig zum Fall UNVERÄNDERT:** Verglichen wird gegen *alle* archivierten Versionen, nicht nur die direkt vorhergehende. Ein Modul, das mehrere Vorlagengenerationen übersprungen hat, wird dadurch trotzdem korrekt erkannt.

### 4. Teil-Inhalte innerhalb eines Abschnitts

Enthält ein vorhandener Abschnitt sowohl Vorlagentext als auch Eigeninhalt (typisch: `## Notationskonventionen` mit Standard-Einleitung **plus** eigenen `### ERM`-Regeln), wird **nur die Einleitung** verglichen und ggf. gehoben. Alles ab der ersten `###`-Unterüberschrift bleibt unangetastet.

**Einleitung sauber abgrenzen** — beim Zerlegen zuerst entfernen, sonst schlägt der Vergleich fälschlich fehl:

- einen abschließenden `---`-Trenner am Ende des Abschnitts (er gehört zur Dateistruktur, nicht zum Abschnittstext),
- Platzhalterzeilen in Kursiv (`_Noch keine …_`) — sie werden ersetzt, sobald der Nutzer echten Inhalt einträgt, und sind kein Beleg für eine Änderung. Gemeint sind nur Zeilen, die so auch in der Vorlage oder einer archivierten Version stehen. **Jede andere kursive Zeile ist Eigeninhalt** (etwa eine Quellenangabe): Sie bleibt beim Heben zeichengleich an ihrer Stelle.
- alles zwischen `<!-- ausfuellhinweis -->` und `<!-- /ausfuellhinweis -->` — das ist Anleitung für noch leere Module, kein zu synchronisierender Vorlagentext. In einem gefüllten Modul fehlt dieser Block regulär und darf **nicht** wieder eingefügt werden.

Danach vergleichen. Stimmt die so bereinigte Einleitung mit der aktuellen Vorlage überein, gilt der Abschnitt als **AKTUELL (+ Eigeninhalt)** — nicht als GEÄNDERT. Im Bericht als `=` mit dem Zusatz „eigener Inhalt vorhanden" ausweisen, damit erkennbar bleibt, dass dort mehr steht als die Vorlage.

Lässt sich Vorlagen- und Eigenanteil auch danach nicht sauber trennen: Abschnitt als GEÄNDERT behandeln, also unberührt lassen und melden.

---

## Was der Sync-Modus nie tut

- Eine Datei komplett überschreiben.
- Einen Abschnitt entfernen, der Eigeninhalt enthält. Entfernt wird nur ein Abschnitt im Zustand VERALTET (unveränderter, überholter Vorlagentext); ZUSÄTZLICH und GEÄNDERT bleiben immer.
- Einträge in `MEMORY.md` löschen oder ändern, Zeilen im `LERN-LOG.md` oder in den früheren Logs anfassen oder Zeilen aus diesen Logs oder einer alten `FEHLER.md` übertragen. Alte Formate werden nur gemeldet (Abschnitt „Lern-Log und `MEMORY.md`“).
- Platzhalterwerte (Kürzel, Modulname, URL) verändern.

- Dateien oder Ordner löschen, verschieben oder migrieren. Sync legt nur fehlende Pflichtordner der Standardstruktur an (`SKILL.md` Schritt 6b) und meldet einen vorhandenen alten `Aufgaben/`-Ordner.

---

## Lern-Log und `MEMORY.md`

Ein Modul hat **ein** Lern-Log, `LERN-LOG.md` (`03 Studium/LERNSYSTEM.md`). Ältere Module haben noch `LOG.md`, `RETRIEVE-LOG.md`, `PRACTICE-LOG.md`, `FEHLER.md` oder ältere Abschnitte in `MEMORY.md`.

**Reihenfolge beim Lern-Log:** Liegt eine der drei Dateien `LOG.md`, `RETRIEVE-LOG.md` oder `PRACTICE-LOG.md` im Modulordner, legt der Sync **kein** `LERN-LOG.md` an: Die Übernahme muss zuerst laufen, und sie lehnt ein `LERN-LOG.md` mit Einträgen ab. Die früheren Logs legt der Sync nie an.

| Befund | Aktion | Bericht |
|---|---|---|
| eines der drei früheren Logs liegt im Modulordner | nichts am Log tun, auch kein `LERN-LOG.md` anlegen | `! Übernahme nötig: [Dateien]` |
| kein früheres Log, `LERN-LOG.md` fehlt | aus `lern-log-template.md` anlegen | `+` |
| `FEHLER.md` im Modulordner | unberührt lassen | `! altes Format: FEHLER.md` |
| `MEMORY.md`: ein anderes älteres Format (`### Stoffstand`, `### Offene Lücken`, `### Offene Fragen`, Spalte `Vorlesung`, Spalte `Erkenntnis` in `### Offene Blätter`, `## Study`, `## Learning`), auch mit leerem Inhalt | unberührt lassen | `! altes Format: [was]` |
| `MEMORY.md`: `### Kursstand`, `### Klausurhinweise`, `### Tipps und Quellen`, `### Erkenntnisse` oder `### Offene Blätter` fehlt | mit dem Platzhalter der Vorlage an der Stelle ergänzen, die er in der Vorlage hat. `### Erkenntnisse` nicht, wenn eine Spalte `Erkenntnis` Inhalt hat | `+` |
| `MEMORY.md` oder `LERN-LOG.md`: der Zweck-Block (Zeile nach der H1) stimmt byte-genau mit einer archivierten Vorlagenversion überein | nur diese Zeile auf den Text der aktuellen Vorlage heben; ist sie aktuell, nichts tun; sonst unberührt lassen | `~` / `=` / `!` |

Eine vorhandene `LERNLÜCKEN.md` gehört zum abgeschafften System: Der Sync legt sie nie an, lässt eine vorhandene unberührt und meldet sie als `! altes Format: LERNLÜCKEN.md`. Ehemalige Abschnitte für offene Punkte fügt er nicht hinzu und meldet etwaige Altbestände.

Beim `LERN-LOG.md` ist der Zweck-Block die einzige Zeile, die der Sync je ändert. Liegt noch ein früheres Log im Modulordner, bleibt auch ein vorhandenes `LERN-LOG.md` unberührt.

---

## Bericht

Nach dem Lauf im Chat ausgeben, pro Datei:

```text
CLAUDE.md
  + ergänzt:     ## Notationskonventionen
  ~ aktualisiert: ## Lernen in diesem Modulordner (war Vorlage v1)
  ! unberührt:    ## Modulspezifische Verhaltensregeln (eigener Inhalt)
  = aktuell:      ## Modul-Info
```

Wurde nichts geändert: `Bereits auf aktuellem Stand — keine Änderungen nötig.`

Für `MODUL.md` zusätzlich unter **Offen** aufführen, welche Angaben in den Abschnitten `## Modulaufbau`, `## Leistungen und Prüfung` und `## Modulablauf` noch den Platzhalter `muss nachgetragen werden` tragen (zum Beispiel `Bestehen und Note`). Auch das gilt, wenn sonst nichts geändert wurde: nur so sieht der Nutzer, welche Module noch ausgefüllt werden müssen. Dasselbe gilt für einen Modulablauf mit „Wochenplan wird nachgeliefert“ oder ohne `### Wochenplan`: Den Plan erstellt der Studienbegleiter in `03 Studium/`, nie der Sync.

`! Übernahme nötig` und `! altes Format` führst du immer auf.

Abschnitte im Zustand GEÄNDERT werden immer aufgeführt, auch wenn sonst nichts passiert ist — nur so ist erkennbar, wo ein Modul bewusst vom Standard abweicht und beim nächsten Vorlagen-Update ggf. manuell nachzuziehen ist.

---

## Vorlagenversionen pflegen

`references/versionen/` enthält die historischen Vorlagentexte, gegen die verglichen wird — Namensschema `<datei>-v<N>.md`, aufsteigend.

**Pflicht bei jeder Vorlagenänderung:** Bevor eine Datei in `references/` geändert wird, den **bisherigen** Stand als neue `-vN`-Datei in `versionen/` ablegen. Ohne diesen Schritt kann der Sync-Modus den alten Text später nicht mehr als „unverändert" erkennen und behandelt ihn als Eigeninhalt — die Änderung käme in bestehenden Modulen nie an.
**Absicherung:** Wird das vergessen, fängt es `SKILL.md` Schritt 0 ab ("Vorab: Versionsarchiv selbst prüfen"). Der Skill vergleicht bei **jedem** Lauf das aktuelle Template gegen die höchste archivierte Version und meldet bzw. korrigiert eine Abweichung, bevor gesynct wird. Das manuelle Archivieren bleibt trotzdem der saubere Weg — die Selbstprüfung kann den *vorherigen* Text nur retten, wenn er sich noch aus einem Modulordner rekonstruieren lässt.
**Vorbeugung per Hook (der eigentliche Schutz):** Ein `PreToolUse`-Hook (`~/.claude/hooks/archiviere-template-version.sh`, registriert in `~/.claude/settings.json` für `Write|Edit`) feuert, **bevor** eine Datei `*-template.md`/`*-template.tex` in diesem `references/`-Ordner überschrieben wird — also solange der bisherige Text noch auf Platte liegt. Weicht er von der höchsten archivierten Version ab, wird er automatisch als neue `-vN`-Datei in `versionen/` abgelegt und im Transcript gemeldet. Der Hook blockiert nie, verändert die Vorlage nicht und archiviert nicht doppelt (ist der Stand bereits gesichert, tut er nichts).

Damit ist das manuelle Archivieren nur noch der dokumentierte Idealweg, kein Single Point of Failure mehr. Die Selbstprüfung in Schritt 0 bleibt als zweite Verteidigungslinie für den Fall, dass eine Vorlage außerhalb von Claude Code geändert wurde (Editor, Finder, git) — dort greift kein Hook.



Die höchste Version jeder Vorlage entspricht dem aktuellen Stand; welche das ist, zeigt `ls references/versionen/`. Doppelte Stände (vom Hook und von Hand archiviert) sind harmlos. Größere Einschnitte:

| Vorlage | ab Version | Änderung |
|---|---|---|
| `claude-md` | v48 | Fachfragen: Kompetenz `wissensrecherche` und Regel `quellen.md` statt `archiv-lesen.md` |
| `claude-md` | v47 | Ein Log statt Log und Lernlücken: keine Lernlücken, keine Fortsetzung; `LERN-LOG.md` mit 12 Spalten (`lern-log` v2) |
| `claude-md` | v46 | Gemeinsame Tutorhaltung, Anliegen und bedarfsgerechte Verweise |
| `modul-md` | v1 | Aufbau, Leistungen und Ablauf als eigene Modulbeschreibung |
| `claude-md` | v45 | Wissensarchiv ist fachliche Hauptgrundlage (Rangfolge, Quellen bei Anlass); Fortsetzung über `lernlog.py fortsetzung` für alle drei Lern-Skills |
| `claude-md` | v44 | `/encode` ersetzt `/nacharbeiten` und die Einzel-Verstehensskills; kein Rückstand, Fortsetzung über `encode-stand` |
| `claude-md` | v43 | `/nacharbeiten` mit Übergabe und getrennten Zuständen (Bearbeitung, Bereitschaft, Leistung) |
| `claude-md` | v42 | Lernziele über den Skill `/lernziele`; Klausurhinweise sind kein Beleg allein |
| `claude-md` | v41 | Verweis auf `skill-auswahl.md` (ersetzt `methodenliste.md`) |
| `claude-md` | v40 | Nächster Schritt: ein bis drei Richtungen zur Wahl statt genau eines Vorschlags |
| `claude-md` | v39 | Lange Regeln und Notationen können in `.claude/references/` (bei Bedarf gelesen) oder `.claude/rules/` (jede Sitzung geladen) ausgelagert werden |
| `claude-md` | v38 | Tutor liest Lernlücken getrennt von Kursstand und Lernergebnissen |
| `claude-md` | v37 | Lernziele: nur Belegtes, Anlass ist Übungsmaterial oder Klausurhinweis; Zuordnen über Thema, Kompetenzen, Voraussetzungen |
| `claude-md` | v36 | Rolle und Notationskonventionen zählen die Lern-Skills nicht mehr einzeln auf (welche es gibt, steht in `methodenliste.md`) |
| `claude-md` | v35 | Lernziele in der Rolle: Verweis auf `lernziele.md`, Schreiben nur nach Ja, Vorschlag aus dem Abstand zwischen Lernziel und Lernstand, Zuordnen von Themen |
| `claude-md` | v33 | Notationskonventionen gelten für alle Lern-Skills, den Generator und `/loesung` |
| `claude-md` | v32 | Rolle auf das eine Lern-Log, Korrekturen nur nach Ja und die gemeinsamen Referenzen umgestellt |
| `claude-md` | v30 | im `## Modulablauf` entfällt der Punkt `Zuordnung`: Sie ergibt sich aus dem Wochenplan |
| `claude-md` | v29 | `## Modulablauf` ist der feste Wochenplan (Tage als Spalten, Wochen als Zeilen) mit Erklärung der Blöcke; geplant vom Studienbegleiter, beim Anlegen „wird nachgeliefert“ |
| `claude-md` | v28 | Stichpunkt „Wissensarchiv“ in der Rolle: bei Fachfragen aktiv nachschlagen, fehlende Notiz benennen, „Schreibe nie ins Wissensarchiv“ |
| `claude-md` | v27 | Stichpunkt „Sprechstunde“ in der Rolle auf Anweisung und Verweis gekürzt (die Regeln stehen in `modulmemory.md`) |
| `claude-md` | v26 | neuer Abschnitt `## Leistungen und Prüfung` (Prüfungsleistung, Studienleistung, weitere Abgaben aus dem Modulaufbau dorthin); Verweise auf `STUDY-SYSTEM.md` und die Skill-Aufzählung in der Rolle entfernt |
| `claude-md` | v20 | Rolle auf Lern-Logs und `LERNSYSTEM.md` umgestellt, Lernphasen im Modulablauf mit Namen (Input, Verstehen, Abrufen, Anwenden), Zeile „Wiederholen“ statt „Vertiefen“ und „Stand einschätzen“ |
| `memory-md` | v10 | Eigenständige Lernlückendatei, bisheriger Abschnitt entfällt |
| `memory-md` | v9 | „Probleme und Schwierigkeiten“ heißt „Noch offen“, Zweck-Block nennt das Lern-Log |
| `memory-md` | v6 | zusätzlich Kursstand, Klausurhinweise, Tipps und Quellen; „Offene Fragen“ heißt „Probleme und Schwierigkeiten“ |
| `memory-md` | v5 | Erkenntnisse, offene Fragen, offene Blätter; ohne Stoffstand und Lücken |
| `lern-log` | v2 | 12 Spalten mit `Kompetenz`; ohne `Durchlauf`, `Stoff`, Abschlusszeilen; Methoden nur `encode`, `retrieve`, `practice` |
| `lern-log` | v1 | neu: ein Log je Modul |
| `log-md`, `retrieve-log`, `practice-log`, `fehler-md` | – | nur noch Archiv, diese Dateien werden nicht mehr angelegt |