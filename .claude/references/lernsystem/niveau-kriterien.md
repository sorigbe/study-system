# Niveau-Kriterien

Welche Bloom-Stufe **eine einzelne Aufgabe oder Frage** verlangt. Gilt für alle Lern-Skills, bevor sie die erste bewertete Frage oder Aufgabe stellen. Wird eine Leistung frei gezeigt (etwa in einer freien Rekonstruktion bei `/retrieve`), bestimmt die tatsächlich gezeigte Denkleistung die Stufe, nach denselben Grundsätzen und getrennt von der Hilfe. Die Grenzen sind Festlegungen des Systems, keine Vorgabe aus der Forschung.

## Vier Ebenen (zentral)

Das System trennt vier Dinge, die nicht voneinander abgeleitet werden dürfen:

1. **Lernprozess:** wie gelernt wird (`/encode`, `/retrieve`, `/practice`). Er sagt nichts über die Stufe.
2. **Zielstufe:** die Bloom-Stufe, die das Lernziel laut `LERNZIELE.md` verlangt.
3. **Denkleistung:** was die einzelne Aufgabe mindestens verlangt (Aufgabenniveau, Grundsätze unten) und was tatsächlich ohne Hilfe erbracht wurde (`Ergebnis` und `Hilfe`). Jeder Skill darf jede Stufe stellen, wenn die Aufgabe im Format des Skills sinnvoll bearbeitbar ist.
4. **Nachhaltiger Kompetenznachweis:** die Leistung ist selbstständig und mit zeitlichem Abstand erneut erbracht (`/retrieve` oder `/practice`, späterer Tag). Eine Erarbeitung in `/encode` ist ein Anfang, kein Nachweis.

Die Skill-Wahl legt weder Aufgabenniveau noch Zielstufe fest. Ein Erfolg gilt für Kompetenz und Niveau der Aufgabe, nie für andere Stufen.

## Grundsätze

1. **Zeitpunkt und Prüffrage:** beim Stellen der Aufgabe, vor der Antwort: *Was muss man mindestens leisten, um sie richtig zu lösen, bei allem, was schon verraten ist* (Wortlaut, Überschrift, vorherige Fragen)? Raten zählt nicht als Weg. Spätere Hilfe ändert die Stufe nicht (sie steht unter `Hilfe`). Verb und Typ bestimmen die Stufe nicht. Eine schwere oder lange Aufgabe liegt nicht automatisch höher.
2. **Erklärung steht schon im Skript:** Wird eine Erklärung oder Begründung verlangt, ist es **Verstehen**. **Erinnern** ist Nennen, Aufzählen, Definieren, wortgetreues Wiedergeben (auch ein auswendig gelernter Beweis). In Kauf genommen: Eine auswendig gelernte Erklärung zählt als Verstehen.
3. **Anwenden oder Analysieren:** Entscheidend ist, ob **die Wahl des Verfahrens zur Aufgabe gehört**. Vorgegeben oder offensichtlich (genannt, Blatt zu einem Verfahren, nur eines möglich): Anwenden. Mehrere kommen ernsthaft infrage und man muss an Merkmalen wählen, auch ohne zu rechnen: Analysieren. Folge: Auf einem Blatt zu nur einem Verfahren lässt sich das Auswählen nicht belegen.
4. **Mehrere Leistungen:** Getrennt beurteilbar: zwei Zeilen. Sonst eine Zeile mit der **höchsten Stufe, die für die Lösung wirklich nötig ist und sich beurteilen lässt**. Beispiel „Konvergiert die Reihe?“ ohne Vorgabe: Wahl und Rechnung sichtbar: zwei Zeilen (Analysieren, Anwenden); Durchführung wegen falscher Wahl nicht beurteilbar: nur Analysieren, falsch; nur das Ergebnis verlangt und kein Weg erkennbar: eine Zeile Analysieren.
5. **Zweifel zwischen zwei Stufen:** die **niedrigere**. Die Standortbestimmung zeigt die Stufe, der Nutzer kann widersprechen. In Kauf genommen: Eine höhere Stufe bleibt manchmal unbekannt.

## Die sechs Stufen

| Stufe | Die Aufgabe verlangt mindestens | Beispiel |
|---|---|---|
| Erinnern | Gelerntes wiedererkennen oder wiedergeben | „Wie lautet das Quotientenkriterium?“ |
| Verstehen | die Bedeutung erfassen: erklären, begründen, einordnen, eigenes Beispiel geben, vergleichen, zusammenfassen, folgern | „Warum reicht Monotonie nicht?“ |
| Anwenden | ein **feststehendes** Verfahren an einem konkreten Fall ausführen | „Prüfe die Reihe mit dem Quotientenkriterium.“ |
| Analysieren | einen Fall oder ein Material zerlegen und **selbst herausfinden, worauf es ankommt** (welches Verfahren passt, wie Teile zusammenhängen) | „Welches Kriterium passt, und woran erkennst du das?“ |
| Bewerten | **nach Kriterien urteilen** und begründen | „Prüfen Sie diese Lösung.“ |
| Erschaffen | etwas Eigenes entwerfen, für das **mehrere Lösungen gültig** sind, geprüft an vorab festgelegten Kriterien | „Entwirf eine Datenstruktur für diese Anforderungen.“ |

Im Log stehen genau diese sechs Namen.

## Grenzfälle

| Fall | Regel |
|---|---|
| 1 Wahr/Falsch, je Aussage | Reicht es, den gelernten Satz zu kennen: Erinnern. Muss man folgern oder auf einen neuen Fall übertragen: Verstehen. Muss man für einen Fall das passende Verfahren bestimmen: Analysieren. Nie allein wegen des Urteils „richtig/falsch“ Bewerten. Eine verlangte Korrektur ändert die Stufe nicht |
| 2 „Entscheiden und begründen“ | fachlich nur eine richtige Antwort (Einordnen, etwa „Ist das eine User Story?“): Verstehen; Verfahrenswahl: Analysieren; mehrere vertretbare Positionen, nach Kriterien abwägen: Bewerten |
| 3 Vergleichen | „Was unterscheidet A und B?“: Verstehen. An konkreten Fällen oder Material selbst herausfinden, welche Merkmale entscheiden: Analysieren |
| 4 Voraussetzungen prüfen | bei feststehendem Verfahren am konkreten Fall: Anwenden |
| 5 Vorgehen beschreiben ohne Ausführen | gelernte Schrittliste aufzählen: Erinnern; Schritte samt Warum erklären: Verstehen; zuerst den Ansatz wählen: Analysieren. Nie Anwenden |
| 6 Beweisen | auswendig wiedergeben: Erinnern; Schritt eines sichtbaren Beweises begründen: Verstehen; mit vorgegebenem oder offensichtlichem Ansatz beweisen: Anwenden; Ansatz unter mehreren selbst wählen: Analysieren |
| 7 Modellieren und Code | nach bekannter Notation oder bekanntem Verfahren aus klaren Vorgaben (etwa ER-Modell aus Text): Anwenden; offener Entwurf mit echten Entwurfsentscheidungen und mehreren gültigen Lösungen: Erschaffen; Code Schritt für Schritt durchspielen: Anwenden; in Worten erklären, was er bewirkt: Verstehen |
| 8 Fehler und Prüfen | „Prüfen Sie“ (offen, ob ein Fehler drinsteckt): Bewerten; Fehler ist angekündigt, finden und erklären: Analysieren |
