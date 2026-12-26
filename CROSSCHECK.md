# CROSSCHECK.md — Markdown vs PDF scan

Reference PDF: `…/Minna no Nihongo Beginner (Second Edition)/Minna No Nihongo I Terjemahan dan Keterangan Tata Bahasa-2.pdf` (205 pp., scanned).
Mapping: print page = PDF page − 22 (lessons 1–10). Pelajaran N → PDF pages `32+6(N−1)` … `37+6(N−1)` (6 pages each).
Rendered evidence: `work/pdf/pages/p-XXX.jpg` (PDF page number, 150 dpi).

## Status legend

`open` · `fixed` (source md corrected) · `book-typo` (source matches book's own typo; kept, noted) · `md-ok` (no error found) · `discuss` (meaning-affecting, needs user)

## Review protocol (per lesson)

1. Read `source/original/pelajaran-XX.md` (baseline) alongside PDF pages for the lesson.
2. Check in order: header/page numbers → I. Kosa Kata (kana, kanji, arti, notes, `*` markers) → 練習 C → 会話 → extra word/country/name tables → II. Terjemahan (Pola Kalimat, Contoh Kalimat, Percakapan) → III. Referensi tables → IV. Tata Bahasa (rules, form tables, example sentences, translations).
3. Record every discrepancy with: lesson, section, md line/context, md text, PDF text, PDF page, status, fix.
4. Apply fixes to `source/pelajaran-XX.md` only; re-check fixed line against PDF crop; commit.

## Sign-off table

| Lesson | PDF pages | Reviewed on | Reviewer | Open items | Status |
| --- | --- | --- | --- | --- | --- |
| 01 | 32–37 | | | | pending |
| 02 | 38–43 | | | | pending |
| 03 | 44–49 | | | | pending |
| 04 | 50–55 | | | | pending |
| 05 | 56–61 | | | | pending |
| 06 | 62–67 | | | | pending |
| 07 | 68–73 | | | | pending |
| 08 | 74–79 | | | | pending |
| 09 | 80–85 | | | | pending |
| 10 | 86–91 | | | | pending |

## Findings

| # | Lesson | Section / md line | MD text | PDF text | PDF page | Class | Status | Fix |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| _none yet_ | | | | | | | | |

## Book typos kept as printed (documented, not md errors)

| Lesson | Page | Book text | Correct form | Handling |
| --- | --- | --- | --- | --- |
| _none yet_ | | | | |

## Notes on scope

- Meaning-affecting differences are marked `discuss` and are not changed until the user confirms.
- Stylistic wording is not changed unless it is a typo, misreading, or factual/grammar error.
