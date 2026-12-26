# PROGRESS.md

```
STATE
milestone:      M0 — Source crosscheck          updated: 2026-12-26 (UTC+7)   by: agent
done:           kickoff answers captured; project scaffold; baseline copies + sha256; PDF pages rendered (32–91)
in flight:      docs pack (this commit); M0 page-by-page review of Pelajaran 1–10
next:           review PDF pages vs md per lesson, log discrepancies, fix source/*.md, sign-off CROSSCHECK.md
blocked by:     none
```

## Summary

Deck project for Minna no Nihongo I Lessons 1–10 (Kosakata + Bunpou/Grammar). The user asked for a source crosscheck against the uploaded PDF before deck work begins. M0 is that crosscheck.

## Milestones

| # | Milestone | Exit condition | Status |
| --- | --- | --- | --- |
| M0 | Source crosscheck & correction | all 60 pages reviewed, fixes logged, CROSSCHECK.md signed off | in progress |
| M1 | Data extraction | `data/lessons-XX.json` for 10 lessons, parser counts match md | pending |
| M2 | Card content & templates | note types, CSS, English gloss, JLPT simulation bank | pending |
| M3 | Build + verification | `.apkg` + CSVs pass `check.py` (C1–C9) | pending |
| M4 | Handoff | README, final review, sync-back decision, final commit | pending |

## Key decisions

- 2026-12-26 — Kickoff Q&A (user): format `.apkg` + `.csv`; vocabulary scope = all (core + expressions + reference tables); cards two-way + English; grammar = cloze + explanation + JLPT simulation; structure = subdeck per lesson.
- 2026-12-26 — D5: corrected copies in `source/`, originals preserved in `source/original/` (backed up in Downloads). Sync-back to Downloads at M4 pending user confirmation.
- 2026-12-26 — D3: add `Simulasi JLPT` subdeck per lesson (default; merge decision at M2).
- 2026-12-26 — PDF mapping print = PDF − 22 for lessons 1–10 (verified TOC + p.32 footer).
- 2026-12-26 — D4/D10: English gloss authored by agent, lowercase comma-separated, tagged `derived`.

## File map

- Spec/criteria/structure: `DESIGN.md`, `CRITERIA.md`, `ARCHITECTURE.md`, `CROSSCHECK.md`
- Source: `source/original/pelajaran-01..10.md` (baseline), `source/pelajaran-01..10.md` (corrected)
- Checks: `checks/latest.json`, `checks/history.log`
- Scratch (gitignored): `work/pdf/pages/p-032..091.jpg`, `source/original/SHA256SUMS`, `.venv/`

## Verification log

- 2026-12-26 — PDF info: 205 pages, no text layer, 110 dpi source images. `pdfinfo`.
- 2026-12-26 — Rendering 60 lesson pages (PDF 32–91) at 150 dpi → `work/pdf/pages/`, count = 60. Verified sample p.32 (print 10, Pelajaran 1 start), p.36 (print 14, IV. Keterangan Tata Bahasa).
- 2026-12-26 — Baseline sha256 of 10 source md files → `source/original/SHA256SUMS`.

## Assumptions

- 2026-12-26 — The uploaded `-2.pdf` is the reference edition for crosscheck (2nd edition, Indonesian, 205 pp.). Confirm at M0 sign-off if wrong.
- 2026-12-26 — A4 assumption: "memperbaiki jika ada yang salah" covers typos, misread kana/kanji, wrong translations, wrong grammar statements, wrong page headers; not stylistic rewriting of the book's own wording.

## Open questions

- Q1 (M2): keep `Simulasi JLPT` subdeck separate or merge into `Grammar`? Default: separate.
- Q2 (M4): sync corrected md back to Downloads folder? Default: report diff, keep project copies.
- Q3: none blocking M0.

## Known issues

- none yet.

## Build / run / review

- Crosscheck evidence pages: `work/pdf/pages/p-XXX.jpg` (PDF page number). Lesson N pages = `p-{32+6(N-1)}..p-{37+6(N-1)}.jpg`.
- Build commands: see `AGENTS.md` quick reference (available from M1).

## Credits

- Content: *Minna no Nihongo I*, 2nd ed., 3A Corporation — Indonesian translation & grammar notes. User's personal copies.
