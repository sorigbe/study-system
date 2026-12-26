# Aufgabentypen und was die Lösung je Typ leisten muss

Gemeinsame Referenz von `loesung` und `generating-practice-sheets`, modulunabhängig. Hier steht, **wie eine Aufgabe klassifiziert wird** und **was ihre Lösung je Typ leisten muss**, egal ob das Blatt von der Uni oder vom Generator kommt. Wie der Generator je Typ variiert, steht in `generating-practice-sheets/references/variation.md`. Die Typen sind die eine Typenliste des Lernsystems: `/retrieve` (nach `retrieve/methoden.md` und dem gezeigten Gedankengang) und `/practice` tragen Typ und Unterform in `LERN-LOG.md` ein (`lernlogs.md`). Der Typ sagt, wie die Antwort aussieht; welche Bloom-Stufe die einzelne Aufgabe verlangt, steht davon unabhängig in `niveau-kriterien.md`. Namen wie „3b Erklären“ legen die Stufe nicht fest.

Dazu gehören:
- `loesungsaufbau.md`: Aufbau und Erklärungstiefe jeder Lösung (Ansatz, begründete Schritte, Stolperfallen)
- `loesungsqualitaet.md`: Vollständigkeit, Belegpflicht, Lösungswege, Verifikation, Notation, Selbstprüfung

Beispiele stammen bewusst aus verschiedenen Fächern. Sie illustrieren den Typ und sind keine Vorlage für ein bestimmtes Fach.

## Inhalt

- Typ 1 Berechnung und Verfahren
- Typ 2 Ankreuzen und Zuordnen
- Typ 3 Freitext
- Typ 4 Modellieren und Konstruieren
- Typ 5 Code und Algorithmus
- Abgrenzung zwischen Typen
- Wenn kein Typ eindeutig passt

**Leitprinzip:** Der **Typ** ergibt sich aus der **Antwortform**, also aus dem, was der Bearbeitende abgibt (Zahl oder Rechnung, Kreuze, Fließtext, Modell oder Zeichnung, Code). Das **Verb** der Aufgabenstellung bestimmt nur die **Unterform** innerhalb des Typs. Zwei Verben mit derselben Antwortform sind kein zweiter Typ.

**Wann eine Unterform existiert:** nur, wenn sie Lösung, Variation oder Verifikation tatsächlich verändert. „Erklären" und „erläutern" sind dieselbe Unterform.

Jede Aufgabe wird vor dem Lösen bzw. Variieren einem Typ zugeordnet. Enthält eine Aufgabe Teilaufgaben unterschiedlichen Typs (z. B. a) Berechnung, b) Erklärung), wird jede Teilaufgabe für sich klassifiziert. Ein gemeinsamer Szenariotext vor mehreren Teilaufgaben ist kein eigener Typ, sondern Blattstruktur.

| Typ | Antwortform | Unterformen |
|---|---|---|
| 1 Berechnung und Verfahren | Zahl, Term, Lösungsmenge oder protokollierte Zwischenzustände | 1a Rechnen · 1b Verfahren ausführen |
| 2 Ankreuzen und Zuordnen | Kreuze oder Zuordnungen | keine |
| 3 Freitext | Text in eigenen Worten | 3a Reproduktion · 3b Erklären · 3c Vergleichen · 3d Entscheiden/Bewerten · 3e Beweisen/Widerlegen · 3f Code/Algorithmus erklären · 3g Vorgehen beschreiben |
| 4 Modellieren und Konstruieren | Modell, Zeichnung oder formale Beschreibung | 4a grafisch aus Text · 4b formal aus Text · 4c Darstellung überführen · 4d In Vorgabe ergänzen/ablesen |
| 5 Code und Algorithmus | Code, Pseudocode oder Ausführungsergebnis | 5a Schreiben/Ergänzen · 5b Entwurf · 5c Ausführen/Vorhersagen |

---

## Typ 1 — Berechnung und Verfahren

Gemeinsam: Formeln, konkrete Werte oder ein definiertes Verfahren. Ein eindeutig nachprüfbares Ergebnis bzw. ein nachprüfbarer Ablauf existiert. Unterschieden wird danach, **was bewertet wird**: das Endergebnis oder der Weg.

| Unterform | Erkennungsmerkmal | Lösung muss leisten |
|---|---|---|
| **1a — Rechnen** | „Berechnen Sie", „Bestimmen Sie", „Lösen Sie", Tabellen mit numerischen Eingaben. Ergebnis ist eine Zahl, ein Term, eine Lösungsmenge oder eine geschlossene Form. Beispiele: eine Ableitung berechnen, den Deckungsbeitrag eines Produkts ermitteln, eine Rekursionsgleichung in geschlossene Form bringen. | Jeder Rechenschritt einzeln, mit der angewandten Regel bzw. Formel, die benannt wird, bevor eingesetzt wird. Einheiten durchgehend mitführen. Rundungs- und Einheitenvorgaben der Aufgabe exakt einhalten. Jedes Ergebnis ist verifiziert (`loesungsqualitaet.md`, Verifikation). |
| **1b — Verfahren ausführen** | „Führen Sie … durch", „Tragen Sie … nach jedem Schritt ein", vorgegebene Tabelle oder Vorlage für Zwischenzustände. Bewertet werden die **Zwischenzustände**, nicht nur das Endergebnis. Beispiele: kürzeste Wege mit einem Graphverfahren, eine Iteration eines Clusterverfahrens, Einfügen in eine balancierte Baumstruktur, ein Suchbaum mit Beschneidung. | **Jeder** Zwischenzustand in der geforderten Form (Tabelle, Grafik, Liste), in der Reihenfolge der Verfahrensschritte, und je Schritt, warum genau dieser Schritt als nächster kommt. An Wahlstellen (Gleichstand, mehrere Kandidaten) die angewandte Regel benennen. Das Endergebnis zusätzlich ausweisen. Die Zwischenzustände sind per Simulation verifiziert. |

**Typische Stolperfallen:** Einheitenfehler, Vorzeichenfehler, falsche Formelvariante bei ähnlich benannten Größen, zu frühes Runden im Zwischenschritt (1a); Zustand „vor" und „nach" einem Schritt verwechselt, Gleichstandsregel vergessen, mit ungerundeten statt gerundeten Zwischenwerten weitergerechnet (1b).

## Typ 2 — Ankreuzen und Zuordnen

| | |
|---|---|
| **Erkennungsmerkmal** | Aussagenliste mit Ankreuzfeldern, „Bewerten Sie, ob folgende Aussagen richtig oder falsch sind", Zuordnungstabellen mit fester Optionsmenge (z. B. Begriffe zu Kategorien zuordnen). Auch Code-Aussagen („gültig/ungültig", „überschreibt/überlädt") gehören hierher, solange die Antwort ein Kreuz ist. |
| **Lösung muss leisten** | Für **jede** Aussage die Bewertung (richtig/falsch) **plus** Begründung, auch für die richtigen Aussagen. Bei falschen Aussagen zusätzlich die korrigierte Fassung, also was stattdessen gilt; bei umgekehrter Richtung, welche Richtung gilt; bei falscher Voraussetzung, welche Voraussetzung tatsächlich nötig bzw. nicht nötig ist. Bei wahren Aussagen, die auf den ersten Blick falsch wirken, sagen, warum sie dennoch gelten. Bei Code-Aussagen die zugrunde liegende Regel benennen (z. B. Zuweisungskompatibilität). Bei Zuordnungsaufgaben jede Zuordnung einzeln begründen und benennen, welche Optionen Distraktoren sind und warum sie nicht passen. |
| **Typische Stolperfallen** | Aussagen, die durch ein eingeschobenes „immer"/„nie" von richtig auf falsch kippen; vertauschte Ursache/Wirkung; vertauschte Richtung einer Beziehung (Teilmenge/Obermenge, größer/kleiner); Spezialfall als allgemeine Regel gelesen; eine genannte Voraussetzung unbesehen als nötig akzeptiert. |

## Typ 3 — Freitext

Gemeinsam: offene Antwort ohne festes Zahlenergebnis, Konzepte und Definitionen im Zentrum. Das Verb bestimmt die Unterform. Die Lösung liefert genau die dadurch erwartete Struktur, nicht „irgendeine Erklärung".

**Länge der Antwort** (der kurze Teil oben, nicht der erklärende Lösungsweg): orientiert sich an der Punktzahl, grob 1–1,5 Sätze pro Punkt, also 5–7 Sätze bei 5 Punkten. Ohne Punktzahl 3–6 Sätze. Kein Essay: Prüfer bewerten Aspekte, nicht Prosa.

**Punktelogik sichtbar machen:** Bei Punktangabe die Antwort so gliedern, dass die bepunktbaren Aspekte erkennbar sind (z. B. Definition / Zweck / Beispiel als getrennte Sätze oder Stichpunkte).

**Lösungsweg bei Freitext:** die Argumentationskette Schritt für Schritt (Behauptung, Grund, Folgerung), bei Abgrenzungen das Kriterium, an dem sich beides unterscheidet.

| Unterform | Erkennungsmerkmal | Lösung muss leisten |
|---|---|---|
| **3a — Reproduktion** | „Nennen Sie", „Definieren Sie", „Was ist …", „Wofür steht …", „Zählen Sie auf": Wissen wird wiedergegeben, ohne Begründung oder Anwendung. | Genau die verlangte Anzahl Elemente, präzise, ohne Beiwerk. Eine Definition vollständig und exakt, nicht umschrieben. Mehr als gefragt kostet Zeit und bringt keine Punkte. |
| **3b — Erklären** (ggf. anhand eines Beispiels) | „Erklären Sie", „Erläutern Sie", „Begründen Sie", „Warum …": Antwort bleibt auf Ebene des Konzepts/Mechanismus. Auch: aus einer Liste von Kriterien eine Teilmenge auswählen und erläutern. Verlangt die Aufgabe „anhand eines Beispiels", muss eine konkrete Instanz durchgespielt werden, nicht nur benannt. | Definition bzw. Kernmechanismus präzise benennen, dann die verlangte Begründung. Kein Beispiel ergänzen, wenn keines verlangt ist. Verlangt die Aufgabe eines: ein konkretes Beispiel, das tatsächlich **durchgespielt** wird; das Konzept muss am Beispiel sichtbar werden. Wählt die Aufgabe das Beispiel frei, ein naheliegendes und gut belegbares wählen. |
| **3c — Vergleichen** | „Vergleichen Sie", „Unterscheiden Sie", „Was ist der Unterschied zwischen …", „Nennen Sie Vor- und Nachteile von … gegenüber …": verlangt zwingend zwei (oder mehr) Gegenstände nebeneinander. | Zwingend **beide** Gegenstände, entlang **derselben** Vergleichsdimensionen. Verlangt die Aufgabe zusätzlich den *Zusammenhang*, ist er ein eigener Punkt; er wird sonst häufig übersehen. Gegenüberstellung als Tabelle ist zulässig und oft klarer. |
| **3d — Entscheiden/Bewerten + Begründen** | „Entscheiden Sie", „Geben Sie an, ob … und begründen Sie", „Ist … geeignet?", „Interpretieren Sie", „Wie ist … zu bewerten": eine Position wird bezogen und gestützt, auf Basis (a) berechneter/gegebener Werte oder (b) einer beschriebenen Situation. Oft getrennte Teilpunkte für Entscheidung und Begründung. | **Entscheidung zuerst, eindeutig, in einem Satz**, danach die Begründung, als getrennte Teile. Der Bezug zum konkreten Wert/Fall wird explizit hergestellt; eine allgemeine Konzeptbeschreibung ohne Rückbezug beantwortet die Frage nicht. Sind mehrere Positionen vertretbar: eine ausführen, die andere kurz benennen (`loesungsqualitaet.md`). |
| **3e — Beweisen/Widerlegen** | „Zeigen Sie, dass …", „Beweisen Sie", „Beweisen oder widerlegen Sie", „Geben Sie ein Gegenbeispiel an", „Gibt es …?": verlangt eine zwingende Herleitung oder ein konkretes Gegenbeispiel, keine freie Diskussion. | Lückenlose Herleitung, jeder Schritt begründet. Ein „analog folgt" ohne ausgeführten Schritt ist keine Lösung. Bei „beweisen **oder widerlegen**" zuerst den Wahrheitswert festlegen, dann belegen. Ein Gegenbeispiel ist konkret und verletzt die Aussage nachweislich; der Nachweis wird ausgeführt und, wo möglich, per Skript geprüft. |
| **3f — Code/Algorithmus erklären** | Code oder Pseudocode ist gegeben; „Was bewirkt Zeile …", „Was macht der Algorithmus" (oft mit „nicht Zeile für Zeile"), „Wofür könnte das eingesetzt werden". Die Antwort ist **Text**. (Ist sie ein Wert oder eine Ausgabe, ist es 5c.) | Die tatsächliche Wirkung des Codes, zuvor durch Ausführen geprüft. Bei zeilenweisen Fragen jede Zeile einzeln; verlangt die Aufgabe die Gesamtfunktion, diese in eigenen Worten statt Zeile für Zeile. Verlangt die Aufgabe einen Anwendungsfall, einen konkreten nennen. |
| **3g — Vorgehen beschreiben** | „Wie gehen Sie vor, um … zu zeigen/zu bestimmen?", „Welchen Ansatz wählen Sie und warum?", „Welche Schritte folgen in welcher Reihenfolge?": verlangt wird der Weg zu einer Aufgabe, nicht ihre Lösung. Nichts wird ausgerechnet. Typisch für `/retrieve` (Vorgehen aus dem Gedächtnis beschreiben), kommt auch auf Blättern vor. | Ansatz, benötigte Definitionen oder Sätze und die Schritte in Reihenfolge, je mit dem Warum. Keine Werte, Zwischenergebnisse oder Fallzahlen, die erst das Durchrechnen zeigt. |

## Typ 4 — Modellieren und Konstruieren

Notationsagnostisch: Beziehungsmodelle (ERM), Prozessmodelle (eEPK, BPMN), Struktur-/Verhaltensmodelle (UML), Graphstrukturen, Funktionsgraphen, geometrische Konstruktionen, Schaltpläne, formale Modelle (z. B. Bedingungserfüllungsproblem, Zielfunktion mit Nebenbedingungen). Welche Konventionen gelten, steht nicht hier, sondern in der Modul-`CLAUDE.md` (`loesungsqualitaet.md`, Notation).

| Unterform | Erkennungsmerkmal | Lösung muss leisten |
|---|---|---|
| **4a — Grafisch aus Text modellieren** | Ein Szenario in Text; verlangt wird, eine Darstellung selbst zu entwerfen/zu zeichnen („Modellieren Sie …", „Zeichnen Sie ein ER-Modell/BPMN-Diagramm/UML-Klassendiagramm für …"). Die Grafik existiert nur in der Lösung. | Ein **notationstreues HTML/SVG-Diagramm** als eigene Datei, gerendert und angesehen (`diagramm-artifacts.md`). Reiner Text (Tabelle aus Entitäten und Kardinalitäten, Aufzählung von Prozessschritten) genügt **nicht**. In der `.md` die Herleitung: welche Textstelle welches Element bzw. welche Kardinalität begründet. |
| **4b — Formal aus Text modellieren** | Ein Szenario in Text; verlangt wird eine formale Beschreibung: „Formulieren Sie … als Bedingungserfüllungsproblem", „Definieren Sie Variablen, Domänen und Constraints", „Stellen Sie Zielfunktion und Nebenbedingungen auf". | Vollständige formale Beschreibung in der Schreibweise des Moduls. **Jede** Bedingung des Aufgabentextes ist einzeln abgebildet, mit belegender Textstelle; Sätze ohne Entsprechung sind ein Warnsignal. Kein Diagramm nötig. Wo möglich, das Modell per Skript auf Konsistenz prüfen. |
| **4c — Darstellung überführen** | Eine Quelle ist gegeben (Tabelle, Relation, Text, Modell) und soll in eine andere Darstellung oder Form gebracht werden („Überführen Sie … in ein ER-Modell", „… in die dritte Normalform"). | Die Zielform vollständig, plus Herleitung: welche Eigenschaft der Quelle (z. B. welche Abhängigkeit) welches Element der Zielform begründet. Grafische Zielform: Diagramm wie bei 4a. Tabellen/Schema/Formeln: Text in der Notation des Moduls. Bei mehreren Prüfungen (z. B. je Normalform) jede **eigenständig** begründen. Prüfbare Zielformen per Skript verifizieren. |
| **4d — In Vorgabe ergänzen/ablesen** | Die Aufgabe enthält bereits eine Grafik/Tabelle/ein Modell, aus der/dem etwas abgelesen, ergänzt oder interpretiert werden soll („Lesen Sie aus folgendem Graphen den Grenzwert an der Stelle x=2 ab", „Vervollständigen Sie folgendes UML-Diagramm um die fehlende Assoziation"). | Der abgelesene Wert bzw. die ergänzte Darstellung, mit Begründung am Bild („weil die Kurve bei x=2 …"). Ist die Antwort selbst grafisch: Diagramm der ergänzten Fassung, die Ergänzung hervorgehoben. Ein abgelesener Zahlenwert kann als Text stehen. |

| | |
|---|---|
| **Pflicht-Herleitung** | Jede Kardinalität, Multiplizität, Verzweigungsbedingung oder Constraint wird **einzeln aus dem Aufgabentext hergeleitet**, die belegende Textstelle zitiert oder benannt. Nicht „ergibt sich aus dem Kontext". |
| **Mermaid oder SVG** | Kein Mermaid für Notationen, die Mermaid nicht verlustfrei abbildet (ERM-Generalisierung mit D/T, eEPK-Konnektoren, UML-Multiplizitäten mit Rollennamen); dort verfälscht Mermaid die Notation. Für nativ unterstützte Notationen (einfache Klassendiagramme, Sequenzdiagramme, Gantt) ist Mermaid zulässig. Kriterium ist die konkrete Notation des Quellmaterials, nicht die Notationsfamilie. Gilt für Diagramme in Aufgabe und Lösung. |

## Typ 5 — Code und Algorithmus

Gemeinsam: Die Antwort ist Code, Pseudocode oder das Ergebnis einer Programmausführung. Alles ist ausführbar oder simulierbar und wird vor der Ablage tatsächlich ausgeführt bzw. simuliert (`loesungsqualitaet.md`, Verifikation).

| Unterform | Erkennungsmerkmal | Lösung muss leisten |
|---|---|---|
| **5a — Schreiben/Ergänzen** | „Implementieren Sie", „Schreiben Sie", „Ergänzen Sie den Code an den markierten Stellen", „Schreiben Sie eine Abfrage". Oft ein Codegerüst, dessen Lücken in mehreren Teilaufgaben gefüllt werden; Hilfen (Interface-Tabellen, Hinweise) sind vorgegeben. | Lauffähiger, mit Testeingaben geprüfter Code. Nur die geforderten Stellen ergänzen, Gerüst und Namen unverändert. Die Idee in Worten, dann der Code; jede nicht offensichtliche Zeile wird im Lösungsweg begründet. Gleichwertige Alternativen kurz benannt (z. B. andere Sprachkonstrukte mit derselben Wirkung). |
| **5b — Entwurf** | „Geben Sie einen Algorithmus an", „Entwerfen Sie", „in Pseudocode", häufig mit Begründung von Korrektheit oder Optimalität, Laufzeit; manchmal Teilpunkte für schlechtere Laufzeit. | Die Idee in Worten, Pseudocode, das verlangte Korrektheits- oder Optimalitätsargument und die Laufzeit. Erfüllt die Lösung eine vorgegebene Laufzeit, das ausdrücklich zeigen. Bei dynamischer Programmierung die Rekursionsgleichung. Ablaufspur auf einem kleinen Beispiel. Unterscheiden, ob „begründen" (Argument) oder „beweisen" (formal) verlangt ist. |
| **5c — Ausführen/Vorhersagen** | Code ist gegeben; „Welche Ausgabe wird erzeugt", „Welchen Wert hat …", „Welche Reihenfolge …". Die Antwort ist ein **Wert oder eine Ausgabe**. (Ist sie ein Kreuz, ist es Typ 2.) | Der exakte Wert bzw. die exakte Ausgabe im geforderten Format, tatsächlich ausgeführt. Ablaufspur, die zeigt, welche Methode warum aufgerufen wird. Bei einer Fehler-Antwort die tatsächliche Fehlerart. |

---

## Abgrenzung zwischen Typen

Es zählt die **Hauptleistung**, nicht der Träger der Antwort.

| Situation | Typ |
|---|---|
| Verfahren ausführen, Antwort wird in eine vorgegebene Grafik eingetragen (z. B. MST nach jeder Kante) | 1b: die Grafik ist nur Träger; die Lösung zeigt die Zwischenzustände als Grafik |
| Verfahren ausführen, aber nur das **Ergebnis** wird bewertet (z. B. nur die fertige Linearisierung, nur die Besuchsreihenfolge einer Traversierung) | 1a: 1b gilt nur, wenn Zwischenzustände gefordert und bewertet werden |
| Code gegeben, Antwort ist ein Wert/eine Ausgabe | 5c |
| Code gegeben, Antwort ist ein Text („Was macht der Algorithmus?") | 3f |
| Code gegeben, Antwort ist ein Kreuz (gültig/ungültig) | 2 |
| „Bestimmen Sie …" mit Ergebnis (Term, Lösungsmenge) | 1a |
| „Zeigen Sie, dass …" mit vorgegebener Aussage | 3e |

---

## Wenn kein Typ eindeutig passt

Passt eine Aufgabe auf keinen Typ klar oder mischt sie mehrere auf ungewöhnliche Weise: kurz in eigenen Worten festhalten, welche Fähigkeit geprüft wird und welche Art von Antwort erwartet ist, und Lösung bzw. Variation danach ausrichten. Die Lösung liefert genau das Artefakt, das die Aufgabe verlangt, in der Form, die ein Korrektor erwartet.
