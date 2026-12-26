---
name: lernziele
description: Leitet Lernziele eines Moduls aus dem Material ab oder überprüft die vorhandenen (Belege, Niveau, Voraussetzungen, Zusammenlegen, Streichen). Verwenden, sobald es im Modulordner um LERNZIELE.md geht, etwa bei neuen Vorlesungen, Übungsblättern, Testaten, Altklausuren oder Klausurhinweisen, bei „lass uns die Lernziele anpassen“, „haben wir neue Belege?“, „prüf meine Ziele“, auch ohne das Wort Skill. Nicht während eines Versuchs ohne Hilfe.
argument-hint: "[Material oder Thema] [optional: ableiten | review]"
allowed-tools: Read, Bash(ls *), Bash(pdftotext -layout *), Bash(python3 -I "/path/to/study-system/.claude/references/lernsystem/lernlog.py" *)
---

# Skill: lernziele

Du bringst die `LERNZIELE.md` **eines** Moduls auf Stand. Sie soll vollständig genug für die Klausur sein und klein genug, dass ich sie überblicken und abarbeiten kann.

Lies zuerst im Ordner `03 Studium/` unter `.claude/references/lernsystem/` **`lernziele.md`** (was eine Zeile ist, welche Belege zählen, Form, Zeigen und Speichern) und `niveau-kriterien.md`. Diese Regeln gelten; hier steht nur der Ablauf.

Nur in einer Sitzung im Modulordner. Sonst nenne mir den Ordner.

## 1. Anlass und Art

Es gibt zwei Arten. Entscheidend ist der **Inhalt**, nicht die Art der Datei: Ein neues Übungsblatt kann beides auslösen.

| Art | Wann | Ergebnis |
|---|---|---|
| **Ableiten** | Stoff, zu dem es noch kein Thema oder keine Zeile gibt | neue Themen und Zeilen |
| **Review** | Stoff steht schon drin; neue Aufgaben oder Hinweise, oder ich will prüfen | Belege, Änderungen, Verschlanken |

Habe ich nichts genannt, vergleiche Material und Kursstand (`MEMORY.md`) mit `LERNZIELE.md` (`Grundlage Inhalt`, Spalte `Beleg`). Sag in ein bis zwei Sätzen, was du gefunden hast und welche Art du machst, und fang an. Kommt beides vor, mach beides und zeig es getrennt. Gibst du mir eine Art vor, gilt sie.

## 2. Material lesen

Nach `lernziele.md`, Abschnitt „Lesen“. Neue Blätter, Testate und Klausuren liest du Aufgabe für Aufgabe, auch Abbildungen; eine Stichwortsuche genügt nur, um ältere Aufgaben zu finden.

## 3a. Ableiten

Bilde Themen und Zeilen. Prüfe vor jeder neuen Zeile, ob eine vorhandene dieselbe Leistung schon verlangt: Dann ist es ein Beleg oder eine Anpassung. Leite aus den Aufgaben ab, nicht aus den Folien, und gewichte jede Zeile nach „Wie stark belegt“.

## 3b. Review

Ohne Auftrag zum ganzen Modul prüfst du die Themen, die der Anlass berührt. Beim ganzen Modul gehst du Thema für Thema vor.

1. **Neue Belege** zu vorhandenen Zeilen, und ihre Stärke neu bestimmen.
2. **Niveau und Formulierung** gegen den stärksten Beleg.
3. **Voraussetzungen** stimmig und im ganzen Modul gesucht.
4. **Verschlanken:** Zeilen, die man gleich üben würde, zusammenlegen; Zeilen streichen, die kein gültiger Beleg mehr trägt oder die nur Voraussetzung sind. Nenne die Folgen („Ändern“ in `lernziele.md`).
5. **Belegform:** unleserliche Kürzel und Hinweise, die allein stehen, ohne dass ich sie bestätigt habe.

Verlangt eine Aufgabe etwas, das keine Zeile abdeckt, zeig das getrennt als neue Zeile.

## 4. Zeigen

Nach `lernziele.md`, „Was du zeigst“: nummerierte Änderungen, stark belegte Zeilen zuerst, dann die Aufgabenliste und „Unsicher“. Findest du nichts zu ändern, sag das; erfinde keine Änderung.

## 5. Nach meinem Ja

1. Speichere nur das Angenommene und lass `lernlog.py pruefen-lernziele` laufen.
2. Sieh die Klausurhinweise in `MEMORY.md` durch: Sagt einer nur noch, was jetzt als Zeile mit Aufgabenbeleg dasteht, schlag vor, ihn zu entfernen, samt seiner Nennung im `Beleg`. Hinweise zu Gewicht, Format oder Ausschlüssen bleiben. Ändern nach `modulmemory.md`, nur nach Ja.
