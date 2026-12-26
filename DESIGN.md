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
| **JLPT Simulasi** (R6) | Lesson chip, "Simulasi JLPT" label, MC question with 4 options (A–D); **every kanji carries furigana (ruby)** in question, options, answer text and full sentence | Correct answer letter, full completed sentence, short explanation citing the lesson rule |
| **Kosakata Satu Arah** (R2 exception) | Same as Kosakata JP→ID only (no ID→JP card) | Used for 20 surnames (Pelajaran 2, shared clue "marga Jepang") and 2 reference items whose Indonesian clue is shared: `たまご` (telur, duplicate of `卵`) and `毎日屋` (pasar swalayan fiksi, duplicate of `フランス屋`) — 22 notes total |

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

## Build result (2026-12-26)

- **946 notes → 1.703 cards**: Kosakata 779 notes (757 two-way = 1.514 cards, 22 one-way = 22 cards), Pola 66, Rumpang 61, JLPT Simulasi 40.
- Deck tree: 1 root + 10 lesson decks + 30 subdecks (42 deck rows incl. Anki Default). See `data/manifest.json`, `data/coverage.json`.
- **CR-1:** Rumpang is generated for every IV section that has ≥1 numbered example (61 of 66). Five sections carry no example sentence in the book (L2 §7, L3 §1, L3 §5, L6 §2, L8 §1); they get a Pola card only. Approved as an explicit exception (user asked "double check singkat dulu lalu lanjut" after the report).
- **CR-2:** `Simulasi JLPT` stays a separate subdeck per lesson (D8 resolved: separate).
- English gloss: lowercase comma-separated (D10 resolved), 779 glosses index-aligned in `src/content_en.py`.
- 22 one-way notes (see card types table): 20 Pelajaran 2 surnames + `たまご`/`毎日屋` collisions.

## Acceptance checklist

- [x] R1 deck tree exactly as above, 10 × 3 subdecks under one root
- [x] R2 two-way vocab cards with ID + EN on both backs (EN shown as clue on ID→JP front); one-way note type for shared clues (22 notes)
- [x] R3 scope: coverage report shows every in-scope source row has a note (779/779 parsed rows)
- [x] R4 expressions present with notes (tag `ungkapan`)
- [x] R5 every lesson grammar section has Pola; Rumpang for the 61 sections with source examples (CR-1 exceptions), sentences verbatim from source
- [x] R6 4 JLPT simulation notes per lesson (40), one correct answer each, explained, tagged `derived`
- [x] R7 no romaji, furigana present on all kanji, Indonesian base
- [x] R8 CSV exports mirror the notes (44 files)
- [x] R9 stable GUIDs (hash of note key; re-import updates, no duplicates)
- [x] R10 deck opens in Anki; description and CSS present (verified structurally via sqlite; GUI import not run)
