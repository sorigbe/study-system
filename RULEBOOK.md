# Rulebook — Studium

> **Zweck dieser Datei:** Ordnerstruktur, Standardstruktur im Modul und Dateinamen für alles unter `03 Studium/`. Sie konkretisiert ein übergeordnetes File-Management-Rulebook (nicht enthalten) und wird von der `CLAUDE.md` in `03 Studium/` referenziert. Gelesen wird sie vor jedem Anlegen, Umbenennen oder Verschieben von Dateien und Ordnern in diesem Bereich sowie von `/init-modul` und `/rulebook-check`. Was sich am Dateisystem ablesen lässt (welche Semester und Module es gibt), steht hier bewusst nicht.

---

## 1 Studium-Ebene

### 1.1 Ordner

| Ordner | Inhalt |
|---|---|
| `01 Organisation` | Bescheinigungen, Ordnungen, Modulhandbücher, Anträge |
| `02 Bachelor` | `NN Semester N` und `99 Archiv`. Ein Semesterordner enthält nur Modulordner und `99 Archiv`; jeder andere Ordner darin ist ein Modul |
| `98 Wissensarchiv` | optionale Wissensbasis, von Skills verwaltet (siehe 4) |
| `99 Archiv` | Abgeschlossenes aus dem Studium |

`03` ist für den Master reserviert und wird erst bei Bedarf angelegt; Semester und Module gelten dort genauso wie unter `02 Bachelor`. Jeder dieser Ordner hat sein eigenes `99 Archiv` (Rulebook 1.4).

### 1.2 Dateien

Neben `CLAUDE.md`, `RULEBOOK.md`, `STUDY-SYSTEM.md` und `LERNSYSTEM.md` liegt hier `WOCHENPLAN.md`: der Wochenplan des laufenden Semesters über alle Module. Er wird nicht umbenannt. Beim Semesterwechsel wandert er nach `99 Archiv`, mit dem Semester im Namen (`WOCHENPLAN 2026-27-WS.md`), und der neue Plan entsteht wieder unter `WOCHENPLAN.md`.

---

## 2 Standardstruktur im Modul

### 2.1 Pflichtordner

Jeder Modulordner hat diese Ordner. Sie sind **Pflicht**, werden von `/init-modul` angelegt und synchron gehalten und sind auch leer erlaubt.

| Ordner | Inhalt |
|---|---|
| `01 Orga` | Modulhandbuch, Organisation, Semesterplan, Hinweise |
| `02 Vorlesung` | Folien, Skripte |
| `03 Übung` | Übungsblätter, Hausaufgaben, Lösungen der Uni |
| `04 Klausur` | Klausuren, Altklausuren, Lösungen, Klausurvorbereitung |
| `20 KI-Übungsmaterial` | Kurzblätter, Übungsblätter und Probeklausuren, die `generating-practice-sheets` erzeugt (offen) |
| `21 KI-Übungsmaterial Lösungen` | Lösungen dazu |
| `22 KI-Übungsmaterial Erledigt` | vollständig bearbeitetes Material samt Lösung (von `/practice` dorthin verschoben) |
| `99 Archiv` | Vorjahresmaterial und Veraltetes |

### 2.2 Pflichtdateien

Im Modulordner: `CLAUDE.md`, `MODUL.md`, `MEMORY.md`, `LERN-LOG.md` und `.claude/settings.local.json`. Auch sie sind Pflicht. Sie werden **nie umbenannt oder verschoben**.

Keine Pflichtdatei (deshalb auch ohne Code-Schreibweise): LERNZIELE.md liegt direkt im Modulordner und entsteht erst mit dem ersten bestätigten Lernziel. /init-modul legt sie nicht an. Auch sie wird nie umbenannt oder verschoben.

Ausnahme für das ältere Format (in diesem Abschnitt bewusst ohne Code-Schreibweise, weil rulebook-check jede so geschriebene Datei hier als Pflicht liest): Eine FEHLER.md aus der Zeit vor den Lern-Logs meldet der Sync von init-modul nur; er verschiebt sie nicht. Außer der folgenden Ausnahme wird keine KI-Datei verschoben.

### 2.3 Zusatzordner und Inhalt der Ordner

- Zusatzordner (z. B. `05 Karteikarten`, `06 Abgaben`, `07 Visualisierungen`, `08 SAP`) legt der Nutzer an oder ein Skill, der sie beschreibt; sonst werden sie vorgeschlagen.
- In den nummerierten Ordnern liegen **nur Dateien**, keine Unterordner. Ausnahme: `99 Archiv` (Rulebook 1.4).
- Literatur und Notizen ohne eigenen Ordner liegen direkt im Modulordner, der Typ steht im Dateinamen.

---

## 3 Dateinamen

### 3.1 Muster im Modul

`KÜRZEL Typ-Nr Thema.ext`. Das Kürzel steht in der `CLAUDE.md` des Moduls (Abschnitt `Modul-Info`); fehlt es, wird es erfragt.

- **Das Thema ist optional.** Es steht nur im Namen, wenn das Dokument inhaltlich ein Thema nennt (z. B. „Linear Regression 1“, „SQL“). Wörter, die nur die Dokumentart wiederholen (Übungsblatt, Aufgaben, Folien, Skript), sind kein Thema und fallen weg: `M3 Übung-05.pdf`, nicht `M3 Übung-05 Übungsblatt.pdf`.

- Typen: `Vorlesung`, `Übung`, `Heimübung`, `Präsenzübung`, `Abgabe`, `Klausur`, `Literatur`, `Praktikum`, `Notiz`, `Visualisierung`.
- **Typ aus dem Dokument:** Die KI liest die Datei und nimmt als Typ die Bezeichnung, die das Dokument für sich selbst benutzt (Titel, Kopfzeile). „Heimübung 4“ wird `Heimübung-04`, „Präsenzübung 4“ wird `Präsenzübung-04`. Kürzel aus dem Originalnamen (`HU`, `PU`, `Blatt03L`) sind kein Typ und stehen nicht im Namen. Gehört der Typ in einen Pflichtordner, entscheidet der Ordner nach 2.1 (Heim- und Präsenzübungen → `03 Übung`). Nennt das Dokument keine Bezeichnung, wird der Typ aus der Liste oben gewählt; ist er dann unklar, wird gefragt.
- Karteikarten (Anki): `KÜRZEL Karteikarten Thema.apkg` im Ordner `05 Karteikarten`.
- Visualisierungen (`/visual-explainer`): `KÜRZEL Visualisierung Thema.ext` (`.html`, `.svg`, `.png`) im Zusatzordner `07 Visualisierungen`, flach. Nur die fertige Datei liegt dort; Tests, Inventar und Entwürfe des Skills nicht.
- Zeitangaben nach Rulebook 2.2 (`2026-SS`, `2025-26-WS`) nur, wo die Zeit das Dokument unterscheidet (Klausurtermine, Archiv). Vorlesung und Übung des laufenden Semesters tragen keine Jahresangabe.

### 3.2 KI-Übungsmaterial (`20`–`22`)

Blatt und Lösung teilen sich denselben Namensstamm.

- Muster: `KÜRZEL Übungsblatt Thema-NN.md` (auch für Kurzblätter); die Lösung hat das Zusatzfeld `Lösung`.
- Probeklausur: `KÜRZEL Probeklausur-NN.md`, ohne Thema; `NN` zählt über alle drei Ordner.
- Diagramme: `… Aufgabe-M.html` (Blatt, in `20`) und `… Aufgabe-M Lösung.html` (Lösung, in `21`); optional PDF mit demselben Stamm.
- Eigene Bearbeitung (handschriftlich, z. B. vom iPad exportiert): `… Bearbeitung.pdf` in `20`, neben dem Blatt. Bei mehreren Bildern `… Bearbeitung-1.png`, `… Bearbeitung-2.png`. Das Blatt selbst bleibt unbeschrieben.
- Das **Thema bleibt stabil**: Gibt es zum Thema schon ein Blatt (in `20`, `21` oder `22`), wird exakt dessen Themenname übernommen. `NN` zählt je Thema weiter, geprüft über alle drei Ordner.

### 3.3 Lösungen zu Uni-Material (`/loesung`)

Die Lösung liegt als Datei im selben Ordner wie die Quelle, die Quelle bleibt unverändert. Name: Name der Quelle ohne Endung plus Zusatzfeld `Lösung`. Diagramme: `… Aufgabe-M Lösung.html`.

### 3.4 Beispiele

#### 3.4.1 Namen und Ort im Modul (zu 3.1)

| Datei | Ordner im Modul |
|---|---|
| `GDBI Vorlesung-04 SQL.pdf` | `02 Vorlesung` |
| `M1 Heimübung-11 Musterlösung.pdf` | `03 Übung` |
| `DSA Präsenzübung-04 2026.pdf` | `03 Übung` |
| `PROG2 Klausur 2026-SS-Ersttermin Aufgaben.md` | `04 Klausur` |
| `GDBI Karteikarten SQL-Grundlagen.apkg` | `05 Karteikarten` (Zusatzordner) |
| `M3 Visualisierung Integrierbarkeit.html` | `07 Visualisierungen` (Zusatzordner) |
| `SE Literatur Software-Engineering Ian-Sommerville.pdf` | Modulordner (ohne eigenen Ordner) |

#### 3.4.2 KI-Übungsblatt (zu 3.2)

Neu erzeugt zum Thema „Binärbaum“, Blatt 2, mit einem Diagramm in Aufgabe 3:

| Datei | Ordner |
|---|---|
| `PROG2 Übungsblatt Binärbaum-02.md` | `20 KI-Übungsmaterial` |
| `PROG2 Übungsblatt Binärbaum-02 Aufgabe-3.html` | `20 KI-Übungsmaterial` |
| `PROG2 Übungsblatt Binärbaum-02 Lösung.md` | `21 KI-Übungsmaterial Lösungen` |
| `PROG2 Übungsblatt Binärbaum-02 Aufgabe-3 Lösung.html` | `21 KI-Übungsmaterial Lösungen` |
| `PROG2 Übungsblatt Binärbaum-02 Bearbeitung.pdf` (eigene Lösung, vom Nutzer abgelegt) | `20 KI-Übungsmaterial` |

Nach vollständiger Bearbeitung liegen alle Dateien mit diesem Stamm in `22 KI-Übungsmaterial Erledigt`. Ein weiteres Blatt zum selben Thema heißt `PROG2 Übungsblatt Binärbaum-03.md` (nicht „Binärbäume-03“ oder „Suchbaum-03“).

#### 3.4.3 Lösung zu Uni-Material (zu 3.3)

| Quelle | Lösung (im selben Ordner) |
|---|---|
| `ISG Übung-05.pdf` in `03 Übung` | `ISG Übung-05 Lösung.md` |
| `ISG Klausur 2025-SS.pdf` in `04 Klausur` | `ISG Klausur 2025-SS Lösung.md`, `ISG Klausur 2025-SS Aufgabe-1 Lösung.html` |

---

## 4 Wissensbasis

`98 Wissensarchiv/` ist die optionale Wissensbasis (eigenes Projekt, nicht enthalten). Die KI benennt, sortiert und verschiebt darin nichts.

**Werkzeugverwaltete Ordner:** `98 Wissensarchiv`

---

## 5 Abweichungen vom Rulebook

| Regel | Lokale Regelung | Grund |
|---|---|---|
| 1.4: neuer Ordner nur ab 10 absehbaren Dateien | Die Standardstruktur (`01`–`04`, `20`–`22`, `99 Archiv`) wird in jedem Modul angelegt, auch leer | Skills und `/init-modul` erwarten diese Ordner |
| 2.2/2.3: Im Modulordner stehen nur Pflichtdateien, nummerierte Ordner und Zusatzordner; in `.claude/` liegt nur `settings.local.json` | Ein Modul darf `.claude/references/` haben, mit Nachschlagedateien (z. B. Notationskonventionen), auf die die Modul-`CLAUDE.md` verweist. Dateinamen dort klein und mit Bindestrichen, ohne Kürzel. Nicht `.claude/rules/` verwenden, das lädt jede Sitzung | Die `CLAUDE.md` bleibt kurz, Referenzen werden nur bei Bedarf gelesen |
