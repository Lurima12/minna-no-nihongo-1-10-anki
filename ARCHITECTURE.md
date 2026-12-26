# ARCHITECTURE.md — Environment, layout, pipeline

## Environment (verified 2026-12-26)

| Tool | Version / path | Use |
| --- | --- | --- |
| Python | 3.14.4 (`python3`) | build scripts |
| genanki | 0.13.1 in `.venv` (latest on index; 0.13.2 unavailable) | .apkg generation |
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
├── data/                              # generated: lessons-XX.json, notes.json, coverage.json, manifest.json
├── src/                               # parse_md.py, content_en.py, content_cloze.py, content_jlpt.py, build.py, check.py
├── export/                            # minna-1-10.apkg + csv/ (44 CSV files)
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

## Resolved / remaining decisions

- **D8 — resolved (CR-2):** `Simulasi JLPT` stays a separate subdeck under each Pelajaran.
- **D9 — open (M4):** sync corrected md back to `folder sumber asli (Downloads/Archives/pelajaran 1 - 10)/`? Default: keep project copies (`source/`), originals untouched.
- **D10 — resolved:** English gloss lowercase, comma-separated.
- **D11 — CR-1:** Rumpang cards only for IV sections that have ≥1 numbered source example (61/66); the five sections without examples get a Pola card only.
- **D12:** learned from genanki 0.13.1: `Model(fields=[{"name": ...}])`, no `Deck.add_child`; subdecks are produced by `::` names and all decks passed to `Package`. `src/build.py` encodes this.

## Build artefact map

- `data/lessons-XX.json` — parsed source (vocab rows incl. src_term/src_line, grammar sections with examples/tables/notes).
- `data/notes.json` — 946 rendered notes `{guid, model, fields, tags, deck, kind, lesson, key, cards}`.
- `export/minna-1-10.apkg` — zip with `collection.anki2` (models, decks, notes, cards, revlog empty) + media.
- `export/csv/*.csv` — `kosakata_all/pola_all/rumpang_all/jlpt_all` and per-lesson `*_L01..L10` (44 files), header = field names + Tags.
- `checks/latest.json`, `checks/history.log` — check results and run history.
