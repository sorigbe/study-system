# Formeln im Chat und in Dateien

Gemeinsame Regel für alle Skills des Lernsystems (`/encode`, `/retrieve`, `/practice`) und für jede Datei mit Formeln (Blätter, Lösungen). Ziel: Die Formeln rendern beim Nutzer als gesetzte Mathematik, nicht als Rohtext mit `$`.

## Inline oder Display

| Form | Wann | Beispiel |
|---|---|---|
| Inline `$…$` | Symbole, Variablen und kurze Ausdrücke mitten im Satz | „Für $a_0 = 1$ gilt $f(x) \le x$ auf $I$." |
| Display `$$…$$` | lange oder hohe Ausdrücke (Bruch, Summe, Integral, Grenzwert), die zentrale Gleichung oder Definition, eine Rechen- oder Umformungskette | die Rekursion $a_{n+1} = \dfrac{a_n^2 + 2}{3}$ als eigene Zeile |

Faustregel: Passt die Formel in eine Zeile, ohne den Satz zu zerreißen, und ist sie nicht der Mittelpunkt der Aussage, dann inline. Soll man sie anschauen, nachrechnen oder wiederfinden, dann Display.

## Damit es rendert

- **Display immer als eigener Absatz:** eine Leerzeile davor, die Zeile `$$…$$`, eine Leerzeile danach. Nie direkt unter einem Satz im selben Absatz und nie mitten im Satz. Steht davor ein Satz, endet er mit Doppelpunkt oder Punkt, der Satz geht danach in einem neuen Absatz weiter.
- **Nicht in Listen, Tabellen und Zitaten:** In Listenpunkten, Tabellenzellen und Zitatblöcken nur Inline-Formeln. Braucht ein Schritt eine Display-Formel, die Liste unterbrechen, die Formel als eigenen Absatz setzen, die Liste danach neu beginnen.
- **Mehrere Zeilen:** eine Umformungskette in einem einzigen `$$ \begin{aligned} … \end{aligned} $$`-Block, mit `&` an den Gleichheitszeichen und `\\` am Zeilenende, nicht als mehrere `$$`-Zeilen untereinander.
- **Keine Leerzeichen innen:** `$x$`, nicht `$ x $`. Ein `$`, direkt gefolgt von einem Leerzeichen oder direkt nach einem Wort, wird nicht als Formelbeginn erkannt.
- **Ganze Formel in einem Span:** nicht halb LaTeX, halb Text oder Unicode (`$a_0$ = 5` oder `a₀ = 5` neben `$a_n$`). Jedes Symbol, das im Text vorkommt und eine Formel ist, in LaTeX setzen.
- **Dollarzeichen als Geld:** `\$` schreiben oder „Euro" ausschreiben, sonst paart sich der Rest des Absatzes falsch.
- **Befehle, die zuverlässig rendern:** `\frac`, `\dfrac`, `\tfrac`, `\sqrt`, `\le`, `\ge`, `\to`, `\mathbb{N}`, `\lvert … \rvert`, `\text{…}`, `\quad`. Keine eigenen Makros und keine Pakete.
- **Prüfen vor dem Senden:** Hat jedes `$` einen Partner? Grenzt keine `$$`-Zeile direkt an Text? Steht keine Display-Formel in einem Listenpunkt oder einer Tabellenzelle?

## Wenn der Nutzer meldet, dass etwas nicht rendert

Zuerst die Struktur prüfen (Leerzeilen um `$$`, Display in einer Liste, unpaarige `$`), nicht die Formel kürzen oder durch Text ersetzen. Die Formel danach noch einmal senden.
