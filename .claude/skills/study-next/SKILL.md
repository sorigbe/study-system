---
name: study-next
description: >-
  Use when the user asks, in any language, what to study now, today, tomorrow or within a time window
  ("what should I study", "I have two hours"). Read-only: says which module to study and why, from
  module state, learning logs, Notion and calendar. How to study it is decided by that module's tutor.
allowed-tools: Read, Bash(python3 -I "${CLAUDE_SKILL_DIR}/scripts/module_status.py" *)
---

# Skill: study-next

Answers **which module** to study now and **why**. **How** to study it (strategy, method, skill) is decided by the tutor in that module's folder. **Read-only:** write no files and change nothing in Notion or the calendar.

How the Study System is built: `03 Studium/STUDY-SYSTEM.md`; how learning in a module works: `03 Studium/LERNSYSTEM.md`.

Reply in the language the user wrote in. Folder, file and database names are German and stay as they are.

## Step 1 — Read the request

Take from the question without asking back: time reference (now, today, tomorrow, a day, "soon"), duration if given (if not, do not ask), and a restriction to a module or topic if named.

## Step 2 — Semester, modules, module state

The semester comes from Notion, never from the highest semester folder (a later one may already exist).

1. Load the Notion tools with `ToolSearch` (keyword "notion"; never hardcode tool names). Conventions and collection links: `~/.claude/references/notion/databases.md`; always fetch the schema live.
2. **Semester DB** (`collection://2779cc45-51e0-818f-a625-000bdaeebaea`): the non-archived semester whose `Start Date` to `End Date` contains today; if none, the next upcoming one, otherwise the most recently ended one. Its `Courses` are the active modules.
3. **Module state from the folders**, as a single command:
   ```bash
   python3 -I "${CLAUDE_SKILL_DIR}/scripts/module_status.py"
   ```
   JSON per module, from `MEMORY.md`, `LERN-LOG.md` and the module folders:
   - `code`, `name`, `path`, `notion_url`
   - `last_log`, `days_since_log`, `log_note` (set when the new log has no entry), `log_error` (log unreadable: name it)
   - `competences`: per competence the facts from the log (`encode` count and last date, `versuche` with count, course such as `✓✗~`, last attempt, last success without help, types, error kinds), `without_row` (competences from `LERNZIELE.md` without any log row), `log_rows`. Facts only: judge what is due yourself. Meaning: `${CLAUDE_SKILL_DIR}/../../references/lernsystem/lernlogs.md`
   - `course_state` (how far lecture and exercise are in the semester; not the learning state); where the lecture stands is for the user to say, there is no rework backlog
   - `open_sheets`, `sheets_unworked`, `sheets_done`, `newest_lecture_file`, `exam_files`
   - `goals_file`: whether the module's `LERNZIELE.md` (learning goals) is `fehlt`, `ok` or `fehlerhaft`; for `fehlerhaft`, name it in the assumptions line. `exam_hints`: not used here
4. **Match** folder and Notion course by the 32-character page ID from `notion_url` (ignore hyphens; Notion relations look like `https://app.notion.com/<id>`, folders `…/p/<id>`). Without an ID, match by `code` or `name`. Briefly name courses without a folder and folders without a course.
5. **If Notion is unreachable:** use modules with activity in the last 60 days (`newest_lecture_file`, `last_log`) and say that this is an assumption.

## Step 3 — Tasks, exams, appointments (live)

- **Tasks DB** (`collection://2779cc45-51e0-8161-88d4-000b6242a644`): open tasks with `Area` = Study (`Status` not `Done`, not archived) of an active module (relation `Modul`) or of none: `Task`, `Status`, `Priority`, `Duration`, `Do Date`, `Due Date`, `Modul`. Use an SQL query; date columns are `date:Do Date:start` and `date:Due Date:start`. A `Do Date` in the past means **overdue**: it goes to the front.
- **Exam Tracker** (`collection://2779cc45-51e0-81cc-a7a4-000b351aa577`): upcoming exams (`date:Date:start` from today, `Status` Pending or Written) with `Type` and `Course`. If all are far away, say that nothing is due in 14 days and name the next one.
- **Google Calendar "Study 🎓"** (ID in `~/.claude/references/calendar-areas.md`), today to 14 days ahead: lectures, tests, exams. Title patterns: `<module> (VORLESUNG | ÜBUNG | ZÜ | ZENTRALÜBUNG | PRAKTIKUM)`, `TESTAT: <module>`, `Praktikumstest:`. Events titled `studying 📚` are **study blocks the user planned**: fit the recommendation into them. Load the tools with `ToolSearch` (keyword "calendar").

If a source fails, name it and continue with the others; do not guess. On a rate limit retry once.

## Step 4 — Rank the modules

In this order, unless the user says otherwise:

1. **Testat, exam, presentation or hand-in within 14 days** (calendar, Exam Tracker, Notion `Due Date`); the closer, the higher.
2. **Notion tasks due:** `Do Date` today or past, or due soon; at equal closeness `Priority` Top, then High, then the longest `Duration`.
3. **Not yet right** (a `competences` entry whose last attempt in `versuche.zuletzt` is not `richtig`, or that has only help-based successes), especially with an exercise coming up. A lecture the user has not attended yet (date in the future, or a number above the `Vorlesung` row of `course_state`) does not count. A missing log record is not a backlog.
4. **Learning log** (`competences`): attempts whose last result is not right first, then competences only encoded and never tried alone, then long-ago successes. The script gives facts only; you judge.
5. **Nothing done for a long time** (`days_since_log`).

An open sheet (`open_sheets`) or unworked sheets may serve as a reason, but do not rank on their own.

**Close call only:** if two modules still rank about equally after this order, read their `LERNZIELE.md` (in the module's `path`, only where `goals_file` is `ok`) and use it as one more reason, e.g. how much of a goal for already taught material has no result yet at its target level (compare with `without_row` and `competences`). Do not turn this into a score or percentage, and a missing file never counts against or for a module. Do not list the goals or their sub-skills in the answer.

A module without any state (`log_note` set, `competences` empty) can still rank by 1, 2 or 3. Say "im neuen Log kein Eintrag", **never** "never studied": older work may not be in the new log. Invent nothing.

## Step 5 — Output

- **One recommendation:** the module, **one or two reasons** (e.g. "exam in 12 days", "two tasks overdue"), and the folder in which to ask the tutor.
- **At most two alternatives** in the same form, shorter.
- With a lot of time, you may recommend two modules one after the other.
- **No method, no skill, no task plan**, no durations per activity. If the user asks how to study it, point to the tutor in that folder.
- One line with the assumptions: semester, sources read, sources missing. Contradictions between module data and Notion or calendar: name both.
- No summary of the Study System.

## Step 6 — Follow up (only after confirmation)

If the question had a time reference, ask **once** whether tasks should be created in Notion. On a yes (full or partial), call the skill `notion-tasks` through the Skill tool; its confirmation rules apply.

## Constraints

- Read-only: write no file and change nothing in Notion or the calendar before the user confirmed.
- Fetch the Notion schema live. Never guess dates or appointments.
- Do not open folders with personal documents.
- The ranking is a suggestion: re-sort on request without reading the sources again.
