# DESIGN.md — What the learner receives

## Goal

An Anki deck for **Minna no Nihongo I Lessons 1–10**, sourced from `source/pelajaran-01..10.md` after a full crosscheck against the uploaded PDF scan of *Minna no Nihongo I: Terjemahan dan Keterangan Tata Bahasa* (2nd ed., Indonesian). Four clearly separated learner purposes:

| Deck | Purpose |
| --- | --- |
| **Kosakata** | menghafal daftar kosakata (dua arah JP↔ID, + English gloss) |
| **Grammar** | penjelasan / teori tata bahasa saja (kartu Pola) |
| **Latihan** | melatih Grammar & Kosakata lewat **type-in**: menulis ulang kata (kosakata) atau mengisi kekosongan ［ ］ (grammar); jawaban diterima dalam hiragana, katakana, atau romaji |
| **Simulasi JLPT** | latihan pilihan ganda standar JLPT N5; opsi A–D bisa diklik; turunan, bukan soal asli |

## Principles

1. **Source fidelity first** — card text is the book's text, not a paraphrase.
2. **One deck, one job** — theory lives in Grammar, memorising in Kosakata, active production in Latihan, exam-style MCQ in Simulasi JLPT.
3. **Practice by typing and clicking** — Latihan uses a text input with kana/romaji normalization; JLPT uses clickable buttons with instant right/wrong feedback.
4. **Stepwise by lesson** — every deck branch has subdecks `Pelajaran 01 … 10`.
5. **Readable and pretty** — centered panel, per-category accent colour, light + dark mode, small ruby with a clear gap above kanji.

## Observed references (verified)

| Item | Value | Label |
| --- | --- | --- |
| Source md | 10 files, `source/pelajaran-01..10.md` (corrected; originals in `source/original/`) | verified |
| PDF scan | 205 pp.; print page = PDF page − 22; L1 PDF 32–37 … L10 PDF 86–91 | verified |
| Source language | Japanese + Indonesian | verified |
| English gloss | 779 agent translations, tag `derived-en` | derived |
| JLPT simulation | 40 agent-authored N5-style items, tag `derived` | derived |

## Deck tree

```
Minna no Nihongo I (Pelajaran 1 - 10)
└── Pelajaran 01 … Pelajaran 10
    ├── Grammar            (Pola: teori/penjelasan tata bahasa)
    ├── Kosakata           (vocab, expressions, reference tables)
    ├── Latihan            (parent; klik = campur Bunpou + Kotoba)
    │   ├── Bunpou          (type-in: isi rumpang ［ ］)
    │   └── Kotoba         (type-in: arti → kata Jepang)
    └── Simulasi JLPT      (clickable multiple-choice)
```

Tags on every note: `pelajaran-XX`, plus `kosakata`/`ungkapan`/`referensi` (vocab), `grammar`/`pola` (Pola), `jlpt`+`derived` (JLPT), `latihan`+`latihan-bunpou`/`latihan-kotoba` (Latihan); `derived-en` where the English gloss appears.

## Card types

| Note type | Cards | Front | Back |
| --- | ---: | --- | --- |
| **Kosakata 2 arah** (`Minna Kosakata (2 arah)`) | 2 (JP→ID, ID→JP) | JP→ID: Term ber-ruby; ID→JP: MeaningID (+ Hint) + English | Reading, meaning, English, note |
| **Kosakata 1 arah** (`Minna Kosakata (JP → ID)`) | 1 | Term ber-ruby | Reading, meaning, English, note. Dipakai 22 note: 20 marga Jepang (Pel. 2) + `たまご`, `毎日屋` (petunjuk ID sama) |
| **Grammar — Pola** | 1 | Chip `Pelajaran XX · Pola N` + judul pola dengan singkatan peran (`[KB₁] + は + [KB₂] + です`) + footnote singkatan + prompt | Aturan (teks buku + singkatan peran), tabel bentuk, 2 contoh, catatan |
| **Simulasi JLPT** | 1 | Chip indigo `Pelajaran XX · Simulasi JLPT · Varian`; varian: `Bun no Bunpou 1` (rumpang), `Yomi` (kanji tebal → hiragana), `Hyoki` (hiragana tebal → kanji), `Bun no Bunpou 2` (4 rumpang; ？ bisa di posisi 1–4 sesuai `star` item); soal ber-ruby, 4 tombol opsi A–D (klik → hijau/merah + feedback) | Jawaban + kalimat lengkap + pembahasan |
| **Latihan (Type-in)** — Kotoba | 1 | Chip plum `Pelajaran XX · Latihan Kotoba`, arti ID (+ Hint) + English (bacaan kana di catatan arti di-mask `…`), kotak input native `{{type:Typed}}` (tanpa tombol Periksa) | Detail kata ber-ruby, reading, arti, English, catatan |
| **Latihan (Type-in)** — Bunpou | 1 | Chip `Pelajaran XX · Latihan Bunpou`, kalimat buku dengan ［ ］ (tanpa judul pola — judul `Meta` hanya di belakang), kotak input native `{{type:Typed}}` (tanpa tombol Periksa) | Judul pola, kalimat lengkap dengan jawaban disorot, terjemahan, pembahasan |

### Type-in rules (Latihan)

- Input memakai field type-in **native Anki** `{{type:Typed}}` (`<input id="typeans">`) — di AnkiDroid/AnkiMobile keyboard muncul otomatis seperti deck WaniKani. Tidak ada tombol Periksa; jawaban dicek saat menekan **Tampilkan Jawaban** (sisi belakang menampilkan kunci kana/kanji ber-ruby + arti/pembahasan).
- Pengguna bebas mengetik hiragana, katakana, atau romaji; sisi belakang menampilkan bacaan kana yang benar sehingga bisa dinilai sendiri (Again/Hard/Good/Easy).
- Latihan (Kotoba) 746 dari 757 note dua arah (yang punya bacaan kana bersih; 11 dilewati karena kanoniknya mengandung Latin/angka, mis. `IMC`, `CD`, `ATM`). Latihan (Bunpou) 61 (semua bagian yang punya contoh bernomor; 5 bagian CR-1 tanpa contoh tidak punya Latihan).
- Prompt Kotoba: bacaan kana yang muncul di catatan arti di-mask `…` (`mask_answer_text`), jadi jawaban tidak bocor; prompt Bunpou tidak menampilkan judul pola (`Meta` hanya di belakang).
- Field `Accepted` (JSON kana ternormalisasi) dan `src/typein.js` tetap disimpan sebagai data referensi (tidak dijalankan di kartu).

### JLPT clickable options

- Setiap opsi adalah `<button class="opt" data-letter="A|B|C|D" onclick="window.__jlptPick(this)">`; JS membandingkan dengan field `Answer` tersembunyi, menandai benar (hijau) / salah (merah), menonaktifkan tombol, menampilkan feedback. "Tampilkan Jawaban" Anki tetap membuka pembahasan.
- Semua kanji di soal, opsi, jawaban, dan kalimat lengkap ber-ruby.

### Grammar presentation

- **Tanda `+` pada judul pola:** komponen berpola dipisah `+` (mis. `[Kata Benda (waktu)] + に + [Kata Kerja]`, `[Kata Benda₁] + は + [Kata Benda₂] + です`); alternatif `／` diformat per segmen; teks Latin seperti `dan lain-lain` / `(kalimat tanya)` tidak diberi `+`.
- **Singkatan peran + footnote:** `Kata Benda` → `KB`, `Kata Sifat` → `KS`, `Kata Kerja` → `KK` (+ `KK Transitif`), `Kata Tanya` → `KT`, `Kata Keterangan` → `KKet` (+ `KKet Bilangan`), `Kata Bantu Bilangan` → `KBil`, dengan subskrip/keterangan dipertahankan (mis. `[KB₁]`, `[KB (waktu)]`, `[KB₂ (posisi)]`); `tempat`/`Tempat` tetap `[tempat]`/`[Tempat]`. Di bawah judul pola ditampilkan footnote kecil `.abbr-legend` yang menjelaskan singkatan yang dipakai (mis. `KB = Kata Benda · KS = Kata Sifat`). Diterapkan di judul Pola, judul di Latihan Bunpou (Meta), paragraf aturan, catatan, dan sel tabel; **tidak** pada kalimat contoh asli.
- **Furigana (CR-6):** ruby HTML; `rt` 0.45em digeser ke atas (`top:-.25em`). **Default tersembunyi:** JS menambahkan kelas `furi-hidden` ke `.mn` (CSS `ruby rt { visibility:hidden; opacity:0 }`), klik pada `<ruby>` men-toggle kelas `show-rt` sehingga furigana muncul/hilang. Tanpa JS, furigana tetap tampil (progressive enhancement).
- **Warna aksen kategori:** Kosakata terakota `#b4532a`, Grammar teal `#1f6b66`, Simulasi JLPT indigo `#4946a5`, Latihan plum `#973c72` (versi gelap: `#f2a36f`, `#7fd4cb`, `#aaa6ff`, `#f09ac8`). Tiap kartu dibungkus panel `.mn` dengan garis aksen atas, sudut membulat, dan latar panel.
- **Mode terang/gelap mengikuti aplikasi:** latar `.card` memakai `var(--canvas, var(--bg))` (warna kanvas Anki), panel `.mn` memakai `--panel` terang/gelap; deteksi kelas `nightMode`/`night_mode`/`night-mode`/`data-bs-theme=dark` + penanda JS `html.mn-dark`. CSS responsif `@media (max-width:560px)` & `(max-width:380px)`, `overflow-wrap:anywhere`, tabel `overflow-x:auto`.

## Scope of Kosakata notes

Semua baris pada: `## I. Kosa Kata` (tabel utama + katakana), `### 練習 C`, `### 会話`, tabel kata/tanah/negara tambahan, dan seluruh `## III. Kata-Kata Referensi dan Informasi` (negara/bahasa, marga, salam, toserba, telepon/alamat, hari libur, makanan, warna/rasa, keluarga, musik/film/olahraga, ruangan rumah). Total 779 baris → 779 note.

## Build result (2026-12-26)

- **1.732 note → 2.489 kartu**: Kosakata 779 (757 dua arah = 1.514 kartu; 22 satu arah = 22 kartu), Grammar Pola 66, Simulasi JLPT 80 (per pelajaran 4 Bun no Bunpou 1 + 1 Yomi + 1 Hyoki + 2 Bun no Bunpou 2), Latihan Kosakata 746, Latihan Grammar 61.
- **Deck (CR-8, menggantikan CR-7):** 1 root + 10 Pelajaran + per pelajaran 6 baris (`Grammar`, `Kosakata`, `Latihan`, `Latihan::Bunpou`, `Latihan::Kotoba`, `Simulasi JLPT`) = 71 deck (+ Anki Default = 72 baris di DB). CSV 55 file. `Latihan` adalah parent tanpa kartu langsung; `Latihan::Bunpou` = note `latihan_grammar` (tag `latihan-bunpou`, chip `Latihan Bunpou`); `Latihan::Kotoba` = note `latihan_kosakata` (tag `latihan-kotoba`, chip `Latihan Kotoba`).
- **CR-1:** 5 bagian tanpa contoh bernomor (L2 §7, L3 §1, L3 §5, L6 §2, L8 §1) tidak punya Latihan Grammar; hanya Pola.
- **CR-2:** Simulasi JLPT tetap subdeck sendiri per pelajaran.
- **CR-9 (2026-12-26):** variasi soal Simulasi JLPT ditambah: **Yomi** (1/pelajaran), **Hyoki** (1/pelajaran), **Bun no Bunpou 2** (2/pelajaran). Total 8 soal/pelajaran, 80 soal. Pilihan kanji pada soal Hyoki sengaja tanpa furigana (kalau diberi furigana jawabannya bocor); kanji target pada Yomi/Hyoki ditandai garis bawah aksen (`.q-target`).
- **CR-3 (2026-12-26):** klarifikasi user — deck Grammar hanya penjelasan/teori; kartu isian (rumpang) dipindah seluruhnya ke Latihan Grammar sebagai type-in; tipe `Grammar — Rumpang` dihapus dari deck Grammar.
- **CR-4:** opsi JLPT bisa diklik; mode terang/gelap; warna aksen per kategori; furigana lebih kecil + berjarak; kurung siku peran di Grammar; deck Latihan type-in.
- **CR-6 (2026-12-26):** mekanisme furigana: default tidak tampil; klik kanji → furigana muncul (toggle). Diterapkan ke semua template (semua deck) lewat `FURIGANA_JS` di `build.py`.
- **CR-8 (2026-12-26):** user memilih kompromi — parent `Latihan` dengan dua subdeck anak `Bunpou` & `Kotoba` per pelajaran (klik `Latihan` = campur, klik anak = fokus).
- **CR-7 (2026-12-26):** (digantikan CR-8) klarifikasi user — Latihan Bunpou + Kotoba digabung menjadi SATU subdeck `Latihan` per pelajaran (bukan global, bukan dua subdeck terpisah). Tag `latihan-bunpou`/`latihan-kotoba` dipertahankan untuk filtered deck; chip menandai jenisnya.
- **CR-5 (2026-12-26):** (digantikan CR-7) Latihan masuk ke tiap deck pelajaran: `Pelajaran XX::Latihan (Bunpou)` (61 type-in grammar) dan `Pelajaran XX::Latihan (Kotoba)` (746 type-in kosakata); cabang `Latihan` di root dihapus. Nama pelajaran tetap `Pelajaran 01 … 10` (zero-padded) agar urutan rapi.

## Acceptance checklist

- [x] R1 deck tree as above: each `Pelajaran XX` has Grammar, Kosakata, Latihan::{Bunpou, Kotoba}, Simulasi JLPT
- [x] R2 two-way vocab with ID + EN; 22 one-way notes for shared clues
- [x] R3 coverage 779/779 parsed rows
- [x] R4 expressions present (tag `ungkapan`)
- [x] R5 Grammar deck = Pola theory only (66); Latihan Grammar = type-in blanks (61) for every section with source examples
- [x] R6 8 clickable JLPT simulation items per lesson (4 Bun no Bunpou 1 + 1 Yomi + 1 Hyoki + 2 Bun no Bunpou 2 = 80), explained, `derived`
- [x] R7 no romaji in Japanese content, furigana on all kanji, Indonesian base
- [x] R8 CSV exports mirror notes (55 files, 5 groups)
- [x] R9 stable GUIDs
- [x] R10 apkg opens structurally; centered theme, accent per category, light+dark, ruby spacing/size
- [x] R11 Latihan type-in memakai `{{type:Typed}}` native (keyboard HP jalan), prompt murni, tanpa tombol Periksa; jawaban di sisi belakang
