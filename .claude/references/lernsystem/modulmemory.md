# `MEMORY.md` im Modul

Gilt für `/encode`, `/retrieve`, `/practice` und den Tutor im Modulordner. `MEMORY.md` hält fest, **wie weit das Modul ist (Kursstand), was der Nutzer von Lehrenden mitbekommen hat, was er sich merken will und welche Blätter unterbrochen sind**. Was passiert ist, steht im Lern-Log (`lernlogs.md`), Regeln für Claude stehen in `CLAUDE.md`, Fachwissen im Wissensarchiv.

**Kursstand und Lernstand sind verschieden.** Der Kursstand sagt, wie weit Vorlesung und Übung im Semester sind (Folie, Aufgabe). Der Lernstand sagt, wie gut der Nutzer den Stoff kann; er steht nie in `MEMORY.md`, sondern wird aus dem Lern-Log abgelesen (`lernlogs.md`).

## Aufbau

Feste Reihenfolge. Ein leerer Abschnitt trägt seinen Platzhalter (`_Noch kein Kursstand._`, `_Noch keine Klausurhinweise._`, `_Noch keine Tipps und Quellen._`, `_Noch keine Erkenntnisse._`, `_Keine offenen Blätter._`), der beim ersten Eintrag durch Tabellenkopf und Zeile ersetzt wird und zurückkommt, wenn die letzte Zeile entfernt ist.

```markdown
### Kursstand

| Baustein | Stand | Datum |
|---|---|---|
| Vorlesung | bis VL 05, Folie 40 | 2026-11-20 |
| Übung | A1 bis A3 besprochen | 2026-11-19 |

### Klausurhinweise

| Hinweis | Quelle | Datum |
|---|---|---|
| Aufgaben zu Folgen und Reihen kommen sicher dran | VL 05 | 2026-11-20 |

### Tipps und Quellen

| Tipp | Thema | Seit |
|---|---|---|
| Bei Grenzwerten zuerst die höchste Potenz ausklammern (Prof, VL 05) | Grenzwert | 2026-11-20 |

### Erkenntnisse

| Erkenntnis | Thema | Seit |
|---|---|---|
| `git merge <branch>` holt die Änderungen immer in den aktuell ausgecheckten Branch | git merge | 2026-11-17 |

### Offene Blätter

| Blatt | Bearbeitet | Offen | Zuletzt |
|---|---|---|---|
```

## Kursstand

Wie weit jeder Baustein des Moduls ist. Die Bausteine stehen in `## Modulaufbau` der `MODUL.md` (Vorlesung, Übung, Praktikum und so weiter); `Baustein` trägt dessen Namen.

- **Eine Zeile pro Baustein, überschrieben.** Nur der aktuelle Stand zählt, ein älterer wird nicht aufgehoben.
- `Stand` in der Form, in der der Nutzer ihn nennt: Vorlesung `bis VL 05, Folie 40`, Übung `A1 bis A3 besprochen`.
- `Datum` ist der Tag des Termins, auf den sich der Stand bezieht (so sagt es der Nutzer oder die Notiz), sonst der Tag des Eintrags.
- Liegt der neue Stand **vor** dem alten, frag nach, bevor du überschreibst (anderer Baustein? Tippfehler?).
- **Entfernen:** nur auf Wunsch des Nutzers.

## Klausurhinweise

Was Lehrende zur Klausur gesagt haben: Format, Schwerpunkte, Hilfsmittel, was nicht drankommt.

- **Eintragen:** wenn der Nutzer einen Hinweis nennt. Ein Hinweis pro Zeile, so konkret, dass er ohne den Gesprächsverlauf verständlich ist.
- `Quelle` sagt, wo der Hinweis fiel (`VL 05`, `Übung`, `Mail`, `Prof`), `Datum` wann.
- Steht derselbe Hinweis schon da, ergänze nichts doppelt; widerspricht ein neuer Hinweis einem alten, zeige beide und frag, was gilt.
- **Entfernen:** nur auf Wunsch des Nutzers oder wenn er sagt, dass er überholt ist.

## Tipps und Quellen

Was von außen kommt und beim Lernen hilft: Tricks und Vorgehensweisen von Lehrenden, Bücher, Webseiten, Videos. Es sind keine Erkenntnisse (die formuliert der Nutzer selbst), deshalb ein eigener Abschnitt.

- **Eintragen:** wenn der Nutzer einen Tipp oder eine Quelle nennt, in seinen Worten, mit dem Zusatz, von wem er kam. Bei einer Quelle steht dabei, wofür sie hilft.
- `Thema` wie eine Kompetenz benannt (`lernlogs.md`, Abschnitt „Kompetenz benennen“), `–` wenn der Tipp kein einzelnes Thema betrifft. `Seit` ist das Datum des Eintrags.
- **Entfernen:** nur auf Wunsch des Nutzers.

## Erkenntnisse

Einsichten, Lösungstricks, Fallen und Merksätze **in den Worten des Nutzers**.

- **Eintragen:** wenn der Nutzer eine Erkenntnis formuliert oder eine vorgeschlagene Formulierung bestätigt. Anlässe: die Erkenntnisfrage am Ende von `/practice`, jedes „das will ich mir merken“ in einer Sitzung oder beim Tutor. Von sich aus trägt Claude nichts ein; es darf am Ende einer Sitzung eine Formulierung vorschlagen, die erst nach Bestätigung eingetragen wird.
- Leere oder triviale Antworten („nichts“, „lief gut“) werden nicht eingetragen.
- `Thema` wie eine Kompetenz benannt (`lernlogs.md`, Abschnitt „Kompetenz benennen“), `–` wenn die Erkenntnis kein einzelnes Thema betrifft. `Seit` ist das Datum des Eintrags.
- **Entfernen:** nur, wenn der Nutzer sagt, dass sie überholt ist.

## Offene Blätter

Unterbrochene Übungsblätter. Schreibt nur `/practice`: bei Abbruch eine Zeile anlegen oder aktualisieren, bei vollständigem Abschluss entfernen.

## Sprechstunde beim Tutor

Der Nutzer meldet sich nach einer Vorlesung oder Übung im Gespräch beim Tutor (Claude im Modulordner, ohne Skill): mit dem Stand von Vorlesung oder Übung, Klausurhinweisen, Tipps und Quellen oder etwas, das er sich merken will. Eine Notiz oder ein Wort wie „Update“ ist nicht nötig. Der Tutor hält es in `MEMORY.md` fest. Für Schwierigkeiten schlägt er je nach Anlass `/encode`, `/practice` oder `/retrieve` vor.

Ablauf des Tutors:

1. **Zuhören und sortieren:** Der Stand eines Bausteins gehört in den Kursstand (ist das Datum älter als das der vorhandenen Zeile, wird nicht überschrieben), Hinweise von Lehrenden zur Klausur in Klausurhinweise, Tricks, Bücher und Quellen in Tipps und Quellen, Einsichten in seinen Worten in Erkenntnisse. Mehrere Punkte in einer Aussage werden getrennt. Der **Baustein** (Vorlesung, Übung, Praktikum …) muss zu den Bausteinen im Abschnitt `## Modulaufbau` der `MODUL.md` passen; ist er nicht erkennbar, fragt der Tutor.
2. **Zeigen:** eine kurze Liste, was in welchen Abschnitt kommt (bei Kursstand mit dem alten Wert). Erst nach dem Ja des Nutzers schreiben.
3. **Fragen statt raten:** Was in keinen Abschnitt passt oder unklar formuliert ist, fragt der Tutor, bevor er etwas einträgt. Was der Nutzer nicht eingetragen haben will, bleibt draußen. Lob und Gesamteindruck („lief gut“) werden nicht gespeichert.
4. **Klären nur zum Einordnen:** Der Tutor stellt nur Fragen, die er zum Einordnen braucht. Das Vertiefen des Verständnisses ist `/encode`.

## Wer schreibt was

Was ein Thema schon hatte, steht im Lern-Log; Pausen und Fortsetzung führt niemand. Die Tabelle offener Blätter ist für Übungsblätter reserviert. Wie weit die Vorlesung ist, steht im Kursstand.

| Abschnitt | `/encode` | `/retrieve` | `/practice` | Tutor (ohne Skill) |
|---|---|---|---|---|
| Kursstand | nie | nie | nie | Sprechstunde, auf Zuruf |
| Klausurhinweise | nie | nie | nie | Sprechstunde, auf Zuruf |
| Tipps und Quellen | nie | nie | nie | Sprechstunde, auf Zuruf |
| Erkenntnisse | auf Zuruf | auf Zuruf | Erkenntnisfrage, auf Zuruf | Sprechstunde, auf Zuruf |
| Offene Blätter | nie | nie | ja | nie |

Jeder ändert nur seine Abschnitte und lässt die anderen unberührt. Sofort schreiben, sobald etwas feststeht (bei der Sprechstunde nach dem Ja des Nutzers).

**Gelesen** wird die Datei vom Tutor, von `/encode` (Einstieg und Vorwissen), `/practice` und `/study-next`.

## Ältere Dateien

Beim ersten Schreiben in eine `MEMORY.md` im alten Format:

- `### Kursstand`, `### Klausurhinweise` und `### Tipps und Quellen` fehlen: mit Platzhalter in der Reihenfolge des Aufbaus ergänzen (vor `### Erkenntnisse`).
- `### Erkenntnisse` an erster Stelle der älteren Abschnitte ergänzen. Steht in `### Offene Blätter` eine Spalte `Erkenntnis` mit Inhalt, diesen Inhalt als Erkenntnis übernehmen (Thema `–`, Seit = `Zuletzt` der Zeile) und die Spalte entfernen.
- `### Stoffstand` und `### Offene Lücken`: Sind sie leer (nur Platzhalter), entfernen. Stehen noch Einträge darin, ist das Modul noch nicht umgestellt: beide Abschnitte unberührt lassen und am Ende der Sitzung in einem Satz auf `/init-modul` (Sync) hinweisen, der solche Reste meldet; übernommen wird ihr Inhalt einmalig mit dem Nutzer.
- Stehen noch `## Study` oder `## Learning` mit Zeiger-Zeilen in der Datei, diese entfernen.
