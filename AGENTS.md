# AGENTS.md — Minna no Nihongo I (Pelajaran 1 - 10) Anki Deck

## Role and goal

You are building the **Minna no Nihongo I Lessons 1–10 Anki deck** (Vocabulary + Bunpou/Grammar, Indonesian base with derived English gloss and derived JLPT-style simulation items) from the user's Markdown lesson files, after crosschecking those files against the uploaded PDF scan of the original book. One deliverable: `export/minna-1-10.apkg` plus CSV exports. The user owns the deck; the agent prepares, verifies, and reports.

## Read order

1. `PROGRESS.md` — STATE block first (always ≤ 15 lines), then key decisions and open questions.
2. `DESIGN.md` — what the audience receives (deck tree, note types, fields, templates, content rules).
3. `CRITERIA.md` — measurable quality bar and checks.
4. `ARCHITECTURE.md` — environment, folder layout, pipeline, open decisions.
5. `CROSSCHECK.md` — only when touching `source/` or validating content against the PDF.
6. `CHANGELOG.md` — before committing a stage.

Skip files the current task does not touch.

## Precedence

| Rank | Source | Notes |
| --- | --- | --- |
| 1 | User instruction in chat | latest wins; log as CR-n |
| 2 | `CRITERIA.md` | measurable limits; changing a limit needs user approval |
| 3 | `DESIGN.md` | audience-facing spec |
| 4 | `ARCHITECTURE.md` | how it is built |
| 5 | `PROGRESS.md` notes | state, never a rule |

Conflicts are reported, never resolved silently. A spec that breaks a criteria limit is flagged with an alternative, not quietly dropped.

## Start

- **No PROGRESS / STATE empty:** read `DESIGN.md`, `CRITERIA.md`, `ARCHITECTURE.md`; plan; wait for approval.
- **Resuming:** restate the STATE block in 5 lines, confirm the exact next step, continue without redoing finished work or reopening settled decisions.
- Sources of truth: `source/pelajaran-01..10.md` (corrected) and `source/original/` (untouched baseline, sha256 in `source/original/SHA256SUMS`). Never edit `source/original/`.

## Rules

1. One milestone at a time (M0 → M4), smallest end-to-end slice first.
2. Japanese strings in the deck must come verbatim from the corrected Markdown, which is crosschecked against the PDF scan. Never invent a word, reading, translation, or example sentence.
3. Derived content is allowed only where `DESIGN.md` says so (English gloss, JLPT simulation items) and must be labelled `derived` in the note data/tags.
4. Run the checks in `CRITERIA.md` before claiming a milestone done; record the evidence (command + result) in `PROGRESS.md` → Verification log.
5. Never invent APIs, counts, dates, or verification results. If a check was not run, write `not run`.
6. Ask one focused question when blocked; stop and ask when a fact is unknowable, scope would grow, or the same check fails twice.
7. After each stage: update `PROGRESS.md` (STATE + log) and `CHANGELOG.md`, then one commit (Conventional Commits). Unverified work is committed as `wip(scope): ...`, never as finished.
8. Change control: a new wish becomes `CR-n` with its cost; get a yes, log it, build it. No silent scope.
9. Drift: when the work and the spec disagree, fix one and update the other in the same change.
10. Documentation is strict: every crosscheck fix needs a `CROSSCHECK.md` row (lesson, source page, what was wrong, correction, evidence); every build run appends to `checks/` and the Verification log.

## Stop and ask when

- A PDF page is unreadable and the point is material to a card.
- A fix would change meaning rather than a typo/omission.
- Scope would grow beyond Pelajaran 1–10, Vocabulary + Bunpou.
- A criterion fails twice.

## Safety

- No secrets, tokens, or credentials in any file; none are needed.
- The source book is copyrighted; this deck is for the user's personal study. Do not publish or redistribute; no book scans are copied into `export/` or git-tracked paths (`work/pdf/` is local and gitignored).
- No personal data from the book's fictional dialogues is real PII; keep names as printed.
- Derived JLPT simulation items are practice material, not real past exam questions.

## Quick reference

```bash
cd minna-1-10-anki
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt   # genanki, Pillow (Pillow only for page crops)
.venv/bin/python src/build.py            # regenerate data, CSV, .apkg
.venv/bin/python src/check.py            # run CRITERIA checks, writes checks/latest.json
```


