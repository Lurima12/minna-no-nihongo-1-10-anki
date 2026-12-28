# PROGRESS.md

```
STATE
milestone:      M4 — Handoff (final deck v2)     updated: 2026-12-26 (UTC+7)   by: agent
done:           M0 crosscheck; M1 parse; M2 content; M3 build; CR-3 deck purposes; CR-4 theme/furigana/Latihan type-in/clickable JLPT/grammar brackets
in flight:      none
last_change:    Terminologi JLPT: varian 'Isian' → 'Bun no Bunpou 1' (文の文法1), tag bunpou1, manifest jlpt_bunpou1; rebuild 11/11 PASS; rilis v1.0.1
next:           user imports export/minna-1-10.apkg (1.732 notes / 2.489 cards); optional D9 sync corrected md back to Downloads
blocked by:     none; GUI import/visual screenshot not run (no display/browser in shell)
```

## Summary

Deck Anki Minna no Nihongo I Pelajaran 1–10 dengan empat tujuan terpisah: **Kosakata** (hafalan, dua arah + English), **Grammar** (teori/pola saja), **Latihan** (type-in kosakata & isian rumpang; hiragana/katakana/romaji), **Simulasi JLPT** (pilihan ganda klik-able, standar JLPT, turunan). Semua dari md yang sudah di-crosscheck ke PDF.

## Milestones

| # | Milestone | Status |
| --- | --- | --- |
| M0 | Crosscheck md vs PDF (60 hlm, 26 temuan) | done (`9611fff`) |
| M1 | Parse md → `data/lessons-XX.json` | done (`b74b642`) |
| M2 | Konten turunan: 779 EN gloss, 61 cloze specs, 40 JLPT | done (`b74b642`) |
| M3 | Build `.apkg` + CSV + `check.py` | done (`5e22d87`) |
| M4 | UI: centered, dark mode, furigana smaller/gap, JLPT clickable, category accents | done (`6dce683`, `e20d9f1`) |
| M4b | CR-3/CR-4: Latihan type-in, Grammar teori-only (rumpang → Latihan), kurung siku | done (commit terakhir) |

## Coverage per lesson (final, `data/coverage.json`)

| Pel. | Vocab | 2 arah | 1 arah | Pola (Grammar) | JLPT (Bun no Bunpou 1/Yomi/Hyoki/★) | Latihan Kosakata | Latihan Grammar | Kartu |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 01 | 98 | 98 | 0 | 6 | 8 | 95 | 6 | 311 |
| 02 | 66 | 46 | 20 | 8 | 8 | 45 | 7 | 180 |
| 03 | 60 | 60 | 0 | 6 | 8 | 60 | 4 | 198 |
| 04 | 71 | 71 | 0 | 6 | 8 | 69 | 6 | 231 |
| 05 | 77 | 77 | 0 | 7 | 8 | 77 | 7 | 253 |
| 06 | 97 | 95 | 2 | 8 | 8 | 95 | 7 | 310 |
| 07 | 81 | 81 | 0 | 6 | 8 | 81 | 6 | 263 |
| 08 | 85 | 85 | 0 | 8 | 8 | 85 | 7 | 278 |
| 09 | 85 | 85 | 0 | 5 | 8 | 81 | 5 | 269 |
| 10 | 59 | 59 | 0 | 6 | 8 | 58 | 6 | 196 |
| **Total** | **779** | **757** | **22** | **66** | **80** | **746** | **61** | **2489** |

Notes: `Latihan Grammar` = 61 bagian IV yang punya contoh bernomor; 5 bagian tanpa contoh = CR-1 (hanya Pola). `Latihan Kosakata` = 746 dari 757 note dua arah (bacaan kana bersih; 11 dilewati karena kanonik mengandung Latin/angka). `1 arah` = 20 marga + `たまご` + `毎日屋`.

- 2026-12-26 — **CR-6:** furigana default tidak tampil; klik kanji (`<ruby>`) = toggle `.show-rt`. `.mn.furi-hidden` ditambahkan oleh JS di setiap render; tanpa JS furigana tetap tampil. Tidak mengubah jumlah note/kartu.
- 2026-12-26 — **CR-8:** user memilih kompromi: `Pelajaran XX::Latihan` (parent) → `::Latihan::Bunpou` (61) + `::Latihan::Kotoba` (746). Deck rows 71 (+Default=72); note/kartu tetap.
- 2026-12-26 — **CR-7:** (digantikan CR-8) klarifikasi user — satu deck `Latihan` per pelajaran menggabungkan Bunpou (61) + Kotoba (746); chip `Latihan Bunpou`/`Latihan Kotoba`; tag `latihan-bunpou`/`latihan-kotoba` tetap. Struktur per pelajaran: Grammar, Kosakata, Latihan, Simulasi JLPT (4 subdeck); 51 deck (+Default=52).
- 2026-12-26 — **CR-5:** struktur akhir per pelajaran: `Pelajaran XX` → `Grammar`, `Kosakata`, `Latihan (Bunpou)`, `Latihan (Kotoba)`, `Simulasi JLPT`; cabang `Latihan` root dihapus. 61 deck (+Default = 62 baris); note/kartu tetap 1.692/2.449.

## Key decisions

- 2026-12-26 — Kickoff: `.apkg`+`.csv`; semua cakupan kosakata; dua arah + English; JLPT simulasi; subdeck per pelajaran.
- 2026-12-26 — D5: koreksi di `source/`, asli di `source/original/` (+`SHA256SUMS`); D9 (sinkron balik ke Downloads) masih terbuka.
- 2026-12-26 — D8/CR-2: `Simulasi JLPT` subdeck sendiri per pelajaran.
- 2026-12-26 — D10: English lowercase comma-separated, tag `derived-en`.
- 2026-12-26 — D11/CR-1: 5 bagian tanpa contoh bernomor (L2 §7, L3 §1, L3 §5, L6 §2, L8 §1) hanya Pola; tanpa Latihan.
- 2026-12-26 — 22 note satu arah (20 marga + `たまご`, `毎日屋`).
- 2026-12-26 — genanki 0.13.1: `fields=[{"name": ...}]`, subdeck lewat nama `::`.
- 2026-12-26 — **CR-3 (klarifikasi user):** tujuan deck — Grammar = penjelasan/teori (Pola saja), Kosakata = hafalan, Latihan = type-in kosakata & isian rumpang, Simulasi JLPT = latihan standar JLPT. Model `rumpang` dihapus dari Grammar; 61 isian menjadi `latihan_grammar` di `Latihan::Grammar`.
- 2026-12-26 — **CR-4:** (a) mode terang/gelap dengan variabel CSS + kelas `.nightMode`/`.night_mode`/`body.nightMode`; (b) aksen warna per kategori: Kosakata terakota, Grammar teal, JLPT indigo, Latihan plum + panel `.mn` centered; (c) ruby `rt` 0.45em + `top:-.25em` (gap); (d) opsi JLPT clickable `<button class="opt" data-letter>` + `__jlptPick`; (e) kurung siku peran grammar `[Kata Benda₁]`, `[Kata Benda₂]`, `[Kata Kerja]`, `[Kata Sifat]`, `[tempat]`, dst. di judul/aturan/tabel Pola dan judul Latihan Grammar; (f) Latihan type-in dengan `typein.js` (hiragana/katakana/romaji).
- 2026-12-26 — Normalisasi type-in: romaji→hiragana (Hepburn/wāpuro), katakana→hiragana, `ー`→vokal, buang spasi/tanda baca; alternatif partikel `は/わ`, `へ/え`, `を/お`; `じゃ(では) ありません` → 3 varian.

## File map

- Docs: `AGENTS.md`, `DESIGN.md`, `CRITERIA.md`, `ARCHITECTURE.md`, `CROSSCHECK.md`, `CHANGELOG.md`, `README.md`
- Source: `source/original/pelajaran-01..10.md`, `source/pelajaran-01..10.md`, `source/original/SHA256SUMS`
- Code: `src/parse_md.py`, `src/content_en.py`, `src/content_cloze.py`, `src/content_jlpt.py`, `src/typein.js`, `src/build.py`, `src/check.py`
- Generated: `data/lessons-XX.json`, `data/notes.json` (1.692 note), `data/manifest.json`, `data/coverage.json`, `export/minna-1-10.apkg`, `export/csv/*.csv` (55 file: kosakata, pola, jlpt, latihan_kosakata, latihan_grammar × all + L01..L10), `checks/latest.json`, `checks/history.log`
- Scratch (gitignored): `work/`, `.venv/`

- 2026-12-26 — CR-5 rebuild: `build.py` OK (1.692 note / 2.449 kartu); apkg `collection.anki2`: Pelajaran 01 → Grammar 6, Kosakata 196, Latihan (Bunpou) 6, Latihan (Kotoba) 95, Simulasi JLPT 4; deck rows 62. `check.py`: **11/11 PASS**.

- 2026-12-26 — CR-6 rebuild: `src/build.py` menambahkan `FURIGANA_JS` ke 9 template (5 model, qfmt+afmt); `node --check` 0 error; `check.py` **11/11 PASS** (C7 furi_js=True, css `.furi-hidden`/`.show-rt` ada); 1.692 note / 2.449 kartu tetap.

- 2026-12-26 — Layout Latihan: `.typebox` diubah `flex-direction:column`; tombol Periksa di bawah input (full width, centered); rebuild + `check.py` 11/11 PASS.

- 2026-12-26 — Latihan front bersih: `LATIHAN_FRONT_INNER` tanpa `{{Meta}}`; `mask_answer_text` masking bacaan kana (termasuk bentuk berspasi) di prompt Kotoba; `check.py` C7 `latihan_front_pure=True`, C11 leaks=0; 1.692 note / 2.449 kartu; 11/11 PASS.

- 2026-12-26 — Separator aturan Pola: `render_rule_html` menyisipkan `<hr class="rule-sep">` sebelum sub-poin bernomor berikutnya; CSS garis pendek centered warna aksen; 10 kartu Pola ber-separator; check 11/11 PASS.

- 2026-12-26 — Judul pola `+`: `plus_pattern_md` di `build.py` dipakai di `bracket_title` (Pola qfmt/afmt + Latihan Grammar Meta); contoh L4-3 → `[Kata Benda (waktu)] + に + [Kata Kerja]`; rebuild + check 11/11 PASS.

- 2026-12-26 — CR-7 rebuild: `Pelajaran 01` → Grammar 6, Kosakata 196, Latihan 101 (95 Kotoba + 6 Bunpou), Simulasi JLPT 4; `Pelajaran 07` → Latihan 87; deck rows 52; 1.692 note / 2.449 kartu; `check.py` 11/11 PASS.

- 2026-12-26 — CR-8 rebuild: Pelajaran 01 → Grammar 6, Kosakata 196, Latihan::Bunpou 6, Latihan::Kotoba 95, Simulasi JLPT 4; Latihan parent ada tanpa kartu langsung; deck rows 72; `check.py` 11/11 PASS.

- 2026-12-26 — Reply lines: `clean_example_line` + `format_dialogue_html` di `build.py`; JLPT q/full jadi `<div class="line">` + `.line.reply`; Latihan/Pola memakai pembersih yang sama; CSS `.line.id` muted, `.line.reply::before` panah; `check.py` regex line disesuaikan; 11/11 PASS.

- 2026-12-26 — Tema aplikasi & HP: `.card` background `var(--canvas, var(--bg))`; FURIGANA_JS menandai `html.mn-dark` dari kelas night/data-bs-theme; CSS `.mn-dark`/`[data-bs-theme=dark]`; media query 560px/380px + `overflow-wrap:anywhere` + `.tables{overflow-x:auto}`; `node --check` semua script template 0 error; `check.py` 11/11 PASS (C7 css termasuk `.mn-dark` & `@media`).

- 2026-12-26 — AnkiDroid type-in: template input diberi `inputmode=text`/`enterkeyhint=done`; JS hanya autofocus di non-touch; listener `click` + `touchend` memanggil fokus (preventDefault, blur+focus 30ms saat sudah fokus); `node --check` semua script OK; rebuild + check 11/11 PASS.

- 2026-12-26 — Native type-in: bandingkan `wanikani-anki-deck/src/models.py` (pakai `{{type:...}}` → `input#typeans`; AnkiDroid hanya mendukung yang native). Latihan diubah ke `{{type:Typed}}`; field `Typed` ditambah; JS `getElementById('typeans')`; CSS `input#typeans`; CSV Latihan + kolom Typed; `node --check` 0 error; rebuild + check 11/11 PASS; total tetap 1.692 note / 2.449 kartu.

- 2026-12-26 — Latihan tanpa tombol Periksa: `LATIHAN_FRONT_INNER` hanya chip + prompt + `{{type:Typed}}` + typehint; script/feedback/`TYPEIN_JS` dihapus dari template; CSS tombol dihapus; check C7 `latihan_native=True`; 11/11 PASS.

- 2026-12-26 — CR-9 variasi JLPT: `content_jlpt_variants.py` (HYOKI 20: 10 Yomi + 10 Hyoki; BUNPOU2 20); field `Variant` ditambah; JLPT 40 → 80 soal (8/pelajaran); `check.py` C6 komposisi varian + C9 pengecualian `.q-target`/Hyoki options; `ruby_keep` menjaga spasi fragmen; rebuild 1.732 note / 2.489 kartu; 11/11 PASS.

- 2026-12-26 — v1.0.1: rename varian JLPT `Isian` → `Bun no Bunpou 1` (build.py fields/tags/manifest, check.py C6, docs); 40 Bun no Bunpou 1 + 10 Yomi + 10 Hyoki + 20 Bun no Bunpou 2 ★; rebuild + check 11/11 PASS.

## Verification log

- 2026-12-26 — M0: 60/60 halaman PDF direview; 26 temuan (2 typo md + 24 typo buku), 26 baris berubah, 1 dibiarkan (`Pramuniaga B: Berapa?`); `CROSSCHECK.md` sign-off 10/10.
- 2026-12-26 — `src/parse_md.py`: vocab 779 (both 757, jp_only 22), grammar 66, examples 151, unhandled 0.
- 2026-12-26 — `src/build.py`: build OK; **1.692 note / 2.449 kartu**; kinds {vocab 779, pola 66, jlpt 40, latihan_kosakata 746, latihan_grammar 61}; apkg 1.237.210 byte; CSV 55 file; deck rows 65 (root + 10 Pelajaran + 30 sub + 23 Latihan + Default).
- 2026-12-26 — `src/check.py`: **11/11 PASS** (`checks/latest.json`): C1 10/10; C2 26/26; C3 bad=0; C4 779/779; C5 sections 66, pola 66, latihan_grammar 61, rumpang_in_grammar 0; C6 40 item, 4 tombol opsi klik-able per item; C7 notes/cards/decks cocok, template terbungkus `.mn cat-*`, CSS nightMode + 4 aksen + ruby ada, JS Latihan & JLPT ada, CSV cocok + 55 file; C8 dup=0; C9 bad=0; C10 docs OK; C11 latihan_kosakata 746, latihan_grammar 61, accepted valid.
- 2026-12-26 — Node test `src/typein.js`: 815 accepted string idempotent + tes katakana (0 gagal); 20 sampel romaji (kaishain, hikouki, purezento, reizouko, gyuunyuu, kippu, ryouri, toshokan, …) OK; partikel `ha/wa`, `e`, `ja arimasen`, `dewa arimasen`, `ajiasutoa desuka` OK; `matcha` → まっちゃ.
- 2026-12-26 — Inspeksi `collection.anki2`: 5 model (Kosakata 2 arah, Kosakata JP→ID, Grammar Pola, JLPT Simulasi, Latihan Type-in); Pelajaran 01: Kosakata 196 kartu, Grammar 6 (Pola saja), JLPT 4; Latihan::Kosakata::Pelajaran 01 95; Latihan::Grammar::Pelajaran 01 6.
- Not run: impor GUI Anki & screenshot tampilan (tidak ada display/browser); struktur diverifikasi lewat SQLite + CSS/JS diperiksa di model.
- Perubahan sebelumnya (sudah dikonfirmasi): JLPT semua kanji ber-ruby (40 item, 4 field); perbaikan blank rumpang L4-1, L5-3, L6-3; Pola L4-1 `分(ふん)`.

## Assumptions

- PDF `-2.pdf` = edisi acuan (2nd ed., Indonesia, 205 hlm).
- Typo buku dikoreksi di working copy; asli dipertahankan di `source/original/`.
- 5 bagian CR-1 tanpa contoh tidak punya kartu Latihan; jika diinginkan, perlu item turunan baru (tag `derived`).
- Jawaban Latihan Kosakata = bacaan kana kata (bukan kanji); kanji ditampilkan di sisi jawaban.
- English gloss & JLPT simulasi = turunan.

## Open questions

- D9: sinkronkan md terkoreksi kembali ke folder sumber asli di luar repo (Downloads/Archives/pelajaran 1 - 10)? Default: tidak, laporan saja.
- CR-1 follow-up: mau item Latihan turunan untuk 5 bagian tanpa contoh? Default: tidak.

## Known issues

- None failing. Catatan: pada beberapa klien Anki (mis. AnkiWeb) JavaScript kartu terbatas; cek Latihan/JLPT interaktif paling aman di Anki desktop/AnkiDroid/AnkiMobile. Bila CSS/tipe kartu tidak berubah setelah impor ulang, hapus deck lama lalu impor lagi.
- Latihan Grammar L7 §6 menampilkan blank di dalam kurung `スプーン[［ ］]` (partikel opsional sesuai buku).

## Build / run / review

```bash
cd minna-1-10-anki
.venv/bin/python src/parse_md.py
.venv/bin/python src/build.py
.venv/bin/python src/check.py     # 11/11 PASS
```

Review: impor `export/minna-1-10.apkg` → `Minna no Nihongo I (Pelajaran 1 - 10)` → Pelajaran 01 (Kosakata / Grammar / Simulasi JLPT) dan `Latihan` → Kosakata / Grammar → Pelajaran 01.

## Measurements

- apkg 1.237.210 byte; note 1.692; kartu 2.449; CSV 55 file; build+check < 5 detik.

## Credits

- *Minna no Nihongo I*, 2nd ed., 3A Corporation — terjemahan & keterangan tata bahasa Indonesia (salinan pribadi user).
- English gloss, JLPT simulation, latihan varian: disusun agent, ditandai derived.
