// Vorlage für Übungsblätter, Lösungen und Probeklausuren des Lernsystems.
// Wird von md2pdf.py importiert. Design: nah an Uni-Übungsblättern
// (Kopfzeile Modul | Semester · Datum, zentrierter Titel mit Thema,
// Hinweiskasten, fette Aufgabenköpfe, umrahmte Antwortflächen,
// Fußzeile mit "Seite x von y"). Änderungen am Aussehen nur hier.

#let farbe-akzent = rgb("#1f3a5f")
#let farbe-linie = luma(150)
#let farbe-feld = luma(248)

#let kasten = box(
  width: 0.8em, height: 0.8em, stroke: 0.7pt + black, baseline: 0.1em,
)

#let kreuz = box(width: 0.8em, height: 0.8em, stroke: 0.7pt + black, baseline: 0.1em)[
  #place(line(start: (0%, 0%), end: (100%, 100%), stroke: 0.7pt))
  #place(line(start: (0%, 100%), end: (100%, 0%), stroke: 0.7pt))
]

// Antwortfläche: umrahmt, nie über einen Seitenumbruch geteilt.
#let antwort(hoehe) = block(
  breakable: false, width: 100%, height: hoehe,
  stroke: 0.6pt + farbe-linie, radius: 2pt, above: 0.7em, below: 1.1em,
)[]

// Leere Tabellenzelle zum Ausfüllen: Mindesthöhe zum Schreiben.
#let leer = box(height: 0.75cm)

#let aufgabe(nr, punkte) = block(sticky: true, above: 1.6em, below: 0.8em)[
  #text(size: 12.5pt, weight: "bold", fill: farbe-akzent)[Aufgabe #nr]
  #if punkte != none [
    #h(1fr) #text(size: 10.5pt, fill: luma(80))[#punkte #if punkte == 1 [Punkt] else [Punkte]]
  ]
  #v(-0.55em)
  #line(length: 100%, stroke: 0.5pt + farbe-linie)
]

// Zwischenüberschrift (z. B. "(a)" in Lösungen oder "## Themenfokus").
#let unterkopf(body) = block(sticky: true, above: 1.1em, below: 0.6em)[
  #text(weight: "bold")[#body]
]

// Teilaufgabe "a) …" mit hängendem Einzug; klebt am folgenden Element.
#let teil(label, body) = block(sticky: true, above: 0.9em, below: 0.5em)[
  #grid(columns: (1.7em, 1fr), column-gutter: 0.2em, [*#label*], body)
]

#let codeblock(body) = block(
  width: 100%, fill: farbe-feld, inset: (x: 8pt, y: 6pt), radius: 2pt,
  stroke: 0.4pt + luma(220), breakable: false,
)[#set text(size: 9.5pt); #body]

#let abbildung(pfad, nr) = block(breakable: false, above: 0.8em, below: 1em)[
  #align(center)[#image(pfad, width: 100%)]
  #align(center)[#text(size: 9.5pt, fill: luma(80))[Abbildung #nr]]
]

#let hinweise(body) = block(
  width: 100%, inset: 9pt, radius: 2pt, stroke: 0.6pt + farbe-linie,
  above: 1em, below: 1.2em,
)[
  #text(weight: "bold", size: 10pt)[Hinweise] \
  #set text(size: 10pt)
  #body
]

#let blatt(
  modul: "", kuerzel: "", art: "Übungsblatt", nr: none, thema: none,
  semester: "", datum: "", loesung: false, gesamt: none, anzahl: none,
  fusstext: "", body,
) = {
  set document(title: art + if nr != none { " " + nr } else { "" })
  set text(font: "New Computer Modern", size: 11pt, lang: "de")
  set par(justify: true, leading: 0.62em, spacing: 0.9em)
  show raw: set text(font: "DejaVu Sans Mono", size: 0.88em)
  set list(indent: 0.6em, body-indent: 0.5em)
  set enum(indent: 0.6em, body-indent: 0.5em)
  set table(stroke: 0.5pt + farbe-linie, inset: (x: 6pt, y: 5pt))
  show table: set par(justify: false)
  show table: set text(size: 10pt, hyphenate: true)
  set page(
    paper: "a4",
    margin: (x: 2.2cm, top: 2.6cm, bottom: 2.3cm),
    header: [
      #set text(size: 9pt, fill: luma(70))
      #modul #if kuerzel != "" [(#kuerzel)] #h(1fr) #semester #if datum != "" [· #datum]
      #v(-0.6em)
      #line(length: 100%, stroke: 0.4pt + farbe-linie)
    ],
    footer: context [
      #set text(size: 9pt, fill: luma(70))
      #fusstext #h(1fr) Seite #counter(page).display() von #counter(page).final().first()
    ],
  )

  // Titelblock
  align(center)[
    #v(0.2em)
    #text(size: 20pt, weight: "bold")[
      #if loesung [Lösung: ] #art #if nr != none [#nr]
    ]
    #if thema != none [
      #v(-0.3em)
      #text(size: 13pt)[Thema: #thema]
    ]
    #if gesamt != none or anzahl != none [
      #v(-0.2em)
      #text(size: 10pt, fill: luma(70))[
        #if anzahl != none [#anzahl Aufgaben]
        #if gesamt != none and anzahl != none [ · ]
        #if gesamt != none [#gesamt Punkte]
      ]
    ]
  ]
  v(0.4em)
  body
}
