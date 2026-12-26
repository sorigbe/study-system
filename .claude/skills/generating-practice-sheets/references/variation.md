# Variationsregeln je Aufgabentyp

Gilt nur für `generating-practice-sheets`, modulunabhängig. Hier steht, **wie eine Aufgabe je Typ variiert wird**. Wie Typ und Unterform bestimmt werden und was die Lösung je Typ leisten muss, steht in der gemeinsamen Referenz `aufgabentypen.md`; dort wird zuerst klassifiziert, hier dann variiert. Die Typnummern sind dieselben.

Grundprinzip: Fertigkeit, Struktur und Schwierigkeit bleiben, die konkrete Instanz ist neu. Abweichen dürfen nur die Übungsarten (`uebungsarten.md`); für fremde Lösungen, Vergleiche von Wegen, abwägende Entscheidungen und Entwürfe gilt zusätzlich `aufgabenarten.md`. Modultypen (deklarativ/prozedural) werden nicht verwendet; die Anforderung steckt im Blatt bzw. in der Einzelaufgabe, nicht im Modul. Ein gemeinsamer Szenariotext vor mehreren Teilaufgaben bleibt beim Variieren konsistent mit den Teilaufgaben (`anforderungen.md`, Abschnitt 2).

## Typ 1 — Berechnung und Verfahren

| Unterform | Variation |
|---|---|
| **1a — Rechnen** | Konkrete Instanz austauschen — andere Zahlen, anderes Szenario/andere Objekte —, aber identische Methodik, identische Anzahl an Rechenschritten, identischer Schwierigkeitsgrad. Die neuen Zahlen müssen tatsächlich durchgerechnet werden (nicht nur plausibel wirken) — jedes Ergebnis in der Lösungsdatei muss aus den neuen Zahlen nachvollziehbar folgen. Rundungs- und Einheitenvorgaben aus dem Original übernehmen. Bei symbolischen Aufgaben (Lösungsmenge, geschlossene Form) die Koeffizienten so wählen, dass derselbe Lösungsfall wie im Original eintritt, sofern die Aufgabe nicht gerade den Fall zum Thema hat. |
| **1b — Verfahren ausführen** | Neue Eingabeinstanz derselben Größe, bei der jedes qualitative Ereignis des Originals ein Gegenstück hat (z.B. ein Fall, in dem umgebaut, verdrängt oder verworfen wird) — sonst übt die neue Instanz einen einfacheren Ablauf. Die Aufgabenstellung legt alles fest, was den Ablauf mehrdeutig machen würde: Reihenfolge bei Gleichstand, Rundung, ob mit gerundeten Zwischenwerten weitergerechnet wird. Wo ein Gleichstand nicht Thema der Aufgabe ist, die Instanz so wählen, dass keiner auftritt. Enthält die Vorlage eine Grafik (z.B. ein Graph), braucht die Aufgabe sie als Artifact (wie 4d). |

## Typ 2 — Ankreuzen und Zuordnen

**Variation:** Aussagen neu formulieren und inhaltlich verschieben — nicht nur Wahr/Falsch spiegeln oder einzelne Wörter tauschen. Bei Konzeptpaaren das jeweils andere Konzept in den Fokus rücken oder eine andere Verwechslung konstruieren. Auch wahre Aussagen neu formulieren, nicht aus dem Original kopieren — sonst wäre die Position durch Wiedererkennen statt Verständnis lösbar.

**Zuordnungsaufgaben (Matching, z.B. Beschreibung → passendes Element/Box):** Zusätzlich zur inhaltlichen Neuformulierung muss auch die *Zuordnung selbst* (welches Element zu welcher Box/Position gehört) gegenüber dem Original neu gewürfelt werden — nicht nur Inhalte austauschen und die Lösungsposition unverändert lassen. Insbesondere: welche Boxen leer bleiben (Distraktoren) und welche Boxen den 1:1-Fallen entsprechen (z.B. zwei Elemente, die sich nur in einem Detail unterscheiden), muss bei jeder Generierung neu und unabhängig vom Original verteilt werden. Wird dasselbe Blatt mehrfach generiert (mehrere Varianten desselben Themas), darf sich das Zuordnungsmuster (Element N → Box X) zwischen den Varianten nicht wiederholen — sonst lässt sich die Lösung durch Auswendiglernen der Positionen statt durch Verständnis lösen. Am Ende prüfen: käme bei blindem Positions-Raten (Element 1→Box A, Element 2→Box B, … in fortlaufender Reihenfolge) zufällig ein Treffer heraus, Positionen nochmals mischen.

**Feste Struktur:**
- Immer genau 5 Aussagen pro Aufgabe, unabhängig vom Original — bei abweichender Anzahl im Original trotzdem auf 5 normieren, sofern das Original keine andere Anzahl explizit erzwingt (z.B. erkennbar an der Punktzahl).
- Jede Aussage hat genau zwei Antwortmöglichkeiten: richtig oder falsch.
- Mindestverteilung zwingend: von den 5 Aussagen mindestens 1 richtig und mindestens 1 falsch — nie alle 5 richtig, nie alle 5 falsch. Das genaue Verhältnis darf und soll vom Original abweichen, damit die Originalpositionen nicht auswendig lernbar durchschlagen.

**Aussagen-Art bestimmen:** Die Art der Aussage steuert, welche Distraktoren sinnvoll sind.

| Aussagen-Art | Beispiel | Besonders passende Distraktoren |
|---|---|---|
| Begriff | Definition, Eigenschaft, Abgrenzung eines Konzepts | Ähnliches Konzept vertauscht, Detailverschiebung, Übergeneralisierung |
| Formel/Relation | Größenordnung, Kennzahl, Mengenbeziehung, Zusammenhang zwischen Größen | Richtung/Relation umgekehrt, Detailverschiebung (Zahl, Vergleichszeichen), Falsche Voraussetzung |
| Code | Gültigkeit einer Anweisung, Verhalten, überschreiben vs. überladen | Richtung/Relation umgekehrt (Zuweisung Ober-/Unterklasse), Falsche Voraussetzung, Detailverschiebung |

**Falsche Aussagen als gezielte Verwechslungen konstruieren** (nicht als plumpe, leicht erkennbare Falschaussagen):

| Distraktor-Typ | Beschreibung |
|---|---|
| Ähnliches Konzept vertauscht | Eigenschaft von Konzept A wird einem verwandten Konzept B zugeschrieben |
| Grenzfall falsch dargestellt | Aussage gilt nur unter einer Bedingung, wird aber als allgemeingültig dargestellt (oder umgekehrt) |
| Kausalität verdreht | Ursache und Wirkung vertauscht, oder eine Korrelation als Kausalität behauptet |
| Übergeneralisierung/Spezialfall | Ein Spezialfall wird als allgemeine Regel behauptet, oder eine allgemeine Regel fälschlich auf einen Ausnahmefall angewendet |
| Detailverschiebung | Aussage liest sich auf den ersten Blick korrekt, enthält aber eine feine Verschiebung (falsche Zahl, vertauschte Reihenfolge, ein zusätzliches „immer"/„nie"), die nur bei genauem Lesen auffällt — trainiert gegen Überfliegen |
| Richtung/Relation umgekehrt | Eine asymmetrische Beziehung, die nicht Ursache und Wirkung ist, wird in die Gegenrichtung behauptet: Teilmenge ↔ Obermenge, größer ↔ kleiner, „A hängt von B ab" ↔ „B hängt von A ab", Unterklasse ↔ Oberklasse, früher ↔ später, Vergleichszeichen. Kausalität verdreht bleibt für Ursache/Wirkung zuständig. |
| Falsche Voraussetzung | Die Aussage nennt eine Voraussetzung oder Annahme eines Verfahrens, Satzes oder Modells, und diese ist falsch: eine Bedingung wird verlangt, die gar nicht nötig ist; eine nötige Bedingung wird weggelassen; oder die Bedingung wird durch eine ähnlich klingende, aber falsche ersetzt. Abgrenzung zu „Grenzfall falsch dargestellt": dort geht es um *allgemeingültig vs. bedingt gültig*, hier um den *konkreten Inhalt* der genannten Voraussetzung. |

**Wahre Aussagen schwer machen:** Pro Aufgabe soll mindestens eine wahre Aussage auf den ersten Blick falsch wirken — z.B. eine wahre Aussage, die ausdrücklich *keine* Voraussetzung verlangt, wo man sie reflexhaft erwartet, oder eine ungewohnt formulierte, aber richtige Relation. Sonst lässt sich die Aufgabe durch die Heuristik „klingt ungewöhnlich, also falsch" lösen. Diese Regel gilt zusätzlich zur Mindestverteilung.

Bei Zuordnungsaufgaben (Mapping) gilt dieselbe Logik sinngemäß für die zuzuordnenden Elemente: neue Elemente erfinden, die eindeutig einer Kategorie zuzuordnen sind, Anzahl der Items beibehalten, Distraktor-Typen für Elemente nutzen, die auf den ersten Blick nach einer anderen Kategorie aussehen.

## Typ 3 — Freitext

Bei der Variation bleibt dieselbe Erwartungsstruktur erhalten (dieselbe Unterform), nicht nur „irgendeine Erklärungsfrage".

| Unterform | Variation |
|---|---|
| **3a — Reproduktion** | Anderes Konzept gleicher Tiefe, gleiche Anzahl geforderter Elemente (z.B. „zwei Schwierigkeiten", „drei Phasen"). Definitionen bleiben korrekt und unverändert. |
| **3b — Erklären** | Anderes Konzept, andere Teilmenge aus derselben Kriterienliste oder andere Rahmung der Warum-Frage. Konzept/Definition bleibt korrekt — nur *welches* Konzept bzw. *welcher Ausschnitt* abgefragt wird, ändert sich. Kein Beispiel ergänzen, wenn das Original keins verlangt; verlangt es eins, ein neues Beispiel-Szenario aus anderer Domäne erfinden. |
| **3c — Vergleichen** | Anderes Gegenstandspaar mit strukturell gleicher Art von Unterschied, oder gleiches Paar mit neuem Anwendungskontext, falls das Original bereits das kanonische Begriffspaar des Themengebiets behandelt und ein anderes Paar keinen Sinn ergäbe. |
| **3d — Entscheiden/Bewerten** | Fall (a): Bewertung folgt aus der Variation der zugehörigen Berechnung, muss zu den neuen Werten passen. Fall (b): neue Situation mit strukturell gleicher Bewertungslage (z.B. gleiche Art von Trugschluss oder Grenzfall). Die Entscheidung darf gegenüber dem Original **kippen** (ja statt nein), damit nicht die Antwortrichtung auswendig gelernt wird. Teilpunktaufteilung Entscheidung/Begründung aus dem Original übernehmen. |
| **3e — Beweisen/Widerlegen** | Andere konkrete Instanz (andere Werte, andere Konstellation), an der dieselbe Eigenschaft gezeigt werden soll. Die Herleitung muss für die neue Instanz tatsächlich durchgeführt werden, nicht nur analog behauptet. Bei „beweisen **oder widerlegen**" steht der Wahrheitswert nicht im Aufgabentext: die neue Aussage darf wahr oder falsch sein, auch abweichend vom Original. Wird per Definition bewiesen, bleibt die Definition dieselbe. |
| **3f — Code/Algorithmus erklären** | Neuer Code gleicher Länge und gleicher Struktur mit gleicher Anzahl verlangter Aussagen. Verlangt die Aufgabe die Gesamtfunktion statt einer Zeilenparaphrase, bleibt das so. |
| **3g — Vorgehen beschreiben** | Neue Ausgangsaufgabe derselben Art, zu der nur der Weg verlangt wird. Es wird nichts ausgerechnet. Gehört die Wahl des Ansatzes zur Aufgabe, nennt der Aufgabentext ihn nicht. |

## Typ 4 — Modellieren und Konstruieren

| | |
|---|---|
| **Variation** | Neues Szenario bzw. neue konkrete Instanz mit strukturell identischer Topologie/Eigenschaft — gleiche Anzahl und Art der Bestandteile, gleiche Art von Verbindungen/Beziehungen, gleiche qualitative Eigenschaften (z.B. gleiche Anzahl an Nullstellen bei einem Funktionsgraphen, gleiche Art von Mehrfachbeziehung bei einem Modell), aber andere konkrete Werte/Domäne. Jedes strukturelle Merkmal des Originals (z.B. „eine Beziehung, die selbst ein Attribut trägt", „eine Funktion mit einer Definitionslücke", „ein Diagramm mit genau zwei lokalen Extrema") hat im neuen Szenario ein Gegenstück. |
| **Zusatz 4b** | Gleiche Anzahl Variablen, gleichartige Domänen und gleiche Arten von Bedingungen wie im Original (z.B. paarweise Verbote, Positionsbedingungen, Abwechslungsregeln). Per Skript prüfen, dass das Szenario konsistent ist und die erwartete Anzahl an Lösungen hat. |
| **Zusatz 4c** | Die neue Quelle entspricht strukturell dem Original — z.B. gleiche Art und Anzahl funktionaler Abhängigkeiten, gleiche Verletzungen derselben Normalformen, gleiche Art von Mehrfachbeziehung — und ist so konstruiert, dass die Zielform eindeutig herleitbar ist. |

**Grafik in der Aufgabenstellung** (die Grafik in der Lösung regelt `aufgabentypen.md`):

| Unterform | Aufgabenstellung braucht |
|---|---|
| **4a** | Kein Artifact, die Aufgabe bleibt reiner Text. |
| **4b** | Kein Artifact, Text bzw. Formelnotation. |
| **4c** | Die Quelle steht als Tabelle/Text in der Aufgabe; braucht sie eine Grafik, gilt 4d. |
| **4d** | Die neu konstruierte Grafik, aus der abgelesen oder die ergänzt werden soll, als Artifact — sonst ist die Aufgabe nicht bearbeitbar. |

Jedes Aufgaben-Artifact wird wie ein Lösungsdiagramm gerendert und angesehen (`diagramm-artifacts.md`, Sichtprüfung).

## Typ 5 — Code und Algorithmus

| Unterform | Variation |
|---|---|
| **5a — Schreiben/Ergänzen** | Neues Szenario/neue Domäne mit gleichem Gerüstaufbau und gleicher Menge an Sprachkonstrukten (z.B. Ausnahmebehandlung mit Schleife, Lambda mit Funktionsparameter, Rekursion mit Hilfsmethode, Verbund mit Gruppierung und Filterbedingung). Anzahl der Teilaufgaben, Aufbau auf demselben Gerüst und vorgegebene Hilfen bleiben erhalten. Das Gerüst wird mit der Musterlösung zusammen ausgeführt. |
| **5b — Entwurf** | Neues Problem mit demselben Lösungsparadigma (z.B. gierig, dynamische Programmierung, Graphsuche mit Modifikation) und derselben Laufzeitklasse; Laufzeitvorgabe und Teilpunktregel aus dem Original übernehmen. Das Paradigma nicht wechseln. |
| **5c — Ausführen/Vorhersagen** | Neuer Code mit gleichen Konstrukten und denselben Stolperstellen (z.B. Sichtbarkeit, Überschreiben vs. Überladen, Initialwerte, Reihenfolge von Seiteneffekten) und gleicher Anzahl Fragen. |

## Wenn kein Typ eindeutig passt

Den Aufgabentyp kurz in eigenen Worten beschreiben (welche Fähigkeit wird geprüft, welche Art von Antwort wird erwartet) und die Variation danach ausrichten: Fertigkeit und Schwierigkeit identisch, konkrete Instanz neu.
