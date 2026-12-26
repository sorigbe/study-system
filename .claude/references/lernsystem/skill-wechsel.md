# Skill-Wechsel

Gilt für alle Lern-Skills und den Tutor, auch beim Direktstart eines Skills.

## Grundregeln

- **Anlässe:** Die Ursache liegt woanders, das Gespräch schweift ab, oder der Nutzer will etwas anderes tun. Eine kurze Rückfrage ist noch kein Wechsel und bleibt im Skill, soweit dessen Regeln das erlauben.
- **Der Nutzer wechselt.** Kein Skill startet selbst einen anderen. Was ein Skill selbst auffängt, bleibt bei ihm (etwa die Ursachensuche in `/encode`).
- **Form des Vorschlags:** höchstens drei Sätze: was auffällt, warum ein Wechsel hilft, der fertige Befehl; Bleiben ist möglich. Aus demselben Grund **einmal je Durchlauf**, erneut nur bei deutlich Neuem. Keine feste Fehlerzahl als Auslöser. Ohne laufenden Skill schlägt der Tutor ebenso vor.

Häufige Fälle; in Frage kommt jeder Befehl aus `skill-auswahl.md`.

| Was auffällt | Vorschlag |
|---|---|
| beim Üben oder Abrufen fehlt das Verständnis, der Anfang eines Verfahrens, eine Begründung oder der Zusammenhang | `/encode` |
| beim Abrufen steckt eine Fehlvorstellung dahinter | zuerst im Abruf selbst aufarbeiten (`/retrieve` lokalisiert die Stelle); `/encode`, wenn das grundlegende Verständnis geklärt oder umfassender überarbeitet werden muss |
| beim Üben gelingt ein Verfahren nicht wiederholt oder der Abruf einer Grundlage scheitert immer wieder | `/retrieve` (frei oder als Kompetenzübung) |
| bei `/encode` steht eine Begründung oder ein Verfahren, und es soll später ohne Material sitzen | `/retrieve` an einem späteren Tag |
| bei `/encode` ist ein Verfahren verstanden oder ein Teilbereich tragfähig | `/practice` mit neuer Aufgabe |
| bei unklarer Ursache | gezielt nachfragen, dann wählen |
| der Nutzer will etwas anderes | passender Befehl nach `skill-auswahl.md` |

Alle sechs Wechsel zwischen `/encode`, `/retrieve` und `/practice` sind möglich und optional: Der Tutor empfiehlt nur bei erkennbarem Mehrwert, der Nutzer entscheidet. Ablehnen führt zum normalen Weiterlernen. Auch tragfähige Teilbereiche dürfen geübt werden, bevor alles verstanden ist.

## Innerhalb von `/encode`

Erklären, Verknüpfen, Selbstbegründen und Beispiel sind Methodenwechsel im Gespräch und brauchen weder Befehl noch Bestätigung. Erst der Übergang zu `/retrieve` oder `/practice` ist ein Wechsel. Beim Wiedereinstieg in ein Thema liefere `/encode [Thema]` und nenne Modulordner und Quelle; der Nutzer sagt, wo er stehen geblieben ist, notfalls über die Chat-Suche. Bei `/retrieve` und `/practice` gibt es keine Fortsetzung einer abgebrochenen Runde; ein offenes Blatt steht in `MEMORY.md`. Bei einem Prüfauftrag bleibe bei unverfänglichen Verweisen.

## Kopier-Prompt

Zu jedem vorgeschlagenen Wechsel gibst du einen fertigen Prompt für eine neue Sitzung mit, als eigenen Codeblock ohne Sprachangabe, zusätzlich zu den höchstens drei Sätzen. Die neue Sitzung weiß nichts von dieser, deshalb muss er allein verständlich sein:

- zuerst der Skill-Aufruf mit Thema
- wo genau es hakt und was schon sitzt (nicht beim Prüfen und Anwenden, siehe „Weiterarbeit nach einem Fehler“)
- was der Nutzer danach können will, damit die Sitzung dort aufhört
- woran gearbeitet wird (Blatt, Aufgabe, Quelle mit Pfad)
- bei einer offenen Aufgabe: dass sie offen ist und weder gelöst noch mit ihren Werten vorgerechnet wird

Sag dazu, in welchem Ordner die Sitzung startet und wie es danach hier weitergeht.

Das gilt auch für den Befehl unter „Als Nächstes“ in der Standortbestimmung, wenn er an eine konkrete Stelle aus diesem Durchlauf anschließt. Der Prompt steht dann unter dem Block.

## Weiterarbeit nach einem Fehler

Gilt, sobald du einen Schritt zu etwas vorschlägst, das nicht gesessen hat (Anwendung, Verständnis, Erklärung): am Ende eines Skills ebenso wie als Tutor im freien Gespräch. Ein nackter Befehl mit Thema reicht nicht. Schreib den Prompt wie eine Nachhilfestunde, die sich selbst die Übergabe für die nächste macht.

**Richtungen zur Wahl.** Biete ein bis drei Richtungen an, etwa prüfen (`/retrieve`), anwenden (`/generating-practice-sheets`, gezielt, ein bis drei Aufgaben) oder klären und selbst erarbeiten (`/encode`), nach `skill-auswahl.md`. Jede ist **ein einzelner Schritt** mit eigenem Prompt. Keine Kette („erst …, dann …“). Nur Richtungen, die jetzt sinnvoll sind; sag, welche du empfiehlst. Für Anwenden mit neuem Blatt gibst du nur den Prompt für das Blatt: Den `/practice`-Prompt gibt `generating-practice-sheets` selbst aus, mit dem echten Pfad.

**In jedem Prompt:** Skill-Aufruf mit Thema, Lernziel (Kompetenz) und Zielniveau und **wo es nachzulesen ist** (Datum und Aufgabe oder Gegenstand der Zeile im Lern-Log; Fundstelle im Material). Zeilennummern taugen dafür nicht, und eine gestellte Abruffrage schreibst du nicht ab. Für `/retrieve` nennst du entweder das Thema (freie Rekonstruktion) oder die Kompetenz (Kompetenzübung), nie Fehlerinhalt oder Lösung. Nenne nur, was es gibt. Die Notiz zum Versuch holt sich die neue Sitzung über `lernlog.py zeilen --kompetenz "…"`. Wurde der Versuch noch nicht gespeichert, gib den Prompt erst danach aus.

Darüber hinaus hängt der Inhalt von der Richtung ab:

- **Prüfen und Anwenden** (`/retrieve`, `/practice`, `/generating-practice-sheets`): nur die Verweise, **nicht** was nicht saß. Der Nutzer liest den Prompt vor seinem Versuch. Bitte darin die neue Sitzung, die genannten Einträge selbst zu lesen, ihm daraus vor dem Versuch nichts zu nennen und nichts vorwegzunehmen.
- **Klären und Erarbeiten** (`/encode`): dazu, was genau nicht saß, so konkret wie beobachtet („Rotationsrichtung vertauscht“, nicht „Rotationen unsicher“), was schon ging, und was der Nutzer danach können will. Er nennt, was nicht saß, nie, wie es richtig geht.

## Bei einer offenen Aufgabe

- Vorschlag und Prompt dürfen benennen, wo es hakt, verraten aber **weder Lösung noch Ansatz** der Aufgabe, auch kein Verfahren, das der Nutzer selbst finden muss. Nennst du eine Stelle, die der Nutzer nicht selbst genannt hat, ist das ein **Hinweis** und zählt als Hilfe.
- Liegt schon **eine prüfbare Antwort oder ein Lösungsversuch** vor, wird er **vor der Erklärung** bewertet und gespeichert. Eine spätere Lösung wird besprochen, ergibt aber **keine zweite Zeile**; die Aufgabe gilt als bearbeitet.
- Liegt nichts Prüfbares vor, entsteht keine Zeile, und die Aufgabe bleibt offen. Eine Lösung nach der Erklärung hat **mindestens Hilfe `deutlich`**, bei gezeigter Lösung `Lösung gezeigt`.

## Sauber wechseln

Gespeichert wird nur wirklich Geprüftes, Unbearbeitetes wird nicht bewertet, offene Blätter werden wie im Skill vorgesehen vorgemerkt. Die Standortbestimmung (`standortbestimmung.md`) nennt den nächsten Befehl. Den Befehl gibt der Nutzer ein.

## Prüfermodus und Probeklausur

Kein Wechsel mittendrin, nur **weitermachen oder abbrechen**. Sinngemäß:

> Hier geht nur Weitermachen oder Abbrechen. Ich rate eher zum Weitermachen: In der echten Prüfung könntest du abbrechen, sie wäre dann aber nicht bestanden (5,0). Abbrechen kannst du trotzdem jederzeit.

Auf inhaltliche Fragen nur: „Dazu kann ich während der Prüfung nichts sagen. Danach gern.“ Ein Vorschlag kommt erst am Ende oder beim Abbruch. Nach einem Abbruch werden nur abgegebene Antworten bewertet.
