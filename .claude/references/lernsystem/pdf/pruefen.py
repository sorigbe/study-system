#!/usr/bin/env python3
"""Prüft ein mit md2pdf.py gebautes PDF und baut einen Kontaktbogen.

Aufruf:
    pruefen.py BLATT.pdf [--bogen ZIEL.png]

Meldet:
  - RAND    Inhalt ragt in den Seitenrand (abgeschnittene oder überlaufende Zeilen/Tabellen)
  - LEER    Seite (außer der letzten) ist zu weniger als 45 % gefüllt
            (meist: eine große Antwortfläche oder Tabelle passte nicht mehr und rutschte weiter)
  - SEITEN  Seitenzahl
Der Kontaktbogen (alle Seiten verkleinert nebeneinander) ist für den einen
abschließenden Blick gedacht. Ohne --bogen landet er neben dem PDF in einem
temporären Ordner; der Pfad wird ausgegeben.

Exit-Code 0: keine Befunde, 2: Befunde (Liste auf stdout). Benötigt: pdftoppm (poppler), Pillow.
"""
import argparse, glob, os, subprocess, sys, tempfile
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow fehlt (pip install pillow)")

DPI = 50
RAND_X = 0.075      # Anteil der Seitenbreite; Satzspiegel beginnt bei 2.2 cm / 21 cm = 0.105
KOPF = 0.085        # Kopfzeile oben ausklammern
FUSS = 0.92         # Fußzeile unten ausklammern
MIN_FUELLUNG = 0.45


def tinte(px):
    return px < 200


def seite_analysieren(pfad):
    im = Image.open(pfad).convert("L")
    w, h = im.size
    pix = im.load()
    y0, y1 = int(h * KOPF), int(h * FUSS)
    unterste = None
    rand_treffer = 0
    for y in range(y0, y1):
        for x in range(w):
            if tinte(pix[x, y]):
                unterste = y
                if x < w * RAND_X or x > w * (1 - RAND_X):
                    rand_treffer += 1
    fuellung = 0.0 if unterste is None else (unterste - y0) / (y1 - y0)
    return fuellung, rand_treffer, im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--bogen")
    a = ap.parse_args()
    tmp = Path(tempfile.mkdtemp(prefix="pruefen-"))
    subprocess.run(["pdftoppm", "-png", "-r", str(DPI), a.pdf, str(tmp / "s")], check=True)
    seiten = sorted(glob.glob(str(tmp / "s-*.png")))
    befunde = []
    bilder = []
    for i, s in enumerate(seiten, 1):
        f, rand, im = seite_analysieren(s)
        bilder.append(im)
        if rand > 3:
            befunde.append(f"RAND   Seite {i}: Inhalt ragt in den Seitenrand ({rand} Pixel)")
        if i < len(seiten) and f < MIN_FUELLUNG:
            befunde.append(f"LEER   Seite {i}: nur zu {f:.0%} gefüllt")
    print(f"SEITEN {len(seiten)}")
    for b in befunde:
        print(b)
    # Kontaktbogen
    w, h = bilder[0].size
    spalten = min(5, len(bilder))
    zeilen = (len(bilder) + spalten - 1) // spalten
    bogen = Image.new("L", (w * spalten + 8 * (spalten - 1), h * zeilen + 8 * (zeilen - 1)), 120)
    for i, im in enumerate(bilder):
        bogen.paste(im, ((i % spalten) * (w + 8), (i // spalten) * (h + 8)))
    ziel = Path(a.bogen) if a.bogen else tmp / "kontaktbogen.png"
    bogen.save(ziel)
    print(f"BOGEN  {ziel}")
    sys.exit(2 if befunde else 0)


if __name__ == "__main__":
    main()
