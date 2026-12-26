# Lernziele

Gilt für den Tutor im Modulordner: **vor dem Ableiten oder Ändern eines Lernziels** lesen; den Ablauf führt der Skill `lernziele`. Die Datei legt fest, wie Lernziele entstehen, wie `LERNZIELE.md` aufgebaut ist und wann sie sich ändert. Die genannten anderen Referenzen liegen im selben Ordner; `lernlog.py` rufst du auf wie in `lernlogs.md`, Abschnitt „Skript“. Alle Zahlen und Grenzen hier sind Festlegungen des Systems, keine Vorgabe aus der Forschung.

**Zweck ist die Klausurvorbereitung.** Der Nutzer will am Ende des Semesters bestmöglich vorbereitet sein. In `LERNZIELE.md` steht deshalb nur, was **belegbar geprüft wird**. Je **Thema** gibt es eine Tabelle mit **Kompetenzen:** was er können muss, überprüfbar formuliert. Eine Vorlesung enthält mehr, als geprüft wird; was ohne Beleg ist, kommt nicht hinein, auch wenn es gelehrt wurde. Ziel ist der **Kern**, nicht der ganze Stoff: Was in Klausuren und Übungen verlangt wird, zeigt, was vermittelt werden soll (siehe „Wie stark belegt“). Die Datei enthält **keinen Lernstand**; der steht im Lern-Log. Du leitest ab, der Nutzer bestätigt oder passt an.

## Anlass und Grenzen

- **Anlässe:** zur Vorlesung ist Übungsmaterial da; ein neues Testat, eine neue Altklausur oder ein neuer Klausurhinweis; ein Anlass aus „Ändern“; sein Wunsch.
- **Erst der Beleg, dann die Ziele:** Zu Stoff, zu dem es weder eine Aufgabe noch einen von ihm als ausreichend bestätigten Klausurhinweis gibt, formulierst du nichts (außer er verlangt es, siehe „Eigener Anspruch“). Sag das und nenne, worauf du wartest. Gelernt werden darf trotzdem.
- **Nie während eines Versuchs ohne Hilfe** (laufende Frage oder Aufgabe, Prüfermodus, Probeklausur, freier Abruf).
- Ein laufender Lern-Skill wird dafür nicht unterbrochen. Seine Standortbestimmung darf darauf hinweisen (`standortbestimmung.md`); abgeleitet wird danach im selben Chat, wenn der Nutzer will.
- Abgeleitet wird nur in einer Sitzung im Modulordner.
- Die Ziele **wachsen Woche für Woche**. Keine Ziele auf Vorrat.

## Ableiten

### 1. Lesen

1. `MEMORY.md` (Kursstand, Klausurhinweise), `LERNZIELE.md` falls vorhanden, die Namen im Log (`lernlog.py kompetenzen`);
2. die Dateiliste des Modulordners;
3. Altklausuren, Tests und Testate, Übungs- und Hausaufgabenblätter: sie bestimmen, **was** gekonnt werden muss und auf welchem **Niveau**;
4. Vorlesung und Skript zum Thema: für Begriffe, Notation und Voraussetzungen. Bei Abweichungen gilt dieses Semester.

Lies nur die passenden Teile, aber sieh **alle** Altklausuren auf das Thema durch. Was du nicht gelesen hast oder nicht lesen konntest, nennst du. Das Wissensarchiv hilft beim Verstehen, ist aber kein Beleg. **Von KI erzeugtes Material ist nie ein Beleg,** auch nicht aus den Ordnern `20` bis `22`.

### 2. Was ein Beleg ist

Belege sind **Aufgaben**. Nach Stärke:

| Rang | Beleg | im Feld `Beleg` etwa |
|---|---|---|
| 1 | Aufgabe einer Altklausur | `Klausur 2023-08 A2.2`, `Klausur WS 24/25 A6b` |
| 2 | Aufgabe eines Tests oder Testats (nicht in jedem Modul) | `Testat 1, A2a` |
| 3 | Aufgabe eines Übungs-, Präsenz- oder Heimübungsblatts, auch eine ähnliche | `ÜB 05, A2`, `PÜ 09 A1c` |

- **Lesbar benennen:** Eine Klausur steht mit Datum oder Semester da, passend zum Dateinamen, nicht mit Kürzeln wie `K23`. Bei mehreren Klausuren im selben Zeitraum kommt die Nummer dazu (`Klausur-02 WS 24/25 A1`).
- **Rangfolge:** Der stärkste vorhandene Beleg bestimmt Niveau und Formulierung und steht im Feld vorn. Gibt es keine stärkere Art, gilt die nächste. Auch eine Zeile, die nur eine Übung belegt, bleibt.
- **Klausurhinweise sind keine Belege.** Sie ergänzen einen: `ÜB 05, A2; Klausurhinweis (VL 01.12.)`. **Allein** trägt ein Hinweis eine Zeile nur, wenn der Nutzer bestätigt hat, dass er ausreicht, etwa weil etwas sicher drankommt und sich keine passende Aufgabe findet: `nur Hinweis (VL 01.12.), bestätigt`. Frag danach, statt es anzunehmen.
- Ein Hinweis zählt nur, wenn er in der `MEMORY.md` des Moduls steht. Du erschließt keinen. „Alles ist relevant“ ist eine Standardauskunft und trägt keine Zeile.
- Ein Hinweis kann die Rangfolge ändern, weitere Quellen zulassen (etwa Skriptbeispiele, dann nach den Übungen) oder ausschließen. Das gilt dann für dieses Modul.
- Etwas, das nur auf Folien oder im Skript steht, ist **kein** Beleg. Dein Allgemeinwissen auch nicht.
- Zum passenden Stoff gibt es Übung und Klausuren, aber keine Aufgabe dazu: Das spricht dafür, dass es nicht klausurrelevant ist. Es bekommt keine Zeile.
- Punkte zählst du nicht und führst keine Häufigkeitsstatistik. Ob dieselbe Leistung über mehrere Klausuren wiederkehrt, brauchst du für „Wie stark belegt“.
- Kommt etwas aus alten Klausuren in diesem Semester nicht mehr vor, zeig das; der Nutzer entscheidet.

### 3. Welches Niveau

Welche Stufe **eine** Aufgabe verlangt, bestimmst du nach `niveau-kriterien.md`. Die Aufgabe entscheidet, nicht das Verb in ihr.

- Verlangen Aufgaben zum selben Inhalt **verschiedene Leistungen** (etwa eine Definition angeben und mit ihr einen Nachweis führen), sind das zwei Kompetenzen, jede mit ihrem Niveau und Beleg. Man übt sie verschieden.
- Verlangen Aufgaben **dieselbe Leistung** verschieden anspruchsvoll, gilt eine Zeile. Was Klausurhinweise zum Gewicht der Quellen sagen, geht vor. Sonst:

| Fall | Regel |
|---|---|
| eine schwächere Quelle verlangt mehr als eine stärkere | die stärkere bestimmt die Stufe, zeig den Unterschied |
| Aufgaben der stärksten Art verlangen Verschiedenes | die höchste Stufe, die **mehrfach** vorkommt; eine nur einmal vorkommende höhere zeigst du, der Nutzer entscheidet |
| nur eine Aufgabe der stärksten Art | sie gilt; sag, dass es nur eine ist |
| nur ein bestätigter Hinweis | Stufe aus seinem Wortlaut; ist sie unklar, frag |

### 4. Zeilen bilden

- **Thema:** zusammengehörender Stoff, nicht je Vorlesung. Kapitel und Termine sind nur Hinweise. Bei mehr als etwa sechs Zeilen prüfst du eine Teilung (keine harte Grenze).
- **Kompetenz:** beginnt mit **„Ich kann …“** und sagt, was in der Aufgabe zu tun ist, so konkret, dass sich daraus eine neue Aufgabe stellen lässt. Eine Zeile, eine Stufe. Teilschritte derselben Aufgabe bekommen keine eigene Zeile.
- **Voraussetzungen:** was man braucht, um die Kompetenz auf dieser Stufe zu zeigen (Begriffe, Definitionen, Formeln, Sätze, Teilverfahren). Hakt es beim Üben, wird zuerst hier gesucht. Nichts Nennenswertes: `–`. Form unter „Voraussetzungen“.
- Mehrere Fundstellen im `Beleg` trennt ein Semikolon, die stärkste zuerst.

### 5. Wie stark belegt

Die Rangfolge aus „Was ein Beleg ist“ sagt, **welche** Aufgabe Niveau und Formulierung bestimmt. Die **Stärke** sagt, **wie sicher** die Leistung geprüft wird. Beides ist getrennt. Was **gar nicht belegt** ist (keine Aufgabe, kein bestätigter Hinweis), bekommt keine Zeile. Sonst gibt es **stark**, **mittel** und **schwach**. Das sind Richtwerte zum Abwägen, keine Rechnung; du nennst den Grund in einem Satz.

Was die Stärke bestimmt:

- **Art:** Eine Klausur oder ein Test zeigt, dass es einmal geprüft wurde, und ist darum grundsätzlich stärker als eine Übungsaufgabe.
- **Zahl:** Mehrere Klausuren, Tests oder Aufgaben, die dieselbe Leistung verlangen, wiegen mehr als eine.
- **Aktualität:** Übungsaufgaben aus diesem Semester sind aktuell. Eine Klausur wiegt weniger, je älter sie ist. Das gilt besonders, wenn die `MEMORY.md` einen anderen Prüfer oder ein anderes Format nennt.
- **Hinweis:** Ein bestätigter Hinweis ist stark.
- **Ohne Klausur und Test im Modul** sind Übungsaufgaben der stärkste vorhandene Beleg und werden so gewichtet, wie sonst Klausuren: mehrere Aufgaben stark, eine mittel.

Richtwerte, wenn es Klausuren oder Tests gibt:

| Stärke | etwa |
|---|---|
| **stark** | in mehreren Klausuren; in einem Test oder Testat; in einer Klausur **und** in Übungen; in mehreren Übungsaufgaben dieses Semesters **und** einer Klausur; ein bestätigter Hinweis |
| **mittel** | in einer einzelnen Klausur; in mehreren Übungsaufgaben dieses Semesters ohne Klausur |
| **schwach** | in einer einzelnen Übungsaufgabe; in einer einzelnen sehr alten Klausur, besonders bei Prüferwechsel |

- Die Stärke gewichtet, sie streicht nicht: Auch schwach Belegtes schlägst du vor. Ob es wegbleibt, entscheidet der Nutzer.
- Sie steht vorn im `Beleg`: `stark: Klausur 2023-08 A2.2; ÜB 05, A2`. Nenne dafür alle Fundstellen und bestimme die Stärke bei jedem neuen Beleg neu.

**Übung und Klausur** stehen verschieden zueinander; das kann je Modul und Thema anders sein und sich ändern. Prüf es am Material, statt es anzunehmen:

- **Übung entspricht der Klausur:** Sie verlangt dieselbe Leistung und zählt als Beleg derselben Zeile.
- **Übung bereitet vor:** Die Klausur fragt anders oder höher. Was in der Übung nur auf eine Klausurleistung hinarbeitet, wird deren Voraussetzung, keine eigene Zeile.

## Voraussetzungen

Jede Voraussetzung ist selbst etwas, das man auf einer bestimmten Stufe können muss. Je Eintrag `Name (Stufe)`, mehrere mit Semikolon getrennt:

`↗ deleteMin und HeapifyDown (Anwenden); BuildHeap, Startindex (Verstehen)`

- **Stufe:** was man **für diese Kompetenz** braucht, höchstens ihr Zielniveau. Sie kann niedriger sein als das Zielniveau der verwiesenen Zeile.
- **Mit `↗`:** Die Voraussetzung wird selbst belegt abgefragt und hat eine eigene Zeile. Der Name ist **genau deren Etikett**.
- **Ohne Pfeil:** Man braucht sie nur für andere Kompetenzen. Keine eigene Zeile, kein eigener Beleg.
- Der Pfeil sagt nichts darüber, ob es Einträge im Log gibt.
- Nur aufnehmen, woran man wirklich scheitern kann und was sich in einer Frage prüfen lässt.
- Gibt es zum Namen schon ein Etikett im Log oder in der Datei, verwende es **exakt**. Ein Name enthält kein Semikolon und keinen senkrechten Strich.
- Suche im **ganzen Modul**, nicht nur in der Vorlesung des Themas, wo etwas als Voraussetzung gebraucht wird, auch bevor du eine Zeile streichst.
- Namen und Stufen schlägst du selbst vor, der Nutzer bestätigt.
- Einträge ohne Stufe (ältere Form) bleiben lesbar, sind nur ein ungenauer Beleg.

## Nichts verraten

Müsste der Nutzer bei einer **offenen Uni-Aufgabe** das Verfahren selbst finden, verbinden **weder Tabelle noch Begründung** diese Aufgabe mit dem Verfahren, auch nicht über „Voraussetzungen“. Nimm eine andere Fundstelle; gibt es keine, schreib `Aufgabe wird nachgetragen` und trag den genauen Beleg später nach. Nennt die Aufgabe das Verfahren selbst, darfst du sie nennen. Dasselbe gilt für noch nicht bearbeitete Altklausuren. Im Zweifel gilt eine Aufgabe als offen. Lösungen darfst du zum Einordnen lesen, aber nicht zeigen. **Grenze:** Schon eine neue Zeile kann ahnen lassen, was auf dem Blatt vorkommt.

## Vorschlagen und Speichern

### Was du zeigst

Die Änderungen sind **durchnummeriert**, damit jede einzeln annehmbar ist. Je Thema, die stark belegten Zeilen zuerst:

- Name, mit „neu“ oder „Ergänzung“;
- Grundlage Inhalt;
- die Tabelle mit Kompetenz, Zielniveau, Voraussetzungen, Beleg, **im Chat ohne die Spalte `Etikett`** (gespeichert wird sie immer);
- kurz **„Unsicher“:** was unsicher ist, Abweichungen zwischen Quellen, nicht Gelesenes.

Um die Etiketten muss sich der Nutzer nicht kümmern. Erwähne eines nur bei Unsicherheit. Am Ende steht eine kurze **Aufgabenliste** zum neuen Material: welche Aufgabe zu welcher Zeile gehört, welche keine bekommt und warum, was nicht gelesen wurde. Bei offenen Aufgaben, die „Nichts verraten“ schützt, nennst du nur, dass sie berücksichtigt sind.

### Das Ja

- **Ohne klares Ja nichts speichern.** Die Skills arbeiten dann wie ohne Lernziel.
- Gespeichert wird **genau das Angenommene**, so wie gezeigt, dazu die Etiketten. Ein Ja zu einem Punkt gilt nicht für die anderen; was er nicht beantwortet hat, fragst du nach.
- Will der Nutzer etwas ändern, zeig die geänderte Stelle und frag erneut. „Ändere X und trag es ein“ ist schon das Ja.
- Nach dem Schreiben lässt du `lernlog.py pruefen-lernziele` laufen. Meldet er etwas, berichtigst du nur den Aufbau. Änderte sich dabei etwas am Inhalt, braucht es ein neues Ja.

### Wenn der Nutzer es anders will

- **Eigener Anspruch** (er will mehr, als belegt ist) ersetzt nie einen Beleg:
  - Höheres Niveau zu belegtem Inhalt: **neue Zeile** mit demselben Etikett; die belegte bleibt unverändert. Beleg: `eigener Anspruch; Klausur 2023-08 A1c (dort Erinnern)`.
  - Zusätzlich, was es an Hinweisen oder Aufgaben gibt, steht immer mit im Feld.
  - `eigener Anspruch` allein nur, wenn es wirklich nichts davon gibt.
- **Weniger oder weglassen:** Sag klar, dass das Material mehr verlangt. Bleibt er dabei, steht `**Bewusst nicht dabei:** …` unter der Tabelle. Dort steht auch, was ein Klausurhinweis ausschließt.
- Spätere Prüfungen überschreiben das nicht. Nur wenn neues Material die Grundlage deutlich ändert, sprichst du es einmal an. Auch hier gilt „Nichts verraten“.

## Die Datei `LERNZIELE.md`

Sie liegt direkt im Modulordner und entsteht **erst mit dem ersten bestätigten Thema**; fehlt sie, ist das kein Mangel. Oben steht der Zweck-Hinweis, dann je Thema eine Überschrift `## Name` (eindeutig; neue Themen ans Ende). Das Skript liest mit, deshalb ist die Form fest. Beispiel mit erfundenen Aufgaben:

```markdown
# Lernziele

> Was für die Klausur gekonnt werden muss. Kein Lernstand; der steht im `LERN-LOG.md`. Nur der Tutor ändert diese Datei, nach deinem Ja.

## Konvergenz von Reihen

**Grundlage Inhalt:** Skript 3.1

| Kompetenz | Zielniveau | Voraussetzungen | Etikett | Beleg |
|---|---|---|---|---|
| Ich kann die Konvergenz einer Reihe definieren | Erinnern | – | Reihe, Partialsumme und Konvergenz | mittel: ÜB 05, A1; ÜB 06, A1 |
| Ich kann eine Reihe mit dem Vergleichskriterium untersuchen | Anwenden | Vergleichskriterium mit Bedingungen (Verstehen); Bekannte Vergleichsreihen (Erinnern) | Vergleichskriterium | mittel: ÜB 05, A2; ÜB 06, A3 |
| Ich kann ohne Vorgabe ein Kriterium wählen und die Wahl begründen | Analysieren | ↗ Vergleichskriterium (Anwenden); Konvergenzkriterien und ihre Bedingungen (Verstehen) | Konvergenzkriterium auswählen | schwach: ÜB 05, A3 |
```

**Form:**

- `Grundlage Inhalt` steht immer da, in einer einzigen Zeile.
- Die Tabelle hat genau diese fünf Spalten in dieser Reihenfolge und mindestens eine Zeile.
- `Zielniveau` ist genau eine der sechs Stufen aus `niveau-kriterien.md`, ohne Zusatz.
- Einen senkrechten Strich im Text einer Zelle schreibst du `\|`.
- `**Bewusst nicht dabei:** …` nur bei Bedarf.

**Etiketten** sind die Namen, unter denen Ergebnisse im Log stehen (`lernlogs.md`, „Kompetenz benennen“). Die Zuordnung zwischen Kompetenz und Etikett steht nur hier; so zählen auch alte Zeilen mit.

- Passt ein Name aus dem Log inhaltlich, übernimm ihn **exakt**. Sonst bilde einen neuen. Ein Name darf Kommas enthalten, aber **kein Semikolon und keinen senkrechten Strich**.
- **Frühere Namen:** Zelle `Gültiger Name; früher: Alter Name A; Alter Name B`. Neue Log-Zeilen bekommen nur den gültigen Namen; das Skript behandelt alle als **eine** Kompetenz. Die Logs bleiben unverändert.
- **Zusammenlegen nur bei gleichem Inhalt:** Sieh im Log nach, **was geprüft wurde** (`lernlog.py zeilen --kompetenz "Name"`, die Notizen darin zeigst du nicht), nicht nur den Namen, und frage den Nutzer, bei Unsicherheit mit Hinweis. Ein früherer Name gehört zu genau einem gültigen Namen.
- Ein **breiterer** alter Name, der mehrere Kompetenzen deckt, wird nicht zusammengelegt. Du darfst ihn beim Lernstand als ungenauen Beleg nennen.
- Derselbe gültige Name darf in zwei Zeilen stehen: gleicher Inhalt auf zwei Stufen oder dieselbe Fähigkeit in zwei Themen. Innerhalb eines Themas kommt jede Verbindung aus Etikett und Zielniveau nur einmal vor.
- Etiketten ohne Lernziel sind erlaubt.

## Ändern

**Anlässe:** neues Material oder ein neuer Klausurhinweis; beim Arbeiten fällt auf, dass etwas fehlt oder nicht passt; Wunsch des Nutzers; ein Etikett ohne Lernziel gehört zu einer Kompetenz (`lernlog.py kompetenzen` zeigt sie).

**Ergebnisse sind kein Anlass:** Eine Kompetenz wird nie leichter, weil etwas nicht gelingt. Dann passt sich der Weg dorthin an.

- **Aufmerksam sein:** Fällt dir beim Arbeiten auf, dass eine Stufe zu niedrig ist, eine Kompetenz oder eine Voraussetzung fehlt oder sich ein neues Thema ergibt, weise darauf hin und schlage es vor. Nie während eines Versuchs ohne Hilfe und so, dass nichts verraten wird.
- **Zeigen:** nur die geänderten Stellen als **vorher → nachher**, mit kurzer Begründung. Gespeichert wird wie unter „Das Ja“.
- Abgelehntes schlägst du erst wieder vor, wenn sich am Material etwas ändert. In der Datei steht kein Änderungsverlauf.

**Folgen.** Die Logs bleiben bei jeder Änderung unverändert; ein neuer Name ist kein Fehler im Log, also keine Korrektur.

| Änderung | Folge |
|---|---|
| Kompetenz anders formulieren | keine |
| Zeile ergänzen | neues Etikett, oder ein vorhandenes bei gleichem Inhalt |
| Zielniveau ändern | Ergebnisse bleiben bei ihrer Stufe; auf der neuen ist der Stand vielleicht unbekannt |
| Etikett umbenennen, gleicher Inhalt | alter Name hinter `früher:`, in allen Zeilen mit diesem Etikett |
| Kompetenz teilen | neue Namen; der alte ist breiter und wird nicht zusammengelegt |
| Kompetenzen verschiedenen Inhalts vereinen | neuer Name, nicht zusammengelegt (ein Teilerfolg zählt nicht für das Ganze) |
| falsch zusammengelegt | früheren Namen streichen, dann sind beide wieder getrennt |

Nicht zusammengelegte alte Namen bleiben als Etiketten ohne Lernziel sichtbar.

**Dateien in der alten Form** (mit Zielsatz, „Teilkompetenz“, „Dazu gehört“) werden Modul für Modul umgestellt, wenn der Nutzer es will. Zeilen ohne Beleg fallen dabei weg; wo der Inhalt gleich bleibt, bleibt das Etikett. Zeig vorher, was wegfällt.

**Nach der Klausur bleibt alles, wie es ist:** nichts streichen, ändern oder archivieren. Bei einem zweiten Versuch mit Stoff eines neuen Semesters prüfst du die Ziele daran erneut.

**Teilen, Zusammenführen, Streichen** ist erlaubt; unverändert mitwandernde Zeilen behalten ihre Etiketten. **Vor dem Streichen** nennst du die Folgen: Die Logs bleiben; Etiketten, die sonst nirgends stehen, haben dann kein Lernziel mehr; mit `früher:` zusammengelegte Namen werden wieder getrennt (außer die Angabe steht noch in einer anderen Zeile), dabei können alte nicht richtige Versuche wieder einzeln auftauchen.
