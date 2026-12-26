# Wochenplanung

Gilt für den **Studienbegleiter** (Claude in `03 Studium/`). Beschreibt, wie der Wochenplan eines Semesters entsteht, wo er steht und wie er in die Module kommt. Zweck: im Vorlesungsbetrieb bleiben und nicht zurückfallen. Der Plan legt fest, an welchem Wochentag was nachgearbeitet, bearbeitet und abgegeben wird und an welchen Tagen für ein Modul nichts ansteht.

## Zwei Orte

| Ort | Inhalt | Rolle |
|---|---|---|
| `03 Studium/WOCHENPLAN.md` | alle Module des laufenden Semesters, Gesamtwoche, Stunden, Puffer, feste Sperrzeiten | **Original** |
| `## Modulablauf` in der `MODUL.md` jedes Moduls | nur der Teil dieses Moduls | Kopie, damit der Tutor ihn kennt |

- **Reihenfolge:** Jede Änderung geht zuerst ins Original, dann in den betroffenen Modulablauf. So passt das Gesamtpaket, und beide bleiben gleich.
- **Wer ändert:** nur der Studienbegleiter, nach dem Ja des Nutzers. Der Tutor liest den Modulablauf und schickt den Nutzer für Änderungen in eine Sitzung in `03 Studium/`.
- **Gültigkeit:** ein Semester. Beim Semesterwechsel das Original nach `99 Archiv/` verschieben, mit dem Semester im Namen (z. B. `WOCHENPLAN 2026-27-WS.md`), und neu planen.

## Was hineingehört

- Feste Wochentage und Uhrzeiten: Termine (Vorlesung, Übung, Tutorium) und eigene Blöcke (nacharbeiten, Blatt anfangen, bearbeiten, abgeben).
- Wann Material erscheint und wann die wiederkehrende Frist ist, relativ zur Woche W.
- Nur, was sich wöchentlich oder in festem Abstand wiederholt. Keine Kalenderdaten, keine Blattnummern, keine einmaligen Leistungen (Testate, Klausuren, Präsentationen); die stehen in Kalender und Notion.

## Ablauf der Planung

1. **Module feststellen:** die Modulordner des laufenden Semesters. Je Modul `MODUL.md` (Modulaufbau, Leistungen) und `01 Orga/` lesen.
2. **Je Modul klären:** welche Termine fest sind; wann Material erscheint; bis wann abzugeben ist; welche Übung zu welcher Vorlesung gehört; ob sich Termine überschneiden. Was aus den Unterlagen nicht hervorgeht, den Nutzer fragen, nie raten.
3. **Kalender prüfen:** **alle** Kalender des Nutzers über mehrere Wochen, nicht nur den Study-Kalender. Auch private Termine sperren Zeiten. Feste Veranstaltungen aus den Unterlagen, die nicht im Kalender stehen, ebenfalls berücksichtigen oder nachfragen.
4. **Planen**, alle Module zusammen:
   - Vorlesung nacharbeiten ist die Vorbereitung auf Übung und Blatt und liegt davor; keine eigene Aufgabe „Übung vorbereiten“.
   - Lange Aufgaben auf mehrere Tage verteilen (anfangen, bearbeiten, fertigstellen, abgeben).
   - Vor jeder Frist möglichst 1 bis 2 Tage Puffer.
   - Freie Pufferblöcke lassen, die keinem Modul gehören.
5. **Zeigen:** je Modul eine Tabelle (Form unten), die Gesamtwoche, eigene Arbeitsstunden je Modul und Aufgabe (ohne Veranstaltungen und Puffer), freie Puffer und jede Überschneidung. Nach den Wünschen des Nutzers anpassen.
6. **Speichern**, erst nach dem Ja: zuerst `WOCHENPLAN.md`, dann den `## Modulablauf` jedes Moduls. Beides gegeneinander prüfen.
7. **Aufgaben, nur auf Wunsch:** wiederkehrende Notion-Aufgaben über `/notion-tasks` anlegen oder anpassen. Allgemeine Namen ohne Nummern; die `Description` sagt so genau, dass sie ohne Gesprächsverlauf verständlich ist: welches Blatt oder welche Vorlesung gemeint ist (über die Frist oder den Abstand beschrieben), was jetzt zu tun ist, wofür, wann fertig, was danach kommt oder bei Verzug gilt.

## Form der Modultabelle

**Spalten sind die Tage Mo bis So, Zeilen die Wochen** `W`, `W+1`, bei Bedarf `W+2` (höchstens drei). Die Tabelle zeigt **einen** Durchlauf, beginnend in der Woche, in der Material oder Vorlesung kommt; keine zusätzliche Summenzeile über alle Durchläufe. `–` heißt: an diesem Tag steht in diesem Durchlauf nichts für das Modul an. Abgaben und Fristen fett. Gilt etwas nur alle zwei Wochen, steht es dabei.

Aufbau des Abschnitts in der `MODUL.md`:

```markdown
## Modulablauf

Fester Wochenplan dieses Moduls für das laufende Semester und was seine Blöcke bedeuten. Feste Wochentage und Uhrzeiten, keine Kalenderdaten und keine einmaligen Fristen (die stehen in Kalender und Notion). Geplant und geändert wird er vom Studienbegleiter (Sitzung in `03 Studium/`, Original: `03 Studium/WOCHENPLAN.md`); der Tutor liest ihn nur.

**So liest du die Tabelle:** Sie zeigt einen Durchlauf. Übungen, Blätter und Abgaben darin gehören zur Vorlesung der Woche W.

### Wochenplan

| Woche | Mo | Di | Mi | Do | Fr | Sa | So |
|---|---|---|---|---|---|---|---|
| **W** | … | … | … | … | … | … | … |
| **W+1** | … | … | … | … | … | … | … |

### Was die Blöcke bedeuten

| Block | Was du tust | Art | Lernphase |
|---|---|---|---|
| … | … | Termin oder Aufgabe | Input, Verstehen, Abrufen und Anwenden oder Anwenden |

- **Besonderheiten:** …
```

Welche Übung und Abgabe zu welcher Vorlesung gehört, zeigt allein die Tabelle; es gibt dafür keinen eigenen Punkt „Zuordnung“. Stimmt der Satz „So liest du die Tabelle“ für ein Modul nicht oder ist das nicht bekannt, entfällt er dort. „Was die Blöcke bedeuten“ erklärt jedes Stichwort der Tabelle. Tätigkeiten ohne festen Tag (z. B. Vertiefen vor der Klausur) stehen nur hier, mit „(ohne festen Tag)“. Solange es für ein Modul keinen Plan gibt, steht unter `### Wochenplan` nur: `_Wochenplan wird nachgeliefert._` Unbekanntes bleibt `_noch nicht bekannt, muss nachgetragen werden_`.
