"""Derived JLPT-style simulation items (agent-authored, N5 level, tagged
`derived`). Not real past JLPT questions. 4 items per lesson = 40.

q    = Japanese prompt with the blank shown as ＿＿
opts = exactly 4 options (strings, unique)
ans  = 0-based index of the correct option
exp  = Indonesian explanation
ref  = grammar section number in the same lesson (or 'kosakata')
"""

JLPT = {
1: [
 dict(q="わたしは 会社員＿＿。", opts=["です", "じゃ", "か", "も"], ans=0, ref=1,
      exp="Kata benda + です membentuk predikat sopan: 会社員です = (saya) karyawan perusahaan."),
 dict(q="ミラーさんは 学生＿＿ ありません。", opts=["です", "では", "が", "を"], ans=1, ref=2,
      exp="Bentuk negatif です adalah じゃ(では) ありません → 学生じゃ(では) ありません."),
 dict(q="田中さんは 会社員です。佐藤さん＿＿ 会社員です。", opts=["も", "は", "の", "か"], ans=0, ref=4,
      exp="も berarti 'juga': predikatnya sama dengan kalimat sebelumnya."),
 dict(q="ミラーさんは IMC ＿＿ 社員です。", opts=["の", "も", "は", "か"], ans=0, ref=5,
      exp="の menghubungkan Kata Benda₁ (IMC) yang menerangkan Kata Benda₂ (社員): karyawan IMC."),
],
2: [
 dict(q="＿＿ 傘は だれのですか。", opts=["これ", "この", "ここ", "こちら"], ans=1, ref=2,
      exp="この dipakai langsung di depan kata benda (この 傘 = payung ini); これ berdiri sendiri tanpa kata benda."),
 dict(q="それは 辞書ですか。……いいえ、＿＿。", opts=["そうです", "ちがいます", "そうですか", "いいえです"], ans=1, ref=3,
      exp="Jawaban negatif untuk pertanyaan ya/tidak: いいえ、違(ちが)います ('bukan'). そう dipakai untuk jawaban positif."),
 dict(q="それは ＿＿ ですか。……カメラです。", opts=["何(なん)", "だれ", "どこ", "どれ"], ans=0, ref="kosakata",
      exp="何 (di sini dibaca なん) = 'apa', menanyakan nama benda."),
 dict(q="ミラーさんは IMC の 社員ですか。……はい、IMC の ＿＿ です。", opts=["社員", "の", "ひと", "もの"], ans=0, ref=6,
      exp="の tidak dipakai untuk menggantikan orang, jadi kata bendanya (社員) harus diulang."),
],
3: [
 dict(q="お手洗いは ＿＿ ですか。……あそこです。", opts=["どこ", "どれ", "だれ", "いつ"], ans=0, ref=3,
      exp="どこ menanyakan tempat; jawabannya あそこです ('di sana')."),
 dict(q="会社は ＿＿ ですか。……あちらです。", opts=["どれ", "どちら", "どんな", "どなた"], ans=1, ref=3,
      exp="どちら adalah bentuk sopan dari どこ dan dipakai untuk menanyakan arah/tempat atau nama perusahaan."),
 dict(q="これは ＿＿ コンピューターですか。……日本の コンピューターです。", opts=["どの", "どこの", "だれの", "どれ"], ans=1, ref=4,
      exp="どこの menanyakan asal pembuat (negara/perusahaan): どこの コンピューター = komputer buatan mana."),
 dict(q="電話 ＿＿ 2階です。", opts=["は", "を", "に", "で"], ans=0, ref=2,
      exp="Pola Kata Benda は tempat です: 電話は 2階です = telepon ada di lantai dua."),
],
4: [
 dict(q="わたしは 毎朝 6時 ＿＿ 起きます。", opts=["に", "を", "で", "へ"], ans=0, ref=3,
      exp="Kata benda waktu yang spesifik (6時) memakai partikel に."),
 dict(q="あした 勉強しますか。……はい、＿＿。", opts=["します", "しました", "しませんでした", "ません"], ans=0, ref=2,
      exp="あした = waktu yang akan datang, jadi dipakai bentuk non-lampau positif します."),
 dict(q="銀行は 9時 ＿＿ 3時 ＿＿ です。", opts=["から／まで", "まで／から", "に／で", "で／に"], ans=0, ref=4,
      exp="から = titik awal, まで = titik akhir: 'dari pukul 9 sampai pukul 3'."),
 dict(q="銀行の 休みは 土曜日 ＿＿ 日曜日です。", opts=["と", "の", "に", "へ"], ans=0, ref=5,
      exp="と menyambung kata benda setaraf ('Sabtu dan Minggu')."),
],
5: [
 dict(q="京都 ＿＿ 行きます。", opts=["へ", "を", "に", "で"], ans=0, ref=1,
      exp="Partikel へ (dibaca え) menunjukkan arah perpindahan dengan 行きます."),
 dict(q="日曜日は ＿＿ 行きませんでした。", opts=["どこへも", "どこへ", "どこか", "どれも"], ans=0, ref=2,
      exp="Kata tanya + も + negatif = penyangkalan total: どこへも 行きませんでした = tidak pergi ke mana-mana."),
 dict(q="電車 ＿＿ 東京へ 行きます。", opts=["で", "に", "を", "へ"], ans=0, ref=3,
      exp="で menunjukkan sarana transportasi: pergi dengan kereta listrik."),
 dict(q="＿＿ 日本へ 来ましたか。……3月25日に 来ました。", opts=["いつ", "どこ", "だれ", "なに"], ans=0, ref=5,
      exp="いつ = 'kapan', menanyakan waktu dan tidak dibubuhi partikel に."),
],
6: [
 dict(q="ジュース ＿＿ 飲みます。", opts=["を", "に", "で", "へ"], ans=0, ref=1,
      exp="を menandai objek kata kerja transitif: ジュースを 飲みます."),
 dict(q="駅 ＿＿ 新聞を 買います。", opts=["で", "に", "を", "へ"], ans=0, ref=5,
      exp="で menunjuk tempat terjadinya aksi: membeli koran di stasiun."),
 dict(q="いっしょに 昼ごはんを 食べませんか。……ええ、食べ ＿＿。", opts=["ましょう", "ます", "ました", "ません"], ans=0, ref=7,
      exp="Menanggapi ajakan ませんか dengan ましょう: 'Ya, ayo kita makan'."),
 dict(q="＿＿ 本ですか。……コンピューターの 本です。", opts=["何(なん)の", "何(なに)", "どれ", "だれの"], ans=0, ref=4,
      exp="何(なん)の 本ですか = 'buku apa?' (buku tentang apa); なん dipakai sebelum の."),
],
7: [
 dict(q="はし ＿＿ 食べます。", opts=["で", "に", "を", "と"], ans=0, ref=1,
      exp="で menunjukkan alat yang dipakai: makan dengan sumpit."),
 dict(q="わたしは 木村さん ＿＿ 花を あげました。", opts=["に", "で", "と", "を"], ans=0, ref=3,
      exp="Kata kerja memberi (あげます) memakai に untuk menandai orang yang menerima."),
 dict(q="もう 荷物を 送りましたか。……はい、もう ＿＿。", opts=["送りました", "送ります", "送りません", "送りませんでした"], ans=0, ref=5,
      exp="Pertanyaan もう ～ましたか ('sudah ...?') dijawab positif dengan はい、もう ～ました."),
 dict(q="「ありがとう」は 英語 ＿＿ 何ですか。……「Thank you」です。", opts=["で", "に", "を", "の"], ans=0, ref=2,
      exp="Pola 「～」は ～語で 何ですか: で menunjukkan bahasa yang dipakai."),
],
8: [
 dict(q="この 本は おもしろく ＿＿ です。", opts=["ない", "じゃ", "く", "に"], ans=0, ref=2,
      exp="Negatif kata sifat い: buang い lalu + くないです → おもしろくないです."),
 dict(q="ワット先生は 親切 ＿＿ 先生です。", opts=["な", "い", "の", "に"], ans=0, ref=3,
      exp="Kata sifat な memakai な sebelum menerangkan kata benda: 親切な 先生."),
 dict(q="日本の 食べ物は おいしいです ＿＿、高いです。", opts=["が", "から", "ね", "よ"], ans=0, ref=4,
      exp="～が、～ menyambung dua hal yang bertentangan: 'enak, tetapi mahal'."),
 dict(q="シャンハイは ＿＿ 寒くないです。", opts=["とても", "あまり", "たくさん", "だいたい"], ans=1, ref=5,
      exp="あまり + bentuk negatif = 'tidak begitu dingin'; とても dipakai pada kalimat positif."),
],
9: [
 dict(q="わたしは 日本語 ＿＿ わかります。", opts=["が", "を", "に", "で"], ans=0, ref=1,
      exp="わかります menandai objek yang dipahami dengan partikel が."),
 dict(q="英語が ＿＿ わかりません。", opts=["ぜんぜん", "たくさん", "だいたい", "すこし"], ans=0, ref=3,
      exp="ぜんぜん + bentuk negatif = 'sama sekali tidak paham'. たくさん/だいたい/すこし tidak cocok untuk menyatakan 'sama sekali tidak'."),
 dict(q="＿＿ 朝 新聞を 読みませんか。……時間が ありませんから。", opts=["どうして", "どんな", "いつ", "どれ"], ans=0, ref=5,
      exp="どうして menanyakan alasan; jawabannya diakhiri から."),
 dict(q="時間が ありません ＿＿、新聞を 読みません。", opts=["から", "まで", "より", "など"], ans=0, ref=4,
      exp="～から、～ menyatakan sebab/alasan: 'karena tidak ada waktu'."),
],
10: [
 dict(q="事務所に ミラーさん ＿＿ います。", opts=["が", "を", "は", "に"], ans=0, ref=2,
      exp="Pola Tempat に Kata Benda が います: kata benda yang berada ditandai が."),
 dict(q="わたしの 部屋 ＿＿ 机が あります。", opts=["に", "を", "で", "へ"], ans=0, ref=2,
      exp="Partikel に menandai tempat keberadaan pada pola Tempat に Kata Benda が あります."),
 dict(q="箱の 中に 手紙 ＿＿ 写真などが あります。", opts=["や", "の", "に", "を"], ans=0, ref=5,
      exp="や menyebut beberapa hal yang mewakili; など ('dan lain-lain') menegaskan masih ada yang lain."),
 dict(q="郵便局は 銀行 ＿＿ 隣に あります。", opts=["の", "に", "を", "で"], ans=0, ref=4,
      exp="Pola Kata Benda₁ の Kata Benda₂ (posisi): 銀行の 隣 = sebelah bank."),
],
}
