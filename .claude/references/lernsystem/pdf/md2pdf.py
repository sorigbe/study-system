#!/usr/bin/env python3
"""Baut aus einer Übungsblatt-, Lösungs- oder Probeklausur-Markdown-Datei ein PDF.

Die .md bleibt unverändert und ist die einzige Quelle. Alle Layout-Entscheidungen
(Antwortflächen, Tabellenbreiten, Diagramme, Kopf- und Fußzeile) trifft dieses
Skript aus der Struktur der .md. Satz mit Typst über die Vorlage blatt.typ.

Aufruf:
    md2pdf.py BLATT.md [--loesung] [--out ZIEL.pdf] [--datum JJJJ-MM-TT]

Ohne --datum gilt das Änderungsdatum der .md (Kopfzeile: Semester und Datum). [--typ-behalten]

Ohne --out landet das PDF neben der .md (gleicher Stamm, Endung .pdf).
--loesung: keine Antwortflächen, Titel "Lösung: …". Wird automatisch gesetzt,
wenn der Dateiname auf " Lösung.md" endet.

Optionale Steuerung in der .md (in Markdown unsichtbar):
    <!-- platz: 6cm -->   Höhe der Antwortfläche der aktuellen Teilaufgabe
    <!-- platz: 0 -->     keine Antwortfläche für die aktuelle Teilaufgabe
    <!-- seitenumbruch --> Seitenumbruch an dieser Stelle

Benötigt: pandoc, typst (Homebrew). Exit-Code 0 bei Erfolg.
"""
import argparse, datetime, json, os, re, shutil, subprocess, sys, tempfile, unicodedata
from pathlib import Path

HIER = Path(__file__).resolve().parent
VORLAGE = HIER / "blatt.typ"
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]
ZEICHEN_VERBEN = re.compile(r"\b(Zeichnen|zeichnen|Skizzieren|skizzieren|Modellieren|modellieren|Ergänzen Sie die Abbildung)\b")
PUNKTE = re.compile(r"\((\d+(?:[.,]\d+)?)\s*Punkte?\)")
TEIL_LABEL = re.compile(r"^([a-z])\)$")
CHECK = "☐"
KREUZ = "☒"


def nfc(s):
    return unicodedata.normalize("NFC", s)


# ---------------------------------------------------------------- Typst-Ausgabe

def tstr(s):
    """Text als Typst-String-Ausdruck: wird nie als Markup interpretiert."""
    s = s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return '#"' + s + '"'


class Konverter:
    def __init__(self, md_pfad, loesung, build):
        self.md = md_pfad
        self.loesung = loesung
        self.build = build
        self.mathe = []          # (index, tex, display)
        self.abb_nr = 0
        self.abb_karte = {}      # html-Dateiname -> Abbildungsnummer
        self.wartende_abb = []   # nach dem aktuellen Absatz einzufügen
        self.stamm = re.sub(r" Lösung$", "", nfc(md_pfad.stem))
        self.vor_code = ""

    # ---- Inlines
    def inl(self, xs):
        out, puffer = [], []

        def flush():
            if puffer:
                out.append(tstr("".join(puffer)))
                puffer.clear()

        for x in xs:
            t, c = x["t"], x.get("c")
            if t == "Str":
                puffer.append(c.replace(CHECK, "\x00").replace(KREUZ, "\x01"))
            elif t in ("Space", "SoftBreak"):
                puffer.append(" ")
            else:
                self.vor_code = "".join(puffer)
                flush()
                out.append(self.inl_komplex(t, c))
        flush()
        s = "".join(out)
        # ☐ als gezeichnetes Kästchen (Glyph fehlt in Serifenschriften)
        return s.replace("\x00", '"#kasten#"').replace("\x01", '"#kreuz#"')

    def inl_komplex(self, t, c):
        if t == "LineBreak":
            return "#linebreak()"
        if t == "Emph":
            return "#emph[" + self.inl(c) + "]"
        if t == "Strong":
            return "#strong[" + self.inl(c) + "]"
        if t == "Strikeout":
            return "#strike[" + self.inl(c) + "]"
        if t == "Underline":
            return "#underline[" + self.inl(c) + "]"
        if t == "Superscript":
            return "#super[" + self.inl(c) + "]"
        if t == "Subscript":
            return "#sub[" + self.inl(c) + "]"
        if t == "SmallCaps":
            return "#smallcaps[" + self.inl(c) + "]"
        if t == "Code":
            code = c[1]
            m = re.search(r"(?:Aufgabe-|aufgabe)(\d+)(?: Lösung|-loesung)?\.html", nfc(code))
            if m:
                ersatz = self.abbildung_fuer(nfc(code), m.group(1))
                if self.vor_code.rstrip().endswith("Abbildung") and ersatz.startswith("Abbildung "):
                    ersatz = ersatz[len("Abbildung "):]
                return tstr(ersatz)
            return "#raw(" + json.dumps(code, ensure_ascii=False) + ")"
        if t == "Quoted":
            q = ("„", "“") if c[0]["t"] == "DoubleQuote" else ("‚", "‘")
            return tstr(q[0]) + self.inl(c[1]) + tstr(q[1])
        if t == "Link":
            return self.inl(c[1])
        if t == "Span":
            return self.inl(c[1])
        if t == "Math":
            i = len(self.mathe)
            self.mathe.append((i, c[1], c[0]["t"] == "DisplayMath"))
            return f"@@MATHE{i}@@"
        if t == "RawInline":
            return ""
        if t == "Image":
            return self.inl(c[1])
        if t == "Note":
            return ""
        if t == "Cite":
            return self.inl(c[1])
        return ""

    def abbildung_fuer(self, code, nr_aufgabe):
        """Ersetzt `…Aufgabe-N.html` durch 'Abbildung k' und merkt das Diagramm vor."""
        name = code.split("/")[-1]
        if not name.startswith(self.stamm):
            name = f"{self.stamm} {name}"
        if name in self.abb_karte:
            return f"Abbildung {self.abb_karte[name]}"
        pfad = self.md.parent / name
        if not pfad.exists() and (self.md.parent / code.split("/")[-1]).exists():
            pfad = self.md.parent / code.split("/")[-1]   # ältere Namen wie aufgabe13.html
        if not pfad.exists():
            # Diagramme liegen bei Lösungen in 21, bei Blättern in 20
            kandidaten = [k for k in self.md.parent.glob("*.html")
                          if re.search(rf"Aufgabe-{nr_aufgabe}( Lösung)?\.html$", nfc(k.name))
                          and nfc(k.name).startswith(self.stamm)]
            exakt = [k for k in kandidaten if nfc(k.name) == nfc(name)]
            passend = [k for k in kandidaten if (" Lösung" in nfc(k.name)) == ("Lösung" in name or "loesung" in name)]
            kandidaten = exakt or passend or kandidaten
            if not kandidaten:
                return code
            pfad = kandidaten[0]
        svg = re.search(r"<svg.*?</svg>", pfad.read_text(encoding="utf-8"), re.S)
        if not svg:
            return code
        self.abb_nr += 1
        k = self.abb_nr
        ziel = self.build / f"abb{k}.svg"
        ziel.write_text(svg.group(0), encoding="utf-8")
        self.abb_karte[name] = k
        self.wartende_abb.append(f'#abbildung("abb{k}.svg", {k})')
        return f"Abbildung {k}"

    # ---- Hilfen
    @staticmethod
    def text_von(xs):
        r = []
        for x in xs:
            t, c = x["t"], x.get("c")
            if t == "Str":
                r.append(c)
            elif t in ("Space", "SoftBreak", "LineBreak"):
                r.append(" ")
            elif t == "Code":
                r.append(c[1])
            elif t in ("Emph", "Strong", "Strikeout", "Underline", "SmallCaps", "Superscript", "Subscript"):
                r.append(Konverter.text_von(c))
            elif t in ("Quoted",):
                r.append(Konverter.text_von(c[1]))
            elif t in ("Link", "Span", "Image", "Cite"):
                r.append(Konverter.text_von(c[1]))
            elif t == "Math":
                r.append(c[1])
        return "".join(r)

    def zellen_text(self, zelle):
        return nfc(" ".join(self.block_text(b) for b in zelle[4])).strip()

    def block_text(self, b):
        if b["t"] in ("Para", "Plain"):
            return self.text_von(b["c"])
        if b["t"] == "CodeBlock":
            return b["c"][1]
        return ""


def punkte_aus(text):
    m = PUNKTE.search(text)
    return float(m.group(1).replace(",", ".")) if m else None


def flaeche(punkte, text):
    """Höhe der Antwortfläche in cm aus Punktzahl und Art der Teilaufgabe."""
    zeichnen = bool(ZEICHEN_VERBEN.search(text))
    p = punkte if punkte is not None else 2
    if zeichnen:
        return max(6.0, min(12.0, 2.0 * p + 2.5))
    return max(2.5, min(8.0, 1.2 * p + 1.2))


# ---------------------------------------------------------------- Tabellen

def tabelle(kv, c):
    _, _, colspecs, kopf, koerper, _ = c
    kopfzeilen = kopf[1]
    zeilen = []
    for k in koerper:
        zeilen += k[3]
    ncol = len(colspecs)

    def zellen(z):
        return z[1]

    alle_texte = [[kv.zellen_text(cl) for cl in zellen(z)] for z in zeilen]
    kopf_texte = [[kv.zellen_text(cl) for cl in zellen(z)] for z in kopfzeilen]
    hat_check = any(CHECK in t or KREUZ in t for r in alle_texte for t in r)
    leer_spalte = [all((r[i] == "" if i < len(r) else True) for r in alle_texte) and len(alle_texte) > 0
                   for i in range(ncol)]
    hat_leer = any(t == "" for r in alle_texte for t in r)
    maxlen, maxwort = [], []
    for i in range(ncol):
        ls = [len(r[i]) for r in alle_texte + kopf_texte if i < len(r)]
        maxlen.append(max(ls) if ls else 0)
        ws = [len(w) for r in alle_texte + kopf_texte if i < len(r) for w in r[i].split()]
        maxwort.append(max(ws) if ws else 0)

    # Spaltenbreiten
    if hat_check:
        art = "mc"
        breit = max(range(ncol), key=lambda i: maxlen[i])
        breiten = ["1fr" if i == breit else "auto" for i in range(ncol)]
        ausrichtung = "(" + ", ".join("left" if i == breit else "center" for i in range(ncol)) + ",)"
    elif hat_leer:
        art = "antwort"
        breiten = []
        for i in range(ncol):
            if leer_spalte[i]:
                breiten.append("1.5fr")
            elif maxlen[i] <= 14:
                breiten.append("auto")
            else:
                breiten.append(f"{min(1.6, max(0.8, maxlen[i] / 45, maxwort[i] / 14)):.2f}fr")
        ausrichtung = "left"
    else:
        art = "daten"
        if sum(maxlen) <= 70:
            breiten = ["auto"] * ncol
        else:
            breiten = [("auto" if m <= 12 else f"{min(2.0, max(0.6, m / 40, w / 14)):.2f}fr")
                       for m, w in zip(maxlen, maxwort)]
        ausrichtung = "left"

    def zelle(cl, im_kopf):
        bl = cl[4]
        inhalt = "".join(kv.blocks_inline(bl))
        if not im_kopf and inhalt.strip() == "" and art != "daten":
            return "table.cell(fill: farbe-feld)[#leer]"
        if im_kopf:
            return "[#strong[" + inhalt + "]]"
        return "[" + inhalt + "]"

    teile = []
    for z in kopfzeilen:
        teile.append("table.header(" + ", ".join(zelle(cl, True) for cl in zellen(z)) + ")")
    for z in zeilen:
        cs = [zelle(cl, False) for cl in zellen(z)]
        cs += ["[]"] * (ncol - len(cs))
        teile.append(", ".join(cs))
    stroke = "(x, y) => (bottom: 0.5pt + farbe-linie, top: if y == 0 { 0.5pt + farbe-linie })" if art == "mc" \
        else "0.5pt + farbe-linie"
    breite = "100%" if any(b.endswith("fr") for b in breiten) else "auto"
    teilbar = "true" if len(zeilen) > 12 else "false"
    tab = (f"#block(breakable: {teilbar}, width: {breite})[#table(columns: ({', '.join(breiten)},), "
           f"align: {ausrichtung}, stroke: {stroke}, " + ", ".join(teile) + ")]")
    if breite == "auto":
        tab = "#align(center)[" + tab + "]"
    return tab, art


# ---------------------------------------------------------------- Blöcke

class Dokument(Konverter):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.aus = []
        self.slot = None   # offene Antwortfläche {punkte, text, erledigt, hoehe, ebene}
        self.aufgaben = []

    # Antwortflächen-Logik
    def slot_schliessen(self):
        """Schließt die offene Teilaufgabe; liefert ggf. die Antwortfläche als Zeile."""
        s = self.slot
        self.slot = None
        if s is None or self.loesung or s["erledigt"]:
            return []
        if s["ebene"] == "aufgabe" and s["aufgabe"]["teile"] > 0:
            return []
        h = s["hoehe"] if s["hoehe"] is not None else flaeche(s["punkte"], s["text"])
        return [f"#antwort({h:.1f}cm)"] if h > 0 else []

    def blocks_inline(self, bl):
        """Blöcke in einer Tabellenzelle als Inline-Inhalt."""
        r = []
        for b in bl:
            if b["t"] in ("Para", "Plain"):
                r.append(self.inl(b["c"]))
            elif b["t"] == "CodeBlock":
                r.append("#raw(" + json.dumps(b["c"][1], ensure_ascii=False) + ")")
        return r

    def absatz(self, inlines):
        s = self.inl(inlines)
        zeilen = [s]
        if self.wartende_abb:
            zeilen += self.wartende_abb
            self.wartende_abb = []
        return zeilen

    def liste(self, items, nummeriert, start=1):
        r = []
        for i, item in enumerate(items):
            inhalt = "\n".join(self.blocks(item, in_liste=True))
            marke = f"#enum.item({start + i})" if nummeriert else "#list.item"
            r.append(marke + "[" + inhalt + "]")
        return "\n".join(r)

    def liste_block(self, items, nummeriert, start=1):
        """Kurze Listen (bis 8 Punkte) werden nicht über einen Seitenumbruch geteilt."""
        inhalt = self.liste(items, nummeriert, start)
        if len(items) <= 8:
            return "#block(breakable: false)[" + inhalt + "]"
        return inhalt

    def blocks(self, bl, in_liste=False):
        r = []
        for i, b in enumerate(bl):
            zeilen = self.block(b, in_liste)
            naechster = bl[i + 1]["t"] if i + 1 < len(bl) else None
            # Ein Absatz direkt vor Tabelle, Code oder Liste bleibt mit ihr auf einer Seite.
            if b["t"] in ("Para", "Plain") and naechster in ("Table", "CodeBlock", "OrderedList", "BulletList") \
                    and not zeilen[0].startswith("#teil") and len(zeilen) >= 2 and zeilen[0] == "":
                zeilen[1] = "#block(sticky: true)[" + zeilen[1] + "]"
            r += zeilen
        return r

    def block(self, b, in_liste=False):
        t, c = b["t"], b.get("c")
        if t in ("Para", "Plain"):
            text = nfc(self.text_von(c))
            # Teilaufgabe "a) …"
            if not in_liste and c and c[0]["t"] == "Str" and TEIL_LABEL.match(c[0]["c"]):
                if self.akt_aufgabe is not None:
                    self.akt_aufgabe["teile"] += 1
                vorher = self.slot_schliessen()
                label = c[0]["c"]
                rest = c[1:]
                while rest and rest[0]["t"] in ("Space", "SoftBreak"):
                    rest = rest[1:]
                self.slot = {"punkte": punkte_aus(text), "text": text, "erledigt": False,
                             "hoehe": None, "ebene": "teil"}
                zeilen = self.absatz(rest)
                return vorher + [f"#teil({json.dumps(label)})[" + zeilen[0] + "]"] + zeilen[1:]
            zeilen = self.absatz(c)
            if self.slot is not None:
                self.slot["text"] += " " + text
            return [("" if in_liste else "") + zeilen[0]] + zeilen[1:] if in_liste else ["", zeilen[0], ""] + zeilen[1:]
        if t == "Header":
            ebene, _, inl = c
            text = nfc(self.text_von(inl))
            if ebene == 1:
                return []
            if ebene == 2:
                m = re.match(r"Aufgabe\s+(\S+)", text)
                vorher = self.slot_schliessen()
                if m:
                    p = punkte_aus(text)
                    self.akt_aufgabe = {"nr": m.group(1), "punkte": p, "teile": 0}
                    self.aufgaben.append(self.akt_aufgabe)
                    self.slot = {"punkte": p, "text": text, "erledigt": False, "hoehe": None,
                                 "ebene": "aufgabe", "aufgabe": self.akt_aufgabe}
                    pt = "none" if p is None else (str(int(p)) if p == int(p) else str(p))
                    return vorher + [f"#aufgabe({json.dumps(m.group(1))}, {pt})"]
                self.akt_aufgabe = None
                return vorher + [f"#block(sticky: true, above: 1.6em, below: 0.8em)[#text(size: 12.5pt, weight: \"bold\", fill: farbe-akzent)[{self.inl(inl)}]]"]
            return [f"#unterkopf[{self.inl(inl)}]"]
        if t == "CodeBlock":
            code = c[1]
            return ["#codeblock[#raw(" + json.dumps(code, ensure_ascii=False) + ", block: true)]"]
        if t == "Table":
            tab, art = tabelle(self, c)
            if art in ("mc", "antwort") and self.slot is not None:
                self.slot["erledigt"] = True
            return [tab]
        if t == "BulletList":
            return [self.liste_block(c, False)]
        if t == "OrderedList":
            start, stil, trenner = c[0]
            # "a) …" auf oberster Ebene liest pandoc als alphabetische Liste: das sind Teilaufgaben.
            if not in_liste and stil["t"] in ("LowerAlpha", "UpperAlpha"):
                r = []
                for i, item in enumerate(c[1]):
                    buchstabe = chr(ord("a" if stil["t"] == "LowerAlpha" else "A") + start - 1 + i)
                    zeichen = ")" if trenner["t"] in ("OneParen", "DefaultDelim") else (
                        "." if trenner["t"] == "Period" else ")")
                    label = buchstabe + zeichen
                    text = nfc(" ".join(self.block_text(b) for b in item))
                    if self.akt_aufgabe is not None:
                        self.akt_aufgabe["teile"] += 1
                    r += self.slot_schliessen()
                    self.slot = {"punkte": punkte_aus(text), "text": text, "erledigt": False,
                                 "hoehe": None, "ebene": "teil"}
                    inhalt = self.blocks(item, in_liste=True)
                    r.append(f"#teil({json.dumps(label)})[" + "\n".join(inhalt) + "]")
                    if self.wartende_abb:
                        r += self.wartende_abb
                        self.wartende_abb = []
                return r
            return [self.liste_block(c[1], True, start)]
        if t == "BlockQuote":
            return ["#pad(left: 1.2em)[" + "\n".join(self.blocks(c)) + "]"]
        if t == "RawBlock":
            fmt, txt = c
            if fmt == "html":
                m = re.match(r"<!--\s*platz:\s*([\d.,]+)\s*(cm)?\s*-->", txt.strip())
                if m and self.slot is not None:
                    self.slot["hoehe"] = float(m.group(1).replace(",", "."))
                if re.match(r"<!--\s*seitenumbruch\s*-->", txt.strip()):
                    return ["#pagebreak(weak: true)"]
            return []   # alte LaTeX-Marker aus früheren Blättern werden ignoriert
        if t == "HorizontalRule":
            return []
        if t == "Div":
            return self.blocks(c[1], in_liste)
        if t == "Figure":
            return self.blocks(c[2], in_liste)
        if t == "LineBlock":
            return [" #linebreak() ".join(self.inl(z) for z in c)]
        return []


def mathe_ersetzen(typ, mathe):
    """LaTeX-Mathe der .md über pandoc in Typst-Mathe übersetzen (ein Aufruf)."""
    if not mathe:
        return typ
    md = "\n\n".join(f"MATHE{i}MARKE {'$$' if d else '$'}{tex}{'$$' if d else '$'}" for i, tex, d in mathe)
    r = subprocess.run(["pandoc", "-f", "markdown", "-t", "typst", "--wrap=none"],
                       input=md, capture_output=True, text=True, check=True).stdout
    for i, _, _ in mathe:
        m = re.search(rf"MATHE{i}MARKE (.*?)(?=\n\nMATHE\d+MARKE |\s*\Z)", r, re.S)
        typ = typ.replace(f"@@MATHE{i}@@", m.group(1).strip() if m else "")
    return typ


# ---------------------------------------------------------------- Kopfdaten

def modul_info(md_pfad):
    for d in [md_pfad.parent, *md_pfad.parents]:
        f = d / "CLAUDE.md"
        if f.exists():
            t = f.read_text(encoding="utf-8")
            name = re.search(r"^Modulname:\s*(.+)$", t, re.M)
            kz = re.search(r"^Kürzel:\s*(.+)$", t, re.M)
            if name or kz:
                return (name.group(1).strip() if name else "", kz.group(1).strip() if kz else "")
    return "", ""


def semester(d):
    if d.month >= 10:
        return f"WiSe {d.year % 100:02d}/{(d.year + 1) % 100:02d}"
    if d.month <= 3:
        return f"WiSe {(d.year - 1) % 100:02d}/{d.year % 100:02d}"
    return f"SoSe {d.year % 100:02d}"


def titel_teile(h1, stamm):
    """Art, Nummer und Thema aus der H1 bzw. dem Dateistamm."""
    h1 = nfc(h1)
    stamm = nfc(stamm)
    art = "Probeklausur" if "Probeklausur" in h1 or "Probeklausur" in stamm else "Übungsblatt"
    nr = None
    m = re.search(r"\((\d+)\)\s*$", h1) or re.search(r"-(\d+)$", re.sub(r" Lösung$", "", stamm))
    if m:
        nr = m.group(1)
    thema = None
    m = re.search(r"(?:Übungsblatt|Probeklausur)\s+(.*?)\s*(?:\(\d+\))?\s*$", h1.split("—")[-1])
    if m and m.group(1).strip():
        thema = m.group(1).strip()
    else:
        m = re.search(r"Übungsblatt (.+)-\d+", stamm)
        if m:
            thema = m.group(1).replace("-", " ")
    return art, nr, thema


# ---------------------------------------------------------------- Hauptablauf

def bauen(md_pfad, ziel, loesung, datum, typ_behalten=False):
    ast = json.loads(subprocess.run(["pandoc", "-f", "markdown", "-t", "json", str(md_pfad)],
                                    capture_output=True, text=True, check=True).stdout)
    build = Path(tempfile.mkdtemp(prefix="md2pdf-"))
    doc = Dokument(md_pfad, loesung, build)
    doc.akt_aufgabe = None
    bloecke = ast["blocks"]

    h1 = ""
    for b in bloecke:
        if b["t"] == "Header" and b["c"][0] == 1:
            h1 = doc.text_von(b["c"][2])
            break

    # Einleitung (vor der ersten ##-Überschrift) -> Hinweiskasten
    erste = next((i for i, b in enumerate(bloecke) if b["t"] == "Header" and b["c"][0] == 2), len(bloecke))
    intro, rest = bloecke[:erste], bloecke[erste:]
    intro_typ = []
    for b in intro:
        if b["t"] in ("Para", "Plain"):
            saetze = re.split(r"(?<=[.!?])\s+", nfc(doc.text_von(b["c"])))
            # Sätze über HTML-Dateien und das Zeichnen in Vorlagen gelten nur für die .md
            gefiltert = [s for s in saetze if ".html" not in s and "Vorlagen" not in s]
            if gefiltert:
                intro_typ.append(tstr(" ".join(gefiltert)))
        elif b["t"] not in ("Header", "HorizontalRule", "RawBlock"):
            intro_typ += doc.block(b)

    koerper = doc.blocks(rest)
    koerper += doc.slot_schliessen()

    modul, kuerzel = modul_info(md_pfad)
    art, nr, thema = titel_teile(h1, md_pfad.stem)
    punkte = [a["punkte"] for a in doc.aufgaben if a["punkte"] is not None]
    gesamt = None
    if punkte and len(punkte) == len(doc.aufgaben):
        g = sum(punkte)
        gesamt = str(int(g)) if g == int(g) else str(g)
    anzahl = len(doc.aufgaben) or None
    d = datum
    datum_txt = f"{d.day}. {MONATE[d.month - 1]} {d.year}"
    fuss = f"{kuerzel + ' · ' if kuerzel else ''}{'Lösung ' if loesung else ''}{art}{' ' + thema if thema else ''}{' ' + nr if nr else ''}"

    def q(s):
        return json.dumps(s, ensure_ascii=False) if s is not None else "none"

    shutil.copy(VORLAGE, build / "blatt.typ")
    kopf = (f'#import "blatt.typ": *\n'
            f"#show: blatt.with(modul: {q(modul)}, kuerzel: {q(kuerzel)}, art: {q(art)}, nr: {q(nr)}, "
            f"thema: {q(thema)}, semester: {q(semester(d))}, datum: {q(datum_txt)}, "
            f"loesung: {'true' if loesung else 'false'}, gesamt: {q(gesamt) if gesamt else 'none'}, "
            f"anzahl: {anzahl if anzahl else 'none'}, fusstext: {q(fuss)})\n\n")
    hinweis = ("#hinweise[" + "\n\n".join(intro_typ) + "]\n\n") if intro_typ else ""
    typ = kopf + hinweis + "\n".join(koerper) + "\n"
    typ = mathe_ersetzen(typ, doc.mathe)
    (build / "blatt-inhalt.typ").write_text(typ, encoding="utf-8")

    r = subprocess.run(["typst", "compile", "--root", str(build), str(build / "blatt-inhalt.typ"), str(ziel)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr, file=sys.stderr)
        print(f"Typst-Quelle: {build / 'blatt-inhalt.typ'}", file=sys.stderr)
        return 1
    if r.stderr.strip():
        print(r.stderr.strip(), file=sys.stderr)
    if typ_behalten:
        print(f"Typst-Quelle: {build / 'blatt-inhalt.typ'}")
    else:
        shutil.rmtree(build, ignore_errors=True)
    print(f"PDF: {ziel}")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("md")
    ap.add_argument("--out")
    ap.add_argument("--loesung", action="store_true")
    ap.add_argument("--datum")
    ap.add_argument("--typ-behalten", action="store_true")
    a = ap.parse_args()
    md = Path(a.md).resolve()
    loesung = a.loesung or nfc(md.stem).endswith(" Lösung")
    ziel = Path(a.out).resolve() if a.out else md.with_suffix(".pdf")
    # Standard: Datum der letzten Änderung der .md (= Erstellungstag des Blatts), nicht heute
    datum = datetime.date.fromisoformat(a.datum) if a.datum else datetime.date.fromtimestamp(md.stat().st_mtime)
    for prog in ("pandoc", "typst"):
        if not shutil.which(prog):
            sys.exit(f"{prog} fehlt (brew install {prog})")
    sys.exit(bauen(md, ziel, loesung, datum, a.typ_behalten))


if __name__ == "__main__":
    main()
