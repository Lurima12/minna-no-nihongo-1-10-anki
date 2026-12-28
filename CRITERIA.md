# CRITERIA.md — What "good enough" means

## Quality bar

| ID | Criterion | Threshold | How measured | Recorded in |
| --- | --- | --- | --- | --- |
| C1 | Crosscheck completeness | all 60 PDF pages (print 10–69) reviewed | CROSSCHECK sign-off table | `checks/latest.json` |
| C2 | Fix accuracy | 26 changed lines documented as 26 finding rows | diff original vs corrected + CROSSCHECK rows | `checks/latest.json` |
| C3 | Source fidelity | 100% vocab terms & grammar examples verbatim in corrected md | `src/check.py` substring check | `checks/latest.json` |
| C4 | Vocabulary coverage | every parsed in-scope row → note; missing = 0 (779/779) | parser count vs notes | `checks/latest.json` |
| C5 | Grammar coverage | every `IV.n` section → 1 Pola theory card in Grammar; every section with ≥1 source example → 1 Latihan Grammar type-in card; 5 sections without source examples are CR-1 exceptions; NO cloze/rumpang cards inside Grammar deck | notes kind counts per section | `checks/latest.json` |
| C6 | JLPT simulation | per lesson: 4 Bun no Bunpou 1 + 1 Yomi + 1 Hyoki + 2 Bun no Bunpou 2 ★ (= 8, total 80); 4 unique clickable `<button class="opt">` options A–D (`__jlptPick`) per item; answer + explanation; `derived` tag; Bun no Bunpou 2 has 4 blanks incl. ★; Yomi/Hyoki have `.q-target`; all kanji ruby-wrapped (Hyoki kanji choices intentionally bare) | `src/check.py` | `checks/latest.json` |
| C7 | Deck integrity | .apkg opens as zip+SQLite; notes/cards = manifest (1.732 / 2.489); 72 deck rows incl. root, Pelajaran 01–10, and per lesson {Grammar, Kosakata, Latihan, Latihan::Bunpou, Latihan::Kotoba, Simulasi JLPT}; GUID unique; field counts match; all templates wrapped in `.mn cat-*`; CSS contains nightMode + all 4 category accents + ruby tweaks + `.furi-hidden`/`.show-rt`; Latihan, JLPT & furigana-click JS embedded in every template (qfmt & afmt); 55 CSV files mirror notes | `src/check.py` | `checks/latest.json` |
| C8 | No duplicates | 0 duplicate GUIDs; 0 duplicate ID→JP fronts among two-way notes | `src/check.py` | `checks/latest.json` |
| C9 | Language rules | 0 romaji letters in Japanese fields (allowlist: IMC, AKC, CD, ATM, SF, VHS, PC, "Thank you"); every kanji wrapped in `<ruby>` in vocab Term, Pola fields, sentence lines of Latihan, and JLPT Question/Options/AnswerText/Full (exception: `.q-target` spans on Yomi/Hyoki, and Options on Hyoki items, intentionally bare so the reading does not leak); Reading kana-only | `src/check.py` | `checks/latest.json` |
| C10 | Docs/checkpoints | docs pack present; STATE block in PROGRESS; commit per stage | `src/check.py` + `git log` | `checks/latest.json` |
| C11 | Latihan type-in | Kosakata ≥700 type-in notes (746); Latihan Grammar = 61 = every section with examples; every `Accepted` is a non-empty JSON list of hiragana-only strings; Front/Back non-empty; tags `latihan` + `latihan-kotoba`/`latihan-bunpou`; deck = `Minna no Nihongo I (Pelajaran 1 - 10)::Pelajaran XX::Latihan::Bunpou` (grammar) / `::Latihan::Kotoba` (kosakata) | `src/check.py` | `checks/latest.json` |

## User limits turned into rules

- No source edits without PDF evidence (CROSSCHECK row).
- Japanese content never invented — derived fields only: EN gloss (`derived-en`), JLPT simulation (`derived`).
- Text only; apkg < 5 MB (current ~1.24 MB); deterministic GUIDs.
- Importable into Anki 2.1.x via genanki (v2/v3).

## Definition of Done per stage

- Checks pass or deviations are logged in `PROGRESS.md` → Known issues.
- `PROGRESS.md` STATE + `CHANGELOG.md` entry added; git commit (`docs|fix|feat|style|chore(scope): ...`).
- Scratch `work/` and `.venv/` stay gitignored.

## Latest run

- 2026-12-26 — `checks/latest.json`: **11/11 PASS** (C1–C11). Headline: notes 1.732, cards 2.489, apkg ~1.24 MB, CSV 55 files.
- Not run: interactive Anki desktop GUI import / visual screenshot (no display/browser); structure verified directly from `collection.anki2`, JS normalization verified with Node (`typein.js`: 815 accepted strings idempotent + katakana test; 20+ romaji samples OK).
