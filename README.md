# torifo.github.io - torifo の作品一覧

<!-- tech-stack:start -->
<p align="center">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css&logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/SVG-FFB13B?style=for-the-badge&logo=svg&logoColor=black" alt="SVG">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
</p>
<!-- tech-stack:end -->

公開している作品を、絵でめぐる一覧。4 つの分類に、それぞれのテーマがある。

**開く**: https://torifo.github.io/

<p align="center">
  <img src="og.jpg" alt="左に駅名標、右に車窓。Anchor Ports の駅で、夕方の港の 3 本の桟橋に 22・80・443 と書かれ、大きな貨物船が着いている" width="820">
</p>

## できること

- **分類ごとのテーマ**: 分類が替わると、頁の色・絵の見せ方・動きがまとめて替わる
  - **旅と暮らし＝列車**: 駅と駅はトンネルでつながる。一覧は路線図
  - **調べる・学ぶ＝図鑑**: 表紙が開き、見開きの頁をめくる。一覧は索引
  - **書く・作る＝絵はがき**: 重ねたはがきを 1 枚ずつめくる。一覧は切手
  - **遊ぶ＝映画館**: 幕が閉じて開くと、次の作品。一覧はフィルム
- **自動と手**: 触らなければ、4 つのテーマを順番にめぐる。一覧をスクロールすると、読んでいる分類のテーマになり、その中をめぐる。いつでも止められ、前後の作品へも動かせる
- **絵**: 作品の中身を景色にした、多色刷りの木版画ふうの 10 枚。朝の空港から始まり、夜の花火で終わる
- **一覧**: 全作品を 4 つに分けて並べる。絵を使わなくても、名前を押せばすぐ開く
- **明るさと動き**: 明るい画面と暗い画面に対応（「遊ぶ」の映画館はいつも暗い）。動きを減らす設定の端末では、動かさずに次の絵へ替わる

## 技術

HTML 1 枚と、`img/` の絵。絵は画像生成で描き、幅 800・1536 の AVIF（「書く・作る」だけは、切手に使う幅 160 も） にしてある。読み込むのは、いまの絵と前後の絵だけ。動きは CSS と JavaScript で、外からの読み込みは無い。

## 作品を足すとき

`index.html` の合う分類（`<section>`）に、`<li>` を 1 行足す。`main` に push すると、GitHub Pages がそのまま公開する。

絵も付けるなら、次の 2 つを足す。

1. `img/` に、絵を `名前-1536.avif`（1536×960）・`名前-800.avif`（800×500）で置く。主役は、まん中の幅 60% に入れる。時刻は、朝の空港から夜の花火までの並びに合わせる
2. 一覧の行に `data-pic="名前"` を付ける。見せる順番は、一覧の上からの順。「書く・作る」では、切手の絵（`名前-160.avif`、160×100）も置き、行に `style="--pic: url(img/名前-160.avif)"` を付ける

絵の中で明るくなる灯りは、CSS の `[data-at="名前"]` に、場所（`--x`・`--y`）と大きさ（`--d`）を書く。灯りの無い絵は、`.glow` を消す行に足す。「遊ぶ」に足した絵は、スクリーンの照り返しの色を `[data-now="名前"]` の `--g` に書く。

## テーマを直すとき

テーマの名前は、分類の名前（`<section>` の class：`life`・`learn`・`make`・`play`）と同じ。頁の色と絵のまわりは CSS の `:root[data-mode="名前"]`、一覧の見た目は `.名前`、言葉は `WORDS`、次の絵へ替わる動きは `MOVE`、はじまりの動きは `INTRO`。絵と札の高さは 4 つともそろえる（ずれると、スマホで替わるたびに一覧が上下に動く）。

`<meta name="google-site-verification">` は、Google Search Console で `torifo.github.io` の持ち主を示す印。消すと確認が外れる。独自ドメインは付けない（下にある作品の住所が全部変わる）。

## 手元で動かす

`index.html` をブラウザで開く。

## ライセンス

© 2026 torifo. All rights reserved.
無断での利用・改変・再配布はできません。
