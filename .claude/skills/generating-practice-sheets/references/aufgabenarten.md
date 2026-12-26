# Besondere Aufgabenarten: erzeugen und prüfen

Nur für `generating-practice-sheets` und nur, wenn eine dieser Arten vorkommt: **fremde Lösung prüfen**, **Lösungswege vergleichen**, **entscheiden und begründen** durch Abwägen, **Entwurfsaufgabe**. Wie sie bearbeitet und bewertet werden, regelt `/practice`.

## Wann sie ins Blatt kommen

Wenn der Nutzer sie verlangt, die Vorlage sie enthält oder eine Kompetenz zum Thema das Zielniveau `Bewerten` oder `Erschaffen` hat. Sie sind **keine neuen Typen:** Die ersten drei sind meist `3d Entscheiden/Bewerten`; eine Entwurfsaufgabe bekommt den Typ ihrer Antwortform (etwa `5b`, `4a`, `4b`, `3b`) nach `aufgabentypen.md`.

**Erst nach erstem Verständnis** (ein Erfolg nach `lernlogs.md`, „Ergebnis“, zur Kompetenz):

- **Fremde Lösung prüfen** nur zu Kompetenzen, bei denen das Log mindestens einen Erfolg zeigt.
- **Lösungswege vergleichen** nur, wenn das für mindestens einen der Wege gilt.
- Hol den Stand dafür mit `lernlog.py zeilen --kompetenz "[Kompetenz]"`. Gibt es dort keine Zeile, ist die Bedingung nicht erfüllt.
- Nähmst **du** die Art von dir aus, lass sie weg und nenne das im Chat nach „Ausgabe im Chat“. Verlangt **der Nutzer** sie oder enthält Material, das er genannt hat, eine solche Aufgabe, sag einmal, was dagegen spricht; er entscheidet. Außerhalb eines Modulordners ist nichts belegt: dort nur so.
- Für die Probeklausur gilt das nicht (`probeklausur.md`).

## Für alle vier

- **Die Bewertungskriterien stehen in der Lösungsdatei, bevor jemand antwortet.** Unter der `Antwort` jeder solchen Teilaufgabe steht ein Block `**Kriterien:**`: prüfbare Punkte, und was mindestens erfüllt sein muss, damit die Antwort `richtig` ist. `/practice` bewertet danach.
- Aufs Blatt kommen Kriterien nur, wenn die Aufgabe sie vorgeben soll. Gehört es zur Leistung, die Maßstäbe selbst zu finden, stehen sie nur in der Lösung.
- `Niveau:` nach `niveau-kriterien.md` (Grenzfälle 2, 7 und 8). Das Verb „Bewerten Sie“ macht keine Aufgabe zu `Bewerten`.

## Fremde Lösung prüfen

Der Nutzer bekommt eine fertige Lösung und urteilt, ob sie stimmt. **Manche sind fehlerfrei,** damit nicht schon vorab feststeht, dass ein Fehler drinsteckt.

**1 Vor dem Schreiben entscheiden,** je Aufgabe, ob sie einen Fehler bekommt. Keine feste Quote und kein Muster: weder immer mit Fehler noch bei mehreren grundsätzlich genau eine fehlerfreie.

**2 Wortlaut,** in jeder solchen Aufgabe gleich, ob mit oder ohne Fehler:

> „Prüfen Sie diese Lösung. Begründen Sie Ihr Urteil. Ist etwas falsch, nennen Sie die Stelle und die richtige Fassung.“

Nie „Finden Sie den Fehler“ und nichts, was einen Fehler voraussetzt oder ausschließt.

**3 Erst richtig, dann ändern.** Schreib zuerst die richtige Lösung und prüf sie (`loesungsqualitaet.md`, Abschnitt 5). Soll sie einen Fehler bekommen:

- **genau ein** Fehler an einer Stelle, den man beim Lernen wirklich macht (eine offene Stelle aus dem Themenfokus oder eine Verwechslung nach `variation.md`);
- alle folgenden Schritte rechnen und argumentieren folgerichtig mit dem falschen Wert weiter;
- kein zweiter Fehler, auch kein unbeabsichtigter Schreib- oder Rundungsfehler.

**4 Prüfen, was wirklich dasteht.** Lies die fertige fremde Lösung Zeile für Zeile, als kenntest du die Absicht nicht. Bei Rechnungen und Code rechnest du jeden Schritt per Skript **aus der Zeile davor** nach, wie sie dort steht:

- mit Fehler: **genau** der beabsichtigte Schritt ist ungültig, jeder andere ist gültig;
- fehlerfrei: **jeder** Schritt ist gültig und begründet genug. Eine Lücke oder schlampige Schreibweise, die man zu Recht bemängeln könnte, macht sie angreifbar.

Ohne Rechnung prüfst du jede Aussage an der Quelle. Bist du unsicher, formuliere neu.

**5 Nichts verrät das Urteil.** Mit und ohne Fehler gleiche Form, Ausführlichkeit und Darstellung; die Fehlerstelle ist weder hervorgehoben noch auffällig knapp oder lang. Dateiname, Überschriften, Punkte und Reihenfolge sagen nichts. Weder Blatt noch Chat sagen, wie viele Lösungen fehlerfrei sind.

**Lösungsdatei,** zusätzlich zum Aufbau nach `loesungsaufbau.md`:

- Die `Antwort` beginnt mit dem Urteil: `fehlerfrei` oder `Fehler in [Stelle]`.
- **Kriterien:** `richtig` nur mit zutreffendem Urteil **und** tragender Begründung, bei einem Fehler außerdem mit Stelle und richtiger Fassung. Ein Urteil allein reicht nie, auch nicht „stimmt“ bei einer fehlerfreien Lösung. Bei einer fehlerfreien Lösung steht hier, was eine tragende Begründung mindestens prüft.
- **Gegenüberstellung:** mit Fehler die fehlerhafte Stelle **neben** der richtigen und warum sie falsch ist; fehlerfrei die Stelle, die man am ehesten anzweifelt, und warum sie stimmt.

## Lösungswege vergleichen

- Zwei Wege zu derselben Aufgabe, ausgeführt oder genannt. Beide sind richtig; soll einer falsch sein, ist es „Fremde Lösung prüfen“ mit deren Regeln. Ausgeführte Wege prüfst du wie jede Lösung.
- Die Frage verlangt ein Urteil nach Maßstäben, etwa welcher Weg hier geeigneter ist und warum (Voraussetzungen, Aufwand, Fehleranfälligkeit, Reichweite). Steht die Antwort durch eine einzige gelernte Tatsache fest, ist es kein `Bewerten`.
- **Lösungsdatei:** die Kriterien, je Kriterium, was für welchen Weg spricht, und welche Urteile vertretbar sind.

## Entscheiden und begründen

- Für `Bewerten` braucht es **mehrere vertretbare Positionen**, zwischen denen nach Kriterien abgewogen wird. Gibt es fachlich nur eine richtige Antwort, ist es eine gewöhnliche Entscheidungsaufgabe mit niedrigerer Stufe.
- **Lösungsdatei:** die Kriterien, die vertretbaren Positionen mit ihren tragenden Gründen und was auf keinen Fall vertretbar ist.

## Entwurfsaufgabe

- Etwas Eigenes entwerfen, wofür **mehrere Lösungen gültig** sind. Lässt die Vorgabe nur eine Lösung zu oder ist sie nach bekanntem Verfahren abzuarbeiten, ist es kein `Erschaffen`.
- Die Anforderungen im Aufgabentext sind vollständig und prüfbar. Was offen ist, ist absichtlich offen.
- **Lösungsdatei:** die Kriterien (aus den Anforderungen abgeleitet, an jedem Entwurf prüfbar) und eine Musterlösung, ausdrücklich überschrieben als **„Eine gültige Möglichkeit“**. Prüf sie gegen jedes Kriterium und nenne mindestens einen anderen gültigen Weg in einem Halbsatz. Findest du keinen, ist die Aufgabe nicht offen: ändere sie oder die Stufe.
