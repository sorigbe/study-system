# Skill-Auswahl

Welcher Skill in welcher Lage vorgeschlagen wird und was über die Wirkung gesagt werden darf. Gilt für alle Lern-Skills am Ende, beim Abbruch und bei einem Wechsel, und für den Tutor. Was ein Skill tut, steht in seiner Beschreibung und wird hier nicht wiederholt. Vorgeschlagen werden nur die Befehle in dieser Datei. Welche Bloom-Stufe eine Aufgabe verlangt, bestimmt `niveau-kriterien.md`.

## So wählst du

1. **Beobachtung festhalten:** Was genau ging, was nicht, bei welchem Lernziel und Zielniveau, und wie belegt (selbst gesehen, Lern-Log). Ist der Grund eines Scheiterns nirgends festgehalten, gilt er als unbekannt.
2. **Alle Lagen durchgehen,** nicht beim ersten Treffer aufhören.
3. **Ein bis drei Richtungen anbieten,** die an verschiedenen Ursachen ansetzen. Jede ist ein einzelner Schritt, keine Kette. Nur eine, wenn nur eine sinnvoll ist.
4. **Eine empfehlen** und den Grund nennen: die wahrscheinlichste Ursache. Ist sie unklar, die Richtung, die sie sichtbar macht.
5. **Das Zielniveau mitdenken:** Verlangt das Lernziel Anwenden und gelingt der Anfang, ist eine Richtung Anwenden. Der Skill legt weder Zielstufe noch Aufgabenniveau fest (`niveau-kriterien.md`, „Vier Ebenen“).

Der Tutor schlägt vor, der Nutzer entscheidet. Wie der Prompt dazu aussieht, steht in `skill-wechsel.md`.

## Lagen

| Lage | Vorschlag | Nicht, wenn |
|---|---|---|
| etwas verstehen, einordnen oder berichtigen: ein Thema, ein Abschnitt, ein Begriff, eine Verwechslung, ein Beweis oder Lösungsweg, dessen Schritte sich nicht begründen lassen, der Anfang eines Verfahrens, die Frage, wo Neues hingehört, oder eine misslungene Wiedergabe | `/encode` | nur der Abruf noch nicht geprüft ist |
| etwas wurde verstanden, aber noch nicht aus dem Kopf geprüft; bestehendes Wissen und seine Zusammenhänge sollen gefestigt oder eine passende Kompetenz ohne Material und ohne Rechnen ausgeübt werden | `/retrieve` (Thema: freie Rekonstruktion; Kompetenz: unmittelbare Übung) | es gerade eben erklärt wurde: für einen späteren Tag empfehlen; konkrete Aufgaben im Übungsformat gehören zu `/practice` |
| nur die Wahl des Verfahrens soll geprüft werden, ohne Rechnen | `/retrieve` | auch das Durchführen geprüft werden soll |
| selbst anfangen geht, und es gibt ein passendes unbearbeitetes Blatt | `/practice` | |
| selbst anfangen geht, aber passende Aufgaben fehlen | `/generating-practice-sheets` | |
| zu einem Blatt fehlt die Lösung | `/loesung [Blatt] verdeckt` | |

## Bei einem Fehler im Log

„Erarbeiten“ heißt, einen konkreten Gegenstand erneut aufzubauen. Dafür gibt es `/encode`; ob der Tutor dort erklärt, verknüpft, Schritte begründen lässt oder ein Beispiel durchgeht, hängt vom fehlenden Zusammenhang, der fehlenden Begründung oder dem fehlenden Einstieg ab. Bei einer Fehlvorstellung die konkrete Annahme prüfen und korrigieren. „Überprüfen“ führt zum späteren selbstständigen Versuch in `/retrieve` oder `/practice`. Bei ungeklärtem Bedarf zuerst die Schwierigkeit eingrenzen. Eine einzelne vergessene Information gehört üblicherweise in die Wiederholung.

## Welches Blatt

| Wunsch oder Lage | Art | Nicht, wenn |
|---|---|---|
| eine oder zwei Kompetenzen hängen | gezielt | |
| es soll auch in anderer Form klappen | variiert | die Grundform noch nicht gelingt |
| Behandeltes wird bei der Wahl verwechselt | gemischt | erst ein Verfahren bekannt ist |
| das Klausurformat üben | Probeklausur | |
| fremde Lösungen prüfen | auf Wunsch | das Thema noch nicht verstanden ist (`lernlogs.md`) |
| Lösungswege vergleichen | auf Wunsch | noch kein Weg bekannt ist (`lernlogs.md`) |

## Wirkung

**Wo hier nichts steht, verspricht niemand eine Wirkung.** Das heißt „nicht belegt oder nicht geprüft“, nicht „wirkt nicht“.

| Darf gesagt werden | Mit dieser Grenze |
|---|---|
| Abrufen mit Fragen bringt im Schnitt mehr als erneutes Lesen | ersetzt das Üben von Aufgaben nicht; für Mathematik schwach belegt |
| Über Zeit verteiltes Wiederholen ist besser als geballtes | dass wachsende Abstände besser sind, ist nicht belegt |
| Selbst begründen zu müssen hilft im Schnitt | mit KI-Rückfragen nicht geprüft |
| Vergleichen von Fällen hilft im Schnitt | untersucht an Beispielfällen, nicht an Begriffen |
| Gemischtes Üben bringt einen kleinen Vorteil | vor allem bei Ähnlichem; je nach Material unklar |
| Fehlerhafte Beispiele können helfen | nicht immer; vor allem Mathematik und Medizin |
| Der Vergleich von Lösungswegen kann helfen, flexibler zwischen Verfahren zu wählen | vor allem Schulalgebra |
| Lösungsbeispiele helfen beim Einstieg | wer selbst anfangen kann, nimmt `/practice`; zum schrittweisen Ausblenden keine Studie geöffnet |
| Sich selbst einzuschätzen hilft, vor allem mit Rückmeldung | die eine Frage vor der Bewertung wurde so nicht untersucht |

Feste Hinweise: **Neues an Bekanntes anschließen:** dazu wird nichts versprochen. **Probeklausur:** nur als Üben des Klausurformats beschreiben. **Methodenwahl begründen, Entscheiden und begründen, Entwurfsaufgaben:** „Aufgabenform dieser Stufe, Lerneffekt nicht belegt“. **Immer:** Fragen, Erklärungen und Bewertungen der KI können falsch sein; maßgeblich ist das Kursmaterial.
