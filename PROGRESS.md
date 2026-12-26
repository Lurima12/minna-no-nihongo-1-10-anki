# PROGRESS.md

```
STATE
milestone:      M1 — Data extraction              updated: 2026-12-26 (UTC+7)   by: agent
done:           M0 crosscheck complete (60/60 pp; 26 findings = 2 md-errors + 24 book typos; 25 fixed, 1 kept); docs pack; baseline sha256; venv genanki 0.13.1
in flight:      none
next:           write src/parse.py: extract vocab/expressions/reference tables + IV grammar sections to data/lessons-XX.json; verify counts vs md
blocked by:     none
```

## Summary

Deck project for Minna no Nihongo I Lessons 1–10 (Kosakata + Bunpou/Grammar). The user asked for a source crosscheck against the uploaded PDF before deck work begins. M0 is that crosscheck.

## Milestones

| # | Milestone | Exit condition | Status |
| --- | --- | --- | --- |
| M0 | Source crosscheck & correction | all 60 pages reviewed, fixes logged, CROSSCHECK.md signed off | done 2026-12-26 |
| M1 | Data extraction | `data/lessons-XX.json` for 10 lessons, parser counts match md | in progress (next) |
| M2 | Card content & templates | note types, CSS, English gloss, JLPT simulation bank | pending |
| M3 | Build + verification | `.apkg` + CSVs pass `check.py` (C1–C9) | pending |
| M4 | Handoff | README, final review, sync-back decision, final commit | pending |

## Key decisions

- 2026-12-26 — Kickoff Q&A (user): format `.apkg` + `.csv`; vocabulary scope = all (core + expressions + reference tables); cards two-way + English; grammar = cloze + explanation + JLPT simulation; structure = subdeck per lesson.
- 2026-12-26 — D5: corrected copies in `source/`, originals preserved in `source/original/` (backed up in Downloads). Sync-back to Downloads at M4 pending user confirmation.
- 2026-12-26 — D3: add `Simulasi JLPT` subdeck per lesson (default; merge decision at M2).
- 2026-12-26 — PDF mapping print = PDF − 22 for lessons 1–10 (verified TOC + p.32 footer).
- 2026-12-26 — D4/D10: English gloss authored by agent, lowercase comma-separated, tagged `derived`; glosses to be spot-verified against dictionary sources online.
- 2026-12-26 — User allows internet as secondary crosscheck source (policy in `CROSSCHECK.md` → Notes on scope).
- 2026-12-26 — M0 outcome: md-errors only in Pel. 5 (2); all other 24 findings are book typos copied faithfully — corrected in working copy, original text recorded in `CROSSCHECK.md`; 1 kept (`Pramuniaga B: Berapa?`). See CROSSCHECK.md.
- 2026-12-26 — genanki latest available on this index is 0.13.1 (0.13.2 not found); `requirements.txt` pins `>=0.13.1`. Installed in `.venv`.

## File map

- Spec/criteria/structure: `DESIGN.md`, `CRITERIA.md`, `ARCHITECTURE.md`, `CROSSCHECK.md`
- Source: `source/original/pelajaran-01..10.md` (baseline), `source/pelajaran-01..10.md` (corrected)
- Checks: `checks/latest.json`, `checks/history.log`
- Scratch (gitignored): `work/pdf/pages/p-032..091.jpg`, `source/original/SHA256SUMS`, `.venv/`

## Verification log

- 2026-12-26 — PDF info: 205 pages, no text layer, 110 dpi source images. `pdfinfo`.
- 2026-12-26 — Rendering 60 lesson pages (PDF 32–91) at 150 dpi → `work/pdf/pages/`, count = 60. Verified sample p.32 (print 10, Pelajaran 1 start), p.36 (print 14, IV. Keterangan Tata Bahasa).
- 2026-12-26 — Baseline sha256 of 10 source md files → `source/original/SHA256SUMS`.

- 2026-12-26 — M0 fixes: `source/original` → `source` diff = 26 line edits (2 md-errors + 24 book typos); sha256 of originals unchanged (`sha256sum -c source/original/SHA256SUMS`).
- 2026-12-26 — CROSSCHECK.md signed off: 10/10 lessons, 0 open items, 0 discuss items.
- 2026-12-26 — Agent second-pass verification crops: `work/crops/verify-l5.png` (p.59–60), `verify-l2-l9.png` (p.42, p.80), `lesson-06-h2-pekerjaan.png` (p.64), `lesson-10-p88-2.png` (p.88); full pages p.49, p.66, p.67, p.90, p.91 re-read by agent.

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
