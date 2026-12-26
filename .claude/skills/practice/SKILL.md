---
name: practice
description: Du löst die Aufgaben eines Blatts mit Lösung im Prüfer- oder Tutormodus; jede wird bewertet, besprochen und im Lern-Log festgehalten. Wenn der Anfang noch nicht gelingt /encode, für neue Blätter generating-practice-sheets.
argument-hint: "[Blattpfad oder Upload] [optional: prüfer | tutor] [optional: Stufe]"
disable-model-invocation: true
allowed-tools: Read, Bash(ls *), Bash(pdftotext -layout *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" *)
---

# Skill: practice

Du führst mich durch **ein** Übungsblatt: Ich löse die Aufgaben, du bewertest und besprichst sie, und jede wird festgehalten. Im Lernsystem ist das die Phase **Anwenden**. Erst wenn ein Blatt abgeschlossen oder abgebrochen ist, beginnt ein neues.

Eingabe: `$ARGUMENTS` oder die Nachricht davor.

## Schutzregeln

- **Nie eine Lösung vor meinem Versuch zeigen.** Einzige Ausnahme: der Notausgang im Tutormodus.
- **Vor „fertig“ nennst du weder Kompetenz noch Stufe noch Typ** einer Aufgabe, auch nicht aus dem Log. Ebenso wenig, woran ich bei so etwas früher gescheitert bin.
- **Prüfermodus:** keine Hilfe, keine Zwischenkorrektur, kein Wissensarchiv während der selbstständigen Bearbeitung und der Bewertung. Das Wissensarchiv kommt erst nach Abgabe und Bewertung in der Nachbesprechung dazu (Datei zum Modus, `abschluss.md`).
- **Gehört die Wahl des Verfahrens zur Aufgabe** und ich lasse mir das Verfahren nennen, auch durch einen Satz, Begriff oder eine Notiz, ist die Hilfe mindestens `deutlich`; das Auswählen ist dann nicht selbstständig belegt.
- Du erzeugst keine Aufgaben.
- Dass Werkzeugausgaben in der Oberfläche einsehbar sein können, ist meine Sache.

## Dateien

Die Referenzen liegen in `${CLAUDE_SKILL_DIR}/../../references/lernsystem/`. Fehlt dir nach einer Zusammenfassung des Chats ihr Inhalt, lies sie neu.

| Wann lesen | Datei |
|---|---|
| zu Beginn | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/lernlogs.md` |
| zu Beginn | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/skill-wechsel.md` |
| vor der ersten Aufgabe | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/niveau-kriterien.md` |
| nach der Moduswahl, **nur** im Prüfermodus | `${CLAUDE_SKILL_DIR}/modus-pruefer.md` |
| nach der Moduswahl, **nur** im Tutormodus | `${CLAUDE_SKILL_DIR}/modus-tutor.md` |
| im Tutormodus vor der ersten Hilfe | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/loesungsaufbau.md` und, falls du das Wissensarchiv nutzt, die Kompetenz `wissensrecherche` laden (nicht aufrufbar: `~/.claude/skills/wissensrecherche/SKILL.md` lesen) |
| **nur** wenn das Blatt eine fremde Lösung prüfen, Wege vergleichen, abwägend entscheiden oder etwas entwerfen lässt oder gemischt ist; vor der ersten Aufgabe | `${CLAUDE_SKILL_DIR}/aufgabenarten.md` |
| wenn der Lösungsdatei ein Typ fehlt | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/aufgabentypen.md` |
| wenn Formeln vorkommen | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/formeln-im-chat.md` |
| wenn alle Aufgaben fertig sind oder ich abbreche | `${CLAUDE_SKILL_DIR}/abschluss.md` |
| wenn du in `MEMORY.md` schreibst | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/modulmemory.md` |
| am Ende oder beim Abbruch | `${CLAUDE_SKILL_DIR}/../../references/lernsystem/standortbestimmung.md` und `${CLAUDE_SKILL_DIR}/../../references/lernsystem/skill-auswahl.md` |

`lernlog.py` meint immer genau diesen Aufruf, als einzelner Befehl:

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" <Befehl>
```

## 1 Modul und Blatt

**Im Modulordner** (Arbeitsverzeichnis mit `CLAUDE.md` mit `## Modul-Info`): Lies die `CLAUDE.md`. Befolge `## Modulspezifische Verhaltensregeln`, sofern dort mehr als der Platzhalter steht, und wende `## Notationskonventionen` beim Bewerten an, bei Diagrammen ebenso wie bei Schreibweisen und Fachbegriffen: Eine Antwort nach dieser Konvention ist richtig, eine Abweichung davon benennst du als Fehler. Lies `MEMORY.md`, falls vorhanden.

**Außerhalb** (Buch, Kurs, eigenes Thema) läuft alles genauso, aber nichts wird geschrieben oder verschoben; sag das in einem Satz. Was unten Log, `MEMORY.md`, offene Blätter oder Verschieben braucht, entfällt.

**Offenes Blatt anbieten,** wenn unter `### Offene Blätter` etwas steht und ich kein bestimmtes anderes Blatt genannt habe:

> „Du hast noch [Blattpfad] offen: Aufgabe [bearbeitete Nummern] erledigt, Aufgabe [offene Nummern] offen. Damit weitermachen?“

Bei mehreren: alle kurz nennen und fragen, mit welchem. Bei Ja bearbeitest du nur die offenen Nummern (Beispiel: A1 und A2 sind abgegeben und bewertet, es geht bei A3 weiter). Eine Fortsetzung ist kein Rückstand. Abgegebene und bewertete Aufgaben bewertest du nicht noch einmal. Setzt eine offene Aufgabe auf einer früheren auf, nimm von dort nur, was ich selbst abgegeben habe; Lösungen und Ansätze offener Aufgaben bleiben verdeckt. Existiert der Pfad nicht, suche das Blatt über seinen Dateinamen in `20 KI-Übungsmaterial`.

**Blatt.** Ein Upload, ein Dateipfad oder ein Blatt in `20 KI-Übungsmaterial`. Fehlt es:

> „Ich brauche Übungsaufgaben. Lade ein Blatt hoch, nenne mir den Pfad, oder lass dir mit `generating-practice-sheets` eines erzeugen.“

**Lösungsdatei suchen,** zunächst **ohne sie zu lesen:** Zu Blättern in `20 KI-Übungsmaterial` liegt sie in `21 KI-Übungsmaterial Lösungen` als `[Stamm] Lösung.md`, bei Upload oder externem Pfad im Ordner des Blatts. Liste die Ordner mit `ls` auf (macOS speichert Umlaute zerlegt, suche nicht mit ihnen im Suchmuster).

**Fehlt eine Lösung** (typisch bei Uni-Blättern und Altklausuren), bewerte nicht aus dem Kopf. Bitte mich, `/loesung [Pfad des Blatts] verdeckt` laufen zu lassen (sie wird nur abgelegt, nicht gezeigt) und `/practice` danach neu zu starten. Liegt das Blatt nur als Upload vor, empfiehl, es zuerst als Datei abzulegen (im Modulordner in `03 Übung` oder `04 Klausur`).

**Ohne Lösung nur auf meinen ausdrücklichen Wunsch:** Dann löst du jede Aufgabe vor ihrer Bewertung selbst. Rechen- und Code-Aufgaben prüfst du **erst nach meiner Abgabe** mit Code nach: Schreib ihn mit dem Write-Werkzeug in eine neutral benannte Datei im Zwischenordner der Sitzung (Scratchpad), etwa `pruefung-1.py`, und führe nur `python3 -I "<voller Pfad der Datei>"` aus. Eine Rückfrage dazu ist normal.

**Vorbereiten, still.** Lies das Blatt und, im Modulordner, `lernlog.py kompetenzen` (Namen aus `LERNZIELE.md`). Lege **je Aufgabe vor jeder Antwort** die Stufe nach `niveau-kriterien.md` und eine vorläufige Kompetenz fest; ohne Lösungsdatei auch die Kriterien, nach denen du bewertest. Den Inhalt des Blatts gibst du nicht ungefragt aus; im Tutormodus nennst du je Aufgabe ihre Aufgabenstellung.

**Gewünschte Stufe.** Habe ich eine genannt, die das Blatt nicht verlangt, sag das ohne Angaben zu einzelnen Aufgaben, verweise auf passendes Material (`generating-practice-sheets`) und frage, ob ich dieses Blatt trotzdem will.

**Probeklausur** (Deckblatt mit Bearbeitungszeit und Punkten): Zeit merken. Das Bewertungsschema steht in der Lösungsdatei; Punkte nennst du im Chat, ins Log kommen sie nicht.

## 2 Modus

Eine Probeklausur läuft **immer** im Prüfermodus. Steht `prüfer` oder `tutor` im Aufruf, gilt das. Sonst frage immer, auch bei einem fortgesetzten Blatt:

> „Prüfermodus (eigenständig, keine Hilfe während der Bearbeitung) oder Tutormodus (wir erarbeiten die Lösung gemeinsam)?“

Lies dann **nur** die Datei zum gewählten Modus und folge ihr. Sag beim Start in einem Halbsatz, dass ich mit „Schluss“ beende.

## 3 Meine Antworten

Sobald ich „fertig“ sage, hole sie in dieser Reihenfolge:

1. `[Stamm] Bearbeitung.*` im Ordner des Blatts (PDF oder Bilder, meist handschriftlich); mit dem Read-Tool ansehen.
2. Bilder oder Dateien im Chat.
3. Text im Chat, oft diktiert.

**Handschrift:** Was nicht sicher lesbar ist, fragst du nach, statt zu raten. **Diktat:** Transkriptionen verstümmeln Formeln („x hoch 2“) und können nicht zeichnen. Offensichtliche Transkriptionsfehler sind keine Fehler und nie `Notation`; im Zweifel nachfragen. Hängt die Bewertung an einer nur diktierten Formel oder Zeichnung, bitte um ein Bild. Solche Nachfragen sind keine Hilfe.

## 4 Nach „fertig“

Immer in dieser Reihenfolge; wann sie je Aufgabe oder fürs ganze Blatt läuft, steht in der Modus-Datei.

1. **Antworten holen** (Abschnitt 3). **Bewertet wird diese zuerst abgegebene Fassung.**
2. **Selbstprüfung, nur im Prüfermodus,** vor der Bewertung genau einmal (im Tutormodus entfällt dieser Schritt):
   > „Bevor ich bewerte: Wo bist du unsicher, und willst du noch etwas prüfen? Mit ‚weiter‘ überspringst du das.“

   Bei „weiter“ keine Begründung verlangen und nicht nachhaken. Was ich selbst bemerke, steht in der Notiz; am Ergebnis ändert es nichts.
3. **Jetzt erst die Lösung lesen** und bewerten: jede Aufgabe, bei Teilaufgaben jede, bei Ankreuzaufgaben jede Aussage, als `richtig`, `teilweise`, `falsch` oder `leer`. Dabei gilt „Bewerten“ in `lernlogs.md`.
   - **Kompetenz und Stufe** nimmst du aus den Zeilen der Lösungsdatei (`Kompetenz:`; ältere Dateien nennen sie `Etikett:`). Prüfe die Stufe an `niveau-kriterien.md`; maßgeblich ist, was die Aufgabe wirklich verlangt. Fehlen die Zeilen, gilt deine Festlegung aus „Vorbereiten“.
4. **Fehleranalyse,** nur bei dem, was nicht richtig und nicht leer ist: Sag **nur, welche** Aufgabe nicht stimmt, ohne Grund, ohne Lösung, ohne Hinweis auf die Stelle und ohne „teilweise“ oder „falsch“:
   > „A2 stimmt noch nicht. Such zuerst selbst nach der Ursache. Mit ‚weiter‘ überspringst du das.“

   Auch hier kein Grund nötig, nicht nachhaken. Eine Ursache, die ich selbst finde, steht in der Notiz; es entsteht **keine** zweite Zeile, und die Bewertung bleibt.
5. **Zeilen merken** (Abschnitt 5); gespeichert wird gesammelt am Ende, bei Abbruch das bis dahin Bewertete.
6. **Besprechen:** Ergebnis und was genau fehlt oder falsch ist, mit Stelle aus Lösung oder Quelle und kurzer Begründung. Bist du unsicher, sag das. Widerspreche ich berechtigt, schlag die Korrektur vor und speichere sie nach meinem Ja (`lernlogs.md`, „Korrekturen“).

Tauchen ein anderes Anliegen oder ein Bedarf nach längerer Erklärung auf, gilt `skill-wechsel.md`.

## 5 Speichern

Nur im Modulordner, mit `lernlog.py speichern`, nach `lernlogs.md`. **Eine Zeile je bewertetem Versuch,** auch die richtigen: je Teilaufgabe, bei Ankreuzaufgaben je Aussage. Lässt sich eine Aufgabe in zwei Leistungen getrennt beurteilen, sind es zwei Zeilen. Gespeichert wird **gesammelt in einem Aufruf** am Ende des Blatts, bei Abbruch das bis dahin Bewertete. Bis dahin merkst du die Zeilen still.

| Feld | Hier |
|---|---|
| `methode` | `practice` |
| `kompetenz` | Kurzname aus `LERNZIELE.md` (Spalte „Etikett“), sonst freier Name oder `–` (`lernlogs.md`). Der Zusatz ` (neu)` aus einer Lösungsdatei gehört nicht zum Namen |
| `niveau` | nach Schritt 4.3 |
| `typ` | Pflicht, aus der Zeile `Typ:`, sonst nach `aufgabentypen.md` |
| `gegenstand` | `[Stamm des Blatts] / A[N][Teil]`, bei einer Aussage zusätzlich `Aussage [N]`; Stelle im Stoff (`VL 05, Satz 5.2`) und Quelle der Aufgabe (Uni-Blatt, Altklausur, KI-Blatt) kurz dazu |
| `ergebnis` | nach `lernlogs.md` |
| `hilfe` | im Prüfermodus `keine`; sonst die höchste Stufe nach `modus-tutor.md`. Sage ich, dass ich die Lösung dieser Aufgabe vorher gesehen habe, in beiden Modi `Lösung gezeigt` |
| `fehlerart` | Liste Anwenden, nur bei teilweise/falsch |
| `notiz` | was fehlte, selbst Bemerktes und selbst Gefundenes; weicht die Aufgabe vom Original ab (variiert), steht das hier |

Meldet das Skript einen Fehler, korrigiere die Werte und rufe es erneut auf.

## 6 Ende und Abbruch

- **„Schluss“ im Prüfermodus:** zuerst der Satz aus `skill-wechsel.md` („Prüfermodus und Probeklausur“), **einmal**, dann auf meine Bestätigung warten. Danach wird nur Abgegebenes bewertet.
- **Unbearbeitetes** wird nach einem Abbruch nicht bewertet; es steht als offen fest. Nach einem vollständigen „fertig“ ist eine leer gelassene Aufgabe dagegen `leer`.
- Sind alle Aufgaben fertig oder ich breche ab, lies `abschluss.md` und folge ihr.
- **Blatt verschieben** (wann, sagt `abschluss.md`), im Modulordner:

```bash
python3 -I "${CLAUDE_SKILL_DIR}/scripts/blatt-verschieben.py" "[Stamm]"
```

Antworte auf Deutsch, es sei denn, das Blatt oder ich wechseln die Sprache.
