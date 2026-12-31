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
  <img src="og.jpg" alt="左に作品名の札、右に開いた図鑑。Anchor Ports の頁で、夕方の港の 3 本の桟橋に 22・80・443 と書かれ、大きな貨物船が着いている" width="820">
</p>

## できること

- **分類ごとのテーマ**: 分類が替わると、頁の色・絵の見せ方・動きがまとめて替わる
  - **旅と暮らし＝列車**: 駅と駅はトンネルでつながる。一覧は路線図
  - **調べる・学ぶ＝図鑑**: 表紙が開き、見開きの頁をめくる。一覧は索引
  - **書く・作る＝絵はがき**: 重ねたはがきを 1 枚ずつめくる。一覧は切手
  - **遊ぶ＝映画館**: 幕が閉じて開くと、次の作品。一覧はフィルム
- **自動と手動**: 触らなければ、4 つのテーマを順番にめぐる。分類の札を押すと、絵・作品名・一覧がその場でまとめて替わり、そのあとは選んだ分類の作品だけをめぐる。一覧に並ぶ作品は、いつも絵と同じ分類。いつでも止められ、前後の作品へも動かせる
- **絵**: 作品の中身を景色にした、多色刷りの木版画ふうの 10 枚。朝の空港から始まり、夜の花火で終わる
- **一覧**: 全作品を 4 つの分類に分け、いま絵に出ている分類の作品を並べる。絵をめくらなくても、作品名を押せばすぐ開く
- **明るさと動き**: ライトモードとダークモードに対応（「遊ぶ」の映画館はいつも暗い）。動きを減らす設定の端末では、動きを付けずに次の絵へ替わる

## 技術

HTML 1 枚と、`img/` の絵。絵は画像生成で描き、幅 800・1536 の AVIF（「書く・作る」だけは、切手に使う幅 160 も）にしてある。いまの絵と前後の絵だけを読み込む。動きは CSS と JavaScript で作る。外部のライブラリや書体は読み込まない。

## 作品を足すとき

手で足さなくてよい。公開リポジトリの About に Website（公開先の URL）を入れておけば、1 日 2 回の自動更新（[`list.yml`](.github/workflows/list.yml)）で一覧に足され、公開される。

| 一覧に出るもの | 取ってくる所 |
|---|---|
| 名前 | README の題。「名前 - 説明」なら前の部分 |
| 説明 | README の題（「名前 - 説明」の「説明」の部分）、About の説明、README の最初の段落の順に探し、最初に見つかった日本語の 1 文 |
| 分類 | リポジトリのトピック。トピックと分類の対応表は [`scripts/update_list.py`](scripts/update_list.py) の `ROUTES` |

- **載らないもの**: README の頭に「開発中」か 🚧 があるもの、デザインと動きの習作（トピック `design-study`）、自分の紹介ページ、作品への入口のページ（リポジトリ名が `.github.io` で終わるもの）、トピック `unlisted` を付けたもの
- **文を自分で書きたいとき**: その行の `data-auto` を消して書き換える。`data-auto` の無い行には、自動更新は触らない
- **非公開リポジトリの作品**: 自動では載らない。合う分類（`<section>`）に `<li>` を 1 行、`data-auto` を付けずに足す

絵も付けるなら、その行の `data-auto` を消して、次の 2 つを足す。そのあと、灯りの指定（「遊ぶ」は照り返しの色も）を CSS に書く。

1. `img/` に、絵を `名前-1536.avif`（1536×960）・`名前-800.avif`（800×500）で置く。主役は、まん中の幅 60% に入れる。絵の中の時間帯は、朝の空港から夜の花火までの並びに合わせる
2. 一覧の行に `data-pic="名前"` を付ける。見せる順番は、一覧の上からの順。「書く・作る」では、切手の絵（`名前-160.avif`、160×100）も置き、行に `style="--pic: url(img/名前-160.avif)"` を付ける

絵の中に明るくなる灯りがあるときは、CSS の `[data-at="名前"]` に、場所（`--x`・`--y`）と大きさ（`--d`）を書く。灯りの無い絵は、`[data-at="…"] .glow { display: none; }` の行に `[data-at="名前"] .glow` を足す。「遊ぶ」に足した絵では、スクリーンの照り返しの色を `[data-now="名前"]` の `--g` に書く。

## テーマを直すとき

テーマの名前は、分類の名前（`<section>` の class：`life`・`learn`・`make`・`play`）と同じ。頁の色と絵の枠は CSS の `:root[data-mode="名前"]`、一覧の見た目は CSS の `.名前` で決める。画面の言葉は JavaScript の `WORDS`、次の絵へ替わる動きは `MOVE`、はじまりの動きは `INTRO` にある。絵と札の高さは、4 つのテーマでそろえる（ずれると、スマホでテーマが替わるたびに一覧が上下に動く）。

`sitemap.xml` は、Google に渡す作品の URL の一覧。`update_list.py` が一覧から作るので、手では直さない。`torifo.github.io` と `riumu.net` の作品が載る。

`<meta name="google-site-verification">` は、Google Search Console で `torifo.github.io` の所有権の確認に使うタグ。消すと確認が外れる。独自ドメインは付けない（`torifo.github.io/…` で公開している作品の URL が全部変わるため）。

## 手元で動かす

`index.html` をブラウザで開く。

## ライセンス

© 2026 torifo. All rights reserved.
無断での利用・改変・再配布はできません。
