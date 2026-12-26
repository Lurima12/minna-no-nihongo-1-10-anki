# Minna no Nihongo I (Pelajaran 1–10) — Anki Deck

Deck Anki untuk **Kosakata** dan **Bunpou (Grammar)** Pelajaran 1–10, disusun dari file Markdown pelajaran yang sudah di-crosscheck baris-per-baris terhadap scan PDF *Minna no Nihongo I: Terjemahan dan Keterangan Tata Bahasa* (edisi ke-2, bahasa Indonesia).

## File siap pakai

| File | Isi |
| --- | --- |
| `export/minna-1-10.apkg` | Paket Anki siap impor (**946 note · 1.703 kartu**) |
| `export/csv/*.csv` | 44 file CSV (header = nama field + Tags): `kosakata_all`, `pola_all`, `rumpang_all`, `jlpt_all`, plus per pelajaran `*_L01.csv … *_L10.csv` |
| `data/coverage.json`, `data/manifest.json` | Laporan cakupan dan manifest build |
| `checks/latest.json`, `checks/history.log` | Hasil verifikasi terakhir (10/10 lolos) |

## Cara impor

1. Buka Anki → **File → Import…** → pilih `export/minna-1-10.apkg`.
2. Biarkan opsi bawaan (deck & note type ikut file); klik **Import**.
3. Deck muncul sebagai `Minna no Nihongo I (1–10)` → `Pelajaran 01` … `Pelajaran 10` → masing-masing `Kosakata`, `Grammar`, `Simulasi JLPT`.
4. Impor ulang file yang sama akan memperbarui catatan lama (GUID stabil), bukan menggandakan.

## Isi deck

| Jenis | Jumlah note | Jumlah kartu | Keterangan |
| --- | ---: | ---: | --- |
| Kosakata dua arah (JP→ID dan ID→JP) | 757 | 1.514 | Kosakata inti, ungkapan 練習 C / 会話, tabel referensi; ada English gloss turunan di kedua sisi |
| Kosakata satu arah (JP→ID) | 22 | 22 | 20 marga Jepang (Pelajaran 2) + 2 item referensi dengan petunjuk ID yang sama (`たまご` telur, `毎日屋` pasar swalayan fiksi) |
| Grammar — Pola | 66 | 66 | 1 per bagian `IV. Keterangan Tata Bahasa`; depan: nama pola, belakang: aturan + tabel bentuk + contoh buku |
| Grammar — Rumpang | 61 | 61 | Isian rumpang dari contoh kalimat buku (1 per bagian yang punya contoh); 5 bagian tanpa contoh dibahas di `Grammar — Pola` (lihat catatan) |
| Simulasi JLPT | 40 | 40 | 4 soal pilihan ganda N5 per pelajaran (turunan, **bukan** soal JLPT asli) |
| **Total** | **946** | **1.703** | |

Rincian per pelajaran ada di `data/coverage.json` dan tabel di `PROGRESS.md`.

### Catatan penting

- **Furigana** setiap kanji memakai ruby HTML (`<ruby>漢字<rt>かんじ</rt></ruby>`), termasuk seluruh soal & opsi **Simulasi JLPT**; tanpa romaji.
- **English gloss** adalah terjemahan turunan (tag `derived-en`), karena sumber hanya berbahasa Indonesia.
- **Simulasi JLPT** adalah soal turunan (tag `derived`), disusun hanya dari kosakata/grammar sampai pelajaran terkait.
- **5 bagian grammar tanpa kartu Rumpang (CR-1):** Pelajaran 2 §7 `お～`, Pelajaran 3 §1 `ここ／そこ／あそこ…`, Pelajaran 3 §5 `Daftar こ／そ／あ／ど`, Pelajaran 6 §2 `Kata Benda を します`, Pelajaran 8 §1 `Kata Sifat` — buku tidak memberi contoh bernomor untuk bagian-bagian ini; penjelasan + tabelnya tetap ada di kartu `Grammar — Pola`.
- **Sumber:** `source/pelajaran-01..10.md` (sudah dikoreksi). Naskah asli sebelum koreksi disimpan di `source/original/` dengan checksum `source/original/SHA256SUMS`; semua koreksi tercatat di `CROSSCHECK.md` (26 temuan: 2 salah ketik md + 24 salah cetak buku; 1 dibiarkan sesuai buku).
- Buku sumber berhak cipta; deck ini untuk belajar pribadi, jangan disebarkan luaskan.

## Regenerasi

```bash
cd minna-1-10-anki
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python src/parse_md.py     # source/*.md -> data/lessons-XX.json
.venv/bin/python src/build.py        # data -> data/notes.json, export/csv, export/minna-1-10.apkg
.venv/bin/python src/check.py        # verifikasi CRITERIA.md -> checks/latest.json
```

- `src/content_en.py` — English gloss per pelajaran (urutan sama dengan `data/lessons-XX.json` → `vocab`).
- `src/content_cloze.py` — definisi blank rumpang per bagian grammar.
- `src/content_jlpt.py` — bank soal simulasi JLPT.
- `src/parse_md.py` — parser tabel & grammar + konversi furigana ke ruby.
- `src/build.py` — perakit note, CSV, `.apkg` (genanki), manifest.
- `src/check.py` — 10 pemeriksaan C1–C10.

## Dokumentasi proyek

`AGENTS.md` (aturan kerja) · `DESIGN.md` (spesifikasi deck) · `CRITERIA.md` (kriteria & hasil) · `ARCHITECTURE.md` (arsitektur & keputusan) · `CROSSCHECK.md` (hasil crosscheck PDF) · `PROGRESS.md` (status & log verifikasi) · `CHANGELOG.md`.
