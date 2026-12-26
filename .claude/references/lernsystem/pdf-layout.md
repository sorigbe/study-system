# PDF aus einer Markdown-Datei bauen

Geteilte Referenz von `generating-practice-sheets` und `loesung`. Hier steht, wie aus einem Übungsblatt, einer Probeklausur oder einer Lösung ein druckfertiges PDF wird. Wann gefragt wird, regelt der jeweilige Skill.

## Grundprinzip

- Die `.md` ist die einzige Quelle und wird für das PDF **nie verändert**: keine Marker, keine Arbeitskopie. `/practice` liest sie unverändert weiter.
- Das PDF baut ein Skript aus der `.md`. Alle Layout-Entscheidungen trifft das Skript, nicht du. Deshalb sind Blatt und PDF inhaltlich immer gleich, und ein PDF lässt sich jederzeit neu bauen.
- Satz mit Typst über die Vorlage `pdf/blatt.typ`. Das Design (Kopfzeile, Titel, Hinweiskasten, Aufgabenköpfe, Antwortflächen, Fußzeile „Seite x von y") ist dort festgelegt und orientiert sich an echten Uni-Übungsblättern. Aussehen nur dort ändern.

## Dateien

Alle im Unterordner `pdf/` neben dieser Datei:

| Datei | Zweck |
|---|---|
| `md2pdf.py` | `.md` → PDF. Entscheidet das Layout, bettet Diagramme ein, übersetzt LaTeX-Mathe |
| `blatt.typ` | Typst-Vorlage mit dem Design |
| `pruefen.py` | prüft das PDF und baut einen Kontaktbogen aller Seiten |

Voraussetzung: `pandoc`, `typst`, `rsvg-convert` (librsvg), `pdftoppm` (poppler), Python mit Pillow. Fehlt `typst` oder `pandoc`, bricht `md2pdf.py` mit einer klaren Meldung ab; dann dem Nutzer sagen, was fehlt (`brew install typst`), statt zu improvisieren.

## Ablauf

`<Referenzordner>` ist der Ordner dieser Datei; der aufrufende Skill nennt seinen Pfad.

1. Bauen:
   ```bash
   python3 -I "<Referenzordner>/pdf/md2pdf.py" "[Datei].md"
   ```
   Das PDF landet neben der `.md` mit gleichem Stamm. Endet der Name auf ` Lösung.md`, setzt das Skript den Lösungsmodus selbst (keine Antwortflächen, Titel „Lösung: …").
2. Prüfen:
   ```bash
   python3 -I "<Referenzordner>/pdf/pruefen.py" "[Datei].pdf" --bogen "<scratchpad>/bogen.png"
   ```
   Ausgabe: `SEITEN n`, gegebenenfalls Befunde `RAND` (Inhalt läuft in den Seitenrand) oder `LEER` (Seite vor der letzten kaum gefüllt), dann der Pfad des Kontaktbogens.
3. Den Kontaktbogen **einmal** mit dem Read-Tool ansehen. Er zeigt alle Seiten verkleinert; das reicht, um Fehler zu sehen, die kein Skript misst (falsch platzierte Abbildung, Antwortfläche an falscher Stelle).
4. Bei Befunden: siehe „Korrigieren". Danach Schritt 1 bis 3 wiederholen.

Den Kontaktbogen und Hilfsdateien in den Scratchpad legen, nie ins Modul.

## Was das Skript aus der `.md` ableitet

Es reicht, die `.md` nach `formatierung.md` (Skill `generating-practice-sheets`) zu schreiben. Daraus folgt:

| In der `.md` | Im PDF |
|---|---|
| `# … — Übungsblatt Thema (NN)` und Dateistamm | Titel „Übungsblatt NN", darunter „Thema: …" |
| Kopfblock `Modulname`/`Kürzel` der Modul-`CLAUDE.md` | Kopfzeile „Modul (Kürzel) · Semester · Datum" |
| Text vor der ersten `## Aufgabe` | Hinweiskasten. Sätze, die `.html`-Dateien oder „Vorlagen" erwähnen, entfallen, weil das PDF die Diagramme selbst enthält |
| `## Aufgabe N (P Punkte)` | Aufgabenkopf mit Punkten rechts; Summe und Anzahl im Titel |
| `a) … (P Punkte)` | Teilaufgabe mit hängendem Einzug |
| Teilaufgabe ohne Ausfülltabelle | umrahmte Antwortfläche: 1,2 cm je Punkt + 1,2 cm (2,5 bis 8 cm). Bei „Zeichnen/Skizzieren/Modellieren" 2 cm je Punkt + 2,5 cm (6 bis 12 cm) |
| Aufgabe ohne Teilaufgaben | wie eine Teilaufgabe mit den Punkten der Aufgabe |
| Tabelle mit ☐ | Ankreuztabelle: breite Aussagenspalte mit Umbruch, gezeichnete Kästchen |
| Tabelle mit leeren Zellen | Ausfülltabelle: leere Spalten breit, Zeilen mit Schreibhöhe, grau hinterlegt. Ersetzt die Antwortfläche dieser Teilaufgabe |
| sonstige Tabelle | Datentabelle, Spaltenbreite nach Textlänge, nie breiter als die Seite |
| `` `Aufgabe-N.html` `` bzw. `` `Aufgabe-N Lösung.html` `` im Text | Diagramm aus der HTML-Datei neben der `.md`, als Vektorgrafik direkt nach dem Absatz, Text wird zu „Abbildung k" |
| `$…$`, `$$…$$` | Mathe, über pandoc nach Typst übersetzt |
| Code-Block | grau hinterlegter Kasten |

Umbrüche: Es gibt keinen erzwungenen Seitenumbruch je Aufgabe, das spart Papier wie bei echten Blättern. Dafür bleiben Aufgabenkopf, Teilaufgabe und der Absatz vor einer Tabelle an dem hängen, was folgt. Antwortflächen, kurze Listen und Tabellen bis 12 Zeilen werden nie geteilt.

Alte Blätter mit Raw-LaTeX-Blöcken (```` ```{=latex} ````) bauen weiter: Das Skript ignoriert diese Blöcke.

## Korrigieren

Erst fragen, ob die `.md` das Problem verursacht. Meist ist es eine zu lange Tabellenzelle oder ein Text ohne Punktangabe.

- **Antwortfläche zu klein oder zu groß:** In der `.md` direkt unter die Teilaufgabe einen unsichtbaren Kommentar setzen: `<!-- platz: 6cm -->`. Keine Fläche: `<!-- platz: 0 -->`. In Markdown sieht man ihn nicht, `/practice` stört er nicht.
- **Ungünstiger Seitenumbruch:** `<!-- seitenumbruch -->` an die Stelle setzen. Nur, wenn `LEER` oder der Kontaktbogen es nahelegt.
- **`RAND`:** fast immer eine Tabellenzelle oder Code-Zeile ohne Umbruchmöglichkeit. Zelle kürzen oder Code-Zeile umbrechen.
- **Strukturelle Fehler, die bei jedem Blatt auftreten würden:** im Skript oder in `blatt.typ` beheben, nicht im Blatt. Dann diese Datei nachziehen.

Kommentare sind die Ausnahme. Ein Blatt, das viele davon braucht, ist ein Zeichen, dass eine Regel im Skript fehlt.

## Bekannte Grenzen

- Tabellen mit verbundenen Zellen (rowspan/colspan) werden als einfache Zellen gesetzt.
- Bilder mit Markdown-Syntax `![…](…)` werden nicht eingebettet; Diagramme kommen nur aus den `Aufgabe-N.html`-Dateien.
- Zweispaltige Teilaufgaben gibt es nicht; jede Teilaufgabe steht für sich.
