# v1.0.4 — Romaji di Latihan & Opsi JLPT Lebih Adil

Rilis ini merapikan dua hal: bantuan romaji pada kartu Latihan dan keadilan opsi Simulasi JLPT.

## Perubahan
- **Romaji di Latihan**: kartu `Latihan::Kotoba` dan `Latihan::Bunpou` kini menampilkan **Romaji** jawaban di sisi belakang (mis. `Romaji: kakarimasu`, `Romaji jawaban: yottsu`). Tanda baca Jepang dinormalisasi ke ASCII.
- **Simulasi JLPT tanpa bocoran visual**: opsi A–D diseragamkan sehingga jawaban benar tidak lagi "berbeda sendiri" (mis. satu-satunya opsi ber-kanji atau bertanda kurung). Opsi Hyoki L10 `ドア` diganti `机`.
- **Kunci jawaban seimbang A–D**: Bun no Bunpou 1 10× tiap huruf (tiap pelajaran A–D masing-masing sekali), Bun no Bunpou 2 5× tiap huruf, Yomi/Hyoki 2–3× tiap huruf.
- **Furigana penghitung angka** (`4(よっ)つ`) tampil benar sebagai ruby.
- Jumlah dan isi kartu tidak berubah: **1.732 catatan · 2.489 kartu**.

## Cara memperbarui
1. Unduh `minna-1-10.apkg` di bawah.
2. Impor ke Anki (GUID sama, progres belajar tetap).
3. Jika sebelumnya masih ada subdeck lama `Pelajaran NN::Latihan::Bunpo` (dari sebelum v1.0.2), hapus bila masih muncul.

**Pemeriksaan build:** 11/11 PASS.
