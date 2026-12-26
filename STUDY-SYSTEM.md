# Study System

> **Zweck dieser Datei:** Erklärt, was das Study System ist, was du von ihm erwarten kannst, wie es aufgebaut ist und wie die Teile zusammenspielen. Wie in einem Modul gelernt und was dabei dokumentiert wird, steht in `LERNSYSTEM.md` (gleicher Ordner). Diese Datei beschreibt keine einzelnen Skills: Welcher Skill wofür da ist, sagt dir Claude auf Nachfrage. Sie ändert sich nur, wenn sich das System selbst ändert.

## Inhalt

1. Was das System ist
2. Aufbau

---

## 1 Was das System ist

### 1.1 Zweck

Das Study System unterstützt das Studium mit Claude Code: Wissen verstehen, aktiv abrufen und üben statt passiv lesen, festhalten, was wann wie gut lief, und das Studium organisieren. Claude Code ist das Gehirn. Die `CLAUDE.md` eines Ordners legt fest, welche Rolle es dort einnimmt, und Skills sind die Fähigkeiten.

Welchen Skill du wofür nimmst, musst du dir nicht merken: Sag Claude, was du vorhast, und es schlägt den passenden vor. Gelernt wird im Modulordner, weil die Skills dort die Moduldateien lesen; auf Studium-Ebene sagt dir der Begleiter, in welchem Ordner du Claude starten musst.

### 1.2 Was es gewährleistet

- **Verstehen im Modul (`/encode`).** Ein Aufruf wie `/encode VL 09` baut mit dir ein zusammenhängendes Bild des Stoffs auf: erklären, selbst begründen, mit Vorwissen verknüpfen, Beispiele durchgehen. Das Wissensarchiv ist der erste fachliche Einstieg, der Tutor korrigiert dein Bild laufend. Ein früheres Thema nimmst du selbst wieder auf; ein offenes Übungsblatt zeigt der Tutor an. Zu `/retrieve` und `/practice` wechselst du, wenn du willst; der Tutor empfiehlt, du entscheidest. Einen Rückstand gibt es nicht; was nicht saß, steht im Lern-Log.

- **Echtes Üben:** Aufgaben werden unter Prüfbedingungen oder mit Tutor bearbeitet. Die Lösung kommt nicht vor deinem Versuch, außer du verlangst sie ausdrücklich (im Prüfermodus auch dann nicht).
- **Dauerhafter Lernstand:** Jedes Ergebnis aus einem Lern-Skill wird im Lern-Log des Moduls festgehalten, auch die richtigen. Beim Abrufen und Üben wird am Ende gespeichert, bei einem Abbruch im Gespräch das bis dahin Bewertete. Daraus wird je Thema und Anforderungsstufe abgelesen, wie oft, wann zuletzt und wie gut es lief und was wieder dran ist. Du musst dir das nicht merken. Der Stand steuert, welches Übungsmaterial als Nächstes entsteht und was als Nächstes zu lernen ist (`LERNSYSTEM.md`).
- **Gleiche Struktur überall:** Jedes Modul sieht gleich aus und folgt denselben Namensregeln (`RULEBOOK.md`).
- **Nichts passiert ohne dich:** Dateien werden nicht ohne deine Bestätigung verschoben, umbenannt oder gelöscht. Ausnahmen stehen im jeweiligen Skill.

### 1.3 Was es nicht tut

- Es nimmt dir das Verstehen nicht ab: Beim Erklären gibst du das Erklärte in eigenen Worten wieder. Beim Abrufen und Anwenden wird nie vor deinem Versuch erklärt (`LERNSYSTEM.md`, Abschnitt 2).
- Es zeigt beim Üben keine Lösung vorab, die du nicht verlangt hast.
- Es lernt nicht für dich: Es sagt dir, was dran ist; abrufen, üben und verstehen musst du selbst.

### 1.4 Was bei dir liegt

Das System hält fest und schlägt vor, aber es steuert nicht, wann und wie du lernst. Das liegt bei dir: Termine wahrnehmen, nach einer Vorlesung rechtzeitig mit dem Nacharbeiten anfangen, den Zeitpunkt für Abrufen und Üben wählen, dem Tutor nach Vorlesung und Übung sagen, wo es hakte. Das System kann dich daran erinnern, aber nicht dazu bringen.

---

## 2 Aufbau

### 2.1 Zwei Ebenen

| Ebene | Start in | Rolle | Typische Aufgaben |
|---|---|---|---|
| Studium | `03 Studium/` | Studienbegleiter | Überblick, Organisation (Bescheinigungen, Ordnungen), Planung, Ablage |
| Modul | `…/NN Modulname/` | Tutor des Moduls | Üben, Übungsmaterial, Lösungen, Fragen zu Vorlesungen |

Die Lern-Skills und ihre Regeln liegen in `03 Studium/.claude/` und gelten nur für Sitzungen in diesem Ordner und seinen Unterordnern. Außerhalb, etwa in `05 Lernen`, gibt es sie nicht.

### 2.2 Was wohin gehört

Die Trennung folgt einer Regel: **Was nur ein Modul betrifft, steht im Modulordner. Was für alle Module gilt, steht hier.**

| | Wo | Beispiele |
|---|---|---|
| Modulspezifisch | im Modulordner | Aufbau und Ablauf des Moduls (welche Bausteine es hat, was Studienleistung und Prüfungsleistung sind, wie die Woche läuft) in `MODUL.md`, Tutorrolle und Notationsregeln in `CLAUDE.md`; Kursstand und Klausurhinweise in `MEMORY.md`; Versuche und Erarbeitetes im Lern-Log; die Lernziele (`LERNZIELE.md`) |
| Übergreifend | hier und in `LERNSYSTEM.md` | die Lernphasen und ihre Regeln, was festgehalten wird, Ebenen, Wissensarchiv, der Wochenplan über alle Module (`WOCHENPLAN.md`) |

Wie ein Modul aufgebaut ist und im Semester abläuft, ist von Modul zu Modul verschieden und wird deshalb dort festgehalten. Den Aufbau gibst du an, wenn du das Modul anlegst, und pflegst ihn dort selbst. Den Ablauf plant der Studienbegleiter als **Wochenplan**: an welchem Wochentag du nacharbeitest, bearbeitest und abgibst, damit du im Vorlesungsbetrieb bleibst. Er plant alle Module zusammen, weil das Gesamtpaket in deine Woche passen muss: Das Original steht in `WOCHENPLAN.md`, der Teil eines Moduls im Modulablauf seiner `MODUL.md`, damit der Tutor ihn kennt. Feste Wochentage und Uhrzeiten stehen dort; einzelne Termine und Aufgaben stehen in Kalender und Notion.

### 2.3 Wissensbasis (optional)

Eine Wissensbasis über alle Module, aufgebaut aus kleinen verknüpften Notizen, kann die fachliche Grundlage liefern. Sie ist ein eigenes Projekt und hier nicht enthalten. Sie ist kein Nachweis, dass etwas gekonnt wird: Der Lernstand steht allein im Lern-Log des Moduls.
