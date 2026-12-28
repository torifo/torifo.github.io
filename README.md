# torifo.github.io - torifo の作品一覧

<!-- tech-stack:start -->
<p align="center">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css&logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/SVG-FFB13B?style=for-the-badge&logo=svg&logoColor=black" alt="SVG">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
</p>
<!-- tech-stack:end -->

公開している作品を、列車の車窓と路線図で見てまわる一覧。気になる駅で降りると、その作品が開く。

**開く**: https://torifo.github.io/

<p align="center">
  <img src="og.jpg" alt="左に駅名標、右に車窓。Anchor Ports の駅で、夕方の港の 3 本の桟橋に 22・80・443 と書かれ、大きな貨物船が着いている" width="820">
</p>

## できること

- **車窓**: 作品の中身を景色にした、多色刷りの木版画ふうの絵が 10 枚。駅と駅はトンネルでつながり、朝の空港から出て、終点は夜の花火
- **駅名標**: 前と次の駅へ動く。「ここで降りて開く」で作品へ。「自動でめぐる」を押すと、止めるまで走り続ける
- **路線図**: 全作品を 4 つの路線に分けた一覧。車窓を使わなくても、名前を押せばすぐ開く
- **明るさと動き**: 明るい画面と暗い画面に対応。動きを減らす設定の端末では、走らずに次の絵へ替わる

## 技術

HTML 1 枚と、`img/` の絵。絵は画像生成で描き、幅 800 と 1536 の AVIF にしてある。読み込むのは、いまの駅と前後の駅だけ。動きは CSS と JavaScript で、外からの読み込みは無い。

## 作品を足すとき

`index.html` の合う路線（`<section>`）に、`<li>` を 1 行足す。`main` に push すると、GitHub Pages がそのまま公開する。

車窓にも停めるなら、次の 2 つを足す。

1. `img/` に、絵を `名前-800.avif`（800×500）と `名前-1536.avif`（1536×960）で置く。視点は列車の窓、主役は画面のまん中の幅 60% に入れる。時刻は、朝の空港から夜の花火までの並びに合わせる
2. 一覧の行に `data-pic="名前"` を付ける。停まる順番は、路線図の上からの順

停車中に明るくなる灯りは、CSS の `[data-at="名前"]` に、場所（`--x`・`--y`）と大きさ（`--d`）を書く。灯りの無い絵は、`.glow` を消す行に足す。

`<meta name="google-site-verification">` は、Google Search Console で `torifo.github.io` の持ち主を示す印。消すと確認が外れる。独自ドメインは付けない（下にある作品の住所が全部変わる）。

## 手元で動かす

`index.html` をブラウザで開く。

## ライセンス

© 2026 torifo. All rights reserved.
無断での利用・改変・再配布はできません。
