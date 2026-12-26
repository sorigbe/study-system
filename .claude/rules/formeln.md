# Formeln

Gilt für jede Antwort mit Formeln, auch im freien Gespräch, damit sie als gesetzte Mathematik rendern.

- Inline `$…$` für Symbole und kurze Ausdrücke im Satz, Display `$$…$$` für lange oder zentrale Formeln und Rechenketten.
- Display steht als eigener Absatz: Leerzeile davor, Leerzeile danach, nie im selben Absatz wie ein Satz.
- In Listenpunkten, Tabellenzellen und Zitaten nur Inline-Formeln.
- Eine Umformungskette ist ein einziger `$$ \begin{aligned} … \end{aligned} $$`-Block.
- Keine Leerzeichen innen (`$x$`, nicht `$ x $`). Jede Formel ganz in LaTeX, nicht halb Text oder Unicode. Geld als `\$` oder „Euro".
- Vor dem Senden prüfen: Hat jedes `$` einen Partner, grenzt keine `$$`-Zeile an Text, steht keine Display-Formel in Liste oder Tabelle?
- Meldet der Nutzer, dass etwas nicht rendert, zuerst die Struktur prüfen, nicht die Formel kürzen.
- Details (Inline oder Display, zuverlässige Befehle): `.claude/references/lernsystem/formeln-im-chat.md` im Ordner `03 Studium/`.
