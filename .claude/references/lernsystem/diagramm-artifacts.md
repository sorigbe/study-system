# Diagramm-Artifacts — Farbe, Layout, Lesbarkeit

Gilt für jede Aufgabe, bei der ein HTML/SVG-Artifact erzeugt wird — vor allem Typ 4 (Modellieren und Konstruieren: 4a, 4d, 4c mit grafischem Ziel), aber ebenso eine Aufgabengrafik bei Verfahrensaufgaben (Typ 1b, z.B. ein Graph, in den ein Ablauf eingetragen wird; siehe `aufgabentypen.md`) — unabhängig von der konkreten Notation (ERM, BPMN, UML, Graph, Funktionsgraph, Schaltplan, …). Notationsagnostisch wie `aufgabentypen.md` (gleicher Ordner) selbst: die Regeln hier gelten für jede Notation, ohne dass diese Datei pro Notationstyp erweitert werden muss.

**Geteilte Referenz.** Wird von `generating-practice-sheets` und `loesung` gemeinsam genutzt — Änderungen hier wirken auf beide Skills. Deshalb bewusst skillneutral formuliert: der aufrufende Skill bestimmt die Dateinamen, diese Datei nur Farbe, Layout und Lesbarkeit.

Diese Dateien sind eigenständige lokale `.html`-Dateien (Benennung legt der aufrufende Skill fest, z.B. `aufgabe[N].html` für Aufgabenstellungen, `aufgabe[N]-loesung.html` für Lösungen), keine Artifacts mit Theme-Switching. Fester heller Hintergrund, kein Dark Mode.

`<meta charset="utf-8">` gehört zwingend in den Kopf der HTML-Datei — fehlt sie, werden Umlaute beim Rendern zerschossen (praktisch aufgetreten und nur im gerenderten Bild sichtbar, nicht im Quelltext).

## Farbrollen

Die Palette ist aus dem `dataviz`-Skill übernommen (validierte, CVD-sichere kategoriale Reihenfolge), aber auf abstrakte Diagramm-Rollen statt auf Chart-Serien gemappt. Jede Notation ordnet ihre eigenen Begriffe diesen fünf Rollen zu — z.B. ERM: Entität=Hauptelement, Beziehung=Verbindung, Attribut=Eigenschaft/Label; UML: Klasse=Hauptelement, Assoziation=Verbindung, Attribut/Methode=Eigenschaft/Label; BPMN: Aktivität=Hauptelement, Sequenzfluss=Verbindung; Graph: Knoten=Hauptelement, Kante=Verbindung.

| Rolle | Hex | Verwendung |
|---|---|---|
| Hauptelement | `#2a78d6` (blue) | Entität, Klasse, Aktivität, Knoten — die zentralen Bausteine des Diagramms |
| Verbindung | `#52514e` (secondary ink) | Kanten, Assoziationen, Sequenzflüsse, Pfeile — neutral, damit Linien nicht mit Hauptelementen konkurrieren |
| Eigenschaft/Label | `#008300` (green) | Attribute, Rollennamen, Kardinalitäten, Beschriftungen an Verbindungen |
| Hervorhebung/Fokus | `#eda100` (yellow) | Das, was in der konkreten Aufgabe im Zentrum steht — z.B. die zu ergänzende Stelle bei Typ 4d, oder das neu hinzugefügte Element gegenüber einer Vorlage |
| Fehler/Distraktor | `#e34948` (red) | Nur wenn die Aufgabe selbst falsche/zu korrigierende Elemente zeigt (z.B. ein UML-Diagramm mit einem Fehler, der gefunden werden soll) |

Chrome/Ink (aus `dataviz`, Light-Werte):

| Rolle | Hex |
|---|---|
| Hintergrund (Diagrammfläche) | `#fcfcfb` |
| Haupttext (Titel, Legende) | `#0b0b0b` |
| Sekundärtext (Kardinalitäten, kleine Labels) | `#52514e` |
| Rahmen/Kontur (Boxen) | `rgba(11,11,11,0.10)` |

Regeln:

- Max. 5 Farben pro Diagramm (die fünf Rollen oben) — nicht mehr, auch wenn die Notation mehr Begriffe kennt. Mehrere Begriffe teilen sich eine Rolle, wenn sie strukturell dieselbe Funktion haben.
- Jede Farbe hat innerhalb eines Diagramms durchgehend dieselbe Bedeutung. Nie zwei verschiedene Rollen mit derselben Farbe im selben Diagramm.
- Farbe trägt niemals allein die Bedeutung — Form (Box/Kreis/Raute je nach Notation) und Text-Label bestätigen immer zusätzlich, was ein Element ist. Farbe ist Verstärkung, nicht einziger Träger.
- Text (Labels, Kardinalitäten, Titel) steht immer in Ink-Farben (`#0b0b0b` / `#52514e`), nie in der Hauptelement- oder Verbindungsfarbe selbst — sonst wird z.B. grüner Text auf hellem Grund schwer lesbar.

## Layout-Regeln

- **Raster statt Freihand:** Hauptelemente auf einem gedachten Grid positionieren (gleichmäßige Spalten/Zeilen-Abstände), nicht frei nach Augenmaß platzieren. Reduziert zufällige Überschneidungen strukturell.
- **Mindestabstand:** mind. 24px Leerraum zwischen zwei Hauptelementen (Boxen/Kreisen), gemessen zwischen den Rändern, nicht den Mittelpunkten.
- **`viewBox`-Größe relativ zur Elementanzahl:** grober Richtwert 160–220px Breite/Höhe pro Hauptelement inkl. Abstand. Bei Unsicherheit lieber großzügiger dimensionieren und zentrieren, als eng an den Elementen zu clippen.
- **Labels über Linien:** ein Label auf oder neben einer Verbindungslinie bekommt einen weißen/hellen Hintergrund-Rect hinter dem Text (leicht größer als der Textblock), damit die Linie den Text nicht durchkreuzt und unlesbar macht.
- **Kanten/Pfeile nicht durch Boxen führen:** Verbindungslinien enden exakt am Rand eines Elements, nie mittendurch oder über ein anderes Element hinweg. Wenn eine direkte Linie ein drittes Element kreuzen würde, die Linie umleiten (Knick/Bogen) statt geradeaus durchzuziehen.
- **Text nie clippen:** Boxen/Container so dimensionieren, dass der enthaltene Text mit Innenabstand (mind. 8px Padding) vollständig hineinpasst — Textlänge vorher grob abschätzen, nicht nachträglich per `overflow:hidden` kürzen.
- **Konsistente Elementgröße:** gleichartige Elemente (z.B. alle Entitäten in einem ERM) bekommen dieselbe Grundgröße, es sei denn die Notation verlangt explizit unterschiedliche Größen.

## Beispiel (ERM-Ausschnitt, als Übertragungsmuster für andere Notationen)

Zeigt Farbrollen, Grid-Platzierung, Label-Hintergrund über einer Kante und Mindestabstände. Auf andere Notationen übertragen: Boxform ändern (Raute für BPMN-Gateway, Kreis für UML-Zustand, …), Rollen-Farben und Abstandsregeln beibehalten.

```html
<svg viewBox="0 0 640 260" xmlns="http://www.w3.org/2000/svg" font-family="system-ui, -apple-system, 'Segoe UI', sans-serif">
  <rect width="640" height="260" fill="#fcfcfb" />

  <!-- Verbindung: neutral, endet exakt am Rand beider Boxen -->
  <line x1="180" y1="80" x2="380" y2="80" stroke="#52514e" stroke-width="2" />

  <!-- Label über der Verbindung: Hintergrund-Rect verhindert Durchkreuzung -->
  <rect x="248" y="64" width="64" height="22" fill="#fcfcfb" />
  <text x="280" y="80" text-anchor="middle" dominant-baseline="middle" font-size="13" fill="#52514e">1..n</text>

  <!-- Hauptelement 1: Entität -->
  <rect x="40" y="40" width="140" height="80" rx="4" fill="#fcfcfb" stroke="#2a78d6" stroke-width="2" />
  <text x="110" y="70" text-anchor="middle" font-size="14" font-weight="600" fill="#0b0b0b">Kunde</text>

  <!-- Eigenschaft/Label: Attribut, mind. 24px Abstand zur Entität-Box -->
  <text x="110" y="96" text-anchor="middle" font-size="12" fill="#008300">kundenId</text>

  <!-- Hauptelement 2: Entität, mind. 24px Abstand zur ersten Box (180 -> 380, Lücke 200px) -->
  <rect x="380" y="40" width="140" height="80" rx="4" fill="#fcfcfb" stroke="#2a78d6" stroke-width="2" />
  <text x="450" y="70" text-anchor="middle" font-size="14" font-weight="600" fill="#0b0b0b">Bestellung</text>
  <text x="450" y="96" text-anchor="middle" font-size="12" fill="#008300">bestellNr</text>
</svg>
```

CSS-Variablen-Grundgerüst, falls das Diagramm per HTML/CSS statt reinem SVG aufgebaut wird:

```css
.diagramm-root {
  --bg:            #fcfcfb;
  --ink-primary:   #0b0b0b;
  --ink-secondary: #52514e;
  --rolle-hauptelement: #2a78d6;
  --rolle-verbindung:   #52514e;
  --rolle-eigenschaft:  #008300;
  --rolle-fokus:        #eda100;
  --rolle-fehler:       #e34948;
  --rand:          rgba(11,11,11,0.10);
}
```

## Sichtprüfung (Pflicht)

Ein geschriebenes SVG ist kein geprüftes SVG: Überschneidungen, abgeschnittene Labels und zerschossene Umlaute sieht man im Quelltext nicht. Jedes Diagramm, ob in der Aufgabe oder in der Lösung, wird deshalb gerendert und angesehen, bevor es als fertig gilt:

1. Rendern: `qlmanage -t -s 1400 -o <scratchpad> <datei>.html` (macOS), alternativ `rsvg-convert`, falls verfügbar. Die Bilder liegen im Scratchpad, nicht im Modul.
2. Das PNG mit dem Read-Tool **ansehen**.
3. Gegen die Checkliste unten prüfen.
4. Bei Fehlern korrigieren und erneut rendern, bis das Bild sauber ist.

Ist das Diagramm länger als das Vorschaubild hoch: die einzelnen SVGs getrennt rendern, um auch den unteren Teil zu sehen. Ein abgeschnittenes Vorschaubild ist kein bestandener Check.

## Checkliste vor Ausgabe

Bei jedem gerenderten Diagramm durchgehen:

- [ ] Überschneiden sich zwei Hauptelemente, oder eine Verbindungslinie mit einem Element, das sie nicht verbinden soll?
- [ ] Ist jedes Label vollständig lesbar — kein Text von einer Linie durchkreuzt, keiner am Rand der `viewBox` abgeschnitten?
- [ ] Passt jeder Text mit Innenabstand vollständig in seine Box/Container (kein `overflow:hidden`, kein Clipping)?
- [ ] Wird jede der max. 5 Farbrollen im ganzen Diagramm konsistent für dieselbe Bedeutung verwendet?
- [ ] Ist der Mindestabstand von 24px zwischen Hauptelementen überall eingehalten?
- [ ] Ist die `viewBox` groß genug dimensioniert, oder wirkt das Diagramm gedrängt/eng?

Wird bei diesem Check ein Problem gefunden: Layout korrigieren (Grid anpassen, `viewBox` vergrößern, Linie umleiten) und erneut prüfen, bevor das Artifact als fertig gilt.
