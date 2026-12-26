# DESIGN.md — What the learner receives

## Goal

An Anki deck that drills **Kosakata (Vocabulary)** and **Bunpou (Grammar)** of Minna no Nihongo I Lessons 1–10, sourced from `source/pelajaran-01..10.md` after a full crosscheck against the uploaded PDF scan of *Minna no Nihongo I: Terjemahan dan Keterangan Tata Bahasa* (2nd ed., Indonesian).

## Principles

1. **Source fidelity first** — card text is the book's text, not a paraphrase.
2. **Two-way vocabulary** — recognise (JP→ID) and recall (ID→JP), with an English gloss as a third anchor.
3. **Grammar is tested, not only read** — cloze items, pattern summaries, and JLPT-style multiple choice.
4. **Stepwise by lesson** — one subdeck per Pelajaran, each with Kosakata / Grammar / Simulasi JLPT.
5. **No clutter** — text only, no romaji, furigana on every kanji.

## Observed references (verified)

| Item | Value | Label |
| --- | --- | --- |
| Source md | 10 files, `folder sumber asli (Downloads/Archives/pelajaran 1 - 10)/pelajaran-01..10.md` | verified (copied to `source/original/`) |
| PDF scan | 205 pages, print page n = PDF page n + 22 for lessons 1–10; each lesson 6 pages: L1 PDF 32–37 … L10 PDF 86–91 | verified (TOC p.2–3, page footer check p.32) |
| Source language | Japanese + Indonesian translations/explanations | verified |
| English gloss | not in source; agent translation of the Indonesian/Japanese meaning | derived |
| User choices | .apkg + .csv; all vocab scope; two-way + English; grammar = recommended + JLPT simulation; subdecks per lesson | verified (chat, 2026-12-26) |

## Deck tree

```
Minna no Nihongo I (1–10)
└── Pelajaran 01 … Pelajaran 10
    ├── Kosakata        (vocabulary, expressions, reference tables)
    ├── Grammar         (cloze + pattern explanation)
    └── Simulasi JLPT   (derived multiple-choice items)
```

Tags on every note: `pelajaran-XX`; plus `kosakata` / `ungkapan` / `referensi` / `grammar` / `jlpt`, and `derived` where applicable.

## Scope of Kosakata notes (R3)

Every row in each lesson md that belongs to one of these sections:
- `## I. Kosa Kata` (main table, counters, katakana words; `*` footnote markers stripped from the display term but kept as a note if meaningful)
- `### 練習(れんしゅう) C` expressions
- `### 会話(かいわ)` expressions and conversation-table words
- extra word/country/name tables placed after expressions (e.g. countries, cities, fictional names, station names)
- `## III. Kata-Kata Referensi dan Informasi` all tables (countries/people/languages, surnames, greetings, department store, phone/address, national holidays, food groups, colours, tastes, seasons, family trees, music/film/sports, house rooms)

Fields per vocabulary note: `Term` (JP display: kanji with furigana, or kana), `Reading` (kana only), `Kanji` (if any), `MeaningID`, `MeaningEN`, `Note` (usage notes from source, e.g. "bentuk sopan dari だれ"), `Lesson`, `Section`, `SourceRow`. IDs `R3.1..R3.6` map to the bullets above.

## Card types (R2, R4–R6)

| Note type | Front | Back |
| --- | --- | --- |
| **Kosakata JP→ID** (R2) | Term (furigana), lesson + section chip | Reading, MeaningID, MeaningEN, Note |
| **Kosakata ID→JP** (R2) | MeaningID (+ MeaningEN as clue), lesson chip | Term (furigana), Reading, Kanji, Note |
| **Ungkapan JP→ID / ID→JP** (R4) | same shape as Kosakata, tagged `ungkapan` | same |
| **Grammar — Pola** (R5) | "Pelajaran X · Pola N" + prompt "Jelaskan pola …" with pattern name | Pattern rule summary (from section IV), form table, 1–2 source examples |
| **Grammar — Rumpang** (R5) | Source example sentence with one grammar target blanked (`[...]`) + Indonesian prompt | Full sentence with answer highlighted, reading/furigana, source translation, rule line |
| **JLPT Simulasi** (R6) | Lesson chip, "Simulasi JLPT" label, MC question with 4 options (A–D) | Correct answer letter, full completed sentence, short explanation citing the lesson rule |

Notes:
- Vocabulary and expressions share one note type **Kosakata** with two card templates generated from one note (two-way). `Section` tag distinguishes `kosakata`/`ungkapan`/`referensi`.
- Counters like `―歳`, `～さん` keep the placeholder characters as printed; the meaning explains them.
- For kana-only words `Kanji` is empty and term = kana (no double display).
- Furigana: ruby HTML `<ruby>漢字<rt>かんじ</rt></ruby>`; multi-reading compounds get per-word ruby; kana reading field is plain kana.

## Content rules

- Indonesian is the base language; English gloss is short, lowercase, comma-separated, derived (R7).
- No romaji anywhere.
- Source typos that are clearly mistakes get fixed in `source/pelajaran-XX.md` only after PDF confirmation; book-intended spellings stay (documented in `CROSSCHECK.md`).
- JLPT simulation items (R6.1): at least 4 per lesson (target 5), N5-style `＿＿に 何を 入れますか` / conjugation / paraphrase, 4 options, exactly one correct answer, distractors plausible, all vocabulary/grammar within lessons 1..X. Each item carries explanation + `derived` tag. No real JLPT questions reproduced.

## Edge cases

- Duplicate term across lessons (e.g. あります appears in L9 and L10 with different senses): keep separate notes per lesson, since lesson and meaning differ; tag both.
- Homophones with different kanji: keep as separate notes (term differs).
- Multi-part expressions with brackets `[どうぞ] よろしく [お願いします]`: display the source form including optional brackets, note explains.
- Long tables (holidays, foods, family) remain as individual cards; no cloze for reference lists.
- Empty Note field → template hides it.

## Acceptance checklist

- [ ] R1 deck tree exactly as above, 10 × 3 subdecks under one root
- [ ] R2 two-way vocab cards with ID + EN on both backs (EN shown as clue on ID→JP front)
- [ ] R3 scope: coverage report shows every in-scope source row has a note (100%)
- [ ] R4 expressions present with notes
- [ ] R5 every lesson grammar section has Pola + Rumpang cards, sentences verbatim from source
- [ ] R6 ≥4 JLPT simulation notes per lesson, one correct answer each, explained
- [ ] R7 no romaji, furigana present on all kanji, Indonesian base
- [ ] R8 CSV exports mirror the notes
- [ ] R9 stable GUIDs (re-import updates, no duplicates)
- [ ] R10 deck opens in Anki; description and CSS present
