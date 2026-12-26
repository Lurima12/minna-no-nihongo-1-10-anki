# CROSSCHECK.md — Markdown vs PDF scan

Reference PDF: `…/Minna no Nihongo Beginner (Second Edition)/Minna No Nihongo I Terjemahan dan Keterangan Tata Bahasa-2.pdf` (205 pp., scanned, no text layer).
Mapping: print page = PDF page − 22 (lessons 1–10). Pelajaran N → PDF pages `32+6(N−1)` … `37+6(N−1)` (6 pages each).
Rendered evidence: `work/pdf/pages/p-XXX.jpg` (PDF page, 150 dpi; gitignored). Per-lesson reviewer notes: `work/crosscheck/lesson-XX.md` and `work/crops/lesson-XX-*.png` (gitignored scratch).

## Status legend

`fixed` = corrected in `source/pelajaran-XX.md` (baseline stays in `source/original/`) · `kept` = left as printed (documented) · `md-ok` = no error found · `discuss` = needs user.

## Result — 2026-12-26

- All 10 lessons (60 pages, print 10–69 / PDF 32–91) reviewed against `source/original/pelajaran-XX.md`.
- **26 discrepancies**: **2 md-errors** (Pelajaran 5) and **24 book typos/misprints**; 25 fixed in the working copy, 1 kept (`Pramuniaga B: Berapa?`, Pel. 3 — ambiguous speaker label, not card content).
- Everything else matches the scan, including furigana, kanji, page headers, example numbering, and grammar wording.
- Suspected but **refuted** on second look: Pel. 10 l.103 `Di situ ada gedung yang putih, bukan?` (PDF p.66 prints *Di situ*, not *Di sana*); Pel. 6 l.46 `pekejaan` (PDF p.42 actually prints *pekejaan* → book typo, not md-error).
- Reviewer method: per-lesson reviewer (10 parallel agents) compared every md line with the 6 rendered pages and crops; agent verified flagged items (crops `verify-l5.png`, `verify-l2-l9.png`, `lesson-06-h2-pekerjaan.png`, `lesson-10-p88-2.png`) and completed unreviewed trailing pages of Pel. 3 (p.49), 6 (p.66–67), 8 (p.75 bottom), 10 (p.90–91).

## Sign-off table

| Lesson | PDF pages (print) | Reviewed on | Open items | Status |
| --- | --- | --- | --- | --- |
| 01 | 32–37 (10–15) | 2026-12-26 | 0 | done — 1 book typo |
| 02 | 38–43 (16–21) | 2026-12-26 | 0 | done — 1 book typo (meaning) |
| 03 | 44–49 (22–27) | 2026-12-26 | 0 | done — 5 book typos (1 kept) |
| 04 | 50–55 (28–33) | 2026-12-26 | 0 | done — 2 book typos |
| 05 | 56–61 (34–39) | 2026-12-26 | 0 | done — 2 md-errors |
| 06 | 62–67 (40–45) | 2026-12-26 | 0 | done — 2 book typos |
| 07 | 68–73 (46–51) | 2026-12-26 | 0 | done — 4 book typos |
| 08 | 74–79 (52–57) | 2026-12-26 | 0 | done — 1 book typo |
| 09 | 80–85 (58–63) | 2026-12-26 | 0 | done — 4 book typos |
| 10 | 86–91 (64–69) | 2026-12-26 | 0 | done — 4 book typos |

## Findings (all rows)

| # | Pel. | Section / md line | MD baseline text | PDF text | Print p. | Class | Status | Correction applied |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 01 | I. Kosa Kata l.53 | `タイ \| Thailan` | Thailan | 11 | book-typo | fixed | Thailand |
| 2 | 02 | IV.1 ① l.161 | Apakah ini kamus? | Apakah ini kamus? | 20 | book-typo (meaning) | fixed | Apakah itu kamus? (それは; same sentence in ⑤ is "itu") |
| 3 | 03 | Percakapan l.108 | Di lantai besemen 1. | besemen | 24 | book-typo | fixed | basement |
| 4 | 03 | Percakapan l.117 | **Pramuniaga B:** Berapa? | Pramuniaga B: Berapa? | 24 | book-typo | kept | speaker label left as printed (ambiguous; not card content) |
| 5 | 03 | III toserba l.134 | barang eletronik | barang eletronik | 25 | book-typo | fixed | barang elektronik |
| 6 | 03 | IV.1 l.152 | untuk menunjukan tempat | menunjukan | 26 | book-typo | fixed | menunjukkan |
| 7 | 03 | IV.1 [Perhatian] l.154 | lawan bicaran berada | lawan bicaran | 26 | book-typo | fixed | lawan bicara |
| 8 | 03 | IV.6 l.215 | hal-hal yang bersangkut dengan | bersangkut | 27 | book-typo | fixed | berkaitan |
| 9 | 04 | extra names l.80 | Los Angels | Los Angels | 29 | book-typo | fixed | Los Angeles |
| 10 | 04 | IV.2 3) l.220 | diletakkan dibagian yang | dibagian | 32 | book-typo | fixed | di bagian |
| 11 | 05 | III note l.167 | Perusahan-perusahan | Perusahaan-perusahaan | 37 | md-error | fixed | Perusahaan-perusahaan |
| 12 | 05 | IV.2 l.190 | pembentukkan | pembentukan | 38 | md-error | fixed | pembentukan |
| 13 | 06 | I. Kosa Kata l.46 | pekejaan rumah, PR | pekejaan | 42 | book-typo | fixed | pekerjaan rumah |
| 14 | 06 | III note l.190 | buah-buahn 38% | buah-buahn | 43 | book-typo | fixed | buah-buahan |
| 15 | 07 | I. Kosa Kata l.31 | staplar | staplar | 46 | book-typo | fixed | stapler |
| 16 | 07 | 会話 l.65 | Terima kaih atas hidangannya. | Terima kaih | 47 | book-typo | fixed | Terima kasih |
| 17 | 07 | IV.3 l.209 | dengan patrikel に. | patrikel | 48 | book-typo | fixed | partikel |
| 18 | 07 | IV.4 l.222 | dengan patrikel に. | patrikel | 48 | book-typo | fixed | partikel |
| 19 | 08 | IV.2 table l.218 | Negaif waktu non lampau | Negaif | 56 | book-typo | fixed | Negatif |
| 20 | 09 | I. Kosa Kata l.20 | *baseball* ～を します: bermain *baseball*) | no opening "(" | 58 | book-typo | fixed | *baseball* (～を します: bermain *baseball*) |
| 21 | 09 | I. Kosa Kata l.22 | melalukan perjalanan | melalukan | 58 | book-typo | fixed | melakukan |
| 22 | 09 | I. Kosa Kata l.52 | dengat cepat | dengat | 59 | book-typo | fixed | dengan cepat |
| 23 | 09 | III olahraga l.161 | olahraga trasional Jepang | trasional | 61 | book-typo | fixed | tradisional |
| 24 | 10 | Percakapan l.112 | masakan Thailan. | Thailan | 66 | book-typo | fixed | Thailand |
| 25 | 10 | IV.3 ⑩⑫ l.205, 211 | Tokyo Diseneyland terletak | Diseneyland | 68 | book-typo | fixed | Tokyo Disneyland |
| 26 | 10 | IV.3 ⑭ l.223 | Di mana Tokyo Diseneyland? | Diseneyland | 69 | book-typo | fixed | Tokyo Disneyland |

## Differences left as printed or non-material

| Pel. | Detail | Handling |
| --- | --- | --- |
| 03 | `Pramuniaga B: Berapa?` (l.117) and the next line `Pramuniaga B: ¥2.500` | book print; left untouched, not used in cards |
| 06 | md `ditunjukkan` vs book `ditunjukan` (l.157) | md already uses correct spelling; no change |
| 06 | `Departemen Kementerian Pertanian, Kehutanan, dan Perikanan` (book wording) | kept as book |
| 08 | book missing closing paren in `(mengungkapkan tentang suhu udara` | md has the closing paren; no change |
| all | md editorial notes (furigana explanation, "Di buku, …" illustration notes, scene-separator markers) | intentional annotations, not in book; kept |
| 10 | md `Tokyo Disneyland` (Pola Kalimat l.79 / title) vs book `Tokyo Diseneyland` in IV.3 | correct name kept in Pola; fixed in IV.3 |

## Notes on scope

- Meaning-affecting differences are marked `discuss` and are not changed until the user confirms. Row 2 was the only meaning-affecting row; fixed because それは = "itu" and the same sentence ⑤ already translates it "itu" in the book.
- Stylistic wording is not changed unless it is a typo, misreading, or factual/grammar error.
- **Secondary crosscheck (user-approved 2026-12-26):** the PDF stays the primary reference for what the book says. Internet sources (dictionary entries, standard Minna no Nihongo references, grammar references) may be used to (a) confirm the correct form of a book typo, (b) verify English glosses, (c) sanity-check a grammar statement or translation when the PDF is ambiguous. Internet findings never override the book's scope; they are labelled `web-verified` with URL + access date, or `unverified` if not checkable.
