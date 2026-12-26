"""Verschiebt ein abgeschlossenes KI-Übungsblatt samt Lösung nach "22 KI-Übungsmaterial Erledigt".

Aufruf im Modulordner:
    python3 -I blatt-verschieben.py "[Stamm]"

Verschoben werden alle Dateien aus "20 …" und "21 …", deren Name mit dem Stamm
beginnt, gefolgt von "." oder " " (Blatt, Lösung, Bearbeitung, PDFs, Bilder, Diagramm-HTMLs).
macOS speichert Dateinamen zerlegt (NFD), daher wird über NFC-normalisierte Namen verglichen.

Exit-Codes: 0 verschoben, 1 Aufruf- oder Ordnerfehler, 2 nichts gefunden, 3 Ziel existiert schon.
"""
import os
import shutil
import sys
import unicodedata


def nfc(s):
    return unicodedata.normalize("NFC", s)


def find_folder(prefix):
    for d in os.listdir("."):
        if os.path.isdir(d) and nfc(d).startswith(prefix):
            return d
    return None


def main():
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        print('Aufruf: blatt-verschieben.py "[Stamm]"')
        return 1
    stem = nfc(sys.argv[1].strip())

    folders = {p: find_folder(p) for p in ("20 ", "21 ", "22 ")}
    missing = [p.strip() for p, d in folders.items() if d is None]
    if missing:
        print("Ordner fehlen im aktuellen Verzeichnis:", ", ".join(missing),
              "- im Modulordner ausführen oder /init-modul nutzen.")
        return 1
    dst = folders["22 "]

    moves = []
    for p in ("20 ", "21 "):
        src = folders[p]
        for f in sorted(os.listdir(src)):
            n = nfc(f)
            if n.startswith(stem + ".") or n.startswith(stem + " "):
                moves.append((os.path.join(src, f), os.path.join(dst, f)))

    if not moves:
        print(f'Keine Dateien mit dem Stamm "{stem}" in {folders["20 "]} oder {folders["21 "]} gefunden.')
        return 2

    # Erst alle Ziele prüfen, damit nie nur ein Teil verschoben wird.
    clashes = [t for _, t in moves if os.path.exists(t)]
    if clashes:
        print("Nichts verschoben, am Ziel existiert schon:")
        for t in clashes:
            print("  ", t)
        return 3

    for s, t in moves:
        shutil.move(s, t)
        print("verschoben:", os.path.basename(s))
    return 0


if __name__ == "__main__":
    sys.exit(main())
