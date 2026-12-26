# Formatierung der Lösungsdatei

Strukturvorgaben für die in Schritt 7 erzeugte Lösungsdatei. Kein starres Template — die konkrete Umsetzung darf sich am Quellmaterial orientieren, aber folgende Punkte sind verbindlich.

## Kopf der Datei

```markdown
# [Quellenbezeichnung] — Lösung

> Musterlösung zu `[Dateiname der Quelle]`. Erstellt am [Datum].
> [Falls vorhanden:] Offizielle Beispiellösung berücksichtigt: `[Dateiname]`.
```

Gibt es Annahmen, die für mehrere Aufgaben gelten, folgt direkt darunter ein Abschnitt `## Annahmen` als Liste. Aufgabenspezifische Annahmen stehen stattdessen bei der jeweiligen Aufgabe.

## Gliederung

- **Nummerierung spiegelt die Quelle exakt.** Heißt die Quelle „Aufgabe 3 (c)", heißt die Lösung `### Aufgabe 3 (c)` — keine eigene Zählung, keine Umsortierung, auch nicht bei ungewöhnlicher Nummerierung im Original. Nur so ist der Abgleich beim Durchsehen verlustfrei.
- **Eine Überschriftenebene pro Aufgabe** (`## Aufgabe N — Kurztitel`), Teilaufgaben eine Ebene darunter (`### (a) …`). Kurztitel benennt das Thema, nicht nur die Nummer.
- **Punktzahl übernehmen**, falls die Quelle sie nennt: `## Aufgabe 1 — Datenmodellierung mit dem ERM (15 Punkte)`. Sie steuert den erwarteten Antwortumfang.
- Aufgaben werden durch `---` voneinander abgesetzt.

## Aufbau einer einzelnen Lösung

Jede Teilaufgabe folgt dem Aufbau aus `loesungsaufbau.md` (`Typ:`-Zeile, Antwort, Ansatz, nummerierter Lösungsweg mit Was/Warum/Ergebnis je Schritt, Alternativen, Annahmen; Stolperfallen am Ende der Aufgabe). **Diese Datei vor dem Schreiben lesen**: Sie legt auch die Erklärungstiefe fest, also dass kein nicht offensichtlicher Schritt übersprungen wird. Der Aufbau wird nur dort gepflegt, nicht hier. Wann Alternativen zählen: `loesungsqualitaet.md` Abschnitt 3.

## Darstellungsregeln

- **Tabellen als Tabellen:** Wahr/Falsch-Bewertungen, Zuordnungen, Attributlisten, Relationenschemata und Gegenüberstellungen (Typ 3c) werden als Markdown-Tabelle dargestellt, nicht als Fließtext.
- **Formeln in der Notation der Quelle.** Verwendet das Quellmaterial mathematische Notation, wird sie beibehalten und nicht durch Fließtext ersetzt.
- **Verlangte Schreibweisen exakt übernehmen** — z.B. `Tabelle(Schlüssel, #Fremdschlüssel, Attribut)`, wenn die Aufgabe dieses Format vorgibt.
- **Zitierte Textstellen** aus der Aufgabenstellung in Anführungszeichen, damit Beleg und eigene Formulierung unterscheidbar bleiben.
- **Diagramme werden verlinkt, nicht beschrieben:** `Diagramm: [ISG Übung-05 Übungsblatt Aufgabe-1 Lösung.html](<ISG Übung-05 Übungsblatt Aufgabe-1 Lösung.html>)` (Name nach `SKILL.md`, Schritt 7). Der begleitende Text ergänzt das Diagramm um die Herleitung, ersetzt es aber nie.


## Trennung von der Quelle

Die Lösungsdatei ist immer eine **eigene Datei** neben der Aufgabenquelle im selben Ordner — die Quelle wird nie mit Lösungen befüllt oder überschrieben, auch nicht bei einer Markdown-Quelle. Ist die Quelle eine `.md`-Datei mit Antwortplatzhaltern, bleiben diese unberührt.