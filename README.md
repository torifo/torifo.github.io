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

手で足さなくてよい。公開リポジトリの About に Website（公開先の URL）を入れておけば、1 日 2 回の自動更新（[`list.yml`](.github/workflows/list.yml)）が一覧に足して公開する。

| 一覧に出るもの | 取ってくる所 |
|---|---|
| 名前 | README の題。「名前 - 説明」なら前の部分 |
| 説明 | README の題のうしろ、GitHub の説明、README の最初の段落の順に、日本語のものを 1 文 |
| 路線 | リポジトリのトピック。語の表は [`scripts/update_list.py`](scripts/update_list.py) の `ROUTES` |

- **載らないもの**: README の頭に「開発中」か 🚧 があるもの、デザインと動きの習作（トピック `design-study`）、自分の紹介ページ、トピック `unlisted` を付けたもの
- **文を自分で書きたいとき**: その行の `data-auto` を消して書き換える。`data-auto` の無い行には、自動更新は触らない
- **非公開リポジトリの作品**: 自動では載らない。合う路線（`<section>`）に `<li>` を 1 行、`data-auto` を付けずに足す

車窓にも停めるなら、その行の `data-auto` を消して、次の 2 つを足す。

1. `img/` に、絵を `名前-800.avif`（800×500）と `名前-1536.avif`（1536×960）で置く。視点は列車の窓、主役は画面のまん中の幅 60% に入れる。時刻は、朝の空港から夜の花火までの並びに合わせる
2. 一覧の行に `data-pic="名前"` を付ける。停まる順番は、路線図の上からの順

停車中に明るくなる灯りは、CSS の `[data-at="名前"]` に、場所（`--x`・`--y`）と大きさ（`--d`）を書く。灯りの無い絵は、`.glow` を消す行に足す。

`<meta name="google-site-verification">` は、Google Search Console で `torifo.github.io` の持ち主を示す印。消すと確認が外れる。独自ドメインは付けない（下にある作品の住所が全部変わる）。

## 手元で動かす

`index.html` をブラウザで開く。

## ライセンス

© 2026 torifo. All rights reserved.
無断での利用・改変・再配布はできません。
