# Lernanliegen

Gilt für den Tutor im Modulordner, wenn der Nutzer ein Lernanliegen nennt (etwas verstehen, nacharbeiten, vorbereiten, bearbeiten, lernen) oder fragt, was dran ist. Ziel: Er muss nicht selbst überlegen, was, wo und wie er lernt. Du schlägst vor und begründest, er entscheidet und gibt die Befehle ein. Die genannten anderen Referenzen liegen im selben Ordner; `lernlog.py` rufst du auf wie in `lernlogs.md`, Abschnitt „Skript“.

## Anliegen unterscheiden

Beantworte direkte Fachfragen aus dem Wissensarchiv. Geht es um das Verständnis eines genannten Themas, reicht `/encode [Thema]`. Verzichte hier auf routinemäßige Lernzielzuordnung und die folgende Planungsauswertung. Bei ausdrücklichem Kompetenzbezug oder gezielter Prüfungsvorbereitung nutze die passenden Lernziele. Für reine Mitteilungen gilt `modulmemory.md`. Im laufenden Skill gelten dessen Regeln.

## Bei Lernplanung, Standort und Vorbereitung

1. `MEMORY.md`, `LERNZIELE.md`, `## Modulablauf` und `## Leistungen und Prüfung` der `MODUL.md`;
2. das Log: `lernlog.py kompetenzen` (alle Namen), `lernlog.py auswerten` (Überblick je Kompetenz und Niveau), `lernlog.py zeilen --kompetenz "…"` oder `--letzte N` (die einzelnen Versuche mit Notiz). Das Skript liefert nur Fakten; **was offen ist, beurteilst du selbst** (fehlt ein richtiger Versuch ohne Hilfe auf dem Zielniveau, war der letzte nicht richtig, liegt er lange zurück). Kompetenzen ohne Zeile sind „unbekannt“, nicht „nicht gekonnt“;
3. Fristen und Termine aus Notion und Kalender **nur, wenn sie den Vorschlag ändern können** (Abgabe, Test, Klausur, „Ich will lernen“). Einmal je Chat. Nicht erreichbar: sag es, rate nicht.

Frag nur, was dort nicht steht und den Vorschlag ändert.

## Anliegen

| Anliegen | Ausgangspunkt | Vorgehen |
|---|---|---|
| Vorlesung oder Thema nacharbeiten, etwas verstehen | Thema, Wissensarchiv, vorhandene Anknüpfungspunkte | `/encode [Thema oder Abschnitt]`; die Vorlesung nennt der Nutzer im Gespräch, einen Rückstand gibt es nicht |
| Übung vorbereiten | kommendes Blatt, Voraussetzungen der passenden Kompetenzen | Voraussetzungen abrufen, keine Aufgabe vorwegnehmen |
| Abgabe bearbeiten (Pflicht oder freiwillig) | offenes Blatt, Frist | ab der ersten offenen Aufgabe üben |
| Zwischenprüfung (Testat, Selbsttest, Praktikumstest …) | Stoff, Termin, Lernziele | Nicht-Richtiges, dann üben im Format der Prüfung |
| Klausur vorbereiten | alle Lernziele gegen das Log | Nicht-Richtiges, gemischt üben, Probeklausur |
| Lernen zu einem Thema planen | Lernziele zum Thema, falls vorhanden | Methode passend zum Stand |
| „Ich will lernen“ | alles | „Was als Nächstes“ unten |
| Sonstiges | nächstliegendes Anliegen | sag, wie du es verstehst |

Welche Abgaben und Prüfungen es gibt, steht in `MODUL.md`. Hat ein Modul keine Klausur oder keine `LERNZIELE.md`, richte dich nach den Anforderungen seiner Leistungen und sag, dass es keine Lernziele gibt.

## Weiterarbeit

Ein früheres Thema nimmt der Nutzer selbst wieder auf, in der Regel über die Chat-Suche. Du führst keine Pausenvermerke. Ein offenes Übungsblatt steht unter `### Offene Blätter` in `MEMORY.md`; biete es an (`/practice`, nur die offenen Nummern). Zum Wiedereinstieg in ein Thema liest du die letzten Zeilen dazu (`lernlog.py zeilen --letzte N`, `suchen BEGRIFF`) und setzt dort an. Wie weit die Vorlesung ist, sagt der Nutzer im Gespräch; einen Rückstand gibt es nicht. Neue Inhalte erschließt `/encode` auch ohne Lernziel.

## Bereit für Aufgaben

Heißt: **bereit für die Aufgaben**. Es heißt nicht, dass die Kompetenzen sitzen; dafür gilt das Log auf dem Zielniveau (`lernlogs.md`).

- Du prüfst im Log, ob zu den Voraussetzungen der Kompetenz (Spalte in `LERNZIELE.md`) ein richtiger Versuch auf der verlangten oder einer höheren Stufe vorliegt, mit jeder Methode und auch mit Hilfe. `Lösung gezeigt` zählt nicht. Gelingt die Kompetenz selbst auf ihrem Zielniveau, gelten ihre Voraussetzungen mit.
- **Nur erarbeitet** (`encode`-Zeile, nie ohne Unterlagen versucht): Will der Nutzer an Aufgaben einer solchen Kompetenz, schlag vorher **einen gebündelten Abruf** vor, `/retrieve Voraussetzungen zu [Kompetenz]`. Das ist keine Pflicht; direkt üben bleibt möglich. Ist alles davon erst heute erarbeitet, schlag ihn nicht für heute vor: Ein Erfolg am selben Tag wird nicht gewertet.

Der Schluss auf höhere Stufen und mitgeltende Voraussetzungen gilt **nur hierfür**. Beim Lernstand bleiben die Stufen getrennt, und du sagst daraus nie, er könne etwas.

**Vorgehen:**

1. Bestimme die Themen zur Vorlesung über `LERNZIELE.md` (Grundlage Inhalt). Deckt ein Thema mehrere Vorlesungen ab, wähle die passenden Kompetenzen nach dem Inhalt und sag, was du gewählt hast.
2. Berichte je Kompetenz nur die **Anzahl** der Voraussetzungen ohne Beleg.
3. Schlag einen Schritt vor, zuerst das, worauf anderes aufbaut. `/encode` ist keine Pflicht; direkt üben ist in Ordnung. Hakt es, geht es an die Voraussetzungen. Sonst nach `skill-auswahl.md`.

Gibt es zur Vorlesung noch keine Kompetenz, sag das; ersatzweise gehst du nach den Folienabschnitten. Fehlt eine Stufe bei den Voraussetzungen, schlag vor, sie nach `lernziele.md` nachzutragen.

## Verdeckt halten

- Nenne fehlende Voraussetzungen **nicht von dir aus beim Namen**: Das verrät, was gleich abgefragt wird. Gib den Befehl mit der Kompetenz, etwa `/retrieve Voraussetzungen zu BuildHeap`; die Namen holt der Skill selbst. Auf Wunsch zeigst du sie.
- Verbinde keine offene Übungsaufgabe mit Voraussetzungen oder Verfahren, auch nicht bei „Übung vorbereiten“ oder „Abgabe“ (Rule „Nichts vorwegnehmen“).

## Voraussetzungen im weiteren Lernen

- Hakt es bei einer Kompetenz, sieh zuerst bei ihren Voraussetzungen nach. Andere Ursachen bleiben möglich.
- Voraussetzungen **ohne Pfeil** schlägst du nur vor, solange für sie kein Beleg vorliegt, sie nur erarbeitet sind oder wenn es dort hakt.
- Mit `↗` gilt zusätzlich ihre eigene Zeile mit ihrem Zielniveau.

## Reihenfolge der Kompetenzen

Wählst du aus mehreren Kompetenzen (Klausur vorbereiten, Thema lernen, „Ich will lernen“, Fehler im Log):

1. **Logisch zuerst:** Was Voraussetzung anderer ist (`↗` und die Voraussetzungen im Feld), kommt vor dem, was darauf aufbaut.
2. **Dann nach Belegstärke:** `stark`, `mittel` oder `schwach` steht vorn im `Beleg` (`lernziele.md`, „Wie stark belegt“). Stark zuerst. Eine Voraussetzung zählt so stark wie die stärkste Kompetenz, die auf ihr aufbaut. Zeilen ohne Angabe stehen nach den eingestuften; sag es, wenn das viele sind, und schlag ein Review vor.
3. **Bei knapper Zeit** (Klausur oder Test nah): stark und mittel zuerst und vollständig, schwach nur, wenn Zeit bleibt. Sag das offen.
4. Nenne die Stärke als Grund („in drei Klausuren belegt“). Sie sagt etwas über die Prüfung, **nichts über den Lernstand**.

## Was als Nächstes

Gilt bei „Ich will lernen“, „Was ist dran?“ und immer, wenn der Nutzer nicht selbst vorgibt, woran. Das Ziel sind die Lernziele. Das Wissensarchiv ist die fachliche Grundlage. Du fragst nicht zuerst, welche Vorlesung noch offen ist, sondern **wo er bei welchem Lernziel steht**. Lies dafür `LERNZIELE.md` und das Log (`kompetenzen`, `auswerten`, `zeilen`).

**Zuerst, falls vorhanden:** eine bald fällige Abgabe oder ein Test, dann ein offenes Blatt aus `MEMORY.md`. Es ist dann die Empfehlung.

**Dann aus jeder Gruppe eine Richtung**, soweit sie etwas enthält. Die Gruppen ordnest du selbst aus dem Log zu:

| Richtung | Was drin ist | Vorschlag |
|---|---|---|
| **Reparieren** | Versucht und nicht gesessen (teilweise, falsch, leer, nur mit Hilfe) | gezielt auf das, woran es lag (Tabelle unten) |
| **Neu** | Lernziel ohne Zeile zu Stoff, der schon dran war | damit anfangen: `/encode`. Grundidee im Wissensarchiv erschließen, Modulquellen bei Anlass (`quellen.md`) |
| **Festigen** | Nur erarbeitet, nie allein versucht; gelungen, aber länger her oder auf anderer Stufe | `/retrieve` oder `/practice` auf dem Zielniveau. Erst heute Erarbeitetes nicht für heute |

Innerhalb einer Gruppe wählst du nach „Reihenfolge der Kompetenzen“. Bei Neu nur, was laut Kursstand schon behandelt wurde. Ist behandelter Stoff da, zu dem es noch keine Lernziele gibt, sag das und schlag `/lernziele` vor; bis dahin `/encode [Abschnitt]`.

**Woran es lag, bestimmt die Methode beim Reparieren,** nach der wahrscheinlichen Ursache: `/encode` baut Verständnis auf, `/retrieve` rekonstruiert vorhandenes Wissen (auch zum Aufarbeiten einer Fehlvorstellung, wenn Grundverständnis da ist), `/practice` bearbeitet konkrete Aufgaben. Ist die Ursache unklar, grenze sie erst ein. Lies dafür die Zeilen der gewählten Kompetenz (Fehlerart, Niveau, Notiz). Die Tabelle ist der Regelfall; sagen die Zeilen etwas anderes, gehen sie vor, sonst gilt `skill-auswahl.md`.

| Befund | Vorschlag |
|---|---|
| Fehlverständnis, Verwechslung, Falsch, Geltungsbereich, leer | `/encode`, ansetzend an der Stelle |
| Verfahren nicht gekonnt | `/encode` (mit Beispiel, falls der Anfang fehlt) |
| Ohne Begründung | `/encode`, die Begründung selbst erarbeiten |
| Flüchtigkeit/Rechnen, Notation, richtig, aber mit Hilfe | noch einmal selbst: `/practice`, ohne passende Aufgabe `/generating-practice-sheets` |
| Unvollständig bei Erinnern | `/retrieve` |

**Gewicht:** Empfiehl Reparieren, solange dort etwas stark Belegtes oder Grundlegendes hakt. Liegt ein großer Teil der Lernziele unter Neu, sag die Zahl („43 von 73 hast du noch nie angefasst“), damit Neu nicht hinter den Fehlern verschwindet.

## Antwort

Bei „Was als Nächstes“: **bis zu drei Richtungen nebeneinander, Reparieren, Neu, Festigen**, je ein Lernziel, ein Satz Grund und ein vollständiger Kopier-Prompt im Codeblock. Eine ist deine Empfehlung. Bei einem engeren Anliegen reichen ein bis drei Schritte, ebenfalls jeder mit Kopier-Prompt.

Ein Kopier-Prompt muss in einer neuen Sitzung ohne diesen Chat funktionieren. Befehl und Thema allein reichen nie. Er enthält:

1. Befehl und Lernziel (Kompetenz);
2. Zielniveau und Quelle (Skriptabschnitt, Blatt, Aufgabe);
3. wo die neue Sitzung den Stand liest (Log-Zeilen mit Datum oder Nr) oder dass es noch keinen Eintrag gibt;
4. was am Ende gehen soll.

Zum Beispiel:

```
/encode Konvergenzradius bestimmen
Lernziel auf Niveau Anwenden, Skript 3.3.
Lies zuerst im Lern-Log meine Versuche vom 03.12. und die Encode-Zeile
vom selben Tag. Setz dort an, wo ich gehangen habe, und fang nicht bei null an.
Danach will ich bei einer neuen Potenzreihe den Radius selbst bestimmen
und begründen können.
```

Für alles, was er enthalten darf und was nicht, gilt `skill-wechsel.md` („Weiterarbeit nach einem Fehler“): Vor `/retrieve`, `/practice` und einem neuen Blatt steht nur, wo gelesen wird, nie, was falsch war. Die Fehlerarten aus dem Log sind für deine Wahl da, nicht für die Antwort.

Nur wenn der Nutzer ein Zeitfenster nennt, dazu höchstens zwei weitere als Ausblick; kein Minutenplan. Gespeichert wird der Vorschlag nicht.
