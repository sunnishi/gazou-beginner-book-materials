# 『画像処理が身につく初心者ガイド』教材

書籍『画像処理が身につく初心者ガイド　Pythonを使った画像処理技術を学べる実践的な入門書』（西城戸 亮、2026年12月 改訂版）のコードです。本文に載せたコードと同じものを、章ごとのファイルにまとめました。

どのコードも OpenCV 4.14 と 5.1 の両方で動くことを確かめています。

## 最初に読む　v1.1.0

[教材ZIPをダウンロード](https://github.com/sunnishi/gazou-beginner-book-materials/releases/download/v1.1.0/gazou_beginner_materials.zip)　／　[旧版 v1.0.1](https://github.com/sunnishi/gazou-beginner-book-materials/releases/tag/v1.0.1)

Pythonを準備する前に「面積を比べる.html」をブラウザーで開くと、判定の下限と測り方を切り替えて試せます。通信は不要です。

1. Releases の gazou_beginner_materials.zip を展開し、src と ch03 が並ぶフォルダーを作業場所にします。コマンドはこの場所で実行します。既に別の OpenCV を使っている場合は教材用の環境を分けます。
2. Anaconda Prompt または conda が使えるターミナルで、初回は次の順に実行します。次に使うときは activate から始めます。

```
conda create -n gazou python=3.12 pip
conda activate gazou
python -m pip install -r requirements.txt
python check_setup.py
python ch03/01_read_show_save.py
```

画像のウィンドウを選んでキーを押すと output/turtle_copy.jpg ができます。GUI のない環境では、次のノートブックを使ってください。教材は画像を配列に読み込むため RAM を使います。第5章の 00_make_blob.py は src/blob.jpg を作り直します。自分の写真に置き換えた場合は別名で保存しておきましょう。

### Jupyter で試す

同じ環境で次を実行し、練習.ipynb を開いて上から Shift + Enter で実行します。画面表示は matplotlib に置き換えています。作業場所と環境が違うとファイルや cv2 が見つかりません。

```
python -m pip install notebook
python -m notebook
```

### この版の変更

第5章は画像保存の成否を確認します。第6章は輪郭面積を小数1桁で表示し、10個と異なる場合と画像の端に白い領域が接する場合は HOLD（判定保留）にします。元の教材で10個・NG5個だった画像はこの版も同じです。印刷時期によって書籍の表示例は異なります。画像全体の OK は本書の条件を満たしたという意味だけです。穴や位置ずれ、撮影倍率の違いは別に調べてください。

## 練習に使う画像

- `src/blob.jpg`（第5章・第6章の図形の画像）は、`python ch05/00_make_blob.py` で作り直せます。本書と同じ数字が出ます。
- 第3章〜第5章の写真は `src` に入っています（本書の図と同じ画像です）。手元の写真で試すときは、`src` に置いてファイル名をコードに合わせてください。結果の数字（しきい値や面積など）は画像によって変わりますが、処理の考え方は同じです。

| ファイル名 | 使う章 |
|---|---|
| `turtle.jpg` | 第3章 |
| `dog.jpg` | 第3章・第4章 |
| `mountain.jpg` | 第3章 |
| `swan.jpg` | 第3章 |
| `flower.jpg` | 第3章・第5章 |
| `castle.jpg` | 第4章・第5章 |
| `leopard.jpg` | 第4章 |

## フォルダーの構成

| 場所 | 中身 |
|---|---|
| `ch03/` | 第3章　基本の画像処理（読み込み・リサイズ・色・ヒストグラム・γ変換・移動と回転・2値化） |
| `ch04/` | 第4章　畳み込み・ぼかし・エッジ検出（Sobel・ラプラシアン・Canny） |
| `ch05/` | 第5章　モルフォロジー・特徴点（ORB・AKAZE・Harris）・ラベリング・輪郭 |
| `ch06/` | 第6章　面積でOK/NGを判定する小さな検査 |
| `src/` | 読み込む画像 |

## 使ってよい範囲

本書の読者が、学習・社内での練習に使うことを目的としています。コードは自由に書き換えてかまいません。画像は本書の練習用です。ほかの目的での再配布はしないでください。
