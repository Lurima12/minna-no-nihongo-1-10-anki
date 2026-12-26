# CRITERIA.md — What "good enough" means

## Quality bar

| ID | Criterion | Threshold | How measured | When / where recorded |
| --- | --- | --- | --- | --- |
| C1 | Crosscheck completeness | all 60 PDF pages (print 10–69) reviewed against md | per-lesson visual review + row log | `CROSSCHECK.md` sign-off table; `PROGRESS.md` log |
| C2 | Fix accuracy | 100% of logged fixes match PDF; meaning changes require user approval | second visual pass on each fixed line | `CROSSCHECK.md` evidence column |
| C3 | Source fidelity | 100% of Japanese strings in card data appear in corrected md; 0 invented strings | `src/check.py` substring check against source | `checks/latest.json` |
| C4 | Coverage | every in-scope source row → ≥1 note; missing = 0 | coverage report `data/coverage.json` | `checks/latest.json` |
| C5 | Grammar coverage | each `IV.n` section → 1 Pola card; each section with ≥1 numbered source example → 1 Rumpang card; 5 sections without source examples (L2 §7, L3 §1, L3 §5, L6 §2, L8 §1) are the approved CR-1 exceptions | parser count per lesson | `checks/latest.json` |
| C6 | JLPT simulation | ≥4 items per lesson, 4 unique options each, 1 valid answer, explanation present | `src/check.py` | `checks/latest.json` |
| C7 | Deck integrity | .apkg opens as SQLite/zip; note count = manifest; GUIDs unique; deck names match R1; CSV rows = notes | `src/check.py` using `anki` collection import or schema assertions | `checks/latest.json` |
| C8 | No duplicates | 0 duplicate GUIDs; 0 duplicate ID→JP fronts among two-way notes (one-way notes create no ID→JP card) | `src/check.py` | `checks/latest.json` |
| C9 | Language rules | 0 romaji letters in Japanese fields (allowlist: IMC, AKC, CD, ATM, SF, VHS, PC, "Thank you"); every kanji in Term wrapped in `<ruby>`; Reading kana-only | `src/check.py` | `checks/latest.json` |
| C10 | Docs/checkpoints | STATE updated + CHANGELOG entry + commit at every milestone | `git log`, `PROGRESS.md` | per stage |

## User limits turned into rules

- **No source edits without evidence** — every source md change needs a PDF page reference.
- **Japanese content never invented** — only derived fields (EN gloss, JLPT simulation) may be authored; they are tagged `derived`.
- **Text only** — no audio/images embedding; deck size target < 5 MB.
- **Build time** < 60 s; deterministic output IDs (fixed GUID seeds).
- **Deck must be importable** into Anki 2.1.x (.apkg v2/v3 compatible via genanki).

## Measurement discipline

- Never invent a number; the first run records the baseline.
- Each `src/check.py` run writes `checks/latest.json` and appends one summary line to `checks/history.log` with UTC time.
- `PROGRESS.md` Verification log cites the check file and the headline numbers.

## Definition of Ready

- PDF scan available locally and page mapping verified.
- User answers to the 5 kickoff questions recorded (done 2026-12-26).
- Project venv with `genanki` installed; `requirements.txt` lists it.

## Definition of Done per milestone

- Checks for the milestone pass or deviations are logged in `PROGRESS.md` → Known issues.
- `PROGRESS.md` STATE + milestones updated; `CHANGELOG.md` entry added.
- Git commit made (`chore|docs|fix|feat(scope): ...`), clean working tree except gitignored `work/`.

## Latest run

- 2026-12-26 — `checks/latest.json`: **10/10 PASS** (C1–C10). Headline: notes 946, cards 1.703, .apkg 667.866 bytes (pre-final rebuild; see manifest sha256).
- Verification sampling: rendered note fields inspected for vocab, pola, rumpang and jlpt notes (`data/notes.json`), apkg opened as SQLite (`notes=946`, `cards=1703`, 42 deck rows, field counts match models).
- Not run: interactive import in the Anki desktop GUI (structure verified programmatically instead).
