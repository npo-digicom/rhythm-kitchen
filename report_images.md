# 画像の軽量化レポート

作成日:2026年12月4日

## 0. まとめ

- ゲームが読み込む画像は **36枚、合計 1.59MB → 1.28MB**(**約0.30MB 軽くなりました**。約19%減)
- いちばん効いたのは**背景**です。JPEG(214KB)を WebP(108KB)にして、半分になりました
- 食材・ペトロス君・器は、iPhone の画面で**くっきり見えるように少し大きく**作り直しました。それでも画質の設定を見直したので、ほとんどの画像は前より軽くなっています
- 目安(食材・アモネス君 100KB 以下、ペトロス君・料理・器 200KB 以下、背景 300KB 以下)は、**すべて満たしています**(いちばん重いのは器のダコス 90KB)
- **元の絵(images/original)は消していません**。背景の元の JPEG も `images/original/background.jpg` に移して残しました
- ゲームの動きや文章は変えていません。変えたのは「背景の画像の名前(.jpg → .webp)」を書いた CSS の1行だけです

### 調べてわかったこと(大切なこと)

ハッカソンのときに、すでに一度「元の絵から軽い WebP を作る」作業がされていました(`tools/make_images.py`)。
そのため、**遊ぶ人のスマホが読み込む画像は、もともと 1.6MB ほどで、大きくはありませんでした**。

「画像が大きい」と感じた原因は、たぶん次の2つです。どちらも**遊ぶ人のスマホは読み込みません**。

| 場所 | 大きさ | ゲームで使う? |
|---|---|---|
| `images/original/`(作者の元の絵 37枚) | 約 59MB | **使いません**(軽い画像を作るためのもと) |
| リポジトリのいちばん上の `*.png`(home_375x667.png など、前の確認用の画面写真 26枚) | 約 6.9MB | **使いません** |

GitHub Pages では、ページを開いた人のスマホは「画面に必要なファイル」だけを読み込みます。
フォルダに大きなファイルがあっても、遊ぶ人の読み込みは重くなりません。
(いちばん上の画面写真は、今回は消していません。いらなければ、あとで消しても大丈夫です)

---

## 1. ゲームが読み込んでいる画像の一覧(変更前と変更後)

「表示の大きさ」は、iPhone の画面(幅 375〜430)で実際にゲーム・図鑑・物語・完成画面を動かして測った、いちばん大きく表示されるときの幅です(単位は CSS の px)。

iPhone の画面は、1px を 2〜3 個の点で細かく描きます。そのため、くっきり見せるには**表示の大きさの約3倍**のピクセルがあるとよい、という考え方で大きさを決めました(大きな絵は約2.5倍)。

| 画像(変更前 → 変更後) | 表示の大きさ | 変更前のピクセル | 変更前のサイズ | 変更後のピクセル | 変更後のサイズ | 差 |
|---|---|---|---|---|---|---|
| amones_dive.webp | 約135 | 400×390 | 37KB | 400×390 | 23KB | -14KB |
| amones_fly.webp | 約135 | 400×330 | 31KB | 400×330 | 19KB | -12KB |
| amones_pose.webp | 約135 | 375×400 | 28KB | 375×400 | 18KB | -11KB |
| amones_quarrel.webp | 約135 | 350×400 | 33KB | 350×400 | 22KB | -11KB |
| amones_rise.webp | 約135 | 400×396 | 31KB | 400×396 | 21KB | -10KB |
| background.jpg → **background.webp** | 画面いっぱい | 944×1680 | 214KB | 944×1680 | 108KB | **-106KB** |
| dish_dakos.webp | 約210 | 640×518 | 129KB | 600×486 | 76KB | -53KB |
| dish_horiatiki.webp | 約210 | 640×612 | 90KB | 600×574 | 61KB | -29KB |
| dish_psari_plaki.webp | 約210 | 640×461 | 72KB | 600×433 | 50KB | -22KB |
| ing_celery.webp | 約110(物語で約135) | 278×288 | 21KB | 309×320 | 20KB | -1KB |
| ing_ebi.webp | 約110 | 288×194 | 20KB | 320×216 | 19KB | -1KB |
| ing_feta.webp | 約110 | 288×288 | 10KB | 320×320 | 9KB | -2KB |
| ing_iwashi.webp | 約110 | 288×125 | 12KB | 320×139 | 11KB | -1KB |
| ing_jagaimo.webp | 約110 | 288×243 | 17KB | 320×270 | 16KB | -1KB |
| ing_kyuri.webp | 約110 | 288×276 | 16KB | 320×307 | 15KB | -1KB |
| ing_ninjin.webp | 約110 | 247×288 | 16KB | 274×320 | 14KB | -2KB |
| ing_ninniku.webp | 約110 | 270×288 | 14KB | 300×320 | 12KB | -2KB |
| ing_olive.webp | 約110 | 288×267 | 21KB | 320×297 | 20KB | -1KB |
| ing_paprika_green.webp | 約110 | 277×288 | 24KB | 307×320 | 23KB | -1KB |
| ing_paprika_purple.webp | 約110 | 252×288 | 21KB | 280×320 | 20KB | -1KB |
| ing_paprika_red.webp | 約110 | 258×288 | 22KB | 286×320 | 21KB | -1KB |
| ing_paprika_yellow.webp | 約110 | 255×288 | 19KB | 283×320 | 17KB | -2KB |
| ing_paximadi.webp | 約110 | 288×268 | 27KB | 320×298 | 25KB | -2KB |
| ing_saba.webp | 約110 | 288×134 | 13KB | 320×149 | 12KB | -1KB |
| ing_tako.webp | 約110 | 288×285 | 32KB | 320×317 | 29KB | -3KB |
| ing_tamanegi.webp | 約110 | 243×288 | 19KB | 270×320 | 17KB | -2KB |
| ing_tomato.webp | 約110(物語で約135) | 288×272 | 23KB | 320×302 | 21KB | -2KB |
| ing_zucchini.webp | 約110 | 288×254 | 21KB | 320×282 | 21KB | ±0KB |
| petros_fly.webp | 約140 | 480×432 | 45KB | 600×540 | 40KB | -5KB |
| petros_open.webp | 約210 | 477×480 | 47KB | 596×600 | 46KB | -1KB |
| petros_pouch.webp | 約135 | 480×477 | 49KB | 600×596 | 45KB | -4KB |
| petros_preen.webp | 約150 | 386×480 | 45KB | 483×600 | 41KB | -4KB |
| petros_wings.webp | 約230 | 468×480 | 42KB | 585×600 | 43KB | +1KB |
| vessel_dakos.webp | 約340 | 640×588 | 76KB | 840×772 | 90KB | +14KB |
| vessel_horiatiki.webp | 約340 | 640×608 | 82KB | 840×798 | 78KB | -5KB |
| vessel_psari_plaki.webp | 約340 | 640×469 | 45KB | 840×615 | 53KB | +8KB |
| vessel_zaru.webp | 約340 | 640×477 | 84KB | 840×625 | 78KB | -7KB |
| **合計(36枚)** | | | **1.59MB** | | **1.28MB** | **-0.30MB** |

※ ペトロス君の絵は、同じ絵を場面によって大きさを変えて使います(例:petros_wings はトップページで約230、お祝いでは小さめ)。
※ 器(ザル・皿)は画面の下で横幅いっぱいに出るので、前の 640px だと iPhone では少しぼやけていました。840px にしたので、ザルの編み目がくっきりしました(下の写真)。器の2枚は少し重くなりましたが、目安の 200KB よりずっと小さいです。

### 料理・器の画像はいつ読み込まれる?

ゲームの仕組みは変えていないので、読み込みの順番も前と同じです。
トップページを開いたときに、食材・鳥・器の画像を前もって読み込み、料理の写真は完成画面で読み込みます。

---

## 2. images/original(作者の元の絵)

**すべて残しています。ゲームはこれらを直接は読み込みません。** ゲームで使う軽い画像(上の表)を作るための「もと」です。

| 元の絵 | ピクセル | サイズ | ゲームで使う? |
|---|---|---|---|
| amones_dive.png | 1254×1254 | 1.7MB | 使わない(amones_dive.webp のもと) |
| amones_fly.png | 1254×1254 | 1.3MB | 使わない(amones_fly.webp のもと) |
| amones_pose.png | 1254×1254 | 1.2MB | 使わない(amones_pose.webp のもと) |
| amones_quarrel.png | 1254×1254 | 1.3MB | 使わない(amones_quarrel.webp のもと) |
| amones_rise.png | 1254×1254 | 1.4MB | 使わない(amones_rise.webp のもと) |
| background.jpg(今回ここへ移動) | 944×1680 | 0.2MB | 使わない(background.webp のもと) |
| dish_dakos.png | 1254×1254 | 2.4MB | 使わない(dish_dakos.webp のもと) |
| dish_horiatiki.png | 1254×1254 | 2.0MB | 使わない(dish_horiatiki.webp のもと) |
| dish_psari_plaki.png | 1254×1254 | 1.8MB | 使わない(dish_psari_plaki.webp のもと) |
| ing_celery.png | 1264×1264 | 1.6MB | 使わない(ing_celery.webp のもと) |
| ing_ebi.png | 1264×1264 | 1.2MB | 使わない(ing_ebi.webp のもと) |
| ing_feta.png | 1264×1264 | 1.6MB | 使わない(ing_feta.webp のもと) |
| ing_iwashi.png | 1264×1264 | 1.0MB | 使わない(ing_iwashi.webp のもと) |
| ing_jagaimo.png | 1264×1264 | 2.1MB | 使わない(ing_jagaimo.webp のもと) |
| ing_kyuri.png | 1264×1264 | 1.4MB | 使わない(ing_kyuri.webp のもと) |
| ing_ninjin.png | 1264×1264 | 1.3MB | 使わない(ing_ninjin.webp のもと) |
| ing_ninniku.png | 1264×1264 | 1.6MB | 使わない(ing_ninniku.webp のもと) |
| ing_olive.png | 1264×1264 | 1.9MB | 使わない(ing_olive.webp のもと) |
| ing_paprika_green.png | 1264×1264 | 1.9MB | 使わない(ing_paprika_green.webp のもと) |
| ing_paprika_purple.png | 1264×1264 | 2.0MB | 使わない(ing_paprika_purple.webp のもと) |
| ing_paprika_red.png | 1264×1264 | 2.0MB | 使わない(ing_paprika_red.webp のもと) |
| ing_paprika_yellow.png | 1264×1264 | 2.0MB | 使わない(ing_paprika_yellow.webp のもと) |
| ing_paximadi.png | 1264×1264 | 1.9MB | 使わない(ing_paximadi.webp のもと) |
| ing_saba.png | 1264×1264 | 1.0MB | 使わない(ing_saba.webp のもと) |
| ing_tako.png | 1264×1264 | 2.0MB | 使わない(ing_tako.webp のもと) |
| ing_tamanegi.png | 1264×1264 | 1.8MB | 使わない(ing_tamanegi.webp のもと) |
| ing_tomato.png | 1264×1264 | 2.1MB | 使わない(ing_tomato.webp のもと) |
| ing_zucchini.png | 1264×1264 | 1.5MB | 使わない(ing_zucchini.webp のもと) |
| petros_fly.png | 1254×1254 | 1.5MB | 使わない(petros_fly.webp のもと) |
| petros_open.png | 1254×1254 | 1.5MB | 使わない(petros_open.webp のもと) |
| petros_pouch.png | 1254×1254 | 1.5MB | 使わない(petros_pouch.webp のもと) |
| petros_preen.png | 1254×1254 | 1.3MB | 使わない(petros_preen.webp のもと) |
| petros_wings.png | 1254×1254 | 1.5MB | 使わない(petros_wings.webp のもと) |
| vessel_dakos.png | 1254×1254 | 2.2MB | 使わない(vessel_dakos.webp のもと) |
| vessel_horiatiki.png | 1254×1254 | 1.8MB | 使わない(vessel_horiatiki.webp のもと) |
| vessel_psari_plaki.png | 1254×1254 | 1.7MB | 使わない(vessel_psari_plaki.webp のもと) |
| vessel_zaru.png | 1254×1254 | 0.7MB | 使わない(vessel_zaru.webp のもと) |
| **合計(37枚)** | | **約 59MB** | |

※ 背景の元の絵は、ハッカソンのときにすでに JPEG(画質80)で保存し直されていたため、これがいま残っているいちばんきれいなものです。もっと大きな元の背景があれば、`images/original/background.jpg` に置きかえてください。

---

## 3. 変えたこと

| ファイル | 変えたこと |
|---|---|
| `images/*.webp`(35枚) | 元の絵から作り直し(大きさと画質の設定を見直し) |
| `images/background.webp` | 新しく作りました(背景の WebP 版) |
| `images/background.jpg` → `images/original/background.jpg` | 消さずに、元の絵の置き場へ移しました |
| `css/style.css` | 背景の画像の名前を `background.jpg` → `background.webp` に(1行と、説明の1行) |
| `tools/make_images.py` | 大きさ・画質の設定を変え、背景も作るようにしました |
| `CLAUDE.md`、`report_final.md` | 背景のファイル名を新しいものに直しました |
| `docs/image_check/` | 変更前・変更後を比べた画面写真(下の「4.」) |

`data/` の JSON、`js/` のプログラム、物語や図鑑の文章は**一切さわっていません**。
画像のファイル名(背景以外)も同じなので、JSON の書き換えは必要ありません。

### 設定(tools/make_images.py)

| 種類 | いちばん長い辺(前 → 後) | 理由 |
|---|---|---|
| 食材 | 288 → 320px | 表示 約110px × 約3 |
| アモネス君 | 400 → 400px | 表示 約135px × 約3 |
| ペトロス君 | 480 → 600px | 表示 約230px × 約2.5 |
| 料理 | 640 → 600px | 表示 約210px × 約3 |
| 器 | 640 → 840px | 表示 約340px × 約2.5 |
| 背景 | 944×1680(そのまま) | 元がこの大きさのため。JPEG → WebP にしました |

画質は、色 78・透明なふち 80・背景 75 です(前は色 84・透明なふち 100)。
拡大して比べても、ふちのギザギザやにじみは見えませんでした。

---

## 4. iPhone の画面で確かめたこと

iPhone 15 Pro と同じ画面(幅393、きめ細かさ3倍)で、トップページ・図鑑・物語・注文・ゲーム中・完成画面を撮影して、変更前(左)と変更後(右)を並べて比べました。

- `docs/image_check/home.jpg` … トップページ。違いはわかりません
- `docs/image_check/order.jpg` … 注文の画面
- `docs/image_check/complete.jpg` … 完成画面(料理の絵)。違いはわかりません
- `docs/image_check/zukan_zoom.jpg` … 図鑑のイワシを拡大。違いはわかりません
- `docs/image_check/game_zaru_zoom.jpg` … ゲーム中のザルを拡大。**変更後のほうが編み目がくっきり**しています(食材は流れてくるので、2枚で絵が違います)

※ この確認は、パソコンの中で iPhone の画面を再現する道具(Playwright)で行いました。本物の iPhone でも、念のため一度遊んで確かめてください。

### 本物のスマホで確かめるには

1. このプルリクエスト(変更の提案)を GitHub で「Merge」すると、数分後に公開ページが新しくなります
2. iPhone の Safari で https://npo-digicom.github.io/rhythm-kitchen/ を開きます
3. 背景・ペトロス君・食材・ザル・完成画面の料理が、前と同じように見えれば大丈夫です
   (前の画像が残って見えるときは、ページを一度下に引っぱって読み込み直してください)

---

## 5. 画像を描き直したとき

元の絵を `images/original/` に**同じ名前の PNG** で入れて、次のコマンドを実行すると、ゲーム用の軽い画像が作り直されます。

**どのフォルダで:** `rhythm-kitchen` のフォルダ(index.html があるところ)

```bash
python3 tools/make_images.py
```

これは「元の絵を、ゲームに合う大きさの WebP に縮めて images/ に保存する」コマンドです。
(Pillow という画像を扱う道具が必要です。入っていなければ、先に `pip3 install pillow` を1回実行します)
