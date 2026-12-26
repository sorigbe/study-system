# Vorlagenarchiv aufräumen

Gilt gelegentlich und nur auf Wunsch des Nutzers, nie als Teil eines Syncs. Ergänzt `sync-modus.md`, Abschnitt „Vorlagenversionen pflegen“. Deren Versionstabelle ist die Änderungsgeschichte: Genannte Versionen müssen nicht mehr in `versionen/` liegen.

**Wozu das Archiv da ist:** Der Sync erkennt damit alten, unveränderten Vorlagentext in einem Modul und hebt ihn. Eine Version, auf deren Stand kein Modul mehr ist, wird dafür nicht mehr gebraucht.

## Ablauf

1. **Alle initialisierten Module prüfen,** ohne etwas zu ändern: jeden Abschnitt von `CLAUDE.md` und `MODUL.md` gegen die jeweilige Vorlage und ihre archivierten Versionen (Vergleich wie in `sync-modus.md`), dazu den Zweck-Block von `MEMORY.md` und `LERN-LOG.md`.
2. Steht ein Modul noch auf einem alten Stand, zuerst `/init-modul sync all` (startet der Nutzer) oder diesen Stand behalten.
3. **Behalten** je Vorlage: immer die höchste Version (sie ist der aktuelle Stand; Schritt 0 in `SKILL.md` vergleicht damit) und alles ab dem ältesten Stand, den noch ein Modul nutzt. Solange ein Umbau zurückgesetzt werden können soll, auch den Stand davor. Versionen alter Dateien, die nicht mehr angelegt werden und gegen die der Sync nichts vergleicht, können ganz weg.
4. Doppelte Dateien (Name mit „ 2“) nur löschen, wenn sie byte-gleich mit dem Original sind.
5. **Vorher** die Liste zeigen und das Ja abwarten. Dann den ganzen Ordner `versionen/` nach `~/.claude/backups/init-modul-versionen-JJJJ-MM-TT/` sichern (es gibt kein Git), erst danach löschen.
6. **Nicht neu nummerieren.** Lücken sind harmlos; die nächste Version ist die höchste plus eins.

**Folge:** Kommt später eine sehr alte Moduldatei aus einer Sicherung oder einem Archiv zurück, meldet der Sync ihre alten Abschnitte als GEÄNDERT. Er überschreibt nichts; sie werden von Hand nachgezogen.

## Bisher aufgeräumt

| Datum | Ergebnis | Sicherung |
|---|---|---|
| 2026-11-30 | 89 von 94 Dateien gelöscht; übrig `claude-md` v35 und v36, `memory-md` v9, `lern-log` v1, `settings-local-json` v4 | `~/.claude/backups/init-modul-versionen-2026-11-30/` |
