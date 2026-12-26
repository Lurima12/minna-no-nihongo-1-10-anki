# PROGRESS.md

```
STATE
milestone:      M4 — Handoff (M0–M3 done)       updated: 2026-12-26 (UTC+7)   by: agent
done:           M0 crosscheck (26 findings fixed, 10/10 lessons signed off); M1 parse (779 vocab, 66 sections); M2 content (779 EN, 61 cloze, 40 JLPT); M3 build + check (946 notes / 1,703 cards, 10/10 PASS)
in flight:      none
last_change:    JLPT furigana on all kanji + 3 rumpang furigana-blank fixes + pola bare-kanji fix; C9 expanded; checks 10/10 PASS
done_ui:        centered + beautified CSS applied to all 5 models; rebuilt (946 notes / 1,703 cards), checks 10/10 PASS
next:           user reviews the deck; optional: sync corrected md back to Downloads (D9) or merge Simulasi JLPT into Grammar
blocked by:     none; GUI import test not run (no display) — structural SQLite check passed
```

## Summary

Anki deck for Minna no Nihongo I Pelajaran 1–10: Kosakata + Bunpou (Grammar) + Simulasi JLPT, built from the user's md lessons after a full crosscheck against the uploaded PDF scan. Deliverables: `export/minna-1-10.apkg` and 44 CSV files in `export/csv/`.

## Milestones

| # | Milestone | Exit condition | Status |
| --- | --- | --- | --- |
| M0 | Source crosscheck & correction | 60 pages reviewed, 26 findings logged, `CROSSCHECK.md` signed off | done 2026-12-26 (commit `9611fff`) |
| M1 | Data extraction | `data/lessons-XX.json`, parser counts match md | done 2026-12-26 |
| M2 | Card content & templates | models/CSS, EN glosses, cloze specs, JLPT bank | done 2026-12-26 |
| M3 | Build + verification | `.apkg` + CSVs pass C1–C10 | done 2026-12-26 (10/10 PASS) |
| M4 | Handoff | README, final review, final commit | done 2026-12-26 (D9 open, non-blocking) |

## Coverage per lesson (from `data/coverage.json`)

| Pel. | Vocab | 2 arah | 1 arah | Pola | Rumpang | JLPT | Kartu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 98 | 98 | 0 | 6 | 6 | 4 | 212 |
| 02 | 66 | 46 | 20 | 8 | 7 | 4 | 131 |
| 03 | 60 | 60 | 0 | 6 | 4 | 4 | 134 |
| 04 | 71 | 71 | 0 | 6 | 6 | 4 | 158 |
| 05 | 77 | 77 | 0 | 7 | 7 | 4 | 172 |
| 06 | 97 | 95 | 2 | 8 | 7 | 4 | 211 |
| 07 | 81 | 81 | 0 | 6 | 6 | 4 | 178 |
| 08 | 85 | 85 | 0 | 8 | 7 | 4 | 189 |
| 09 | 85 | 85 | 0 | 5 | 5 | 4 | 184 |
| 10 | 59 | 59 | 0 | 6 | 6 | 4 | 134 |
| **Total** | **779** | **757** | **22** | **66** | **61** | **40** | **1.703** |

Notes on the numbers: `Rumpang` = grammar sections with ≥1 numbered source example (5 sections have none → CR-1). `1 arah` = 20 surnames + `たまご` + `毎日屋` (22 notes with no ID→JP card because their Indonesian clue is shared).

## Key decisions

- 2026-12-26 — Kickoff answers (user): `.apkg` + `.csv`; vocabulary scope = all (core + expressions + reference tables); two-way + English; grammar = cloze + explanation + JLPT simulation; subdeck per lesson.
- 2026-12-26 — D5: corrected copies in `source/`, originals preserved in `source/original/` (+ `SHA256SUMS`). D9 (sync back to Downloads) still open.
- 2026-12-26 — D8 resolved (CR-2): `Simulasi JLPT` stays a separate subdeck per lesson.
- 2026-12-26 — D10 resolved: English gloss lowercase, comma-separated, tag `derived-en`; 779 glosses in `src/content_en.py`.
- 2026-12-26 — D11 / CR-1: Rumpang only where the book gives a numbered example (61/66); `L2 §7`, `L3 §1`, `L3 §5`, `L6 §2`, `L8 §1` get Pola only. Reason: no source sentence exists for those sections; inventing one would break source fidelity.
- 2026-12-26 — 22 one-way Kosakata notes: 20 surnames (Pel. 2, section 名前) + `たまご` and `毎日屋` (same Indonesian clue as `卵` / `フランス屋` in the same lesson). All other vocab notes are two-way with one shared note generating 2 cards.
- 2026-12-26 — Internet allowed as secondary crosscheck source (policy in `CROSSCHECK.md`); no internet lookup was needed for M0 because the PDF was legible; English glosses authored by agent and labelled derived.
- 2026-12-26 — genanki 0.13.1 (not 0.13.2; not on index): models need `fields=[{"name": ...}]`; no `add_child` (subdecks by `::` name).

## File map

- Docs: `AGENTS.md`, `DESIGN.md`, `CRITERIA.md`, `ARCHITECTURE.md`, `CROSSCHECK.md`, `CHANGELOG.md`, `README.md`
- Source: `source/original/pelajaran-01..10.md` (baseline), `source/pelajaran-01..10.md` (corrected), `source/original/SHA256SUMS`
- Code: `src/parse_md.py`, `src/content_en.py`, `src/content_cloze.py`, `src/content_jlpt.py`, `src/build.py`, `src/check.py`
- Generated: `data/lessons-XX.json`, `data/notes.json`, `data/manifest.json`, `data/coverage.json`, `export/minna-1-10.apkg`, `export/csv/*.csv` (44), `checks/latest.json`, `checks/history.log`
- Scratch (gitignored): `work/pdf/pages/p-032..091.jpg`, `work/crops/`, `work/crosscheck/`, `.venv/`

- 2026-12-26 — UI polish: CSS replaced in `src/build.py` (centered layout, warm palette, pills/panels, dark-mode variables); rebuilt apkg; `src/check.py` 10/10 PASS; verified all 5 models embed the new CSS in `collection.anki2`. Not run: visual screenshot (no browser/Qt renderer available in shell).

- 2026-12-26 — JLPT furigana: `src/content_jlpt.py` rewritten so every kanji in the 40 items is 漢字(かな) → ruby; `src/check.py` C9 extended to require ruby-wrapped kanji in JLPT (Question/Options/AnswerText/Full), Rumpang lines and Pola fields. Also fixed: L4-1/L6-3 cloze blank now includes furigana; L5-3 cloze uses タクシーで 来ました (previous blank hit で inside でんしゃ); Pola L4-1 rule renders 分(ふん). Rebuild + check: 10/10 PASS, notes 946 / cards 1.703.

## Verification log

- 2026-12-26 — PDF: 205 pages, no text layer, 110 dpi source images; rendered 60 lesson pages (PDF 32–91) at 150 dpi. `pdfinfo`, `pdftoppm`; count = 60.
- 2026-12-26 — Baseline sha256 of 10 source md → `source/original/SHA256SUMS`; `sha256sum -c` passed after edits (originals intact).
- 2026-12-26 — M0 crosscheck: 10/10 lessons reviewed; 26 findings (2 md-errors in Pel. 5, 24 book typos), 26 lines changed, 1 finding kept as printed; `CROSSCHECK.md` signed off. Second-pass visual checks: `work/crops/verify-l5.png` (p.59–60), `verify-l2-l9.png` (p.42, p.80), `lesson-06-h2-pekerjaan.png` (p.64), `lesson-10-p88-2.png` (p.88); full pages p.49, p.66, p.67, p.90, p.91 re-read by agent. Refuted suspicions: Pel. 10 l.103 (`Di situ` as printed), Pel. 6 l.46 (`pekejaan` as printed).
- 2026-12-26 — `python3 src/parse_md.py`: vocab 779 (both 757, jp_only 22), grammar_sections 66, examples 151, unhandled tables 0.
- 2026-12-26 — `src/content_en.py` lengths validated 779/779 against parsed vocab (per lesson 98/66/60/71/77/97/81/85/85/59).
- 2026-12-26 — `.venv/bin/python src/build.py`: notes 946, cards 1703, by kind {vocab 779, pola 66, rumpang 61, jlpt 40}; apkg 667,866 bytes; CSV files 44.
- 2026-12-26 — `.venv/bin/python src/check.py`: **10/10 PASS** (`checks/latest.json`; history line appended). Details: C1 rows=10 done=10; C2 changed_lines=26 finding_rows=26; C3 bad=0; C4 source_vocab=779 notes=779; C5 sections=66 pola=66 rumpang=61; C6 items=40; C7 notes=946 cards=1703 decks=42 missing_decks=0 field-count errors=0, csv kosakata=779 pola=66 rumpang=61 jlpt=40, csv_files=44; C8 dup_guids=0 dup_id_fronts=0; C9 bad=0; C10 docs present + STATE block.
- 2026-12-26 — apkg inspected as SQLite (`collection.anki2` inside zip): notes=946, cards=1703, 42 deck rows (Default + root + 10 pelajaran + 30 subdecks), models field/template counts match.
- 2026-12-26 — Spot-read rendered note fields (`data/notes.json`): vocab-L01-044, vocab-L02-047, vocab-L07-047, rumpang-L01-3, rumpang-L02-3, pola-L02-7, jlpt-L09-2 — HTML/ruby/blank/answer look correct.
- Not run: interactive Anki GUI import (no display); internet secondary verification (not required for M0; English glosses are agent-authored and tagged derived).

## Assumptions

- 2026-12-26 — Uploaded `-2.pdf` is the reference edition (2nd ed., Indonesian, 205 pp.).
- 2026-12-26 — Book typos corrected in the working copy (`source/`); baseline preserved in `source/original/`; one ambiguous item kept as printed.
- 2026-12-26 — 5 grammar sections without source examples have no Rumpang card (CR-1). If the user wants them covered, new cloze items must be authored as `derived` (scope change).
- 2026-12-26 — English glosses are translations, not from the book (tag `derived-en`).

## Open questions

- Q2 (D9): sync corrected md back to `folder sumber asli (Downloads/Archives/pelajaran 1 - 10)/`? Default: keep project copies; originals untouched. Optional, non-blocking.
- Q4 (CR-1 follow-up): want derived Rumpang cards for the 5 exception sections? Would add 5 notes tagged `derived`.
- Q5: if re-import or merging subdecks is wanted, note Anki cannot change a note's deck via CSV; regenerate with `src/build.py` instead.

## Known issues

- None failing. Subdeck counts verified programmatically, not by opening Anki GUI.
- `data/manifest.json` `.apkg` sha256 is recomputed every build; `checks/latest.json` headline `apkg_bytes` = 667,866 bytes.

## Build / run / review

```bash
cd minna-1-10-anki
.venv/bin/python src/parse_md.py    # optional; data/lessons-XX.json already generated
.venv/bin/python src/build.py       # notes.json + 44 CSV + export/minna-1-10.apkg
.venv/bin/python src/check.py       # C1–C10 → checks/latest.json (exit 0 = all pass)
```

Review path: import `export/minna-1-10.apkg` in Anki → browse `Minna no Nihongo I (1–10)` → check `Pelajaran 01 :: Kosakata`, `:: Grammar`, `:: Simulasi JLPT`.

## Measurements

- Deck size 667,866 bytes (text only); build + parse under 5 s on local machine; notes 946, cards 1,703, CSV 44 files.

## Credits

- Content: *Minna no Nihongo I*, 2nd ed., 3A Corporation — Indonesian translation & grammar notes (user's personal copies).
- English glosses and JLPT simulation items: authored by the agent, labelled derived.
