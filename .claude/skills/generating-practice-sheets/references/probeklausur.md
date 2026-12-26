# Probeklausur erzeugen

Gilt nur für den Umfang `klausur`. Ergänzt die Schritte des Skills; alles, was hier nicht abweicht (Aufgabentypen, Verifikation, Anforderungen, Formatierung, Lösungsdatei), gilt unverändert.

Die Probeklausur bleibt nah an den Altklausuren: **keine Übungsarten** (`gezielt`, `variiert`, `gemischt`). Eine fremde Lösung prüfen, Wege vergleichen, abwägend entscheiden oder entwerfen lässt du nur, wenn die Altklausuren solche Aufgaben enthalten. Dann gelten zum Erzeugen und Prüfen die Regeln aus `aufgabenarten.md`, **ohne** die Bedingung „erst nach erstem Verständnis“; Kriterien und Teilpunkte stehen im Bewertungsschema.

## Inhalt

- Vorlagen
- Bauplan
- Aufgaben auswählen und variieren
- Rahmen und Punkte
- Lösung und Bewertungsschema
- Name und Ablage

## Vorlagen

Grundlage sind **alle** verfügbaren Altklausuren des Moduls, nicht eine einzelne: das genannte Material oder, ohne Angabe, die Klausuren in `04 Klausur`. Vorhandene Musterlösungen dort mitlesen. Eigene Probeklausuren aus `20`–`22` sind keine Vorlage.

Gibt es keine Altklausur: nachfragen, ob eine Probeklausur aus Übungsblättern und Vorlesung entstehen soll. Dann Umfang, Zeit und Punkte beim Nutzer erfragen, statt sie zu erfinden.

## Bauplan

Vor dem ersten Aufgabentext aus den Altklausuren intern einen Bauplan ableiten:

- Anzahl der Aufgaben, Gesamtpunkte, Bearbeitungszeit, erlaubte Hilfsmittel (aus Deckblättern; weichen die Klausuren ab, die jüngste nehmen).
- Pro Aufgabenposition: Thema, Aufgabentyp nach `aufgabentypen.md`, Punkte, Anzahl Teilaufgaben.
- Wie oft jedes Thema über alle Klausuren vorkommt.

Den Bauplan nicht ausgeben, außer der Nutzer fragt danach.

## Aufgaben auswählen und variieren

- Themen nach Häufigkeit im Bauplan wählen: was in fast jeder Klausur vorkommt, kommt sicher vor; Seltenes höchstens einmal.
- Je Position eine Aufgabe nach dem Vorbild einer passenden Altklausur-Aufgabe variieren (Regeln aus `variation.md`). Kein Aufgabentext und keine Instanz aus einer Altklausur übernehmen.
- Ein Themenfilter des Nutzers schränkt den Stoff ein; ohne Filter gilt der gesamte Prüfungsstoff.
- Themenfokus nur nebenbei: Gibt es zu einem Thema, das ohnehin vorkommt, laut Themenfokus eine nicht richtige Stelle, darf die Aufgabe genau diese prüfen. Keine Aufgabe nur wegen des Fokus ergänzen und kein Thema der Altklausuren seinetwegen weglassen, auch nicht, wenn noch nichts erarbeitet ist; die Probeklausur soll den echten Stand messen.
- Schwierigkeit und Punktverhältnis wie im Durchschnitt der Altklausuren.

## Rahmen und Punkte

Die Klausurdatei beginnt mit einem Deckblatt:

```markdown
# [Modulname] — Probeklausur [NN]

Bearbeitungszeit: [Minuten] Minuten · Hilfsmittel: [laut Altklausur] · Gesamtpunkte: [P]

| Aufgabe | 1 | 2 | … | Summe |
|---|---|---|---|---|
| Punkte | [p1] | [p2] | … | [P] |
```

Jede Aufgabe und Teilaufgabe trägt ihre Punkte, z. B. `## Aufgabe 2 (12 Punkte)` und `a) (4 Punkte)`.

## Lösung und Bewertungsschema

Die Lösungsdatei enthält zusätzlich zu Lösung (Aufbau nach `loesungsaufbau.md`) und den Zeilen `Typ:`, `Niveau:`, `Kompetenz:`, `Vorlage:` je Teilaufgabe ein Bewertungsschema: wofür es wie viele Teilpunkte gibt (z. B. „2 P. Ansatz, 1 P. Rechnung, 1 P. Ergebnis mit Einheit"). Typische Teilpunktregeln der Altklausuren übernehmen. `/practice` bewertet danach in Punkten.

## Name und Ablage

Name `[KÜRZEL] Probeklausur-[NN]`, ohne Thema; `NN` zählt über `20`, `21` und `22`. Ablage wie bei jedem Blatt: Klausur in `20 KI-Übungsmaterial`, Lösung `[Stamm] Lösung.md` in `21 KI-Übungsmaterial Lösungen`. PDF-Export ist hier besonders sinnvoll (Ausdruck); in Schritt 1 trotzdem normal abfragen, mit „Markdown + PDF (Blatt)" als empfohlener Option.
