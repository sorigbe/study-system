# Lernsystem

> **Zweck dieser Datei:** Wie das Lernen mit diesem System funktioniert: welche Phasen es kennt, wozu die Lernziele da sind, wie sich die Verantwortung zwischen dir und dem System aufteilt, was dabei dokumentiert wird und was du davon hast. `STUDY-SYSTEM.md` beschreibt das Ganze (Ebenen, Wissensarchiv) und verweist für das Lernen hierher. Diese Datei schreibt dir nicht vor, wie du ein Thema lernst, und beschreibt keine einzelnen Skills: Sie beschreibt, was das System tut und was du davon erwarten kannst.
>
> **Pflege:** Ändert sich der Ablauf eines Lern-Skills oder eine gemeinsame Regel, wird diese Datei nachgezogen.

## Inhalt

1. Die Phasen
2. Was bei dir bleibt und was das System tut
3. Die Wissensbasis beim Lernen
4. Was dokumentiert wird
5. Was du davon hast
6. Lernziele

---

## 1 Die Phasen

Das System unterscheidet vier Phasen. Sie sind kein Zwang und werden nie „abgeschlossen“: Beim Lernen geht man immer wieder zurück.

```
Input ──► Verstehen ──► Abrufen ⇄ Anwenden
              ▲               │
              └── zurück, ────┘
                  wenn es am Verstehen liegt

Wiederholung: Abrufen und Anwenden kehren in wachsendem Abstand wieder.
```

| Phase | Was passiert | Woran man merkt, dass es geklappt hat |
|---|---|---|
| **Input** | Vorlesung hören, Folien, Skript oder Buch lesen. Das passiert dir, du tust dabei noch nichts aktiv | Das Material liegt im Modulordner, und `/encode` erschließt den behandelten Abschnitt |
| **Verstehen** | Konzepte und Verfahren durchdringen, offene Fragen klären, Zusammenhänge herstellen | Du kannst es **direkt danach** in eigenen Worten wiedergeben |
| **Abrufen** | ohne Material aus dem Kopf holen und erklären | Du beantwortest eine Frage richtig, ohne dass es dir am selben Tag vorher erklärt wurde |
| **Anwenden** | Aufgaben lösen | Du löst eine Aufgabe richtig, ohne Hilfe oder nur mit einer Nachfrage, die nichts verrät |

**`/encode` verbindet diese Schritte in einem Gespräch.** Bei `/encode Heaps` erschließt du die Grundidee und knüpfst an vorhandenes Wissen an. Du kannst dein Bild im Gespräch entwickeln und korrigieren. Lernziele kommen bei konkretem Bedarf hinzu. `/encode VL 09` oder `/encode Skript 4.1` beginnt mit einem kurzen Überblick. Du erklärst frei, nutzt Unterlagen oder erschließt neuen Stoff zunächst anhand einer Quelle. Der Tutor findet die passende Stelle, fragt bei Bedarf nach, erklärt und lässt dich selbst begründen. Kleine Anwendungen sind erlaubt. Bei einem ausdrücklich genannten Zeitbudget berücksichtigt er die verstrichene Zeit, sofern die Uhr verfügbar ist. Der Tutor baut mit dir ein zusammenhängendes Bild auf, korrigiert es laufend und verknüpft es mit deinem Vorwissen. Ein früheres Thema nimmst du selbst wieder auf (zum Beispiel über die Chat-Suche); der Tutor liest dafür die letzten Log-Zeilen dazu. Zu `/retrieve` und `/practice` wechselst du, wenn du willst; der Tutor empfiehlt, du entscheidest.

**Verstehen ist vorläufig.** Dass du etwas direkt nach einer Erklärung wiedergeben kannst, heißt noch nicht, dass es sitzt. Direkt danach steckt die Antwort noch im Kurzzeitgedächtnis, wie eine Telefonnummer, die du gerade gelesen hast. Bestätigt ist es erst, wenn Abrufen oder Anwenden an einem späteren Tag gelingt.

**Abrufen und Anwenden** greifen ineinander: Beim Abrufen holst du Wissen aus dem Kopf, beim Anwenden setzt du es in einer Aufgabe ein. Beides prüft und festigt.

**Wiederholung ist keine Phase, sondern der Abstand.** Abrufen und Anwenden kehren wieder, nicht erst vor der Klausur. Je öfter etwas **hintereinander** gelingt, desto länger darf es bis zum nächsten Mal dauern. Scheitert es, ist es bald wieder dran. Feste Tageszahlen gibt es nicht; was dran ist, beurteilt der Tutor aus dem, was dokumentiert ist (Abschnitt 5).

**Wann du zum Verstehen zurückgehst, entscheidest du.** Das System sagt dir, wenn es das für sinnvoll hält, sperrt aber nichts.

---

## 2 Was bei dir bleibt und was das System tut

Lernen muss anstrengend sein („wünschenswerte Schwierigkeiten“): Das System nimmt dir die Anstrengung nicht ab, die den Lerneffekt erzeugt. Welche das ist, hängt von der Phase ab. Nicht jede Schwierigkeit ist gut: Eine unverständliche Erklärung ist unnötige Last. Darum sind die Verantwortungen getrennt:

| Phase | Bleibt bei dir | Das System hilft mit | Das System tut nicht |
|---|---|---|---|
| Input | hinhören, mitschreiben, das Material im Modulordner ablegen | der Tutor im Modulordner hört in der **Sprechstunde** zu und hält Kursstand und Hinweise in `MEMORY.md` fest (4.5) | Gesamteindrücke wie „lief gut“ speichern |
| Verstehen | mitdenken, das Erklärte in eigenen Worten wiedergeben, Schritte selbst begründen, Zusammenhänge selbst formulieren | `/encode`: erklären, nachfragen, Beispiele, Analogien, Bilder, einen anderen Zugang suchen; die Schritte eines sichtbaren Beweises, Lösungswegs oder Textes selbst begründen; sichtbar machen, wo Neues an Bekanntes anschließt (du suchst zuerst, dann ergänzt es); ein Verfahren vom Beispiel zur eigenen Aufgabe führen; bei Bedarf die Ursache suchen, woran es hängt | „verstanden“ sagen ohne Probe, eine offene Übungsaufgabe vorrechnen; in `/encode` die Begründung oder Verbindung vor deinem Versuch verraten |
| Abrufen | aus dem Gedächtnis holen und erklären | `/retrieve`: Fragen stellen, Rückmeldung geben, nach deinem Versuch erklären | Hinweise geben oder Fragen stellen, die die Antwort verraten; erklären, bevor du es versucht hast (außer du bittest darum) |
| Anwenden | selbst lösen | Übungsblätter und Probeklausuren erzeugen, gezielt zu dem, was zuletzt nicht saß; Lösungen zu Uni-Blättern (`/loesung`); `/practice` im Prüfermodus (ohne Hilfe) oder Tutormodus (wie im Tutorium: Hilfe, so viel du brauchst); `/encode`, wenn du ein Verfahren noch nicht selbst beginnen kannst: ein gelöstes Beispiel, dann eine Aufgabe mit Lücken, dann allein (zählt als erarbeitet, nie als selbstständiger Erfolg) | die Lösung vor deinem Versuch zeigen, wenn du sie nicht verlangst; im Prüfermodus helfen |

**Arten zu üben.** Ohne Wunsch entsteht ein Blatt nah an der Vorlage. Auf Wunsch übst du **gezielt** (mehrere Aufgaben zu ein oder zwei Fähigkeiten, mit leichterem Einstieg), **variiert** (dieselbe Fähigkeit in verschiedenen Formen) oder **gemischt** (mehrere schon behandelte Verfahren ohne Hinweis, welches passt; lässt du dir das Verfahren nennen, zählt das als Hilfe). Dazu gibt es Aufgaben, in denen du eine fremde Lösung prüfst (manche sind fehlerfrei, und ein Urteil ohne Begründung zählt nicht als richtig), Lösungswege vergleichst, nach Kriterien entscheidest oder selbst etwas entwirfst. Bewertet wird nach Kriterien, die vor deiner Antwort feststehen. Eine fremde Lösung prüfen oder Wege vergleichen schlägt das System erst vor, wenn du das Thema (beim Vergleichen: einen der Wege) schon einmal richtig hattest. Die Probeklausur bleibt bei dem, was in den Altklausuren vorkommt. **Das System kann sich irren,** etwa wenn eine fremde Lösung einen ungewollten Fehler enthält oder ein gemischtes Blatt doch etwas verrät: Widersprich dann.

**Du führst die Schritte aus, der Tutor schlägt sie vor.** Die Lern-Skills startest immer du. Der Tutor und die Skills nennen dir den nächsten Schritt mit fertigem Befehl und Grund, oft in bis zu drei Richtungen zur Wahl, und starten nichts von selbst. Geht es um etwas, das noch nicht saß, bekommst du dazu einen Prompt für eine neue Sitzung, der festhält, wo das im Log nachzulesen ist, beim Erklären auch, wo es gehakt hat. Merkt ein Skill, dass etwas anderes gerade mehr bringt, sagt er das einmal; du entscheidest. Im Prüfermodus und in der Probeklausur gibt es nur weitermachen oder abbrechen.

**Am Ende jedes Lern-Skills** bekommst du eine kurze **Standortbestimmung**: was du gezeigt hast und unter welcher Kompetenz und Stufe es dokumentiert wurde, was in dieser Sitzung offen blieb und was als Nächstes sinnvoll ist. Gibt es zum Thema ein Lernziel, vergleicht sie deinen Stand damit (Abschnitt 6). Sie wird nicht gespeichert.

**Regeln, die immer gelten,** auch im freien Gespräch: Das System sagt ohne Beleg nicht, dass du etwas kannst. Zu einer Übungsaufgabe, die du noch selbst lösen willst, verrät es ohne deinen ausdrücklichen Wunsch weder Ergebnis noch Weg. Eigenes Wissen und eigene Beispiele kennzeichnet es als eigene.

---

## 3 Die Wissensbasis beim Lernen (optional)

Das System kann beim Lernen auf eine Wissensbasis zugreifen: Notizen aus den Quellen des Studiums, verknüpft und um erklärende Ergänzungen erweitert. Sie ist ein **eigenes Projekt** und hier nicht enthalten. Ohne sie arbeiten die Skills mit den Modulquellen.

- **Kein Lernstand.** Dass es zu einem Thema eine Notiz gibt, heißt nicht, dass du es kannst. Der Stand steht allein im Lern-Log (Abschnitt 4).
- **Nicht maßgeblich bei Abweichungen.** Es gelten Vorlesung und Skript dieses Semesters.
- **Nur lesend.** Beim Lernen wird nichts hineingeschrieben.
- **Im Prüfermodus gesperrt,** bis abgegeben und bewertet ist.

Was beim Lernen für Quellen gilt, steht in `.claude/rules/quellen.md`.

---

## 4 Was dokumentiert wird

Die Skills dokumentieren, du pflegst nichts. Du kannst jederzeit hineinschauen.

| Datei | Wer schreibt | Was | Wofür |
|---|---|---|---|
| `LERN-LOG.md` | die Lern-Skills (neue Zeilen); Korrekturen die Lern-Skills und der Tutor, nur nach deinem Ja | eine Zeile je Versuch (Abruf, Aufgabe) und je abgeschlossenem Gegenstand beim Erarbeiten | was du wann wie gut und mit wie viel Hilfe gezeigt hast |
| `MEMORY.md` | der Tutor (Sprechstunde, auf Zuruf); `/practice` (offene Blätter, Erkenntnisse) und auf Zuruf `/encode`, `/retrieve` (Erkenntnisse) | Kursstand, Klausurhinweise, Tipps und Quellen, Erkenntnisse, offene Blätter | wie weit das Modul ist, was Lehrende gesagt haben, was du dir merken willst und welche Blätter unterbrochen sind |
| `LERNZIELE.md` (entsteht mit dem ersten Lernziel) | allein der Tutor, nur nach deinem Ja | je Thema die belegt geprüften Kompetenzen mit Zielniveau und Fundstellen | woran dein Stand gemessen wird (Abschnitt 6) |
| `CLAUDE.md` | du, `/init-modul` | Modul-Info, Tutorrolle, Grundhaltung, Verhaltensregeln und Notation | Regeln und Besonderheiten des Tutors |
| `MODUL.md` | du, `/init-modul` und für den Ablauf der Studienbegleiter | Modulaufbau, Leistungen und Prüfung, Wochenablauf | Organisation und Planung |

### 4.1 Das Lern-Log

**Eine** Datei je Modul. Sie wird **nur ergänzt** und ausschließlich über ein Skript geschrieben, das unvollständige oder unpassende Einträge ablehnt. Retrieve und Practice sammeln ihre Zeilen und speichern sie am Ende der Sitzung gemeinsam (bei einem Abbruch das bis dahin Bewertete). Eine Zeile je Versuch; bei `/encode` eine Zeile je abgeschlossenem Gegenstand, ohne Bewertung.

| Angabe | Bedeutung |
|---|---|
| Nr, Korrigiert | laufende Nummer; Verweis, falls eine spätere Zeile diese korrigiert |
| Datum | wann |
| Methode | `encode`, `retrieve` oder `practice` |
| Kompetenz | Kurzname der Kompetenz aus `LERNZIELE.md`, sonst ein freier Name oder `–` (bei `/encode` immer `–`) |
| Niveau | was die Aufgabe verlangt hat, in sechs Stufen: Erinnern, Verstehen, Anwenden, Analysieren, Bewerten, Erschaffen (Bloom) |
| Aufgaben-/Fragetyp | die Aufgabenform, etwa Freitext, Rechnung oder Beweis |
| Gegenstand | die Frage oder Aufgabe, bei Übungsmaterial mit Quelle |
| Ergebnis | `richtig`, `teilweise`, `falsch`, `leer` |
| Hilfe | `keine`, `Nachfrage` (verrät nichts), `Hinweis`, `deutlich`, `Lösung gezeigt` |
| Fehlerart, Notiz | was schiefging oder auffiel, bei Aufgaben auch die Abweichung vom Original |

- **Kompetenznamen** stehen in der Spalte „Etikett“ der Tabellen in `LERNZIELE.md`. Bevor ein Skill eine Zeile schreibt, prüft er, welche Namen es gibt, und nimmt denselben. So lässt sich dasselbe über alle Methoden zusammen auswerten.
- **Niveau** und **Typ** sind verschieden: Der Typ sagt, wie die Aufgabe aussieht, das Niveau, was du dafür leisten musst. Im Zweifel zwischen zwei Stufen wird die niedrigere eingetragen. Eine eigene Schwierigkeitsspalte gibt es nicht: Die Schwierigkeit zeigt die Quelle im Gegenstand.
- **Encode bewertet nichts.** Die Zeile hält nur fest, dass du einen Gegenstand erarbeitet hast (Niveau, Typ, Ergebnis, Hilfe, Fehlerart und Kompetenz bleiben `–`). Erst Abrufen oder Üben liefert einen Nachweis.
- **Keine Pausen und Abschlusszeilen.** Ein Thema nimmst du selbst wieder auf; ein offenes Übungsblatt steht in `MEMORY.md`.

### 4.2 Korrekturen

Ist etwas falsch dokumentiert oder wurde deine Antwort falsch bewertet, wird das **nach deinem Ja** korrigiert: Das Skript hängt eine Zeile mit den richtigen Werten und dem Grund an. Die alte Zeile bleibt sichtbar, gezählt wird nur die neue. Was du später besser kannst, ist kein Grund für eine Korrektur. Widersprich, wenn du eine Bewertung für falsch hältst: Die KI kann sich irren.

### 4.3 Lange Dateien

Das Log kann im Semester einige hundert Zeilen lang werden. Die Skills lesen es deshalb nicht ganz, sondern über das Skript, das zusammenfasst (Abschnitt 5).

### 4.4 `MEMORY.md`

**Kursstand und Lernstand sind verschieden.** Der **Kursstand** sagt, wie weit Vorlesung und Übung im Semester sind (Folie, Aufgabe); du gibst ihn dem Tutor. Der **Lernstand** sagt, wie gut du den Stoff kannst; er steht allein im Lern-Log.

| Abschnitt | Inhalt | Regeln |
|---|---|---|
| Kursstand | wie weit jeder Baustein des Moduls ist, z. B. Vorlesung „bis VL 05, Folie 40“ | eine Zeile pro Baustein, wird überschrieben |
| Klausurhinweise | was Lehrende zur Klausur gesagt haben: Format, Schwerpunkte, Hilfsmittel | ergänzt, entfernt nur auf dein Wort |
| Tipps und Quellen | Tricks von Lehrenden, Bücher, Webseiten, Videos | ergänzt, entfernt nur auf dein Wort |
| Erkenntnisse | in deinen Worten: Einsichten, Lösungstricks, Fallen, Merksätze | eingetragen, wenn du sie formulierst oder bestätigst; entfernt nur auf dein Wort |
| Offene Blätter | unterbrochene Übungsblätter: bearbeitet, offen, zuletzt | schreibt `/practice` |

### 4.5 Sprechstunde beim Tutor

Statt dir alles zu merken, kannst du kurz mit dem Tutor im Modulordner sprechen, wann immer es etwas festzuhalten gibt, am besten bald nach Vorlesung oder Übung, solange es noch frisch ist. Das ist ein Angebot, keine Pflicht. Du brauchst dafür keinen Skill und keine Notiz: Wie weit seid ihr, was haben Lehrende zur Klausur oder an Tipps gesagt, was willst du dir merken. Der Tutor ordnet das in die Abschnitte von `MEMORY.md`, zeigt dir vorher, was er einträgt, und schreibt erst nach deinem Ja. Was er nur errät oder was in keinen Abschnitt passt, kennzeichnet er oder fragt nach. Für Schwierigkeiten schlägt er `/encode`, `/retrieve` oder `/practice` vor.

Ein Beispiel (erfunden), du sagst nach der Vorlesung: „Mathe 3, VL 05 bis Folie 40. Der Prof hat gesagt, Folgen und Reihen kommen sicher dran, und bei Grenzwerten zuerst die höchste Potenz ausklammern.“ Daraus entstehen: eine Zeile im Kursstand (Vorlesung), ein Klausurhinweis und ein Tipp.

---

## 5 Was du davon hast

Aus dem Lern-Log liefert das Skript auf Abruf Fakten, es speichert nichts: wie oft und wann zuletzt etwas dran war, wie die Versuche liefen (zum Beispiel `✓✗~`), womit es hakte und welche Aufgabentypen vorkamen. **Was dran ist, beurteilt der Tutor** aus diesen Fakten und deinen Lernzielen. Es gibt keine automatischen Zustände, keine Dringlichkeitsrangfolge und keine festen Wiederholungsabstände.

### 5.1 Der Stand

Der Stand gilt **je Kompetenz und Stufe**. Kannst du etwas nennen, heißt das noch nicht, dass du es erklären oder anwenden kannst, und ein Erfolg auf einer Stufe verdeckt keinen Fehler auf einer anderen. Was nie geprüft wurde, ist **unbekannt**. Einen Zustand „gekonnt“ gibt es nicht.

### 5.2 Was als Erfolg zählt

1. **Abrufen und Anwenden (gleich, für jede Stufe):** richtig, ohne Hilfe oder nur mit einer Nachfrage, die nichts verrät. Was zählt, ist der Einfluss der Hilfe auf die nötige Denkleistung, nicht der Skill.
2. **Vier Ebenen:** Lernprozess, Zielstufe, gezeigte Denkleistung und nachhaltiger Nachweis sind getrennt (`niveau-kriterien.md`). Erarbeitung in `/encode` ist noch kein Nachweis.
3. **Am selben Tag:** Wurde dir etwas am selben Tag vorher erklärt, wird ein richtiger Versuch danach **nicht gewertet**; er bleibt sichtbar. Gespeichert wird jeder Versuch, auch mehrere zum selben Thema.

Die Fakten liefert ein Skript, das du selbst starten oder über den Tutor aufrufen lassen kannst (`auswerten`, `zeilen`, `kompetenzen`).

---

## 6 Lernziele

Das Lern-Log sagt, wie gut etwas lief. Ein **Lernziel** sagt, was du am Ende können musst. Aus dem Abstand zwischen beidem schlägt der Tutor vor, wie du weitermachst.

- **Aufbau:** je Thema eine Tabelle mit **Kompetenzen** („Ich kann …“). Jede hat ein Zielniveau (eine der sechs Stufen), die Voraussetzungen, die man dafür braucht, ein Etikett (der Kompetenzname, unter dem ihre Zeilen im Log stehen) und einen Beleg.
- **Nur Belegtes:** Eine Kompetenz steht dort nur, wenn eine Aufgabe sie belegt: stärkste Belege sind Altklausuren, dann Tests oder Testate, dann Übungs-, Präsenz- und Hausaufgaben. Ein Klausurhinweis aus der `MEMORY.md` ergänzt einen Beleg und trägt allein nur, wenn du bestätigt hast, dass er reicht. Jede Zeile ist `stark`, `mittel` oder `schwach` belegt; danach richtet sich auch die Lernreihenfolge. Was nur auf Folien oder im Skript steht, zählt nicht. KI-erzeugtes Material ist kein Beleg.
- **Entstehen:** Die Ziele wachsen Woche für Woche, sobald zum Stoff Übungsmaterial, ein Test oder eine Altklausur da ist. Der Tutor im Modulordner leitet sie mit dem Skill `/lernziele` ab, zeigt dir den Vorschlag und schreibt erst nach deinem Ja.
- **Ändern:** wenn neues Material oder ein Klausurhinweis dazukommt (Skill `/lernziele`, auch als Review mit Verschlanken), wenn etwas fehlt oder nicht passt, oder wenn du es willst. Dass etwas nicht gelingt, ist kein Grund, ein Ziel leichter zu machen.
- **Voraussetzungen:** Jede hat eine Stufe, nämlich die, die du für diese Kompetenz brauchst. Mit `↗` hat sie auch eine eigene Zeile, weil sie selbst geprüft wird. Ohne Pfeil brauchst du sie nur als Grundlage: Ihre Ergebnisse stehen im Log, sie wird aber nicht für sich wiederholt, wenn sie zuletzt richtig war.
- **Kein Muss:** Alle Lern-Skills laufen auch ohne Lernziel.
- **Beim Üben:** Vor deinem Versuch bleiben die Kompetenzen verdeckt, weil sie die Antwort nahelegen können. Auch ein Lernziel verrät nichts über offene Übungsaufgaben.
- **Frühere Namen:** Wird eine Kompetenz umbenannt und bedeutet dasselbe, kann der alte Name im Lernziel vermerkt werden. Die Auswertung zählt dann beide als eines; das Log bleibt unverändert.

Die genauen Regeln stehen in `.claude/references/lernsystem/lernziele.md`.

### 6.1 Lernanliegen

Sag dem Tutor im Modulordner, was du vorhast, etwa „Vorlesung 7 nacharbeiten“, „Abgabe bearbeiten“ oder „Ich will lernen“. Bei der Lernplanung liest er Stand, Lernziele und bei Bedarf die Termine und schlägt den nächsten Schritt mit Befehl und Grund vor, bei Bedarf mit bis zu drei Richtungen zur Wahl.

Bei „Ich will lernen“ geht er von deinen Lernzielen aus und legt Lernziele und Log zusammen. Du bekommst bis zu drei Richtungen nebeneinander, jede mit fertigem Kopier-Prompt: **Reparieren** (nicht gesessen, gezielt auf den Fehler), **Neu** (Lernziele ohne jeden Eintrag, damit anfangen) und **Festigen** (erarbeitet, aber nie allein versucht, oder länger her).

**Aufgabenbereitschaft** fragt, ob du die Voraussetzungen einer Kompetenz bereits richtig gezeigt hast. Unterstützung ist erlaubt, eine gezeigte Lösung zählt nicht. Auch ein richtiger Versuch auf Zielniveau kann die Voraussetzungen abdecken. Der **Lernstand** beruht auf den Versuchen je Kompetenz und Stufe; Erarbeiten allein liefert keinen unabhängigen Anwendungs- oder Abruferfolg. Wie weit die Vorlesung ist, sagst du selbst; einen Rückstand „nicht nachgearbeitet“ gibt es nicht.

Die genauen Regeln stehen in `.claude/references/lernsystem/anliegen.md`.
