# Changelog

All notable changes to this project are documented here. Format follows Keep a Changelog; code versions use SemVer, content stages use dated labels (UTC+7).

## [1.0.6] - 2026-12-30

### Diubah
- Repositori dipublikasikan; ditambahkan [`DISCLAIMER.md`](DISCLAIMER.md) dan penafian di README (proyek penggemar tidak resmi, tidak berafiliasi dengan 3A Corporation, materi buku untuk belajar pribadi).
- Tidak ada perubahan isi kartu/deck.

## [1.0.5] - 2026-12-28

### Diubah
- **Singkatan peran di pola grammar:** `[Kata Benda₁]` → `[KB₁]`, `[Kata Sifat]` → `[KS]`, `[Kata Kerja]` → `[KK]`, `[Kata Kerja Transitif]` → `[KK Transitif]`, `[Kata Tanya]` → `[KT]`, `[Kata Keterangan]` → `[KKet]`, `[Kata Bantu Bilangan]` → `[KBil]`; subskrip/keterangan dipertahankan (mis. `[KB (waktu)]`, `[KB₂ (posisi)]`). Berlaku di judul Pola, Meta Latihan Bunpou, aturan, catatan, dan sel tabel.
- **Footnote singkatan** `.abbr-legend` di bawah judul pola menjelaskan singkatan yang dipakai (mis. `KB = Kata Benda · KS = Kata Sifat`).
- Teks aturan/rule memakai singkatan yang sama; tidak ada lagi label `[Kata ...]` panjang di kartu Pola/Latihan Bunpou.
- Jumlah tetap **1.732 catatan · 2.489 kartu**; pemeriksaan **11/11 PASS** (C5 kini memeriksa singkatan + footnote).

## [1.0.4] - 2026-12-28

### Ditambahkan
- Baris **Romaji** pada sisi belakang kartu Latihan (Kotoba & Bunpou) sebagai bantuan pengucapan; tanda baca Jepang dinormalisasi ke ASCII.

### Diperbaiki
- Simulasi JLPT: menghilangkan petunjuk visual jawaban benar — opsi diseragamkan (tidak ada lagi opsi yang "berbeda sendiri", mis. satu-satunya kanji atau tanda baca bocor). Kunci jawaban diseimbangkan A–D: Bun no Bunpou 1 10× tiap huruf (tiap pelajaran A–D masing-masing sekali), Bun no Bunpou 2 5× tiap huruf, Yomi/Hyoki 2–3× tiap huruf.
- Opsi Hyoki L10 `ドア` diganti `机` agar semua opsi ber-kanji.
- Format furigana penghitung angka (`4(よっ)つ`) kini dirender sebagai ruby dengan benar (tidak lagi tampil literal).
- Jumlah tetap **1.732 catatan · 2.489 kartu**; pemeriksaan **11/11 PASS**.

## [1.0.3] - 2026-12-28

### Diubah
- Simbol bintang (★) dihapus: varian `Bun no Bunpou 2 ★` → `Bun no Bunpou 2`; rumpang target soal Bun no Bunpou 2 ditandai kotak `？`, pembahasan `？ = <jawaban>`. Jumlah tetap 1.732 catatan · 2.489 kartu.

## [1.0.2] - 2026-12-28

### Diubah
- Penyelarasan istilah di seluruh deck: **Bunpo → Bunpou** (subdeck `Latihan::Bunpou`, chip `Latihan Bunpou`, tag `latihan-bunpou`) dan varian JLPT **Bunpou 2 → Bun no Bunpou 2**. Jumlah dan isi kartu tidak berubah (1.732 catatan · 2.489 kartu).

## [1.0.1] - 2026-12-26

### Diubah
- Terminologi Simulasi JLPT: varian isian rumpang (partikel/bentuk) **"Isian" → "Bun no Bunpou 1"** (文の文法1) — label chip kartu, tag `isian` → `bunpou1`, manifest `jlpt_isian` → `jlpt_bunpou1`; pemeriksaan C6 diperbarui. Jumlah dan isi kartu tidak berubah (1.732 catatan · 2.489 kartu).

## [1.0.0] - 2026-12-26

Rilis publik pertama — **Minna no Nihongo I (Pelajaran 1–10) Anki Deck** (1.732 catatan · 2.489 kartu).

### Ditambahkan
- Kosakata Pelajaran 1–10 lengkap (inti, ungkapan, tabel referensi): 779 catatan (757 dua arah + English gloss, 22 satu arah).
- Grammar (Pola): 66 kartu teori dengan kurung siku peran, tanda `+`, garis pemisah, contoh dialog rapi.
- Latihan type-in: Bunpou 61 kartu + Kotoba 746 kartu (kolom ketik native `{{type:Typed}}`, keyboard HP didukung).
- Simulasi JLPT: 80 soal — Bun no Bunpou 1 (40), Yomi (10), Hyoki (10), Bun no Bunpou 2 (20, posisi ？ bervariasi).
- Tampilan: centered panel, aksen warna per kategori, mode terang/gelap mengikuti Anki, responsif HP, furigana klik (default tersembunyi).
- Struktur: `Pelajaran 01–10` → `Grammar`, `Kosakata`, `Latihan::{Bunpou, Kotoba}`, `Simulasi JLPT`.
- Ekspor CSV (55 file), dokumentasi lengkap, `check.py` 11/11 PASS.

### Diperbaiki
- 26 temuan crosscheck md vs PDF (2 typo md + 24 typo buku) — lihat `CROSSCHECK.md`.
- Label chip `Pola 1` (tidak lagi "Pola Pola 1"), furigana lebih kecil + berjarak, jawaban tidak bocor di prompt Latihan, latar mengikuti tema aplikasi.

## [Unreleased]

_Tidak ada perubahan setelah 1.0.0._

<details><summary>Riwayat pengembangan sebelum rilis</summary>



### Added — 2026-12-26
- Project kickoff: trailhead pack (`AGENTS.md`, `DESIGN.md`, `CRITERIA.md`, `ARCHITECTURE.md`, `PROGRESS.md`, `CHANGELOG.md`, `CROSSCHECK.md`).
- Baseline copies of 10 lesson md files in `source/original/` with sha256 in `source/original/SHA256SUMS`; working copies in `source/`.
- Rendered PDF pages 32–91 (Pelajaran 1–10 of the uploaded scan) at 150 dpi into gitignored `work/pdf/pages/`.

### Changed — 2026-12-26
- Kickoff brief updated: M0 source crosscheck added before deck generation, per user instruction.

### Changed — 2026-12-26 (Bun no Bunpou 2 target blank position)
- Posisi ？ pada Bun no Bunpou 2 tidak lagi selalu di rumpang ke-3: tiap item punya `star` (0–3); sebaran 20 item = 5× posisi 1, 5× posisi 2, 5× posisi 3, 5× posisi 4. Jawaban = fragmen di posisi ？; pembahasan & sorotan `Full` mengikuti posisi ？. `check.py` C6 memverifikasi posisi ？ bervariasi dan jawaban = fragmen tersorot. Rebuild + checks 11/11 PASS.

### Added — 2026-12-26 (CR-9: JLPT variations Yomi, Hyoki, Bun no Bunpou 2)
- Simulasi JLPT: tiap pelajaran kini 8 soal — 4 Bun no Bunpou 1 + **1 Yomi** (kanji tebal → pilih hiragana) + **1 Hyoki** (hiragana tebal → pilih kanji) + **2 Bun no Bunpou 2** (susun 4 fragmen ke 4 rumpang, slot ke-3 ？). Total 80 soal (40 baru); `src/content_jlpt_variants.py`.
- Template JLPT: field baru `Variant` (chip `Pelajaran XX · Simulasi JLPT · Varian`), gaya `.q-target` (garis bawah aksen), `.blank.target` (kotak ？), `.line.inst` untuk instruksi Yomi/Hyoki, spasi antar fragmen dipertahankan (`ruby_keep`).
- `check.py` C6 diperbarui (komposisi varian per pelajaran, 4 blank + ？, q-target) dan C9 pengecualian terbatas untuk Hyoki. Total 1.732 note / 2.489 kartu; checks 11/11 PASS.

### Changed — 2026-12-26 (Remove Periksa button)
- Tombol Periksa, blok feedback, dan script pengecekan kustom di kartu Latihan dihapus (tidak berfungsi di AnkiDroid). Kartu Latihan kini murni type-in native `{{type:Typed}}`: ketik jawaban (hiragana/katakana/romaji) lalu tekan Tampilkan Jawaban untuk melihat kunci + penjelasan. Petunjuk teks tetap ada. Field `Accepted` dan `src/typein.js` disimpan sebagai data referensi. Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (Deck rename)
- Root deck di-rename menjadi `Minna no Nihongo I (Pelajaran 1 - 10)` (sebelumnya `Minna no Nihongo I (1–10)`); semua subdeck, GUID, jumlah note/kartu tidak berubah. Rebuild + checks 11/11 PASS.

### Fixed — 2026-12-26 (AnkiDroid type-in keyboard, native typeans)
- Setelah membandingkan dengan deck WaniKani (yang keyboard-nya muncul di AnkiDroid): input kustom `<input id="typein">` diganti dengan field type-in native Anki `{{type:Typed}}` (`<input id="typeans">`) di depan kartu Latihan. AnkiDroid hanya membuka keyboard untuk type-in native ini.
- Field baru `Typed` (= jawaban kana kanonik) di model `Minna Latihan (Type-in)`; tidak ditampilkan di belakang (tanpa diff native). Pemeriksaan jawaban tetap milik kita: JS membaca `#typeans`, normalisasi hiragana/katakana/romaji (`minnaNormalize`), tombol Periksa/Enter → feedback `✓ Benar!` / `✗ Belum tepat, coba lagi.`.
- CSS: `input#typeans` distyling seperti kotak input sebelumnya (centered, panel, focus ring); `.typefield` wrapper. Check C7 kini memverifikasi `{{type:Typed}}` + `typeans` ada dan tidak ada `id="typein"`.
- Rebuild + checks 11/11 PASS; tetap 1.692 note / 2.449 kartu (55 CSV; kolom Latihan +1 `Typed`).

### Fixed — 2026-12-26 (AnkiDroid type-in keyboard)
- Latihan type-in: di perangkat sentuh, input tidak lagi di-autofocus saat kartu dibuka (menghindari kondisi sudah-fokus tapi keyboard IME tidak muncul di AnkiDroid); ditambahkan handler `click` & `touchend` (preventDefault, fokus di dalam gesture; blur+refocus 30ms bila sudah fokus) + atribut `inputmode="text"` & `enterkeyhint="done"`. Desktop tetap autofocus.

### Fixed — 2026-12-26 (Pola label)
- Chip kartu Grammar tidak lagi dobel: `Pelajaran 01 · Pola Pola 1` → `Pelajaran 01 · Pola 1` (template `{{Lesson}} · {{PolaNo}}`; `PolaNo` sudah berisi `Pola N`). Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (Follow app theme + mobile layout)
- Latar kartu memakai `var(--canvas, var(--bg))`: di Anki modern (mis. 26.11) `--canvas` adalah warna kanvas aplikasi sehingga latar otomatis mengikuti tema terang/gelap Anki; fallback `--bg` untuk klien lama. Panel `.mn` tetap putih (terang) / abu gelap (gelap).
- Deteksi gelap ditambah via JS: cek `html.night-mode` / `nightMode` / `night_mode` / `data-bs-theme=dark` / body `nightMode`/`night_mode` → menambah kelas `mn-dark` di `<html>`; CSS memakai `.mn-dark` + `[data-bs-theme="dark"]` + kelas night bawaan.
- CSS responsif untuk HP: `@media (max-width:560px)` & `(max-width:380px)` — ukuran font, padding panel, opsi JLPT, kotak input, tabel (`overflow-x:auto`), dan `overflow-wrap:anywhere` agar tidak meluber.
- Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (Reply lines cleaned)
- Baris balasan contoh (`……`) tidak lagi tampil mentah: `……` dihapus dari tampilan; baris tanya & balasan dipisah sebagai baris (`.line.reply` diberi panah `→` via CSS, terjemahan Indonesia `.line.id` kecil & muted). Diterapkan di Simulasi JLPT (13 soal dialog), Latihan (Bunpou) depan/belakang, dan contoh di Pola. `source/` tidak diubah. Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (Shorter feedback)
- Teks feedback benar di JLPT & Latihan dipendekkan menjadi `✓ Benar!` (sebelumnya `✓ Benar! Tekan "Tampilkan Jawaban" untuk melihat pembahasan/detail.`). Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (CR-8: parent Latihan + subdeck Bunpou/Kotoba)
- Per pelajaran: `Latihan` menjadi parent tanpa kartu langsung; anaknya `Latihan::Bunpou` (61 type-in grammar) dan `Latihan::Kotoba` (746 type-in kosakata). Klik `Latihan` = campur keduanya; klik anak = fokus.
- Deck rows 52 → 72 (71 + Default). Jumlah tetap 1.692 note / 2.449 kartu / 55 CSV; checks 11/11 PASS.

### Changed — 2026-12-26 (CR-7: Latihan digabung per pelajaran)
- Latihan Bunpou + Kotoba digabung menjadi satu subdeck `Pelajaran XX::Latihan`; subdeck `Latihan (Bunpou)` dan `Latihan (Kotoba)` dihapus.
- Chip membedakan jenis: `Latihan Bunpou` / `Latihan Kotoba`; tag `latihan-bunpou` / `latihan-kotoba` tetap ada untuk filtered deck.
- Struktur per pelajaran: Grammar, Kosakata, Latihan, Simulasi JLPT. Deck rows 62 → 52 (51 + Default). Jumlah tetap 1.692 note / 2.449 kartu / 55 CSV; checks 11/11 PASS.

### Changed — 2026-12-26 (Pattern plus signs)
- Judul pola grammar kini memakai tanda `+` di antara komponen berpola: contoh `[Kata Benda (waktu)] に [Kata Kerja]` → `[Kata Benda (waktu)] + に + [Kata Kerja]`; berlaku di kartu Pola (depan & belakang) dan Meta Latihan (Bunpou). Alternatif `／` dipisah per segmen; teks penjelasan Latin (`dan lain-lain`, `(kalimat tanya)`, `yang berfungsi…`) tidak diberi `+`. Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (Grammar separators)
- Pola rule text: garis pemisah pendek `<hr class="rule-sep">` (38% lebar, warna aksen, centered) ditambahkan antar sub-poin bernomor (`1)`, `2)`, …) — 10 kartu Pola terdampak. Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (Latihan: pure question front)
- Latihan (Bunpou): judul pola (`Meta`) dihapus dari sisi depan — hanya tampil di belakang; depan kini murni kalimat rumpang.
- Latihan (Kotoba): bacaan kana yang muncul di catatan arti (mis. `なんさい`, `あの ひと`, `しゃいん`) di-mask jadi `…` pada prompt depan (`mask_answer_text`), sehingga jawaban tidak terlihat; `check.py` C11 memverifikasi 0 kebocoran (whitespace-insensitive) dan C7 memverifikasi `{{Meta}}` tidak ada di qfmt Latihan.
- Rebuild + checks 11/11 PASS; tetap 1.692 note / 2.449 kartu.

### Changed — 2026-12-26 (Latihan button placement)
- Latihan type-in: tombol **Periksa** dipindah ke bawah kolom input (`.typebox` jadi kolom vertikal, input & tombol selebar 480px, centered). Rebuild + checks 11/11 PASS.

### Changed — 2026-12-26 (CR-6: click-to-reveal furigana)
- Furigana now hidden by default; clicking any kanji (`<ruby>`) toggles its furigana on/off. Implemented via `FURIGANA_JS` + `.furi-hidden`/`.show-rt` CSS applied to every template (all decks, front & back). Without JS, furigana still show. JS syntax checked with `node --check`; checks 11/11 PASS.

### Changed — 2026-12-26 (CR-5: Latihan per pelajaran)
- Deck `Latihan` di root dihapus; tiap `Pelajaran XX` kini berisi: `Grammar`, `Kosakata`, `Latihan (Bunpou)`, `Latihan (Kotoba)`, `Simulasi JLPT`.
- Note Latihan Kosakata → `Pelajaran XX::Latihan (Kotoba)` (tag `latihan-kotoba`); Latihan Grammar → `Pelajaran XX::Latihan (Bunpou)` (tag `latihan-bunpou`).
- Tetap 1.692 note / 2.449 kartu / 55 CSV; deck rows 65 → 62 (61 + Default); `check.py` C7/C11 diperbarui; 11/11 PASS.

### Changed — 2026-12-26 (CR-3/CR-4: deck purposes, theme, type-in)
- **Deck purposes clarified (CR-3):** `Grammar` = Pola theory only (66); the 61 cloze cards (`rumpang` model) removed from Grammar and delivered as type-in `Latihan::Grammar::Pelajaran 01..10` (61). New `Latihan::Kosakata::Pelajaran 01..10` (746 type-in vocab). New model `Minna Latihan (Type-in)` with `src/typein.js` normalization accepting hiragana, katakana, romaji; Periksa/Enter feedback.
- **Simulasi JLPT:** options A–D are now clickable buttons (`__jlptPick`), instant green/red feedback, disabled after pick; Show Answer still reveals explanation. All kanji carry ruby.
- **Light & dark mode** variables + selectors (`.nightMode`, `.night_mode`, `body.nightMode`, etc.).
- **Category accents:** Kosakata terracotta, Grammar teal, JLPT indigo, Latihan plum; centered `.mn` panel with top accent bar and per-category dark variants.
- **Furigana:** size 0.55em → 0.45em, lifted `top:-.25em` for a gap above kanji (all decks).
- **Grammar brackets:** role labels in Pola titles/rules/tables now `[Kata Benda₁]`, `[Kata Benda₂]`, `[Kata Kerja]`, `[Kata Sifat]`, `[tempat]`, etc.
- **Totals:** 1.692 notes / 2.449 cards; 65 deck rows; 55 CSV files (rumpang CSVs removed; latihan_kosakata & latihan_grammar CSVs added). Checks expanded to C11 → 11/11 PASS.

### Changed — 2026-12-26 (JLPT furigana + cloze fixes)
- All 40 Simulasi JLPT items: inline furigana added to every kanji in `src/content_jlpt.py` (question, options, answer text, full sentence); `check.py` C9 now enforces kanji-in-ruby for JLPT, rumpang and pola fields.
- Fixed 3 Rumpang blanks that split furigana (`L04-1` 何時(なんじ), `L05-3` switched to タクシーで 来ました, `L06-3` 何(なに)); fixed bare 分 in Pola L04-1 rule (render-time furigana ふん). Checks 10/10 PASS.

### Changed — 2026-12-26 (UI polish)
- Card CSS redesigned in `src/build.py` (applies to all 5 models): fully centered layout, warm paper palette, pill chips, rounded answer panels, dashed blank pill, option cards, gradient answer divider, compact tables/examples; light + dark (`.nightMode`/`.night_mode`) variable themes. Templates unchanged; apkg rebuilt, checks 10/10 PASS.

### Added — 2026-12-26 (M1–M3 build)
- `src/parse_md.py`: parses 10 lessons → `data/lessons-XX.json` (779 vocab rows, 66 grammar sections, 151 numbered examples, 0 unhandled tables) with furigana→ruby alignment.
- `src/content_en.py` (779 derived English glosses), `src/content_cloze.py` (61 cloze specs + explanations), `src/content_jlpt.py` (40 derived N5-style simulation items).
- `src/build.py`: genanki models (Kosakata 2 arah, Kosakata JP→ID, Grammar Pola, Grammar Rumpang, JLPT Simulasi) → `export/minna-1-10.apkg` (946 notes, 1.703 cards) + 44 CSV files + `data/notes.json`, `data/manifest.json`, `data/coverage.json`.
- `src/check.py`: C1–C10 verification → `checks/latest.json` (10/10 PASS).
- `README.md`: import guide, deck overview, regeneration steps, notes (one-way cards, CR-1, derived tags).
- `DESIGN.md` one-way note type + build result; `CRITERIA.md` CR-1 exception wording + latest run; `ARCHITECTURE.md` resolved decisions + artefact map.

### Fixed — 2026-12-26 (M0 crosscheck)
- Pel. 5 md-errors: `Perusahan-perusahan` → `Perusahaan-perusahaan`; `pembentukkan` → `pembentukan`.
- 24 book typos/misprints corrected in `source/pelajaran-XX.md` (originals preserved in `source/original/`): Thailand ×2, Apakah itu kamus?, basement, barang elektronik, menunjukkan, lawan bicara, berkaitan, Los Angeles, di bagian, pekerjaan, buah-buahan, stapler, Terima kasih, partikel ×2, Negatif, baseball (…), melakukan, dengan cepat, tradisional, Tokyo Disneyland ×3.
- Left as printed: `Pramuniaga B: Berapa?` (Pel. 3, l.117) — documented in `CROSSCHECK.md`.
- `CROSSCHECK.md` filled: sign-off 10/10 lessons, 26 findings, refuted suspicions, non-material differences, internet secondary-source policy.

</details>
