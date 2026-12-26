"""Cloze (Rumpang) definitions: one per grammar section that has at least one
numbered example in the book (61 of 66; CR-1 exceptions: L2 §7, L3 §1, L3 §5,
L6 §2, L8 §1 carry no example sentence in the source).

sec   = grammar section number (1-based as printed in the md)
ex    = 0-based index of the numbered example inside that section
blank = exact substring (as written in md, furigana included) to hide
exp   = Indonesian explanation shown on the back
"""

CLOZE = {
1: [
 dict(sec=1, ex=0, blank="は", exp="Partikel は menandai topik kalimat; dibaca わ."),
 dict(sec=2, ex=0, blank="じゃ(では) ありません", exp="じゃ(では) ありません adalah bentuk negatif sopan dari です (では dipakai dalam bahasa resmi/tulis)."),
 dict(sec=3, ex=1, blank="か", exp="Partikel か di akhir kalimat mengubah kalimat menjadi pertanyaan."),
 dict(sec=4, ex=0, blank="も", exp="も dipakai bila predikatnya sama dengan predikat sebelumnya ('juga')."),
 dict(sec=5, ex=0, blank="の", exp="の menghubungkan Kata Benda₁ yang menerangkan Kata Benda₂ (di sini: afiliasi)."),
 dict(sec=6, ex=0, blank="さん", exp="さん dipakai di belakang nama orang lain untuk kesopanan; tidak untuk nama sendiri."),
],
2: [
 dict(sec=1, ex=0, blank="それ", exp="それ menunjuk benda yang dekat dengan lawan bicara; これ dekat pembicara, あれ jauh dari keduanya."),
 dict(sec=2, ex=0, blank="この", exp="この/その/あの dipakai di depan kata benda (この 本 = buku ini)."),
 dict(sec=3, ex=0, blank="そう", exp="Jawaban positif: はい、そうです. Jawaban negatif lazimnya ちがいます atau menyebut jawaban yang benar, bukan そう."),
 dict(sec=4, ex=0, blank="か", exp="Pola ～か、～か menawarkan pilihan; jawaban langsung menyebut pilihan, tanpa はい/いいえ."),
 dict(sec=5, ex=1, blank="の", exp="の menghubungkan pemilik dengan benda miliknya (わたしの 本 = buku saya)."),
 dict(sec=6, ex=0, blank="の", exp="の menggantikan kata benda yang sudah disebut sebelumnya (さとうさんの かばん → さとうさんのです); tidak dipakai untuk menggantikan orang."),
 dict(sec=8, ex=0, blank="そうですか", exp="そうですか dengan intonasi menurun = 'oh, begitu' setelah mendapat informasi baru."),
],
3: [
 dict(sec=2, ex=0, blank="あそこ", exp="Pola Kata Benda は tempat です menyatakan tempat keberadaan; あそこ = jauh dari pembicara dan lawan bicara."),
 dict(sec=3, ex=0, blank="どこ", exp="どこ menanyakan tempat; どちら lebih sopan dan juga dipakai untuk nama organisasi/perusahaan."),
 dict(sec=4, ex=0, blank="どこの", exp="どこの menanyakan asal pembuat (negara/perusahaan) untuk produk."),
 dict(sec=6, ex=0, blank="[お]", exp="Prefiks お pada hal yang berkaitan dengan lawan bicara/orang ketiga menyatakan rasa hormat."),
],
4: [
 dict(sec=1, ex=0, blank="何時(なんじ)", exp="なんじ menanyakan pukul; ～時 dan ～分 adalah kata bantu bilangan waktu."),
 dict(sec=2, ex=0, blank="します", exp="Bentuk ます = positif non-lampau (kebiasaan sekarang/masa depan). Bentuk lain: ません, ました, ませんでした."),
 dict(sec=3, ex=0, blank="に", exp="Partikel に dibubuhkan setelah kata benda waktu (6時半に) untuk menunjuk waktu aksi."),
 dict(sec=4, ex=0, blank="から", exp="から = titik awal, まで = titik akhir (waktu atau tempat)."),
 dict(sec=5, ex=0, blank="と", exp="と menyambung kata benda setaraf ('dan')."),
 dict(sec=6, ex=0, blank="ね", exp="ね di akhir kalimat mengharapkan persetujuan/penegasan dari lawan bicara."),
],
5: [
 dict(sec=1, ex=0, blank="へ", exp="Partikel へ (dibaca え) menunjukkan arah perpindahan dengan 行きます/来ます/帰ります."),
 dict(sec=2, ex=0, blank="も", exp="Kata tanya + も + kata kerja negatif = penyangkalan total (どこへも 行きません = tidak pergi ke mana-mana)."),
 dict(sec=3, ex=1, blank="で", exp="Partikel で menunjukkan sarana/kendaraan; あるいて tidak memakai で."),
 dict(sec=4, ex=0, blank="と", exp="Partikel と menunjukkan melakukan sesuatu bersama orang lain; untuk sendirian dipakai ひとりで."),
 dict(sec=5, ex=0, blank="いつ", exp="いつ menanyakan waktu dan tidak dapat dibubuhi partikel に."),
 dict(sec=6, ex=2, blank="よ", exp="よ memberitahukan hal yang belum diketahui lawan bicara atau menyampaikan pendapat pembicara."),
 dict(sec=7, ex=0, blank="ね", exp="ね di sini menyatakan persetujuan/sependapat dengan hal yang dikatakan lawan bicara."),
],
6: [
 dict(sec=1, ex=0, blank="を", exp="Partikel を menandai objek kata kerja transitif."),
 dict(sec=3, ex=0, blank="何(なに)", exp="何を しますか menanyakan hal yang dilakukan; bentuk lampau: 何を しましたか."),
 dict(sec=4, ex=0, blank="何(なん)", exp="なん dipakai sebelum kata berawalan baris た/だ/な dan sebelum kata bantu bilangan; selain itu なに."),
 dict(sec=5, ex=0, blank="で", exp="Partikel で menunjuk tempat terjadinya aksi."),
 dict(sec=6, ex=0, blank="ませんか", exp="Kata kerja ませんか = ajakan ('bagaimana kalau kita ...?'); lebih menghormati keinginan lawan bicara daripada ましょう."),
 dict(sec=7, ex=0, blank="ましょう", exp="Kata kerja ましょう = usulan/ajakan aktif ('mari ...')."),
 dict(sec=8, ex=0, blank="か", exp="か di akhir kalimat (intonasi tanya) menyatakan pembicara memahami informasi baru; sama seperti そうですか."),
],
7: [
 dict(sec=1, ex=0, blank="で", exp="Partikel で menunjukkan alat/sarana atau bahasa yang dipakai."),
 dict(sec=2, ex=0, blank="で", exp="Pola 「～」は ～語で 何ですか menanyakan padanan kata/kalimat dalam bahasa lain."),
 dict(sec=3, ex=0, blank="に", exp="Kata kerja memberi (あげます, かします, おしえます) memakai に untuk menandai penerima."),
 dict(sec=4, ex=0, blank="に", exp="Kata kerja menerima (もらいます, かります, ならいます) memakai に untuk menandai pemberi; から juga bisa, terutama untuk organisasi."),
 dict(sec=5, ex=0, blank="もう", exp="もう + kata kerja ました = sudah selesai. Jawaban negatif: いいえ、まだです. ませんでした tidak dipakai untuk 'belum'."),
 dict(sec=6, ex=0, blank="は", exp="Partikel dapat dihilangkan dalam percakapan bila hubungan kalimat sudah jelas."),
],
8: [
 dict(sec=2, ex=2, blank="じゃ(では) ありません", exp="Negatif kata sifat な: buang な lalu + じゃ(では) ありません. Negatif kata sifat い: ～い → ～くないです (いいです → よくないです)."),
 dict(sec=3, ex=0, blank="な", exp="Kata sifat な memakai な sebelum menerangkan kata benda (親切な 先生); kata sifat い langsung di depan kata benda."),
 dict(sec=4, ex=0, blank="が", exp="～が、～ menyambung dua hal yang bertentangan ('tetapi')."),
 dict(sec=5, ex=2, blank="あまり", exp="あまり + bentuk negatif = 'tidak begitu'; とても dipakai pada kalimat positif ('sangat')."),
 dict(sec=6, ex=0, blank="どう", exp="Kata Benda は どうですか menanyakan kesan/pendapat tentang hal yang dialami lawan bicara."),
 dict(sec=7, ex=0, blank="どんな", exp="どんな + kata benda menanyakan sifat/keadaan orang atau benda."),
 dict(sec=8, ex=0, blank="そうですね", exp="そうですね di sini menunjukkan pembicara sedang berpikir ('bagaimana ya...') sebelum menjawab."),
],
9: [
 dict(sec=1, ex=0, blank="が", exp="Kata kerja/sifat tertentu (あります, わかります, 好きです, 嫌いです, 上手です, 下手です) menandai objeknya dengan が."),
 dict(sec=2, ex=0, blank="どんな", exp="Pertanyaan どんな Kata Benda dapat dijawab dengan nama konkret (contoh: サッカーが 好きです)."),
 dict(sec=3, ex=2, blank="あまり", exp="あまり + negatif = tidak begitu; ぜんぜん + negatif = sama sekali tidak; よく/だいたい/すこし dipakai pada kalimat positif."),
 dict(sec=4, ex=0, blank="から", exp="～から、～ menyatakan sebab/alasan; から juga dapat diletakkan di akhir kalimat."),
 dict(sec=5, ex=0, blank="どうして", exp="どうして menanyakan alasan; jawabannya diakhiri から."),
],
10: [
 dict(sec=1, ex=0, blank="が", exp="あります (benda mati) dan います (makhluk hidup) menyatakan keberadaan; kata bendanya ditandai partikel が."),
 dict(sec=2, ex=0, blank="に", exp="Pola Tempat に Kata Benda が あります/います: partikel に menandai tempat keberadaan."),
 dict(sec=3, ex=0, blank="に", exp="Pola Kata Benda は tempat に あります/います menempatkan kata benda yang sudah dikenal sebagai topik di depan."),
 dict(sec=4, ex=0, blank="の", exp="Kata Benda₁ の Kata Benda₂ (posisi): の menghubungkan benda dengan posisi (うえ, した, となり, あいだ, dll.)."),
 dict(sec=5, ex=0, blank="や", exp="や menyebut beberapa hal yang mewakili (masih ada yang lain); など dapat ditambahkan di belakang."),
 dict(sec=6, ex=0, blank="アジアストアですか", exp="Dalam percakapan, lawan bicara sering mengulang inti pertanyaan (アジアストアですか) untuk menegaskan sebelum menjawab."),
],
}
