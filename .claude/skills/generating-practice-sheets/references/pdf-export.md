# PDF-Export des Übungsblatts

Das PDF baut ein Skript aus der fertigen `.md`. Die `.md` wird dafür nicht verändert und bleibt die einzige Quelle. Wie das Skript arbeitet und was es aus der `.md` ableitet: `pdf-layout.md`.

## Inhalt

- Abfrage (in Schritt 1)
- Beim Schreiben beachten
- Erzeugung (in Schritt 5)

## Abfrage

In Schritt 1, zusammen mit dem Umfang, damit die Entscheidung vor dem Schreiben fällt. Hat der Nutzer PDF schon genannt („als PDF", „zum Ausdrucken"), nicht fragen und „Markdown + PDF (Blatt)" annehmen. Sonst per `AskUserQuestion`:

- „Nur Markdown" (Standard): reicht, wenn das Blatt am Bildschirm oder mit `/practice` bearbeitet wird.
- „Markdown + PDF (Blatt)": zum Ausdrucken, mit Antwortflächen.
- „Markdown + PDF (Blatt und Lösung)": zusätzlich die Lösung als PDF.

Bei einer Probeklausur „Markdown + PDF (Blatt)" als empfohlene erste Option anbieten.

## Beim Schreiben beachten

Das Skript entscheidet das Layout aus der Struktur der `.md`. Was ohnehin nach `formatierung.md` gilt, macht auch das PDF gut. Diese Punkte zählen fürs PDF besonders, deshalb die Abfrage vor dem Schreiben:

- **Punkte an jeder Teilaufgabe** (`(3 Punkte)`). Danach richtet sich die Größe der Antwortfläche. Ohne Punkte wird eine Standardgröße angenommen.
- **Verlangt eine Teilaufgabe eine Zeichnung, das Verb nennen** („Zeichnen Sie", „Skizzieren Sie", „Modellieren Sie"). Dann wird die Fläche groß genug zum Zeichnen.
- **Antworten, die in eine Tabelle gehören, als Tabelle mit leeren Zellen.** Dann entfällt die freie Fläche, und die Zeilen bekommen Schreibhöhe.
- **Tabellenzellen kurz halten** (ein bis zwei Sätze). Lange Fließtexte gehören in den Absatz über der Tabelle.
- **Diagramme mit Dateinamen im Text verweisen** (`` `Aufgabe-1.html` ``), wie bisher. Das Skript bettet sie an dieser Stelle ein.

## Erzeugung

In Schritt 5, nur wenn ein PDF gewählt wurde. Ablauf und Korrekturen stehen in `pdf-layout.md`; kurz:

1. Blatt bauen und prüfen, mit den beiden Aufrufen genau wie in `SKILL.md`, Schritt 5, jeder als einzelner Befehl, zuerst für `20 KI-Übungsmaterial/[Stamm].md`.
2. Den Kontaktbogen einmal ansehen. Befunde (`RAND`, `LEER`) oder sichtbare Fehler nach `pdf-layout.md`, Abschnitt „Korrigieren", beheben und neu bauen.
3. Bei „Blatt und Lösung" dasselbe für `21 KI-Übungsmaterial Lösungen/[Stamm] Lösung.md`.

Das PDF liegt neben der `.md` mit gleichem Stamm. `/practice` verschiebt es beim Blattabschluss mit.
