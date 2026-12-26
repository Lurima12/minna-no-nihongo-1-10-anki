# ARCHITECTURE.md — Environment, layout, pipeline

## Environment (verified 2026-12-26)

| Tool | Version / path | Use |
| --- | --- | --- |
| Python | 3.14.4 (`python3`) | build scripts |
| genanki | not installed yet → project venv | .apkg generation |
| Pillow | 12.1.1 | page crops for visual crosscheck (not used by build) |
| pdftoppm | `/bin/pdftoppm` | render PDF pages at 150 dpi |
| Anki | `/usr/local/bin/anki` | optional import sanity check |
| PDF | `…/Minna no Nihongo I Terjemahan dan Keterangan Tata Bahasa-2.pdf`, 205 pp., scanned (no text layer), 110 dpi source images | crosscheck source |
| md source | `…/Archives/pelajaran 1 - 10/pelajaran-01..10.md` | content source |

PDF page mapping (verified against TOC and footers): print page = PDF page − 22 for lessons 1–10. Pelajaran N occupies PDF pages `32 + 6(N−1)` … `37 + 6(N−1)`.

## In scope / out of scope

- **In:** Pelajaran 1–10; I. Kosa Kata, III. Kata-Kata Referensi dan Informasi, 練習 C, 会話 expressions/words, IV. Keterangan Tata Bahasa; Indonesian + derived English; derived JLPT simulation items.
- **Out:** audio, images, stroke order, Pelajaran 11–25, AnkiWeb sync, editing original md in Downloads (project copy is canonical; a sync-back is a separate approved change).

## Folder layout (suggested, to confirm)

```
minna-1-10-anki/
├── AGENTS.md DESIGN.md CRITERIA.md ARCHITECTURE.md PROGRESS.md CHANGELOG.md CROSSCHECK.md README.md
├── source/
│   ├── original/pelajaran-01..10.md   # untouched baseline copies (sha256 in source/original/SHA256SUMS)
│   └── pelajaran-01..10.md            # corrected working copies → canonical for deck build
├── data/                              # generated: lessons/notes JSON, coverage.json, manifest.json
├── src/                               # crosscheck helpers, parser, content, build, check
├── export/                            # minna-1-10.apkg + CSVs
├── checks/                            # latest.json, history.log
├── docs/crosscheck/                   # per-lesson review notes (optional evidence crops)
└── work/                              # gitignored: rendered PDF pages, venv, scratch
```

## Pipeline

```
PDF pages (work/pdf/pages, 150 dpi)
        │ visual review per lesson
source/original/*.md ──► source/*.md (corrected, logged in CROSSCHECK.md)
        │ parse tables + IV sections (src/parse.py)
        ▼
data/lessons-XX.json  (vocab rows, expressions, references, grammar sections, examples)
        │ enrich: English gloss + JLPT simulation items (src/content/*.json, derived)
        ▼
data/notes.json  (normalized notes: GUID, type, fields, tags, cards)
        ├──► export/csv/*.csv  (Anki-importable, header = fields)
        └──► genanki build ──► export/minna-1-10.apkg
                │
          src/check.py ──► checks/latest.json + data/coverage.json
```

## Key design decisions

| ID | Decision | Rationale / trade-off |
| --- | --- | --- |
| D1 | genanki (Python) for .apkg | deterministic GUIDs, custom CSS, no Anki GUI needed; one extra venv dependency |
| D2 | Two-way from a single note (2 card templates) | Anki best practice; ID→JP and JP→ID share the same fields |
| D3 | `Simulasi JLPT` as its own subdeck per lesson | user chose "per lesson" structure; keeps drill mode separate from cloze; can merge later if user prefers |
| D4 | English gloss authored by agent, tagged `derived` | user asked "dua arah + English"; source has no English |
| D5 | Corrected working copies in `source/`; originals untouched in `source/original/` | protects user data; diffable in git; sync-back to Downloads is a separate step to confirm with user |
| D6 | Furigana as ruby HTML generated from source `漢字(かんじ)` notation | source md encodes readings inline; parse them, keep kana reading field plain |
| D7 | JLPT simulation = original N5-style items drawn only from grammar ≤ lesson | copyright-safe and pedagogically aligned; labelled `derived`, not real exam questions |

## Open decisions

- **D8 (to confirm at M2):** whether to merge `Simulasi JLPT` into `Grammar` subdeck or keep separate (default: keep separate as in R1).
- **D9 (to confirm at M4):** sync corrected md back to `folder sumber asli (Downloads/Archives/pelajaran 1 - 10)/` (default: keep project copies, report diff).
- **D10:** English gloss style — lowercase comma-separated (e.g. `company employee, office worker`) vs single word (default: comma-separated).
