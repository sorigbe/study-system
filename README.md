# AI Study System

A study companion built on [Claude Code](https://claude.com/claude-code): instead of answering everything right away, it makes the learner explain, recall and apply first, and keeps an honest record of what actually worked.

*Ein Studienbegleiter auf Basis von Claude Code. Er lässt erst erklären, abrufen und anwenden und hält ehrlich fest, was geklappt hat. Die Dokumente und Skills sind auf Deutsch.*

## The problem

With an AI at hand it is easy to read a good explanation and believe you understood it. This system is designed against that.

## How it works

```mermaid
flowchart LR
    I[Lecture material] --> E["/encode<br>understand"]
    E --> R["/retrieve<br>recall"]
    R <--> P["/practice<br>apply"]
    R --> L[(learning log)]
    P --> L
    E -. history only .-> L
    L --> T[tutor suggests next step]
    L --> G[practice sheet generator]
```

| Skill | Does |
|---|---|
| `/encode` | builds understanding in conversation, never graded |
| `/retrieve` | recall from memory, no explanation before your attempt |
| `/practice` | exercise sheets in exam mode (no help) or tutor mode |
| `generating-practice-sheets` | new sheets aimed at what did not work |
| `/loesung` | model solutions, optionally kept hidden |
| `lernziele` | learning goals, only if backed by real exam or exercise material |
| `init-modul`, `study-next` | set up a course, decide what to study |

## Repository layout

| Path | Content |
|---|---|
| `CLAUDE.md`, `.claude/rules/` | role and hard behavioural rules |
| `.claude/skills/` | the workflows |
| `.claude/references/lernsystem/` | shared rules and `lernlog.py` |
| `LERNSYSTEM.md`, `STUDY-SYSTEM.md` | the design, in German |
| `02 Bachelor/01 Semester 1/01 Beispielmodul/` | an invented example course |

See [DESIGN.md](DESIGN.md) for the reasoning behind the main decisions.

## Status

This is a showcase copy of a system in personal use, not a ready-to-install product.

- Paths are written as `/path/to/study-system`. Replace them before running anything.
- The knowledge base the system can draw on is a separate project: [llm-wiki-public](https://github.com/sorigbe/llm-wiki-public).
- Some skills expect tools that are not part of this repository (a Notion connection, `pdftotext`, `pandoc` and Typst for PDF export, personal helper skills).
- Old template versions used by `init-modul` to migrate courses are left out.
- Built with Claude Code.

## License

No license. You are welcome to read it; reuse is not granted.
