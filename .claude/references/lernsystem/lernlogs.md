# Lern-Log

Gilt für alle Lern-Skills, für den Tutor im Modulordner (lesen und korrigieren) und für alle, die das Log auswerten. Die Referenz legt fest, was in `LERN-LOG.md` steht, wie bewertet und gespeichert wird und wie daraus gelesen wird. Wer schreiben darf, steht in der Rule „Schreibrechte im Lernsystem“. Die Beschreibung für den Nutzer steht in `03 Studium/LERNSYSTEM.md`.

## Grundsatz

- Jedes Modul hat **ein** Log: `LERN-LOG.md` im Modulordner. Es ist die einzige Dokumentation des Lernens; eine Lückenliste oder einen Zustand je Thema gibt es nicht.
- **Eine Zeile je Versuch** bei `retrieve` und `practice`: bei `practice` je Aufgabe, bei `retrieve` je eigenständig beurteilbarer Leistung (auch die richtigen, gescheiterte Versuche und jeder Wiederholungsversuch; eine freie Äußerung kann mehrere Leistungen enthalten, ohne künstliche Aufspaltung), **eine Zeile je erarbeitetem Gegenstand** bei `encode`. Festgehalten werden Ereignisse, keine Zustände.
- Das Log wird nur ergänzt. Geschrieben und gelesen wird über `lernlog.py` (letzter Abschnitt), nie durch Bearbeiten oder Durchsuchen der Datei.
- `retrieve` und `practice` speichern **gesammelt am Ende der Sitzung**, bei Abbruch das bis dahin Bewertete. Unbeantwortetes und Unbearbeitetes bekommt keine Zeile. `encode` speichert, wenn ein Gegenstand abgeschlossen ist, spätestens am Ende.
- Das Log sagt nicht, was dran ist. Das beurteilt der Tutor aus den Zeilen (Datum, Verlauf, Hilfe, Fehlerarten) und aus der Frage des Nutzers. Das Skript liefert nur Fakten.
- Festgehalten wird nur in einem Modulordner (Arbeitsverzeichnis mit `CLAUDE.md` mit `## Modul-Info`).

## Spalten

`Nr`, `Korrigiert`, `Datum`, `Methode`, `Kompetenz`, `Niveau`, `Aufgaben-/Fragetyp`, `Gegenstand`, `Ergebnis`, `Hilfe`, `Fehlerart`, `Notiz`

`Nr`, `Korrigiert` und `Datum` setzt das Skript. Eine leere Angabe wird zu `–`.

| Spalte | Inhalt | `–`, wenn |
|---|---|---|
| Methode | `encode`, `retrieve` oder `practice` (nur diese drei) | nie |
| Kompetenz | Kurzname der Kompetenz aus der Spalte `Etikett` der Tabellen in `LERNZIELE.md` (exakt so geschrieben), bei nur geprüfter Voraussetzung deren Name; sonst freier Name | bei `encode` immer; bei den anderen, wenn nichts passt |
| Niveau | Bloom-Stufe **dieses Versuchs** nach `niveau-kriterien.md`, festgelegt beim Stellen | bei `encode` immer |
| Aufgaben-/Fragetyp | Code und Name aus `aufgabentypen.md`, z. B. `3b Erklären`, `2 Ankreuzen`: die Form der Aufgabe, unabhängig von Kompetenz und Niveau | bei `encode` immer; sonst Pflicht |
| Gegenstand | `retrieve`: die Leistung so, dass man sie neu abrufen kann (was rekonstruiert, erklärt oder begründet wurde, mit fachlichem Bezug); `practice`: Aufgabe mit Quelle (`Blatt / A2b`, bei KI-Material auch ob Variante); `encode`: was erklärt oder durchgearbeitet wurde | nie |
| Ergebnis | `richtig`, `teilweise`, `falsch`, `leer` | bei `encode` immer |
| Hilfe | `keine`, `Nachfrage`, `Hinweis`, `deutlich`, `Lösung gezeigt` | bei `encode` immer |
| Fehlerart | Liste unten; Pflicht bei `teilweise` und `falsch`, verboten bei `richtig` und `leer` | bei `encode` immer |
| Notiz | höchstens zwei kurze Sätze | es nichts zu sagen gibt |

Kompetenz, Niveau, Typ und Methode beschreiben einen Versuch zusammen: **was** (Kompetenz), **auf welcher Stufe** (Niveau), **in welcher Form** (Typ), **wie gelernt** (Methode). Eine Schwierigkeitsspalte gibt es nicht: Die Schwierigkeit hängt über die Quelle im Gegenstand am Original. Weicht eine Aufgabe merklich vom Original ab (deutlich leichter oder schwerer), steht das in der Notiz.

## Methoden

| Methode | Zeile | Zählt als |
|---|---|---|
| `encode` | Gegenstand, Notiz (wo es hakte, was half); alles andere `–` | Verlauf des Verstehens, **nie** Leistungsnachweis, auch nicht in einer älteren Zeile mit Ergebnis |
| `retrieve` | je Leistung (freie Rekonstruktion oder gezielte Aufgabe) | Leistungsnachweis für Abrufen |
| `practice` | je Aufgabe | Leistungsnachweis für Anwenden |

Ein Erfolg ist `richtig` bei Hilfe `keine` oder `Nachfrage`. Ein Erfolg auf einer Stufe gilt für keine andere. Was im Gespräch gelang, steht nicht im Log und beweist nicht, dass es bleibt (Rule „Ehrlicher Lernstand“).

## Kompetenz benennen

- Vor dem Speichern `lernlog.py kompetenzen` ansehen. Passt ein Name, **exakt** übernehmen, über alle Methoden hinweg. Mit `LERNZIELE.md` ordnest du nach den Kompetenzen zu; eine nur geprüfte Voraussetzung zählt nicht für die Kompetenz (ihr Name wird ohne `↗` und Stufe verwendet).
- Passt nichts, schreibst du einen eigenen kurzen Namen oder `–`. Das ist erlaubt; das Skript weist nur auf unbekannte Namen hin und lehnt falsche Schreibweisen und frühere Namen ab.
- Ein Name enthält kein Semikolon und keinen senkrechten Strich.
- Gibt das Blatt oder seine Lösung Kompetenz, Niveau und Typ schon vor, werden sie übernommen. Zeigt eine Aufgabe zwei Kompetenzen getrennt, entstehen zwei Zeilen.
- Ein vorhandener, aber inhaltlich falscher Name besteht die Prüfung. Darum nennt jeder Skill am Ende, unter welcher Kompetenz und welchem Niveau er dokumentiert hat.

## Ergebnis

| Wert | bedeutet |
|---|---|
| richtig | vollständig und korrekt; eine sachlich richtige, von der Quelle abweichende Antwort ist richtig |
| teilweise | der Kern stimmt, etwas Wesentliches fehlt; die Fehlerart sagt, was |
| falsch | Aussage oder Lösung ist falsch |
| leer | nichts gekommen, „weiß ich nicht“, Aufgabe leer gelassen |

Beim Anwenden zählt die Antwort, die der Nutzer **selbst** abgegeben hat. Kam sie erst mit Hilfe zustande, ist das Ergebnis die Antwort mit Hilfe, und `Hilfe` sagt, wie viel.

## Hilfe

| Wert | bedeutet |
|---|---|
| keine | ganz allein |
| Nachfrage | eine gezielte Frage, die **nichts verrät** („Was meinst du mit diesem Schritt?“) |
| Hinweis | kleiner Tipp zur Lösung, auch eine richtungsweisende Rückfrage („Welchen Satz könntest du brauchen?“) |
| deutlich | wesentliche Hilfe |
| Lösung gezeigt | die Lösung war sichtbar |

Eine `Nachfrage` liefert keine Lösungsinformation und nimmt keinen Denkschritt vorweg: Sie klärt, was der Nutzer meint oder wo er steht, nennt kein Verfahren, keinen Begriff, keinen Satz und keine Richtung und bestätigt oder verneint nichts. Alles, was einen Ansatz nahelegt, einen Schritt vorgibt oder etwas bestätigt oder verneint, ist mindestens `Hinweis`. Im Zweifel die stärkere Stufe. Im Prüfermodus gibt es keine Hilfe. Nachfragen wegen unlesbarer Handschrift oder Diktat sind keine Hilfe. Bei `retrieve` zählt der höchste Hilfegrad, den die jeweilige Leistung brauchte. Korrigiert der Nutzer einen Fehler selbst, gilt die Leistung als `richtig` mit Hilfe `keine`. Benennt die KI die fehlerhafte Stelle, ist das `deutlich` (Ausgangsidee und Korrektur in die Notiz; kein eigenständiger Erfolg). Was die KI selbst erklärt, zählt nicht als Leistung des Nutzers; eine Erklärung vor jedem Versuch ergibt keine Zeile.

## Fehlerart

**Eine** Fehlerart je Zeile: die tatsächliche Ursache, an der die Antwort vor allem hing. Weiteres in die Notiz. Das Skript nimmt Werte aus beiden Listen an.

**Abrufen (`retrieve`)**

| Fehlerart | Bedeutung |
|---|---|
| Unvollständig | Kern stimmt, ein Schritt oder Aspekt fehlt |
| Falsch | Aussage sachlich falsch; auch verdrehte Kausalität, umgekehrte Richtung |
| Verwechslung | Eigenschaft oder Name eines ähnlichen Konzepts statt des gefragten |
| Geltungsbereich | Bedingung vergessen, Spezialfall verallgemeinert oder umgekehrt |
| Ohne Begründung | Aussage oder Urteil richtig, die Begründung oder Korrektur fehlt oder ist falsch |

**Anwenden (`practice`)**

| Fehlerart | Bedeutung |
|---|---|
| Fehlverständnis | Konzept falsch verstanden, Abgrenzung verwechselt, falsches Verfahren gewählt |
| Verfahren | ein Schritt des Lösungswegs fehlt oder ist falsch ausgeführt, oder die Reihenfolge stimmt nicht |
| Flüchtigkeit/Rechnen | Verständnis da, Ausführung schlampig; der Nutzer erkennt den Fehler selbst, sobald er ihn sieht |
| Notation | Schreibweise weicht von den Notationskonventionen in `CLAUDE.md` ab; ein offensichtlicher Diktatfehler ist nie `Notation` |
| Ohne Begründung | Ergebnis stimmt, aber die verlangte Begründung oder Prüfung der Voraussetzungen fehlt |

## Notiz

Maßstab: Eine neue Sitzung kann damit dort weitermachen, wo der Nutzer stand. Was in Ergebnis, Hilfe und Fehlerart steht, wird nicht wiederholt.

Hinein: was nicht saß, so wie der Nutzer es gesagt oder getan hat („Rotationsrichtung vertauscht“); wobei Hilfe nötig war; die Ursache, nur wenn der Nutzer sie selbst nannte oder zeigte; was schon ging, wenn es die Schwäche eingrenzt; bei `practice` eine auffällige Abweichung der Schwierigkeit vom Original; bei `encode` wo es hakte und was half.

Nicht hinein: Bewertungen wie „noch üben“, Vermutungen als Tatsachen, die Musterlösung, der Gesprächsverlauf. War alles richtig und ohne Hilfe, bleibt die Notiz leer.

## Bewerten

Gilt für `retrieve` und `practice`. Eine Bewertung durch die KI kann falsch sein.

1. Die erwarteten Kernpunkte oder Kriterien stehen **vor der Antwort** fest.
2. Fehlt etwas oder ist etwas falsch, nenne den Punkt **mit Quelle**.
3. Bist du unsicher, sag das und werte **nicht** als `richtig`.
4. Der Nutzer darf widersprechen. Ändert sich die Wertung, entsteht ein Korrektureintrag.

## Korrekturen

- **Wer und wann:** Lern-Skills und Tutor, **nur nach dem Ja des Nutzers**, nur über `korrigieren`.
- **Nur für Fehler in der Dokumentation oder in der damaligen Bewertung,** auch zugunsten des Nutzers. Was der Nutzer später erklärt, nachliefert oder besser kann, ist kein Korrekturgrund.
- Du nennst Nummer, Änderung und **Grund** (Pflicht). Das Skript hängt eine neue Zeile an, die alte bleibt sichtbar, gültig ist die neue Fassung; Datum und Platz bleiben die der ursprünglichen Zeile. Eine weitere Korrektur nennt wieder die ursprüngliche Nummer.
- **Änderbar:** Methode, Kompetenz, Niveau, Typ, Gegenstand, Ergebnis, Hilfe, Fehlerart, Notiz. **Fest:** Nr, ursprüngliches Datum. `unbekannt` bei Niveau oder Hilfe einer älteren Zeile wird nicht geraten, nur durch einen echten Wert ersetzt, wenn ihn die Dokumentation belegt.
- **Streichen** (`"streichen": true`) nur für das, was **nie so passiert ist oder nicht hätte bewertet werden dürfen** (doppelt gespeichert, unbearbeitete Aufgabe bewertet), nie für einen echten Fehlversuch.

## Lesen

Alles wird bei jedem Aufruf aus den Zeilen berechnet; gestrichene Zeilen zählen nicht, frühere Namen aus `LERNZIELE.md` gelten als der heutige Name. `auswerten` nennt je Kompetenz nur Fakten: Zahl und letztes Datum der `encode`-Zeilen, Zahl und Verlauf der Versuche (✓ richtig, ◐ teilweise, ✗ falsch, ○ leer), den letzten Versuch mit Methode, Niveau, Ergebnis und Hilfe, die Fehlerarten, dazu die Kompetenzen aus `LERNZIELE.md` ohne Zeile. Was daraus folgt (üben, wiederholen, weitergehen), entscheidet der Tutor im Gespräch.

| Wer | wofür |
|---|---|
| `/retrieve` | frühere Versuche zum Stoff ansehen (`zeilen`), Fragen darauf ausrichten |
| `generating-practice-sheets` | Kompetenzen aus `LERNZIELE.md` und bisherige Versuche (`auswerten`) für Aufgabenwahl |
| `/loesung` | Fehlerarten früherer Versuche als Stolperfallen |
| Tutor | Lernstand und nächster Schritt |

## Skript `lernlog.py`

Liegt neben dieser Datei. Nicht lesen, nur ausführen: im Modulordner (oder mit `--modul PFAD`), immer mit `python3 -I` und dem **vollen Pfad**, als einzelner Befehl ohne `cd`, Verkettung, Variablen oder `..`.

```bash
python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" auswerten
```

| Befehl | Wirkung |
|---|---|
| `speichern --datei F.json` | prüft und hängt Zeilen an (mehrere auf einmal) |
| `korrigieren --datei F.json` | hängt Korrekturzeilen an |
| `zeilen [--kompetenz TEXT] [--methode M] [--letzte N] [--json]` | gültige Zeilen, auch nach Stichwort im Gegenstand |
| `auswerten [--kompetenz TEXT] [--json]` | Fakten je Kompetenz (siehe „Lesen“) |
| `kompetenzen` | Namen aus Log und `LERNZIELE.md`, mit Zeilenzahl und Hinweis auf falsche Schreibweise |
| `suchen BEGRIFF …` | sucht in den Logs aller Module (`vorwissen.md`) |
| `pruefen-lernziele` | prüft den Aufbau von `LERNZIELE.md` |

**Daten übergeben:** Schreib die JSON-Datei mit dem Write-Werkzeug in den Zwischenordner der Sitzung (Scratchpad), nicht in den Modulordner, und nenne sie hinter `--datei`. Bei einem Fehler schreibt das Skript nichts und nennt den Grund: Aufruf korrigieren.

`speichern` (Felder je Zeile: `kompetenz`, `niveau`, `typ`, `gegenstand`, `ergebnis`, `hilfe`, `fehlerart`, `notiz`; fehlende werden `–`):

```json
{"methode": "retrieve",
 "zeilen": [{"kompetenz": "Quotientenkriterium", "niveau": "Verstehen",
             "typ": "3b Erklären", "gegenstand": "Warum reicht q = 1 nicht?",
             "ergebnis": "teilweise", "hilfe": "keine", "fehlerart": "Unvollständig",
             "notiz": "Gegenbeispiel fehlte"}]}
```

```json
{"methode": "encode",
 "zeilen": [{"gegenstand": "Heap: Invarianten und Array-Darstellung erklärt", "notiz": "Parent-Index zuerst verwechselt, am Beispiel geklärt"}]}
```

`korrigieren` (eine Korrektur oder eine Liste; mit `aenderungen` oder `"streichen": true`):

```json
{"nr": 37, "aenderungen": {"niveau": "Anwenden"}, "grund": "Verfahren war vorgegeben"}
```
