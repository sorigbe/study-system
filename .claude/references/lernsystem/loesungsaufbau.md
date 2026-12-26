# Aufbau und Erklärungstiefe einer Lösung

Gemeinsame Referenz von `loesung` und `generating-practice-sheets`. Hier steht, **wie eine einzelne Lösung aufgebaut und erklärt ist**. Wer eine Lösungsdatei schreibt, liest diese Datei, zusammen mit `aufgabentypen.md` (was je Typ dazugehört) und `loesungsqualitaet.md` (Vollständigkeit, Belegpflicht, Verifikation, Selbstprüfung), beide im gleichen Ordner. Was zur Datei als Ganzes gehört (Kopf, Ablage, Bewertungsschema, beim Generator die Zeilen `Niveau:`, `Kompetenz:` und `Vorlage:`), steht im jeweiligen Skill. Den Aufbau pflegen wir nur hier.

`/practice` liest die fertige Lösungsdatei und nutzt sie zum Helfen und zum Besprechen. Die Datei muss deshalb ohne den Chat verständlich sein.

## Haltung

Die Lösung ist die Erklärung, die man braucht, wenn man nicht auf den Weg gekommen ist. Wer sie liest, hat es versucht und ist hängen geblieben, entweder beim Anfangen oder an einem Schritt, den er nicht sieht. Sie muss ihm den Weg so zeigen, dass er ihn beim nächsten Mal selbst findet.

- **Kein Schritt wird übersprungen**, der nicht offensichtlich ist. „Man sieht", „offensichtlich", „klar" und „daraus folgt" ersetzen nie eine Begründung. Ob ein Schritt offensichtlich ist, entscheidet jemand, der den Stoff gerade lernt, nicht jemand, der ihn kann.
- **Jeder Schritt ist aus dem vorigen und der Aufgabe begründet.** Wer Schritt n versteht, kann Schritt n+1 nachvollziehen, ohne etwas dazuzuraten.
- **Einfach vor kurz.** Lieber ein Satz mehr als ein Sprung. Kurze Sätze, bekannte Wörter, Fachbegriffe beim ersten Gebrauch kurz erklärt.
- **Ordnung statt Länge.** Die Lösung darf lang sein, wenn man sich darin zurechtfindet (siehe Aufbau).

## Aufbau je Teilaufgabe

Überschriftenebenen und Nummerierung (`## Aufgabe N`, `### (a)`) legt der Skill fest. Innerhalb einer Teilaufgabe gilt diese Reihenfolge:

1. **`Typ:`-Zeile** direkt unter der Überschrift, mit Typ und Unterform nach `aufgabentypen.md` (gleicher Ordner), z. B. `Typ: 1b Verfahren ausführen`. `/practice` übernimmt sie für `LERN-LOG.md`. Verlangt die Teilaufgabe zwei Leistungen (z. B. erst entscheiden, dann rechnen), steht zuerst der Typ der Hauptleistung, der zweite in Klammern: `Typ: 1a Rechnen (mit 3d Entscheiden/Bewerten)`. Hauptleistung ist die, die das Endergebnis liefert.
2. **Antwort:** das Ergebnis bzw. die Musterantwort, kurz. Steht zuerst. Wer nur abgleichen will, hört hier auf. Bei Diagrammen der Verweis auf die Datei.
3. **Ansatz:** woran man erkennt, welches Verfahren oder welche Idee gebraucht wird, und warum. Das ist oft die eigentliche Hürde. Meist 1–3 Sätze: Was ist gegeben, was gesucht, welche Sorte Aufgabe ist das, welches Werkzeug passt.
4. **Lösungsweg:** nummerierte Schritte (siehe unten).
5. **Alternativen**, falls es sachlich gleichwertige Wege gibt: ein Halbsatz je Alternative und wodurch sie sich unterscheidet. Nicht ausführen. Ein Satz, warum die Hauptlösung gewählt wurde.
6. **Annahmen**, falls welche getroffen wurden: eigene markierte Zeile.

Bei langen Aufgaben (viele Schritte oder mehrere Teilziele) steht zwischen Ansatz und Lösungsweg ein **Überblick**: der Weg in 3–4 Zeilen, damit man beim Lesen weiß, wo man ist.

**Gemeinsamer Ansatz:** Gehen mehrere Teilaufgaben nach demselben Ansatz vor (z. B. dieselbe Prüfung an drei Gleichungen), steht der Ansatz einmal unter der Überschrift der Aufgabe, vor der ersten Teilaufgabe. Die Teilaufgaben haben dann keinen eigenen Ansatz, außer ein Teil weicht ab; dann steht dort nur die Abweichung. Kein Ansatz wird dreimal gleich wiederholt.

## Stolperfallen

Am Ende jeder **Aufgabe** steht ein Abschnitt `**Stolperfallen:**` mit 3–5 typischen Fehlern bei genau dieser Aufgabe, jeweils mit dem Grund, warum der Fehler naheliegt, und was stattdessen gilt. Betrifft ein Punkt nur eine Teilaufgabe, nennt er sie („bei b)"). Die höchste Lernwirkung steckt hier, deshalb nie weglassen. Ein Fehler, der laut Lern-Log zu dieser Aufgabe noch offen ist, steht als erster Punkt (wann das gilt, sagt der Skill). Betrifft ein Fehler das ganze Blatt, steht er stattdessen am Ende der Datei.

Ausnahme: Behandeln die Teilaufgaben verschiedene Themen (z. B. a) Pseudocode, d) Laufzeit), dürfen die Stolperfallen pro Teilaufgabe stehen, wenn sie sonst unübersichtlich würden.

### Formeln

Jede Display-Formel `$$…$$` steht in einer eigenen Zeile, mit einer Leerzeile davor und danach, nie direkt unter Text im selben Absatz (sonst rendert der ganze Absatz nicht). In Listenpunkten, Schritten und Tabellenzellen nur Inline-Formeln `$…$`. Vor der Ablage prüfen, dass keine `$$`-Zeile direkt an Text grenzt.

### Ein Schritt im Lösungsweg

```markdown
1. **[Kurzer Titel: was in diesem Schritt geschieht]**
   - Was: [die Handlung, so konkret, dass man sie nachmachen kann]
   - Warum: [die Regel, Definition oder Textstelle, die das erlaubt oder erzwingt]
   - Ergebnis: [was jetzt dasteht, mit Zwischenwert bzw. Zwischenzustand]
```

- **Warum entfällt nie.** Bei einem Schritt, der wirklich selbstverständlich ist, genügt ein Halbsatz, aber er steht da.
- **Einfacher Schritt in einer Zeile:** Enthält ein Schritt keine Entscheidung und keine neue Regel (z. B. ein Ergebnis aus einem gerade genannten Satz ablesen, einen Wert einsetzen), darf er kompakt stehen: `2. **Ergebnis ablesen:** [Was], weil [Warum], also [Ergebnis].` Die Dreiteilung ist für Schritte, in denen etwas entschieden oder hergeleitet wird; dort bleibt sie.
- **Mehrere triviale Schritte dürfen zusammengefasst werden**, sobald keiner davon eine Entscheidung enthält (z. B. mehrere Additionen hintereinander). Jede Umformung, jede Wahl eines Wertes, jede Regelanwendung und jede Fallunterscheidung ist ein eigener Schritt.
- **Die Regel wird benannt und, wenn sie nicht ganz geläufig ist, einmal ausgeschrieben.** Nicht „nach dem Satz von …", sondern was der Satz sagt und warum die Voraussetzungen hier erfüllt sind.
- **Bei Textaufgaben** zeigt der Schritt die Textstelle in Anführungszeichen, aus der er folgt.
- **Zwischenergebnisse stehen jeweils da**, damit man nach jedem Schritt prüfen kann, ob man bis dahin richtig war.

### Je nach Aufgabentyp

Was Antwort und Lösungsweg je Typ enthalten müssen (z. B. jeder Zwischenzustand bei 1b, Begründung je Aussage bei 2, Entscheidung zuerst bei 3d), steht in der Spalte „Lösung muss leisten" von `aufgabentypen.md` (gleicher Ordner).

## Beispiel

Aufgabe (Typ 1a): „Für welche reellen x gilt x² − 5x + 6 < 0?"

```markdown
**Antwort:** 2 < x < 3

**Ansatz:** Gesucht sind die x, für die ein quadratischer Term negativ ist. Das Vorzeichen eines
quadratischen Terms kann nur an seinen Nullstellen wechseln. Wir finden also zuerst die Nullstellen
und prüfen dann, in welchem Bereich dazwischen der Term negativ ist.

**Lösungsweg:**

1. **Nullstellen bestimmen**
   - Was: x² − 5x + 6 = 0 lösen, hier durch Faktorisieren in (x − 2)(x − 3).
   - Warum: Gesucht sind zwei Zahlen mit Produkt 6 und Summe −5. Das sind −2 und −3. Beim
     Ausmultiplizieren von (x − 2)(x − 3) kommt wieder x² − 5x + 6 heraus.
   - Ergebnis: Nullstellen x = 2 und x = 3.
2. **Die Bereiche festlegen**
   - Was: Die Zahlengerade in drei Bereiche teilen: x < 2, 2 < x < 3, x > 3.
   - Warum: In jedem Bereich hat der Term überall dasselbe Vorzeichen, weil es nur an den
     Nullstellen wechseln kann.
   - Ergebnis: Je Bereich genügt ein Testwert.
3. **Vorzeichen je Bereich testen**
   - Was: Testwerte 0, 2,5 und 4 in den Term einsetzen.
   - Warum: Ein Wert pro Bereich reicht nach Schritt 2.
   - Ergebnis: 6 > 0, −0,25 < 0, 2 > 0. Nur der mittlere Bereich ist negativ.
4. **Randpunkte prüfen**
   - Was: x = 2 und x = 3 einsetzen.
   - Warum: Die Aufgabe fordert „< 0", also strikt. An den Nullstellen ist der Term genau 0.
   - Ergebnis: Beide Randpunkte gehören nicht dazu, die Lösung ist das offene Intervall.

**Stolperfallen:**

1. **Intervall „außen" statt „innen" wählen** — bei „> 0" wäre es außen. Die Parabel öffnet nach
   oben, also liegt sie zwischen den Nullstellen unter der x-Achse.
```

## Verifikation

Rechen- und Codeergebnisse sind vor dem Schreiben intern per Skript geprüft (`loesungsqualitaet.md` Abschnitt 5). Die Lösungsdatei erwähnt das nicht. Die Schritte stimmen mit dem geprüften Ergebnis überein, auch jeder Zwischenwert.

## Prüffrage vor Ablage

Alle Schritte einmal so lesen, als kenne man das Verfahren nicht: Gibt es einen Schritt, bei dem man fragen würde „Woher kommt das?" oder „Warum darf man das?" Wenn ja, fehlt dort das Warum.
