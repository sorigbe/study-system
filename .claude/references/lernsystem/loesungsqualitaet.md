# Anforderungen an eine Lösung

Gemeinsame Referenz von `loesung` und `generating-practice-sheets`, modulunabhängig. Hier steht, was eine Lösung inhaltlich leisten muss, egal ob die Aufgabe von der Uni kommt oder vom Generator erzeugt wurde.

Dazu gehören:
- `aufgabentypen.md`: was die Lösung je Aufgabentyp leisten muss
- `loesungsaufbau.md`: wie die einzelne Lösung aufgebaut und erklärt ist

Was nur für einen Skill gilt, steht dort: bei `loesung` der Umgang mit fremder Aufgabenstellung und offizieller Musterlösung (`loesung/references/fremde-aufgaben.md`), beim Generator die Eindeutigkeit der eigenen Aufgabenstellung und die Konsistenz des Blatts (`generating-practice-sheets/references/anforderungen.md`).

---

## 1. Vollständigkeit

- **Jede Teilaufgabe wird beantwortet**, auch die, die trivial wirkt. Eine übersprungene Teilaufgabe ist der häufigste Weg, wie eine sonst gute Lösung unbrauchbar wird.
- **Jede Forderung innerhalb einer Teilaufgabe wird beantwortet.** Aufgaben bündeln oft mehrere Forderungen in einem Satz („Erklären Sie die Unterschiede **und** den Zusammenhang", „Modellieren Sie … **und** geben Sie den Typ an"). Vor dem Schreiben die Forderungen einzeln auflisten und am Ende abhaken.
- **Formvorgaben werden eingehalten**: verlangtes Format (Tabelle, Schema-Schreibweise, Notation), Kennzeichnungen (Primär-/Fremdschlüssel), Rundung, Einheiten. Nennt die Aufgabe ein Beispiel für die erwartete Form, richtet sich die Lösung genau danach.

## 2. Belegpflicht — keine Behauptung ohne Herleitung

- Jeder nicht triviale Lösungsbestandteil wird auf seine Quelle zurückgeführt: die Stelle im Aufgabentext, die ihn erzwingt, oder die angewandte Regel, Formel, Definition.
- Bei Modellierungsaufgaben heißt das: **jede** Kardinalität, jeder Generalisierungstyp, jede Verzweigung wird einzeln aus dem Text hergeleitet, mit der belegenden Textstelle. „Ergibt sich aus dem Kontext" oder „logischerweise" sind kein Beleg.
- Beruht ein Schritt auf einer Annahme statt auf dem Text, wird das als Annahme gekennzeichnet.

## 3. Mehrere gültige Lösungswege

Lässt die Aufgabe mehr als einen sachlich richtigen Weg zu (mehrere Modellierungsvarianten, Beweisstrategien, Sprachkonstrukte, zulässige Beispiele):

- **Eine** Hauptlösung wählen, die einfachste, gängigste und im Kontext naheliegendste, und nur diese vollständig ausführen.
- Gleichwertige Alternativen kurz **benennen** (ein Halbsatz: welche Variante, wodurch sie sich unterscheidet), nicht ausführen. Zweck: eine abweichende, aber richtige eigene Antwort wird beim Abgleich nicht fälschlich als falsch gewertet.
- Begründen, **warum** die Hauptlösung bevorzugt wird (einfacher, gängiger, effektiver), nicht nur, dass sie richtig ist.
- Gleichwertig sind nur Wege, die dieselbe geforderte Wirkung erzielen. Varianten mit anderem Verhalten oder anderen Nebenwirkungen werden nicht als Alternative genannt.
- Das gilt für jeden Aufgabentyp, auch für Freitext und Wahr/Falsch, wenn eine Formulierung mehr als eine vertretbare Antwort zulässt.

## 4. Notation, Schreibweisen, Fachbegriffe

Notation ist harte Vorgabe, nicht Stilfrage, und gilt für jede Lösung, nicht nur für Diagramme: Schema-, Formel- und Mengennotation, Angaben im Fließtext, Fachbegriffe. Eine Textantwort in modulfremder Terminologie ist derselbe Fehler wie ein Diagramm in falscher Notation.

Woher die geltende Fassung kommt, in dieser Rangfolge:

1. Der Abschnitt `## Notationskonventionen` der Modul-`CLAUDE.md`. Er hat Vorrang vor allem anderen.
2. Eine offizielle Musterlösung zur Quelle, falls vorhanden (nur bei `loesung`): Sie zeigt, was der Lehrstuhl erwartet.
3. Das Quellmaterial selbst (Hinweisseiten, Beispieldarstellungen, Altklausuren, Vorlesung).

Außerhalb eines Modulordners kommen Notation und Begriffe aus dem Quellmaterial (Buch, Kurs, Artikel). Nie die Konvention eines anderen Moduls unterstellen. Ist zu einer Konvention nirgends etwas hinterlegt: die fachlich gängige Variante wählen und als Annahme kennzeichnen.

## 5. Verifikation

Gilt für jede Teilaufgabe vom Typ 1 und Typ 5. Bei Ankreuzaufgaben, Freitext und reiner Modellierung gibt es kein nachrechenbares Ergebnis. Ausnahmen, in denen ein Skript trotzdem prüft: ein Gegenbeispiel (3e), die Wirkung von gegebenem Code (3f), die Konsistenz eines formalen Modells (4b), prüfbare Zielformen wie Normalformen (4c).

1. Die eigene Rechnung zusätzlich als Python nachprüfen. Der Code enthält die Lösung, deshalb immer so: mit dem Write-Werkzeug in eine **neutral benannte Datei** im Zwischenordner der Sitzung (Scratchpad) schreiben, etwa `pruefung-1.py`, und nur `python3 -I "<voller Pfad der Datei>"` ausführen, als einzelner Befehl. Kein Code über die Shell (kein `-c`, keine Eingabeumleitung). Eine Rückfrage dazu ist normal; **möglichst eine Datei für alle Aufgaben**, damit sie selten kommt. Je Unterform:
   - **1a:** Ergebnis nachrechnen, bei symbolischen Ergebnissen mit einer Computer-Algebra-Bibliothek (z. B. SymPy).
   - **1b:** das Verfahren als Skript simulieren und **jeden Zwischenzustand** abgleichen, nicht nur das Endergebnis.
   - **5a/5c:** Code kompilieren bzw. ausführen und mit Testeingaben prüfen; Abfragen gegen eine kleine Beispieldatenbank laufen lassen. Bei „Fehler"-Antworten die tatsächliche Fehlermeldung prüfen.
   - **5b:** Pseudocode umsetzen und gegen eine Brute-Force-Lösung auf Zufallsinstanzen prüfen, besonders jede Optimalitätsbehauptung.
   - Ist für die Sprache keine Toolchain verfügbar: das im Chat benennen, statt eine Prüfung zu behaupten.
2. Ergebnis mit dem selbst notierten Wert abgleichen.
   - Stimmen beide überein: weiter.
   - Weichen sie ab: nicht kommentarlos den Python-Wert übernehmen. Erst prüfen, ob der Fehler in der eigenen Rechnung liegt oder in einer bewussten Rundung oder Vereinfachung. Dann die richtige Fassung eintragen, bei einer generierten Aufgabe in Aufgabe und Lösung.
3. Die Verifikation bleibt intern: kein „mit Python geprüft" und kein Snippet-Code in Blatt oder Lösung. Nur das geprüfte Ergebnis und der fachliche Rechenweg fließen ein, jeder Zwischenwert im Lösungsweg stimmt mit der Prüfung überein.

## 6. Selbstprüfung vor Ablage

Ein eigener Durchgang über die fertige Lösung, nicht beiläufig während des Schreibens:

- **Rückwärts gegen die Aufgabe:** jede Teilaufgabe und jede Einzelforderung abhaken. Fehlt etwas?
- **Zahlen und Code verifiziert?** (Abschnitt 5)
- **Diagramme gerendert und angesehen?** (`diagramm-artifacts.md`, Sichtprüfung)
- **Lückenlos erklärt?** Den Lösungsweg lesen, als kenne man das Verfahren nicht: Gibt es einen Schritt, bei dem man fragen würde „Woher kommt das?" oder „Warum darf man das?" Dort fehlt das Warum (`loesungsaufbau.md`).
- **Konsistenz:** dieselbe Bezeichnung für dasselbe Objekt über alle Teilaufgaben; Verweise zwischen Teilaufgaben („mit dem Ergebnis aus a)") stimmen; kein Widerspruch zwischen Diagramm und Text.
- **Punktabdeckung:** Trägt die Aufgabe Punkte, prüfen, ob die **Antwort** (der kurze Teil oben) dazu passt. Eine 5-Punkte-Frage mit zwei Sätzen ist ein Warnsignal, ebenso eine 2-Punkte-Frage mit einer halben Seite. Der erklärende Lösungsweg darf länger sein.

Bei Auffälligkeiten korrigieren, bevor abgelegt wird.

## 7. Was eine Lösung nicht ist

- **Kein Tutoring.** Die Lösung erklärt den Weg vollständig und Schritt für Schritt, führt aber kein sokratisches Gespräch und stellt keine Gegenfragen. Das ist Sache von `/practice`, das die Schritte der Lösung als Hilfestufen nutzt.
- **Keine Bewertung des Nutzers.** Weder `loesung` noch der Generator dokumentieren Fehler oder Lücken oder beurteilen Antworten des Nutzers.
- **Kein Ersatz für eigenes Üben.** Die Lösung ist so ausführlich, wie sie zum Nachvollziehen sein muss, ersetzt aber nicht die eigene Bearbeitung.
