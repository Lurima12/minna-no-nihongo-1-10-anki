# Minna no Nihongo I (Pelajaran 1–10) — Anki Deck

Deck Anki untuk **Kosakata**, **Bunpou (Grammar)**, **Latihan type-in**, dan **Simulasi JLPT** Pelajaran 1–10, disusun dari file Markdown pelajaran yang sudah di-crosscheck baris-per-baris terhadap scan PDF *Minna no Nihongo I: Terjemahan dan Keterangan Tata Bahasa* (edisi ke-2, bahasa Indonesia).

## File siap pakai

| File | Isi |
| --- | --- |
| `export/minna-1-10.apkg` | Paket Anki siap impor (**1.732 note · 2.489 kartu**) |
| `export/csv/*.csv` | 55 CSV (header = nama field + Tags): `kosakata`, `pola`, `jlpt`, `latihan_kosakata`, `latihan_grammar` — masing-masing `*_all.csv` + `*_L01..L10.csv` |
| `data/coverage.json`, `data/manifest.json` | Laporan cakupan & manifest build |
| `checks/latest.json`, `checks/history.log` | Hasil verifikasi terakhir (11/11 lolos) |

## Cara impor

1. Buka Anki → **File → Import…** → pilih `export/minna-1-10.apkg`.
2. Biarkan opsi bawaan; klik **Import**.
3. Impor ulang file yang sama memperbarui catatan lama (GUID stabil), bukan menggandakan. Jika sebelumnya sudah impor versi lama, hapus deck lama dulu agar tipe kartu & CSS ikut terbarui.
4. Untuk Latihan type-in (parent `Latihan` = campur Bunpo + Kotoba; pilih subdeck `Bunpo`/`Kotoba` untuk fokus): ketik jawaban (hiragana / katakana / romaji) lalu tekan **Tampilkan Jawaban** untuk melihat kunci + penjelasan. Untuk Simulasi JLPT: opsi A–D bisa diklik langsung.

## Struktur & isi deck

```
Minna no Nihongo I (Pelajaran 1 - 10)
└── Pelajaran 01 … Pelajaran 10
    ├── Grammar            → penjelasan/teori pola tata bahasa saja (Pola)
    ├── Kosakata           → menghafal daftar kosakata (dua arah JP↔ID + English)
    ├── Latihan            → parent (0 kartu langsung) → klik = campur Bunpo + Kotoba
    │   ├── Bunpo          → type-in isi rumpang ［ ］
    │   └── Kotoba         → type-in arti → ketik kata Jepang
    └── Simulasi JLPT      → pilihan ganda standar JLPT (opsi A–D bisa diklik)
```

| Jenis | Note | Kartu | Keterangan |
| --- | ---: | ---: | --- |
| Kosakata dua arah | 757 | 1.514 | JP→ID dan ID→JP; English gloss turunan (`derived-en`) di kedua sisi |
| Kosakata satu arah | 22 | 22 | 20 marga Jepang (Pel. 2) + `たまご`, `毎日屋` (petunjuk ID sama) — hanya JP→ID |
| Grammar — Pola | 66 | 66 | Subdeck `Pelajaran XX::Grammar`; 1 per bagian `IV. Keterangan Tata Bahasa`; label peran ditulis dalam kurung siku: `[Kata Benda₁] は [Kata Benda₂] です` |
| Simulasi JLPT | 80 | 80 | 8 soal/pelajaran: **4 Isian** (rumpang), **1 Yomi** (kanji tebal → pilih hiragana), **1 Hyoki** (hiragana tebal → pilih kanji), **2 Bunpou 2 ★** (susun kalimat / soal bintang); semua opsi bisa diklik; kanji berfurigana (pilihan kanji Hyoki sengaja tanpa furigana); turunan, bukan soal asli |
| Latihan — Kotoba (type-in) | 746 | 746 | Subdeck `Pelajaran XX::Latihan::Kotoba` (tag `latihan-kotoba`, chip `Latihan Kotoba`); arti (ID + EN) → ketik kata Jepang; jawaban hiragana, katakana, atau romaji |
| Latihan — Bunpo (type-in) | 61 | 61 | Subdeck `Pelajaran XX::Latihan::Bunpo` (tag `latihan-bunpo`, chip `Latihan Bunpo`); kalimat contoh buku dengan rumpang ［ ］; jawaban hiragana/katakana/romaji |
| **Total** | **1.732** | **2.489** | |

### Tampilan

- **Mode terang & gelap** (dukungan kelas `nightMode`, `night_mode`, `night-mode`)
- **Warna aksen per kategori:** Kosakata = terakota, Grammar = teal, Simulasi JLPT = indigo, Latihan = plum; panel kartu terpusat (centered) dengan garis aksen atas
- **Furigana klik:** tersembunyi secara default; klik kanji (elemen `<ruby>`) untuk memunculkan/menyembunyikan furigana-nya. Ukuran ruby `0.45em` dengan jarak di atas kanji; jawaban rumpang/blank bergaya dashed; opsi JLPT berupa tombol

### Catatan penting

- **Furigana** setiap kanji memakai ruby HTML (termasuk seluruh soal & opsi Simulasi JLPT) dan **muncul saat kanji diklik** (default tersembunyi); tanpa romaji di konten Jepang. Jika JavaScript tidak tersedia, furigana tampil biasa.
- **English gloss** dan **Simulasi JLPT** adalah konten turunan (tag `derived-en` / `derived`).
- **5 bagian grammar tanpa Latihan type-in (CR-1):** Pelajaran 2 §7 `お～`, Pelajaran 3 §1, Pelajaran 3 §5, Pelajaran 6 §2, Pelajaran 8 §1 — buku tidak memberi contoh bernomor; bagian ini tetap punya kartu Pola (teori).
- **Sumber:** `source/pelajaran-01..10.md` (sudah dikoreksi). Naskah asli di `source/original/` + `SHA256SUMS`; 26 koreksi tercatat di `CROSSCHECK.md` (2 typo md + 24 typo buku; 1 dibiarkan sesuai buku).
- Buku sumber berhak cipta; deck ini untuk belajar pribadi, jangan disebarluaskan.

## Regenerasi

```bash
cd minna-1-10-anki
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python src/parse_md.py     # source/*.md -> data/lessons-XX.json
.venv/bin/python src/build.py        # data -> notes.json, CSV, export/minna-1-10.apkg
.venv/bin/python src/check.py        # verifikasi CRITERIA.md -> checks/latest.json (11/11)
```

- `src/content_en.py` — English gloss (urutan = `data/lessons-XX.json` → `vocab`).
- `src/content_cloze.py` — definisi blank untuk Latihan Grammar.
- `src/content_jlpt.py` — bank soal Simulasi JLPT tipe Isian (kanji berfurigana).
- `src/content_jlpt_variants.py` — bank soal Yomi, Hyoki, dan Bunpou 2 ★ (soal bintang).
- Kartu Latihan type-in memakai field native Anki `{{type:Typed}}` (`#typeans`) agar keyboard HP (AnkiDroid/AnkiMobile) muncul otomatis. Ketik jawaban (hiragana/katakana/romaji) lalu tekan **Tampilkan Jawaban** untuk melihat kunci + penjelasan — tanpa tombol Periksa.
- `src/typein.js` — normalisasi jawaban type-in (hiragana/katakana/romaji → hiragana) yang disematkan ke kartu Latihan.
- `src/parse_md.py` — parser tabel & grammar + konversi furigana ke ruby.
- `src/build.py` — perakit note, CSV, `.apkg` (genanki), CSS/tema, kurung siku placeholder, opsi JLPT klik-able.
- `src/check.py` — 11 pemeriksaan C1–C11.

## Dokumentasi proyek

`AGENTS.md` · `DESIGN.md` · `CRITERIA.md` · `ARCHITECTURE.md` · `CROSSCHECK.md` · `PROGRESS.md` · `CHANGELOG.md`.
