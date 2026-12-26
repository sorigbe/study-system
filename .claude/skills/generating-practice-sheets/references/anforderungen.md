# Anforderungen an Aufgabenstellung und Blatt

Gilt nur für `generating-practice-sheets`, modulunabhängig. Hier steht, was eine selbst formulierte Aufgabenstellung eindeutig macht und was das Blatt als Ganzes stimmig macht. Was jede Lösung leisten muss, steht im gemeinsamen Lösungsstandard: `loesungsqualitaet.md`, `loesungsaufbau.md` und `aufgabentypen.md` (gemeinsame Referenzen).

---

## 1. Eindeutigkeit der Aufgabenstellung

Jede Aufgabenstellung muss ohne Rückfrage eindeutig beantworten:

- **Umfang:** Wie viele Artefakte/Antworten werden verlangt — genau eine Lösung (eine Abfrage, ein Beweis, eine Konstruktion) oder mehrere? Singular- und Pluralformulierungen sind bewusst zu wählen, nicht der einfacheren Formulierung wegen austauschbar. Bei mehreren Teilanforderungen in einer Aufgabe: klar machen, ob sie in *einer* Lösung zusammengefasst oder als *getrennte* Lösungen erwartet werden.
- **Gegenstand:** Auf welche konkrete Instanz (Tabelle, Funktion, Szenario) sich die Aufgabe bezieht, muss aus der Aufgabenstellung selbst hervorgehen — nicht nur aus dem Kontext einer vorherigen Teilaufgabe erschließbar, außer die Abhängigkeit ist explizit benannt („aus a)", „mit dem Ergebnis aus …").
- **Erwartete Handlung:** Das Verb/die Formulierung muss zum verlangten Aufgabentyp passen (`aufgabentypen.md`) — „Erklären Sie" darf nicht mit einer Aufgabe verwechselbar sein, die tatsächlich eine Berechnung oder Konstruktion verlangt.
- **Lösungswege bewusst steuern:** Soll genau ein Weg geübt werden, die Aufgabe so formulieren, dass er verlangt ist. Lässt sie mehrere gleichwertige Wege zu, ist das in Ordnung; die Lösung benennt sie dann (`loesungsqualitaet.md` Abschnitt 3).
- **Nach dem Formulieren einmal gegenlesen:** Könnte ein Bearbeiter die Aufgabenstellung so lesen, dass er *mehr* oder *weniger* Artefakte/Fälle/Objekte bearbeitet als eigentlich verlangt? Wenn ja: Formulierung schärfen, bevor die Aufgabe ins Blatt übernommen wird.

## 2. Konsistenz des Blatts vor Ablage

Nach der Generierung aller Aufgaben, vor dem Schreiben der Dateien (Schritt 4): einmal über das gesamte Blatt gehen, nicht nur Aufgabe für Aufgabe isoliert:

- Einheitliche Terminologie/Notation über alle Aufgaben hinweg (z.B. dieselbe Bezeichnung für dieselbe Tabelle/dasselbe Konzept, nicht in Aufgabe 2 anders benannt als in Aufgabe 4).
- Referenzen zwischen Teilaufgaben stimmen (z.B. „das Ergebnis aus a)" passt tatsächlich zu dem, was a) verlangt). Ein gemeinsamer Szenariotext bleibt mit allen Teilaufgaben stimmig.
- Keine widersprüchlichen Angaben zwischen Aufgabenstellung und Lösung (z.B. Rundungsvorgabe in der Aufgabe, aber ungerundeter Wert in der Lösung).
- Wo das Original etwas hervorhebt (fett, Tabelle, Kennzeichnung als Pflicht-/Zusatzaufgabe), wird das im neuen Blatt gleichwertig hervorgehoben — Hervorhebungen gehen bei der Variation nicht stillschweigend verloren.

Diese Prüfung ist ein eigener gedanklicher Durchgang, kein beiläufiger Nebeneffekt der Generierung — bei Auffälligkeiten wird korrigiert, bevor das Blatt abgelegt wird.

## 3. Stufe und Verrat

Im selben Durchgang, je Aufgabe:

- **Wird die Stufe wirklich verlangt?** Prüfe jede Zeile `Niveau:` an `niveau-kriterien.md`, bei allem, was das Blatt schon verrät. Nennt die Aufgabe das Verfahren, ist das Auswählen nicht mehr verlangt. Passt die Angabe nicht, ändere die Aufgabe oder die Zeile; eine vom Nutzer gewünschte Stufe erfüllt die Aufgabe, nicht nur die Zeile.
- **Verraten Reihenfolge, Überschriften oder Dateiname etwas?** Gehört die Wahl des Verfahrens zur Aufgabe, darf weder der Name des Blatts noch die Anordnung noch eine Nachbaraufgabe es nennen oder nahelegen.
- **Gemischtes Blatt:** Geh es zusätzlich so durch, als würdest du es bearbeiten: Lässt sich bei einer Aufgabe das Verfahren erschließen, **ohne ihre Merkmale zu prüfen** (Titel, Dateiname, Signalwort, vorgegebener Zwischenschritt, Reihenfolge, Nachbaraufgabe, Ausschluss)? Prüf jede Zeile der Tabelle in `uebungsarten.md`.
- **Fremde Lösung:** Lässt sich ohne fachliches Prüfen erraten, ob ein Fehler drinsteckt (Wortlaut, Darstellung, Ausführlichkeit, Punkte, Anordnung)? Wurde „Prüfen, was wirklich dasteht“ (`aufgabenarten.md`) durchgeführt?
- **Kriterien:** Hat jede Aufgabe nach `aufgabenarten.md` in der Lösungsdatei ihren Block `Kriterien`, bei einer fremden Lösung auch die Gegenüberstellung?
