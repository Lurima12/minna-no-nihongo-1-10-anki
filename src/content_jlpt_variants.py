"""Derived JLPT-style variations for the Simulasi JLPT deck (tag `derived`):

HYOKI   — 表記: 1 reading item (bold kanji -> choose hiragana) + 1 writing item
          (bold hiragana -> choose kanji) per lesson. 20 items.
          Sentence md: non-target kanji carry furigana `漢字(かな)`, target is
          wrapped in [[...]] (no furigana on target for reading items).
          Writing-item options are kanji WITHOUT furigana on purpose (otherwise
          the reading would give the answer away).

BUNPOU2 — 文の文法2 / soal bintang (？): sentence with four blanks (3rd blank is
          ？), 4 fragments; seq = option indices in the correct blank order
          (seq[2] is the answer at ？). 20 items (2 per lesson).
"""

HYOKI = {
1: [
 dict(kind="reading", sentence="わたしは [[学生]]です。",
      opts=["がくせい", "がくしい", "がっせい", "がくせえ"], ans=0,
      exp="学生 dibaca がくせい (mahasiswa)."),
 dict(kind="writing", sentence="わたしは [[いしゃ]]です。",
      opts=["会社員", "医者", "銀行員", "学生"], ans=1,
      exp="いしゃ ditulis 医者 (dokter). 会社員 = かいしゃいん, 銀行員 = ぎんこういん, 学生 = がくせい."),
],
2: [
 dict(kind="reading", sentence="これは [[辞書]]です。",
      opts=["じっしょ", "じしゅ", "じしょ", "じしょう"], ans=2,
      exp="辞書 dibaca じしょ (kamus)."),
 dict(kind="writing", sentence="それは [[かさ]]です。",
      opts=["車", "机", "時計", "傘"], ans=3,
      exp="かさ ditulis 傘 (payung). 車 = くるま, 机 = つくえ, 時計 = とけい."),
],
3: [
 dict(kind="reading", sentence="ここは [[会議室]]です。",
      opts=["かいきしつ", "かいぎしつ", "がいぎしつ", "かいぎしき"], ans=1,
      exp="会議室 dibaca かいぎしつ (ruang rapat)."),
 dict(kind="writing", sentence="[[かいだん]]は あそこです。",
      opts=["部屋", "受付", "階段", "事務所"], ans=2,
      exp="かいだん ditulis 階段 (tangga). 部屋 = へや, 受付 = うけつけ, 事務所 = じむしょ."),
],
4: [
 dict(kind="reading", sentence="わたしは 毎朝(まいあさ) 6時(じ)に [[起きます]]。",
      opts=["おこします", "おきます", "あきます", "おきまし"], ans=1,
      exp="起きます dibaca おきます (bangun)."),
 dict(kind="writing", sentence="わたしは [[まいにち]] べんきょうします。",
      opts=["毎朝", "毎晩", "今日", "毎日"], ans=3,
      exp="まいにち ditulis 毎日 (setiap hari). 毎朝 = まいあさ, 毎晩 = まいばん, 今日 = きょう."),
],
5: [
 dict(kind="reading", sentence="あしたは [[友達]]と 東京(とうきょう)へ 行(い)きます。",
      opts=["ともたち", "ともだち", "ともだつ", "どもだち"], ans=1,
      exp="友達 dibaca ともだち (teman)."),
 dict(kind="writing", sentence="[[きょねん]] 日本(にほん)へ 来(き)ました。",
      opts=["今年", "来年", "先月", "去年"], ans=3,
      exp="きょねん ditulis 去年 (tahun lalu). 今年 = ことし, 来年 = らいねん, 先月 = せんげつ."),
],
6: [
 dict(kind="reading", sentence="まいあさ [[新聞]]を 読(よ)みます。",
      opts=["しんぷん", "しぶん", "しんぶん", "しんふん"], ans=2,
      exp="新聞 dibaca しんぶん (koran)."),
 dict(kind="writing", sentence="[[たまご]]を 買(か)います。",
      opts=["卵", "肉", "魚", "野菜"], ans=0,
      exp="たまご ditulis 卵 (telur). 肉 = にく, 魚 = さかな, 野菜 = やさい."),
],
7: [
 dict(kind="reading", sentence="これは 父(ちち)の [[手紙]]です。",
      opts=["てかみ", "てがま", "でがみ", "てがみ"], ans=3,
      exp="手紙 dibaca てがみ (surat)."),
 dict(kind="writing", sentence="[[きっぷ]]を 買(か)いました。",
      opts=["荷物", "切符", "手紙", "花"], ans=1,
      exp="きっぷ ditulis 切符 (karcis). 荷物 = にもつ, 手紙 = てがみ, 花 = はな."),
],
8: [
 dict(kind="reading", sentence="この 町(まち)は [[有名]]です。",
      opts=["ゆうめ", "ゆめい", "ゆうめい", "ゆうまい"], ans=2,
      exp="有名 dibaca ゆうめい (terkenal)."),
 dict(kind="writing", sentence="この へやは [[しずか]]です。",
      opts=["親切", "元気", "静か", "便利"], ans=2,
      exp="しずか ditulis 静か (sunyi/tenang). 親切 = しんせつ, 元気 = げんき, 便利 = べんり."),
],
9: [
 dict(kind="reading", sentence="わたしは [[漢字]]が 好(す)きです。",
      opts=["かんし", "かんじ", "かんぢ", "がんじ"], ans=1,
      exp="漢字 dibaca かんじ (kanji)."),
 dict(kind="writing", sentence="日曜日(にちようび)は [[やきゅう]]を します。",
      opts=["音楽", "旅行", "野球", "料理"], ans=2,
      exp="やきゅう ditulis 野球 (baseball). 音楽 = おんがく, 旅行 = りょこう, 料理 = りょうり."),
],
10: [
 dict(kind="reading", sentence="へやの [[冷蔵庫]]の 中(なか)に ジュースが あります。",
      opts=["れいそうこ", "れえぞうこ", "れいぞうこ", "れいぞうご"], ans=2,
      exp="冷蔵庫 dibaca れいぞうこ (kulkas)."),
 dict(kind="writing", sentence="[[まど]]の 外(そと)に 木(き)が あります。",
      opts=["棚", "箱", "ドア", "窓"], ans=3,
      exp="まど ditulis 窓 (jendela). 棚 = たな, 箱 = はこ, ドア = pintu."),
],
}

BUNPOU2 = {
# star = 0-based index of the ？ blank (0..3); answer = opts[seq[star]]
1: [
 dict(sentence="ミラーさんは ＿＿ ＿＿ ＿＿ ＿＿ ありません。",
      opts=["の", "社員(しゃいん)", "では", "IMC"], seq=[3, 0, 1, 2], star=1,
      exp="ミラーさんは IMC の 社員では ありません: [IMC] + の + [社員] + では ありません. ？ = 社員."),
 dict(sentence="あの 方(かた)は ＿＿ ＿＿ ＿＿ ＿＿ ありません。",
      opts=["では", "わたし", "の", "先生(せんせい)"], seq=[1, 2, 3, 0], star=3,
      exp="あの 方は わたしの 先生では ありません: [わたし] + の + [先生] + では ありません. ？ = 先生."),
],
2: [
 dict(sentence="これは ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["本(ほん)", "ではありません", "わたし", "の"], seq=[2, 3, 0, 1], star=0,
      exp="これは わたしの 本ではありません: [わたし] + の + [本] + ではありません. ？ = 本."),
 dict(sentence="あれは ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["ですか", "かばん", "の", "だれ"], seq=[3, 2, 1, 0], star=1,
      exp="あれは だれの かばんですか: [だれ] + の + [かばん] + ですか. ？ = かばん."),
],
3: [
 dict(sentence="山田(やまだ)さんは ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["の", "です", "2階(かい)", "事務所(じむしょ)"], seq=[3, 0, 2, 1], star=2,
      exp="山田さんは 事務所の 2階です: [事務所] + の + [2階] + です. ？ = 2階."),
 dict(sentence="これは ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["の", "です", "日本(にほん)", "コンピューター"], seq=[2, 0, 3, 1], star=3,
      exp="これは 日本の コンピューターです: [日本] + の + [コンピューター] + です. ？ = コンピューター."),
],
4: [
 dict(sentence="わたしは ＿＿ ＿＿ ＿＿ ＿＿ 起(お)きます。",
      opts=["半(はん)", "に", "毎朝(まいあさ)", "6時(じ)"], seq=[2, 3, 0, 1], star=0,
      exp="わたしは 毎朝 6時半に 起きます: [毎朝] + [6時] + [半] + に 起きます. ？ = 半."),
 dict(sentence="銀行(ぎんこう)は ＿＿ ＿＿ ＿＿ ＿＿ です。",
      opts=["から", "まで", "9時(じ)", "3時(じ)"], seq=[2, 0, 3, 1], star=2,
      exp="銀行は 9時から 3時までです: [9時] + から + [3時] + まで です. ？ = 3時."),
],
5: [
 dict(sentence="わたしは ＿＿ ＿＿ ＿＿ ＿＿ 行(い)きます。",
      opts=["京都(きょうと)へ", "電車(でんしゃ)で", "来週(らいしゅう)", "友達(ともだち)と"], seq=[2, 3, 1, 0], star=1,
      exp="わたしは 来週 友達と 電車で 京都へ 行きます: [来週] + [友達と] + [電車で] + 京都へ 行きます. ？ = 電車で."),
 dict(sentence="＿＿ ＿＿ ＿＿ ＿＿ 来(き)ましたか。",
      opts=["日本(にほん)へ", "いつ", "新幹線(しんかんせん)で", "家族(かぞく)と"], seq=[1, 3, 2, 0], star=3,
      exp="いつ 家族と 新幹線で 日本へ 来ましたか: [いつ] + [家族と] + [新幹線で] + 日本へ 来ましたか. ？ = 新幹線で."),
],
6: [
 dict(sentence="きのう ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["映画(えいが)を", "大阪(おおさか)で", "見(み)ました", "友達(ともだち)と"], seq=[3, 1, 0, 2], star=0,
      exp="きのう 友達と 大阪で 映画を 見ました: 友達と + 大阪で + [映画を] + 見ました. ？ = 映画を."),
 dict(sentence="いっしょに ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["レストランで", "ませんか", "昼(ひる)ごはんを", "食(た)べ"], seq=[2, 0, 3, 1], star=2,
      exp="いっしょに 昼ごはんを レストランで 食べませんか: 昼ごはんを + レストランで + [食べ] + ませんか. ？ = 食べ."),
],
7: [
 dict(sentence="わたしは ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["もらい", "ました", "花(はな)を", "山田(やまだ)さんに"], seq=[3, 2, 0, 1], star=1,
      exp="わたしは 山田さんに 花を もらいました: 山田さんに + 花を + [もらい] + ました. ？ = もらい."),
 dict(sentence="＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["ましたか", "もう", "送(おく)り", "荷物(にもつ)を"], seq=[1, 3, 2, 0], star=3,
      exp="もう 荷物を 送りましたか: もう + 荷物を + [送り] + ましたか. ？ = 送り."),
],
8: [
 dict(sentence="日本(にほん)の 食(た)べ物(もの)は ＿＿ ＿＿ ＿＿ ＿＿ 高(たか)いです。",
      opts=["です", "が", "とても", "おいしい"], seq=[2, 3, 0, 1], star=0,
      exp="日本の 食べ物は とても おいしいですが 高いです: とても + おいしい + [です] + が 高いです. ？ = です."),
 dict(sentence="シャンハイは ＿＿ ＿＿ ＿＿ ＿＿。",
      opts=["寒(さむ)く", "です", "あまり", "ない"], seq=[2, 0, 3, 1], star=2,
      exp="シャンハイは あまり 寒くないです: あまり + 寒く + [ない] + です. ？ = ない."),
],
9: [
 dict(sentence="わたしは ＿＿ ＿＿ ＿＿ ＿＿ 好(す)きです。",
      opts=["が", "料理(りょうり)", "の", "イタリア"], seq=[3, 2, 1, 0], star=1,
      exp="わたしは イタリアの 料理が 好きです: イタリア + の + [料理] + が 好きです. ？ = 料理."),
 dict(sentence="きょうは ＿＿ ＿＿ ＿＿ ＿＿ 帰(かえ)ります。",
      opts=["あります", "早(はや)く", "から", "用事(ようじ)が"], seq=[3, 0, 2, 1], star=3,
      exp="きょうは 用事が ありますから 早く 帰ります: 用事が + あります + [から] + 早く 帰ります. ？ = から."),
],
10: [
 dict(sentence="わたしの 部屋(へや)に ＿＿ ＿＿ ＿＿ ＿＿ あります。",
      opts=["いす", "が", "机(つくえ)", "と"], seq=[2, 3, 0, 1], star=0,
      exp="わたしの 部屋に 机と いすが あります: 机 + と + [いす] + が あります. ？ = いす."),
 dict(sentence="郵便局(ゆうびんきょく)は ＿＿ ＿＿ ＿＿ ＿＿ あります。",
      opts=["に", "間(あいだ)", "銀行(ぎんこう)と", "スーパーの"], seq=[2, 3, 1, 0], star=2,
      exp="郵便局は 銀行と スーパーの 間に あります: 銀行と + スーパーの + [間] + に あります. ？ = 間."),
],
}
