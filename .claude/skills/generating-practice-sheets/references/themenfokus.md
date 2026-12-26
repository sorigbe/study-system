# Lernziel und Themenfokus

Aufgaben richten sich im Modulordner nach den **Kompetenzen** aus `LERNZIELE.md` und nach dem, was das Lern-Log zu ihnen zeigt. Grundlage: `lernlogs.md`. Nur im Modulordner. Der Generator holt den Stand selbst:

```bash
lernlog.py kompetenzen
lernlog.py zeilen --kompetenz "[Kompetenz]"
lernlog.py auswerten --kompetenz "[Kompetenz]"
```

Zählt ein Thema keine Kompetenz, such mit `lernlog.py suchen BEGRIFF`. Gibt es keine Einträge, gibt es keinen Themenfokus; das Lernziel gilt trotzdem. Die Ausgabe ist verdeckt: Im Chat und auf dem Blatt erscheint daraus und aus `LERNZIELE.md` nichts. Du beurteilst selbst, was offen ist; das Skript liefert nur Fakten.

## Ausrichtung am Lernziel

Gibt es in `LERNZIELE.md` ein Lernziel zum Thema, richtest du dich nach seinen Kompetenzen und dem Log. Ohne Lernziel gelten Thema und Material.

- **Auswahl:** Zuerst Kompetenzen, bei denen das Log auf ihrem Zielniveau **keinen richtigen Versuch ohne Hilfe** zeigt (nicht richtig, nur mit Hilfe, nie versucht; ein Erfolg auf einer anderen Stufe zählt nicht), danach die übrigen.
- **Stufe:** Eine vom Nutzer genannte geht vor. Sonst zielt die Aufgabe auf das Zielniveau; wo ein früherer Versuch nicht richtig war, auf dessen Stufe. Ohne Wunsch gehst du nicht über den Anspruch von Lernziel und Altklausuren hinaus.
- **Schwierigkeit** ergibt sich aus der Quelle der Aufgabe (Uni-Übungsblatt, Altklausur, Testat, eigene Aufgabe). Es gibt dafür keine eigene Spalte; `/practice` trägt die Quelle in den Gegenstand ein und Abweichungen vom Original in die Notiz. Die Lösungsdatei hält sie in der Zeile `Vorlage:` fest (SKILL.md, „Angaben je Aufgabe“).
- **Kompetenz** der Aufgabe: die aus `LERNZIELE.md`, wenn die Aufgabe sie prüft (nicht nur eine ihrer „Voraussetzungen“) (`lernlogs.md`, „Kompetenz“). Ein Name nur aus `LERNZIELE.md` ist nicht „(neu)“.
- **Noch nicht behandelt** (laut Kursstand): Von dir aus nimmst du es nicht dazu. Verlange ich es oder gehört es zum genannten Material, bleibt es.
- Ob ein Lernziel passt, ändert nichts an den Aufgaben, die der Umfang aus dem Material verlangt. Die Probeklausur folgt ihrem Bauplan aus den Altklausuren.

## Was in den Fokus kommt

Reihenfolge:

1. **Nicht richtige Versuche** (Ergebnis `teilweise`, `falsch`, `leer`) zum Thema: je Stelle eine (Teil-)Aufgabe in **neuer Form** auf **gleicher Stufe**, nie dieselbe Frage. Die Notiz sagt, woran es lag.
2. Kompetenzen ohne Beleg auf dem Zielniveau.
3. Aufgabentypen, bei denen mehrere Versuche zum Thema nicht richtig waren: mindestens eine Aufgabe dieses Typs, in der Form, die `aufgabentypen.md` verlangt.
4. Übrige Kompetenzen, wenn noch Platz ist.

**Noch nichts erarbeitet:** Gibt es zum Thema weder `encode`- noch andere Zeilen und scheint es dem Nutzer neu, nimmst du es von dir aus nicht auf und nennst es am Ende im Chat mit `/encode`. Verlangt der Nutzer es ausdrücklich, sagst du einmal, was dagegen spricht; er entscheidet.

**Von heute:** Steht zu einer Kompetenz des Blatts heute eine `encode`-Zeile oder ein nicht richtiger Versuch (`datum` gleich heute), empfiehlst du **einmal**, dieses Blatt erst an einem späteren Tag zu üben, ohne die Aufgabe oder das Thema zu nennen. Die Aufgabe bleibt im Blatt.

## Von der Fehlerart zur Aufgabe

| Fehlerart / Ergebnis | Geeignete Aufgaben |
|---|---|
| `leer` | derselbe Typ, neue Instanz; bei Freitext 3a oder 3b |
| Unvollständig | Freitext mit verlangter Anzahl Aspekte (3a, 3b), Punktelogik sichtbar |
| Ohne Begründung | Erklären oder Begründen (3b), Entscheiden mit Begründung (3d) |
| Verwechslung | Vergleichen (3c), Wahr/Falsch mit Konzeptverwechslung, Zuordnen (2) |
| Geltungsbereich | Wahr/Falsch mit Grenzfall oder falscher Voraussetzung, Entscheiden (3d), Gegenbeispiel (3e) |
| Falsch | derselbe Typ, neue Instanz mit derselben Falle |
| Fehlverständnis | derselbe Typ mit der Falle aus `notiz`; wenn passend, dazu eine kurze Erklär-Teilaufgabe (3b) |
| Verfahren | Verfahren ausführen (1b), Schrittfolge begründen (3b), vorgegebenen Lösungsweg beurteilen (3d) |
| Flüchtigkeit/Rechnen, Notation | kein eigener Zuschnitt; höchstens dieselbe Aufgabenart im normalen Umfang |

Die Vorschläge gelten nur, soweit die **gleiche Stufe** erhalten bleibt. Ist ein vorgegebener Lösungsweg zu beurteilen oder eine offene Stelle auf `Bewerten` oder `Erschaffen`, gilt für solche Aufgaben `aufgabenarten.md`, samt der Bedingung „erst nach erstem Verständnis“.

## Regeln

- Quellmaterial, vor allem Altklausuren, bleibt maßgeblich für Stil, Schwierigkeit und Prüfungslogik; Fokus und Lernziel steuern nur Auswahl und Variation.
- Der Themenfokus erhöht die Schwierigkeit nicht künstlich. Eine Steigerung gibt es nur bei `gezielt` (`uebungsarten.md`).
- Bei einer Übungsart bestimmt sie Zahl und Anlage der Aufgaben (`uebungsarten.md`), der Fokus liefert, woran geübt wird. Auf einem gemischten Blatt darf eine wiederaufgegriffene Stelle nicht erkennen lassen, welches Verfahren sie braucht.
- Die Aufgabe prüft dieselbe Fertigkeit und trifft die Schwachstelle.
- Auf dem Blatt ist kein Fokus erkennbar, auch nicht durch Reihenfolge oder Überschriften.
- In der Lösungsdatei steht **kein** eigener Fokus-Abschnitt; die Zeilen `Kompetenz:`, `Niveau:` und `Vorlage:` je Teilaufgabe reichen. Verwende die Namen exakt wie in `lernlog.py kompetenzen`.
