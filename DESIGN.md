# Design decisions

## 1. The attempt comes before the explanation
`/retrieve` and `/practice` do not explain or hint before the learner has tried. Open exercises are never solved on the side (`.claude/rules/nichts-vorwegnehmen.md`).

## 2. No claim without evidence
The tutor may not say something is understood unless the log shows it, and distinguishes levels: being able to define is not being able to apply (`.claude/rules/ehrlicher-lernstand.md`).

## 3. The log is written only through a script
`lernlog.py` validates every entry and only appends. A wrong rating is corrected by a new line, so history stays visible.

## 4. The script reports facts, the tutor judges
There are no automatic mastery states or fixed repetition intervals. The script counts; what is due is decided in conversation, and the learner decides.

## 5. Understanding is not proof
`/encode` sessions are recorded as history but never graded. Proof comes from recall or practice later.

## Known limits
- AI ratings can be wrong; the learner is expected to object.
- Most rules are instructions to a model, not enforced by code. Only the log format is checked by the script.
- Some guidance is repeated in more than one file (for example the formula formatting rules).
