#!/usr/bin/env python3
"""Schreibt und liest das Lern-Log eines Moduls (LERN-LOG.md).

Regeln, Spalten und Aufrufe: lernlogs.md im selben Ordner. Ausführen im Modulordner oder mit --modul PFAD.

    lernlog.py [--modul PFAD] speichern    --datei DATEI.json
    lernlog.py [--modul PFAD] korrigieren  --datei DATEI.json
    lernlog.py [--modul PFAD] zeilen       [--kompetenz TEXT] [--methode M] [--letzte N] [--json]
    lernlog.py [--modul PFAD] auswerten    [--kompetenz TEXT] [--json]
    lernlog.py [--modul PFAD] kompetenzen
    lernlog.py [--modul PFAD] pruefen-lernziele
    lernlog.py suchen BEGRIFF [BEGRIFF ...]

Geschrieben wird nur, wenn alle Werte gültig sind. Das Datum setzt das Skript.
Das Skript hält Fakten bereit und trifft keine Entscheidungen: Was offen ist, beurteilt der Tutor.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True

HIER = Path(__file__).resolve()                       # <Studium>/.claude/references/lernsystem/lernlog.py
STUDIUM = HIER.parents[3]
VORLAGEN = HIER.parents[2] / "skills/init-modul/references"
LOGDATEI = "LERN-LOG.md"
VORLAGE = "lern-log-template.md"
ZIELDATEI = "LERNZIELE.md"
SPALTEN = ["Nr", "Korrigiert", "Datum", "Methode", "Kompetenz", "Niveau", "Aufgaben-/Fragetyp",
           "Gegenstand", "Ergebnis", "Hilfe", "Fehlerart", "Notiz"]
LEER = "–"

ENCODE, RETRIEVE, PRACTICE = "encode", "retrieve", "practice"
METHODEN = [ENCODE, RETRIEVE, PRACTICE]
VERSUCH = [RETRIEVE, PRACTICE]                        # nur Versuche sind Leistungsnachweise
ERGEBNIS = ["richtig", "teilweise", "falsch", "leer"]
HILFE = ["keine", "Nachfrage", "Hinweis", "deutlich", "Lösung gezeigt"]
NIVEAU = ["Erinnern", "Verstehen", "Anwenden", "Analysieren", "Bewerten", "Erschaffen"]
FEHLERART = ["Unvollständig", "Falsch", "Verwechslung", "Geltungsbereich", "Ohne Begründung",
             "Fehlverständnis", "Verfahren", "Flüchtigkeit/Rechnen", "Notation"]
TYP = re.compile(r"^(2|[1345][a-g])\b")
SYMBOL = {"richtig": "✓", "teilweise": "◐", "falsch": "✗", "leer": "○"}
HEUTE = dt.date.today()
FELDER = ["kompetenz", "niveau", "typ", "gegenstand", "ergebnis", "hilfe", "fehlerart", "notiz"]
AENDERBAR = {"methode": "Methode", "kompetenz": "Kompetenz", "niveau": "Niveau", "typ": "Aufgaben-/Fragetyp",
             "gegenstand": "Gegenstand", "ergebnis": "Ergebnis", "hilfe": "Hilfe", "fehlerart": "Fehlerart",
             "notiz": "Notiz"}
STREICHVERMERK = "[Korrektur: gestrichen"


class Fehler(Exception):
    pass


def nfc(s):
    return unicodedata.normalize("NFC", str(s))


def schluessel(name):
    """Vergleichsform eines Namens: ohne Unterschiede in Groß-/Kleinschreibung und Leerzeichen."""
    return re.sub(r"\s+", "", nfc(name)).casefold()


def datum(s):
    try:
        return dt.date.fromisoformat(str(s).strip())
    except ValueError:
        return None


def wert(v):
    s = nfc("" if v is None else v).strip()
    return LEER if s in ("", "-", LEER) else s


# ---------------------------------------------------------------- Modul und Datei

def modul(pfad):
    p = Path(pfad).resolve()
    cm = p / "CLAUDE.md"
    if not cm.is_file() or "## Modul-Info" not in cm.read_text(encoding="utf-8"):
        raise Fehler(f"Kein Modulordner (CLAUDE.md mit ## Modul-Info fehlt): {p}")
    return p


def modulname(p):
    cm = p / "CLAUDE.md"
    m = re.search(r"^Modulname:\s*(.+)$", cm.read_text(encoding="utf-8"), re.M) if cm.is_file() else None
    return m.group(1).strip() if m else p.name


def zellen(zeile):
    inneres = zeile.strip()
    if inneres.startswith("|"):
        inneres = inneres[1:]
    if inneres.endswith("|") and not inneres.endswith("\\|"):
        inneres = inneres[:-1]
    return [nfc(t.strip().replace("\\|", "|")) for t in re.split(r"(?<!\\)\|", inneres)]


def zelle(wert_):
    s = nfc("" if wert_ is None else wert_)
    s = re.sub(r"[\r\n  ]+", " ", s).strip()
    if s.endswith("\\"):
        s += " "                                      # sonst würde der Strich dahinter geschützt
    return s.replace("|", "\\|") if s else LEER


def lies_log(p):
    """Alle Zeilen der Log-Tabelle als Dicts. Fehlt die Datei: leere Liste. Unlesbares: Fehler mit Zeilennummer."""
    pfad = p / LOGDATEI
    if not pfad.is_file():
        return []
    kopf, aus, kaputt = None, [], []
    for nr_datei, z in enumerate(pfad.read_text(encoding="utf-8").split("\n"), 1):
        if not z.startswith("|"):
            continue
        c = zellen(z)
        if kopf is None:
            if c[:1] == ["Nr"]:
                kopf = c
                if kopf != SPALTEN:
                    raise Fehler(f"{LOGDATEI} hat nicht den erwarteten Tabellenkopf {SPALTEN}.")
            continue
        if set("".join(c)) <= set("-: "):
            continue
        if len(c) != len(SPALTEN) or not c[0].isdigit() or not datum(c[2]):
            kaputt.append(nr_datei)
            continue
        aus.append(dict(zip(SPALTEN, c)))
    if kopf is None:
        raise Fehler(f"{LOGDATEI}: keine Log-Tabelle gefunden.")
    if kaputt:
        raise Fehler(f"{LOGDATEI}: unlesbare Tabellenzeile(n) in Dateizeile {', '.join(map(str, kaputt))}. "
                     "Nicht von Hand reparieren; dem Nutzer melden.")
    nummern = [int(z["Nr"]) for z in aus]
    if len(set(nummern)) != len(nummern):
        raise Fehler(f"{LOGDATEI}: eine Zeilennummer ist doppelt vergeben. Dem Nutzer melden.")
    return aus


def tabellenzeile(z):
    return "| " + " | ".join(zelle(z[s]) for s in SPALTEN) + " |"


def schreibe(p, neue):
    """Hängt fertige Zeilen an. Legt die Datei bei Bedarf aus der Vorlage an. Ersetzt die Datei in einem Schritt."""
    if not p.resolve().is_relative_to(STUDIUM) or (p / LOGDATEI).is_symlink():
        raise Fehler("Schreiben außerhalb von 03 Studium oder in einen Link gesperrt")
    modul(p)
    ziel = p / LOGDATEI
    if ziel.is_file():
        inhalt = ziel.read_text(encoding="utf-8")
    else:
        inhalt = (VORLAGEN / VORLAGE).read_text(encoding="utf-8").replace("[Modulname]", modulname(p))
    inhalt = inhalt.rstrip("\n") + "\n" + "".join(tabellenzeile(z) + "\n" for z in neue)
    import tempfile
    with tempfile.NamedTemporaryFile("w", dir=p, encoding="utf-8", delete=False) as tmp:
        tmp.write(inhalt)
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, ziel)


def neue_nummer(zeilen):
    return max([int(z["Nr"]) for z in zeilen], default=0) + 1


# ---------------------------------------------------------------- wirksamer Stand

def wirksam(zeilen):
    """Je ursprünglicher Zeile die gültige Fassung (letzte Korrektur), am ursprünglichen Platz und Datum."""
    original = {int(z["Nr"]): z for z in zeilen if z["Korrigiert"] == LEER}
    letzte = {}
    for z in sorted(zeilen, key=lambda z: int(z["Nr"])):
        if z["Korrigiert"] != LEER and z["Korrigiert"].isdigit() and int(z["Korrigiert"]) in original:
            letzte[int(z["Korrigiert"])] = z
    aus = []
    for nr, o in original.items():
        g = dict(letzte.get(nr, o))
        g["Nr"], g["Datum"], g["Korrigiert"] = o["Nr"], o["Datum"], LEER
        aus.append(g)
    return sorted(aus, key=lambda z: (z["Datum"], int(z["Nr"])))


def ist_gestrichen(z):
    return STREICHVERMERK in z["Notiz"]


def gueltige(zeilen):
    return [z for z in wirksam(zeilen) if not ist_gestrichen(z)]


# ---------------------------------------------------------------- LERNZIELE.md (nur lesen und prüfen)

ZIELSPALTEN = ["Kompetenz", "Zielniveau", "Voraussetzungen", "Etikett", "Beleg"]
ZIELFELDER = ["Grundlage Inhalt"]
# Frühere Form; bleibt lesbar, bis ein Modul umgestellt ist.
ALTSPALTEN = ["Teilkompetenz", "Zielniveau", "Etikett", "Dazu gehört", "Beleg"]
ALTFELDER = ["Lernziel", "Grundlage Inhalt", "Grundlage Niveau", "Fehlt noch"]


def etikettzelle(text):
    """'Gültiger Name; früher: A; B' -> (gültig, [A, B], Probleme)."""
    teile = [t.strip() for t in text.split(";")]
    gueltig, rest, probleme = teile[0], teile[1:], []
    frueher = []
    if rest:
        m = re.match(r"^früher:\s*(.*)$", rest[0])
        if not m:
            probleme.append("nach dem gültigen Namen darf nur '; früher: …' stehen "
                            "(ein Etikett darf kein Semikolon enthalten)")
        else:
            frueher = [t for t in [m.group(1).strip()] + rest[1:] if t]
            if not frueher:
                probleme.append("'früher:' ohne Namen")
    if not gueltig or gueltig == LEER or gueltig.startswith("früher:"):
        probleme.append("gültiger Etikett-Name fehlt")
    if "|" in text:
        probleme.append("ein Etikett darf keinen senkrechten Strich enthalten")
    return gueltig, frueher, probleme


VORAUSSETZUNG = re.compile(r"^(↗\s*)?(.+?)\s*\((" + "|".join(NIVEAU) + r")\)$")


def voraussetzungen(text):
    """'↗ Name (Stufe); Name (Stufe)' -> (feste Einträge, Zahl loser Einträge, Probleme). Lose zählen nicht."""
    fest, lose, probleme = [], 0, []
    for t in (t.strip() for t in text.split(";")):
        if t in ("", "-", LEER):
            continue
        m = VORAUSSETZUNG.match(t)
        if m:
            fest.append({"name": m.group(2).strip(), "niveau": m.group(3), "pfeil": bool(m.group(1))})
        elif t.startswith("↗"):
            probleme.append(f"Voraussetzung '{t}': nach ↗ gehören Name und (Stufe)")
        else:
            lose += 1
    return fest, lose, probleme


def lies_lernziele(p):
    """Liest und prüft LERNZIELE.md. Nutzt nur fehlerfrei Lesbares. Schreibt nie."""
    pfad = p / ZIELDATEI
    leer = {"vorhanden": False, "meldungen": [], "paare": [], "frueher": {}, "gueltig": [],
            "voraussetzungsnamen": [], "grundlagen": {}}
    if not pfad.is_file():
        return leer
    try:
        text = nfc(pfad.read_text(encoding="utf-8"))
    except UnicodeDecodeError:
        return dict(leer, vorhanden=True, meldungen=[f"{ZIELDATEI}: nicht lesbar (kein UTF-8)"])
    meldungen = []

    def meld(zeile, was):
        meldungen.append(f"{ZIELDATEI}, Zeile {zeile}: {was}")

    ziele, ziel = [], None
    for i, z in enumerate(text.split("\n"), 1):
        if z.startswith("## "):
            ziel = {"name": z[3:].strip(), "zeile": i, "felder": {}, "tabelle": []}
            ziele.append(ziel)
            continue
        if ziel is None:
            if z.startswith("|"):
                meld(i, "Tabelle vor dem ersten Ziel (## Name)")
            continue
        m = re.match(r"^\*\*([^*]+?):\*\*\s*(.*)$", z)
        if m:
            ziel["felder"][m.group(1).strip()] = (m.group(2).strip(), i)
        elif z.strip().startswith("|"):
            ziel["tabelle"].append((i, zellen(z)))

    namen, paare, frueher_zu, gueltig_namen = {}, [], {}, {}
    for ziel in ziele:
        if schluessel(ziel["name"]) in namen:
            meld(ziel["zeile"], f"Zielname '{ziel['name']}' kommt doppelt vor "
                                f"(zuerst Zeile {namen[schluessel(ziel['name'])]})")
        namen.setdefault(schluessel(ziel["name"]), ziel["zeile"])
        alte_form = bool(ziel["tabelle"]) and ziel["tabelle"][0][1] == ALTSPALTEN
        spalten = ALTSPALTEN if alte_form else ZIELSPALTEN
        for f in ALTFELDER if alte_form else ZIELFELDER:
            if f not in ziel["felder"]:
                meld(ziel["zeile"], f"Angabe '{f}' fehlt")
            elif not ziel["felder"][f][0] and f != "Lernziel":
                meld(ziel["felder"][f][1], f"Angabe '{f}' ist leer" + (f" (nichts offen: '{f}: –')" if alte_form else ""))
        if not ziel["tabelle"]:
            meld(ziel["zeile"], "Tabelle der Kompetenzen fehlt")
            continue
        kopfzeile, kopf = ziel["tabelle"][0]
        if kopf != spalten:
            meld(kopfzeile, f"Tabellenspalten müssen {ZIELSPALTEN} sein")
            continue
        daten = [(i, c) for i, c in ziel["tabelle"][1:] if not set("".join(c)) <= set("-: ")]
        if not daten:
            meld(kopfzeile, "Tabelle hat keine Kompetenz")
        im_ziel = set()
        for i, c in daten:
            if len(c) != len(spalten):
                meld(i, f"{len(c)} Zellen statt {len(spalten)} (senkrechten Strich als \\| schreiben)")
                continue
            r = dict(zip(spalten, c))
            if r["Zielniveau"] not in NIVEAU:
                meld(i, f"Zielniveau '{r['Zielniveau']}' ist keine der Stufen {NIVEAU}")
                continue
            g, alt, probleme = etikettzelle(r["Etikett"])
            if probleme:
                for pr in probleme:
                    meld(i, pr)
                continue
            if (g, r["Zielniveau"]) in im_ziel:
                meld(i, f"'{g}' mit Zielniveau {r['Zielniveau']} steht im selben Ziel doppelt")
            im_ziel.add((g, r["Zielniveau"]))
            gueltig_namen.setdefault(g, i)
            for a in alt:
                frueher_zu.setdefault(a, {}).setdefault(g, i)
            fest, lose, probleme = voraussetzungen(r.get("Voraussetzungen", ""))
            for pr in probleme:
                meld(i, pr)
            paare.append({"ziel": ziel["name"], "etikett": g, "frueher": alt, "niveau": r["Zielniveau"],
                          "beleg": r.get("Beleg", ""),
                          "voraussetzungen": fest, "lose": lose, "zeile": i})

    vergleich = {}
    for g, i in gueltig_namen.items():
        k = schluessel(g)
        if k in vergleich and vergleich[k] != g:
            meld(i, f"'{g}' und '{vergleich[k]}' unterscheiden sich nur in der Schreibweise")
        vergleich.setdefault(k, g)
    frueher = {}
    for a, zu in frueher_zu.items():
        if len(zu) > 1:
            meld(max(zu.values()), f"früherer Name '{a}' steht bei zwei gültigen Namen: {', '.join(zu)}")
            continue
        g, i = next(iter(zu.items()))
        if a in gueltig_namen:
            meld(i, f"früherer Name '{a}' ist zugleich ein gültiger Name")
            continue
        frueher[a] = g

    vor_namen = {}
    for paar in paare:
        for v in paar["voraussetzungen"]:
            v["name"] = frueher.get(v["name"], v["name"])
            if v["pfeil"] and v["name"] not in gueltig_namen:
                meld(paar["zeile"], f"↗ '{v['name']}' ist kein Etikett einer Kompetenz")
            if NIVEAU.index(v["niveau"]) > NIVEAU.index(paar["niveau"]):
                meld(paar["zeile"], f"Voraussetzung '{v['name']}' verlangt mehr als das Zielniveau der Kompetenz")
            k = schluessel(v["name"])
            if k in vergleich and vergleich[k] != v["name"]:
                meld(paar["zeile"], f"'{v['name']}' und '{vergleich[k]}' unterscheiden sich nur in der Schreibweise")
            vergleich.setdefault(k, v["name"])
            vor_namen.setdefault(v["name"], None)
    grundlagen = {z["name"]: z["felder"].get("Grundlage Inhalt", ("", 0))[0] for z in ziele}
    return {"vorhanden": True, "meldungen": meldungen, "paare": paare, "frueher": frueher,
            "gueltig": list(gueltig_namen), "voraussetzungsnamen": list(vor_namen), "grundlagen": grundlagen}


# ---------------------------------------------------------------- Werte prüfen

def namen_der_lernziele(ziele):
    """Alle Namen, die LERNZIELE.md vergibt (gültige Kompetenzen und Voraussetzungen), je Schlüssel der Name."""
    bekannt = {}
    for n in ziele["gueltig"] + ziele["voraussetzungsnamen"]:
        bekannt.setdefault(schluessel(n), n)
    return bekannt


def pruefe_werte(z, wo, ziele, alt=False):
    """Prüft eine Zeile (Spaltennamen als Schlüssel). Gibt (Fehler, Hinweise) zurück. `alt`: übernommene Altzeile."""
    pr, hinweise = [], []
    m = z["Methode"]
    if m not in METHODEN:
        return [f"{wo}: methode '{m}' nicht in {METHODEN}"], hinweise
    if z["Gegenstand"] == LEER:
        pr.append(f"{wo}: gegenstand fehlt (bei {ENCODE}: was erarbeitet wurde; sonst die Frage oder Aufgabe)")
    k = z["Kompetenz"]
    if ";" in k or "|" in k:
        pr.append(f"{wo}: eine kompetenz darf kein Semikolon und keinen senkrechten Strich enthalten")
    elif k != LEER and ziele["vorhanden"]:
        bekannt = namen_der_lernziele(ziele)
        gleich = bekannt.get(schluessel(k))
        if gleich and gleich != k:
            pr.append(f"{wo}: kompetenz '{k}' schreibt sich in {ZIELDATEI} '{gleich}'")
        elif k in ziele["frueher"]:
            pr.append(f"{wo}: kompetenz '{k}' heißt in {ZIELDATEI} jetzt '{ziele['frueher'][k]}'")
        elif not gleich:
            hinweise.append(f"{wo}: '{k}' steht nicht in {ZIELDATEI} (frei vergeben; '–', wenn keine Kompetenz passt)")
    bewertet = [z["Niveau"], z["Aufgaben-/Fragetyp"], z["Ergebnis"], z["Hilfe"], z["Fehlerart"]]
    if m == ENCODE:
        if any(b != LEER for b in bewertet) and not alt:
            pr.append(f"{wo}: {ENCODE} wird nicht bewertet (niveau, typ, ergebnis, hilfe, fehlerart bleiben leer)")
        return pr, hinweise
    if z["Niveau"] not in NIVEAU:
        pr.append(f"{wo}: niveau '{z['Niveau']}' nicht in {NIVEAU}")
    if z["Aufgaben-/Fragetyp"] == LEER:
        pr.append(f"{wo}: typ fehlt (bei {m} Pflicht)")
    elif not TYP.match(z["Aufgaben-/Fragetyp"]):
        pr.append(f"{wo}: typ '{z['Aufgaben-/Fragetyp']}' ist kein Code aus aufgabentypen.md (z. B. '3b Erklären')")
    if z["Hilfe"] not in HILFE:
        pr.append(f"{wo}: hilfe '{z['Hilfe']}' nicht in {HILFE}")
    erg, fa = z["Ergebnis"], z["Fehlerart"]
    if erg not in ERGEBNIS:
        pr.append(f"{wo}: ergebnis '{erg}' nicht in {ERGEBNIS}")
    elif fa == LEER:
        if erg in ("teilweise", "falsch"):
            pr.append(f"{wo}: ergebnis '{erg}' braucht eine fehlerart aus {FEHLERART}")
    elif erg in ("richtig", "leer"):
        pr.append(f"{wo}: ergebnis '{erg}' hat keine fehlerart")
    elif fa not in FEHLERART:
        pr.append(f"{wo}: fehlerart '{fa}' nicht in {FEHLERART}")
    return pr, hinweise


def nur_felder(d, erlaubt, wo):
    return [f"{wo}: unbekanntes Feld '{k}' (erlaubt: {', '.join(erlaubt)})" for k in d if k not in erlaubt]


# ---------------------------------------------------------------- speichern und korrigieren

def speichern(p, daten):
    if not isinstance(daten, dict) or not isinstance(daten.get("zeilen"), list) or not daten["zeilen"]:
        raise Fehler('Erwartet: {"methode": "encode|retrieve|practice", "zeilen": [ {"gegenstand": "…", …} ]}')
    pr = nur_felder(daten, ["methode", "zeilen"], "Aufruf")
    methode = wert(daten.get("methode"))
    zeilen = lies_log(p)
    ziele = lies_lernziele(p)
    nr = neue_nummer(zeilen)
    neu, hinweise = [], []
    for i, e in enumerate(daten["zeilen"], 1):
        wo = f"Zeile {i}"
        if not isinstance(e, dict):
            pr.append(f"{wo}: kein Objekt")
            continue
        pr += nur_felder(e, FELDER, wo)
        z = {"Nr": str(nr + len(neu)), "Korrigiert": LEER, "Datum": HEUTE.isoformat(), "Methode": methode}
        z.update({s: wert(e.get(k)) for s, k in
                  [("Kompetenz", "kompetenz"), ("Niveau", "niveau"), ("Aufgaben-/Fragetyp", "typ"),
                   ("Gegenstand", "gegenstand"), ("Ergebnis", "ergebnis"), ("Hilfe", "hilfe"),
                   ("Fehlerart", "fehlerart"), ("Notiz", "notiz")]})
        fehler, hinweis = pruefe_werte(z, wo, ziele)
        pr += fehler
        hinweise += hinweis
        neu.append(z)
    if pr:
        raise Fehler("Nichts geschrieben:\n" + "\n".join(pr))
    schreibe(p, neu)
    print(f"{len(neu)} Zeile(n) in {LOGDATEI} gespeichert.")
    for z in neu:
        bewertung = "" if z["Methode"] == ENCODE else f" · {z['Niveau']} · {z['Ergebnis']}, Hilfe {z['Hilfe']}"
        print(f"  Nr {z['Nr']}: {z['Kompetenz']}{bewertung}")
    for h in hinweise:
        print("Hinweis: " + h)
    if ziele["meldungen"]:
        print(f"Hinweis: {ZIELDATEI} ist fehlerhaft ({len(ziele['meldungen'])} Meldung(en), Befehl pruefen-lernziele).")


def ohne_korrekturvermerk(notiz):
    return re.sub(r"(^|\s+)\[Korrektur: [^\[\]]*\]$", "", notiz)


def korrekturzeile(zeilen, ziele, auftrag, neue_nr):
    if not isinstance(auftrag, dict):
        raise Fehler('Erwartet: {"nr": N, "aenderungen": {…}, "grund": "…"} oder mit "streichen": true')
    pr = nur_felder(auftrag, ["nr", "aenderungen", "grund", "streichen"], "Aufruf")
    if pr:
        raise Fehler("\n".join(pr))
    nr = auftrag.get("nr")
    ziel = next((z for z in zeilen if z["Nr"] == str(nr)), None)
    if ziel is None:
        raise Fehler(f"Zeile Nr {nr} gibt es nicht.")
    if ziel["Korrigiert"] != LEER:
        raise Fehler(f"Nr {nr} ist selbst eine Korrektur. Bitte die ursprüngliche Zeile Nr {ziel['Korrigiert']} nennen.")
    grund = wert(auftrag.get("grund"))
    if grund == LEER:
        raise Fehler("Ein Grund ist Pflicht.")
    if "[" in grund or "]" in grund or "\n" in grund:
        raise Fehler("Der Grund ist ein einzeiliger Text ohne eckige Klammern.")
    gueltig = next(z for z in wirksam(zeilen) if z["Nr"] == str(nr))   # frühere Korrekturen bleiben erhalten
    neu = {s: gueltig[s] for s in SPALTEN}
    aend = auftrag.get("aenderungen") or {}
    if not isinstance(aend, dict):
        raise Fehler("aenderungen ist ein Objekt aus Feld und neuem Wert.")
    streichen = auftrag.get("streichen") is True
    if not streichen and not aend:
        raise Fehler("Weder Änderungen noch Streichen angegeben.")
    notiz = ohne_korrekturvermerk(gueltig["Notiz"])
    notiz = LEER if notiz == "" else notiz
    if streichen:
        if aend:
            raise Fehler("Beim Streichen keine weiteren Änderungen angeben.")
        if not grund.lower().startswith("gestrichen"):
            grund = f"gestrichen: {grund}"
    else:
        if grund.lower().startswith("gestrichen"):
            raise Fehler("Ein Grund, der mit 'gestrichen' beginnt, gehört zu \"streichen\": true.")
        pr = nur_felder(aend, list(AENDERBAR), "aenderungen (fest sind Nr und ursprüngliches Datum)")
        if pr:
            raise Fehler("\n".join(pr))
        if ist_gestrichen(gueltig):
            raise Fehler("Diese Zeile ist gestrichen. Eine gestrichene Zeile wird nicht mehr geändert.")
        for k, v in aend.items():
            neu[AENDERBAR[k]] = wert(v)
        if "notiz" in aend:
            notiz = neu["Notiz"]
        alt = gueltig["Methode"] == ENCODE and gueltig["Ergebnis"] != LEER      # übernommene, bewertete Altzeile
        fehler, _ = pruefe_werte(neu, "Korrektur", ziele, alt=alt)
        if fehler:
            raise Fehler("Nichts geschrieben:\n" + "\n".join(fehler))
    neu["Notiz"] = ("" if notiz == LEER else notiz + " ") + f"[Korrektur: {grund}]"
    neu.update({"Nr": str(neue_nr), "Korrigiert": str(nr), "Datum": HEUTE.isoformat()})
    return neu


def korrigieren(p, daten):
    auftraege = daten if isinstance(daten, list) else [daten]
    if not auftraege:
        raise Fehler("Nichts zu korrigieren.")
    zeilen = lies_log(p)
    ziele = lies_lernziele(p)
    neu = []
    for a in auftraege:                               # erst alle prüfen, dann alles schreiben
        neu.append(korrekturzeile(zeilen + neu, ziele, a, neue_nummer(zeilen + neu)))
    schreibe(p, neu)
    for z in neu:
        print(f"Korrektur Nr {z['Nr']} zu Zeile Nr {z['Korrigiert']} gespeichert. Die alte Zeile bleibt sichtbar.")


# ---------------------------------------------------------------- lesen

def aktuelle_zeilen(p):
    """Gültige Zeilen mit Kompetenz unter ihrem heutigen Namen (frühere Namen aus LERNZIELE.md werden umgesetzt)."""
    ziele = lies_lernziele(p)
    aus = []
    for z in gueltige(lies_log(p)):
        z = dict(z)
        z["Kompetenz"] = ziele["frueher"].get(z["Kompetenz"], z["Kompetenz"])
        aus.append(z)
    return aus, ziele


def passt(z, kompetenz):
    return not kompetenz or nfc(kompetenz).casefold() in (z["Kompetenz"] + " " + z["Gegenstand"]).casefold()


def zeilen_zeigen(p, kompetenz, methode, letzte, als_json):
    zeilen, _ = aktuelle_zeilen(p)
    treffer = [z for z in zeilen if passt(z, kompetenz) and (not methode or z["Methode"] == methode)]
    if letzte:
        treffer = treffer[-letzte:]
    if als_json:
        print(json.dumps(treffer, ensure_ascii=False, indent=1))
        return
    if not treffer:
        print("Keine Zeilen.")
        return
    print("| " + " | ".join(SPALTEN[:1] + SPALTEN[2:]) + " |\n|" + "---|" * (len(SPALTEN) - 1))
    for z in treffer:
        print("| " + " | ".join(zelle(z[s]) for s in SPALTEN[:1] + SPALTEN[2:]) + " |")


def fakten(zeilen, ziele):
    """Je Kompetenz (und je Gegenstand ohne Kompetenz) nackte Zahlen und Verlauf. Keine Wertung."""
    gruppen = {}
    for z in zeilen:
        gruppen.setdefault(z["Kompetenz"], []).append(z)
    aus = []
    for name, zs in gruppen.items():
        enc = [z for z in zs if z["Methode"] == ENCODE]
        ver = [z for z in zs if z["Methode"] in VERSUCH]
        letzter = ver[-1] if ver else None
        aus.append({
            "kompetenz": name,
            "encode": {"anzahl": len(enc), "zuletzt": enc[-1]["Datum"] if enc else None},
            "versuche": {
                "anzahl": len(ver),
                "verlauf": "".join(SYMBOL.get(z["Ergebnis"], "?") for z in ver),
                "zuletzt": None if not letzter else {k: letzter[s] for k, s in
                    [("datum", "Datum"), ("methode", "Methode"), ("niveau", "Niveau"), ("typ", "Aufgaben-/Fragetyp"),
                     ("ergebnis", "Ergebnis"), ("hilfe", "Hilfe"), ("fehlerart", "Fehlerart")]},
                "richtig_ohne_hilfe": max([z["Datum"] for z in ver if z["Ergebnis"] == "richtig" and z["Hilfe"] == "keine"],
                                          default=None),
                "typen": sorted({z["Aufgaben-/Fragetyp"] for z in ver}),
                "fehlerarten": sorted({z["Fehlerart"] for z in ver if z["Fehlerart"] != LEER}),
            }})
    aus.sort(key=lambda a: (a["kompetenz"] == LEER, a["kompetenz"].casefold()))
    if ziele["vorhanden"]:
        vorhanden = {a["kompetenz"] for a in aus}
        ohne = [n for n in ziele["gueltig"] if n not in vorhanden]
    else:
        ohne = []
    return aus, ohne


def auswerten(p, kompetenz, als_json):
    zeilen, ziele = aktuelle_zeilen(p)
    zeilen = [z for z in zeilen if passt(z, kompetenz)]
    aus, ohne = fakten(zeilen, ziele)
    if als_json:
        print(json.dumps({"kompetenzen": aus, "ohne_zeile": ohne if not kompetenz else []}, ensure_ascii=False, indent=1))
        return
    if ziele["meldungen"]:
        print(f"Hinweis: {ZIELDATEI} ist fehlerhaft (Befehl pruefen-lernziele).")
    if not aus:
        print("Keine Zeilen.")
    for a in aus:
        v, e = a["versuche"], a["encode"]
        teile = [f"encode {e['anzahl']}× (zuletzt {e['zuletzt']})" if e["anzahl"] else "nie encodiert"]
        if v["anzahl"]:
            z = v["zuletzt"]
            teile.append(f"Versuche {v['anzahl']}: {v['verlauf']} (zuletzt {z['datum']} {z['methode']}, {z['niveau']}, "
                         f"{z['ergebnis']}, Hilfe {z['hilfe']})")
            if v["fehlerarten"]:
                teile.append("Fehler: " + ", ".join(v["fehlerarten"]))
        else:
            teile.append("nie selbst versucht")
        name = a["kompetenz"] if a["kompetenz"] != LEER else "(ohne Kompetenz)"
        print(f"{name} — " + " · ".join(teile))
    if ohne and not kompetenz:
        print("\nKompetenzen aus den Lernzielen ohne Zeile im Log: " + "; ".join(ohne))


def kompetenzen(p):
    zeilen, ziele = aktuelle_zeilen(p)
    im_log = {}
    for z in zeilen:
        if z["Kompetenz"] != LEER:
            im_log[z["Kompetenz"]] = im_log.get(z["Kompetenz"], 0) + 1
    bekannt = namen_der_lernziele(ziele)
    if ziele["meldungen"]:
        print(f"Hinweis: {ZIELDATEI} ist fehlerhaft (Befehl pruefen-lernziele).")
    namen = sorted(set(im_log) | set(ziele["gueltig"]) | set(ziele["voraussetzungsnamen"]), key=lambda n: (n.casefold(), n))
    if not namen:
        print("Noch keine Kompetenzen.")
    for n in namen:
        herkunft = "Lernziel" if n in ziele["gueltig"] else "Voraussetzung" if n in ziele["voraussetzungsnamen"] else \
                   "nur im Log" if ziele["vorhanden"] else "nur im Log (keine LERNZIELE.md)"
        gleich = bekannt.get(schluessel(n))
        warn = f"  ⚠ Schreibweise: '{gleich}'" if gleich and gleich != n else ""
        print(f"{n} — {herkunft}, {im_log.get(n, 0)} Zeile(n){warn}")


def pruefen_lernziele(p):
    z = lies_lernziele(p)
    if not z["vorhanden"]:
        print(f"Keine {ZIELDATEI} in diesem Modul.")
    elif z["meldungen"]:
        print("\n".join(z["meldungen"]))
        sys.exit(1)
    else:
        print(f"{ZIELDATEI} in Ordnung: {len({x['ziel'] for x in z['paare']})} Ziel(e), "
              f"{len(z['paare'])} Kompetenz(en).")


# ---------------------------------------------------------------- suchen (alle Module)

def modulordner(wurzel):
    for dp, dn, fn in os.walk(wurzel):
        dn[:] = sorted(d for d in dn if not d.startswith(".") and nfc(d) != "98 Wissensarchiv")
        if LOGDATEI in fn:
            yield Path(dp)


def suchen(begriffe, wurzel=STUDIUM):
    begriffe = [nfc(b).strip().casefold() for b in begriffe if b.strip()]
    if not begriffe:
        raise Fehler("Suchbegriff fehlt.")
    treffer, probleme = [], []
    for p in modulordner(wurzel):
        try:
            zeilen, _ = aktuelle_zeilen(p)
        except (Fehler, OSError, UnicodeDecodeError) as e:
            probleme.append(f"{p.name}: {e}")
            continue
        for z in zeilen:
            if any(b in nfc(t).casefold() for b in begriffe for t in (z["Kompetenz"], z["Gegenstand"])):
                werte = [modulname(p), z["Kompetenz"], z["Methode"], z["Niveau"], z["Ergebnis"], z["Hilfe"], z["Datum"]]
                treffer.append("| " + " | ".join(zelle(w) for w in werte) + " |")
    if treffer:
        print("| Modul | Kompetenz | Methode | Niveau | Ergebnis | Hilfe | Datum |\n|---|---|---|---|---|---|---|")
        print("\n".join(treffer))
    else:
        print("Keine Treffer in den Lern-Logs.")
    for m in probleme:
        print("Nicht lesbar: " + m)


# ---------------------------------------------------------------- Aufruf

ENTFALLEN = {"abschluss": "(entfällt: keine Abschlusszeilen mehr)", "etiketten": "kompetenzen",
             "nacharbeit": "speichern mit methode encode", "nacharbeit-stand": "(entfällt)",
             "encode-vermerk": "(entfällt: keine Pausen; Fortsetzen über die Chat-Suche)",
             "encode-stand": "(entfällt)", "fortsetzung": "(entfällt)", "lage": "auswerten",
             "bereitschaft": "auswerten", "nachgearbeitet": "auswerten"}


def lies_daten(pfad):
    f = Path(pfad)
    if not f.is_file():
        raise Fehler(f"Datendatei nicht gefunden: {pfad}")
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        raise Fehler(f"Kein gültiges JSON in {f.name}: {e}")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    rest = argv[2:] if argv[:1] == ["--modul"] else argv[1:] if argv and argv[0].startswith("--modul=") else argv
    if rest and rest[0] in ENTFALLEN:
        print(f"'{rest[0]}' gibt es nicht mehr: {ENTFALLEN[rest[0]]}. "
              "Aufrufe und Felder: lernlogs.md im Ordner dieses Skripts.", file=sys.stderr)
        sys.exit(1)
    ap = argparse.ArgumentParser(description="Lern-Log eines Moduls schreiben und lesen.")
    ap.add_argument("--modul", default=".")
    sub = ap.add_subparsers(dest="befehl", required=True)
    for name in ("speichern", "korrigieren"):
        sub.add_parser(name).add_argument("--datei", required=True)
    z = sub.add_parser("zeilen")
    z.add_argument("--kompetenz")
    z.add_argument("--methode", choices=METHODEN)
    z.add_argument("--letzte", type=int)
    z.add_argument("--json", action="store_true")
    w = sub.add_parser("auswerten")
    w.add_argument("--kompetenz")
    w.add_argument("--json", action="store_true")
    sub.add_parser("kompetenzen")
    sub.add_parser("pruefen-lernziele")
    sub.add_parser("suchen").add_argument("begriffe", nargs="+")
    args = ap.parse_args(argv)
    try:
        if args.befehl == "suchen":
            suchen(args.begriffe)
            return
        p = modul(args.modul)
        schreibend = {"speichern": speichern, "korrigieren": korrigieren}
        if args.befehl in schreibend:
            import fcntl
            fd = os.open(p, os.O_RDONLY)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX)
                schreibend[args.befehl](p, lies_daten(args.datei))
            finally:
                os.close(fd)
        elif args.befehl == "zeilen":
            zeilen_zeigen(p, args.kompetenz, args.methode, args.letzte, args.json)
        elif args.befehl == "auswerten":
            auswerten(p, args.kompetenz, args.json)
        elif args.befehl == "kompetenzen":
            kompetenzen(p)
        else:
            pruefen_lernziele(p)
    except (Fehler, OSError, ValueError) as e:
        print(e, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
