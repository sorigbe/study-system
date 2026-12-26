# Vorwissen aus anderen Modulen

Gilt für den Tutor, `/encode` und `/retrieve`. Logs anderer Module werden **nur gelesen, und nur, wenn das Vorwissen gerade wichtig ist**.

1. **Welches Vorwissen:** Es ergibt sich aus der Ursachensuche beim Scheitern, aus den Verlinkungen im Wissensarchiv (Abschnitt „Voraussetzungen zu einem Thema finden“) oder aus der Modulquelle.
2. **Erst im eigenen Modul** nachsehen (`lernlog.py auswerten`, `zeilen`).
3. **Dann in allen Modulen,** auch archivierten: `lernlog.py suchen BEGRIFF …` mit mehreren Begriffen. Der Befehl liest nur und nennt Modul, Kompetenz, Ergebnis, Hilfe, Niveau und Datum. Aufruf wie in `lernlogs.md`, Abschnitt „Skript“.
4. **Zuordnung prüfen:** Gleiche Namen sind nicht sicher gleicher Inhalt, und verschiedene Namen können dasselbe meinen. Nenne den Treffer mit **Modul und Datum**; bist du unsicher, sag das.
5. **Findest du nichts, ist der Stand unbekannt.** Rate nicht.
6. **Neue Ergebnisse** zu diesem Vorwissen stehen im Log des **aktuellen** Moduls. In andere Module wird nie geschrieben.

## Voraussetzungen zu einem Thema finden

Zwischen Lern-Log und Wissensarchiv wird nichts gespeichert; wer wissen will, worauf ein Thema aufbaut, sucht jedes Mal neu (Kompetenz `wissensrecherche`).

1. **Notiz zum Thema** über den Kopfbegriff der Kompetenz (ohne Zusatz nach Komma, „vs.“ oder Klammer), bei Bedarf mit Begriffen aus `Gegenstand`. Passt keine eindeutig, nimm keine; die Namen im Log und im Wissensarchiv müssen nicht übereinstimmen.
2. **Voraussetzungen nach dem Text wählen,** aus Notiz und `--links`: „Verlinkt auf“ enthält auch Anwendungen und Verwandtes.
3. **Lernstand allein aus dem Log,** über die Auswertung des ganzen Moduls (`lernlog.py auswerten`, `zeilen`; die Voraussetzung stammt oft aus früherem Stoff), nach Kompetenz, nicht nach Notizname. Steht dort nichts, weiter mit Punkt 3 im ersten Abschnitt.
4. **Anker im Log** bleibt die Folienstelle im `Gegenstand`. Der Notizname steht dort nur, wenn eine Frage aus einer Notiz kam.

## `LERNZIELE.md` eines anderen Moduls

Du darfst sie lesen, aber eng begrenzt:

- **Erst die Suche in den Logs** (Punkt 3). Die Datei liest du nur bei einem Treffer dort oder wenn frühere Namen das Zuordnen erschweren.
- **Nur zum Zuordnen** (Kompetenzen, „Voraussetzungen“, frühere Namen). Ein Lernziel ist **kein Beleg** für Können.
- Dort **nie schreiben**; nenne das Modul. Fehlt die Datei, geht es ohne sie.

`suchen` rechnet frühere Namen anderer Module selbst mit; dafür musst du ihre Dateien nicht öffnen.
