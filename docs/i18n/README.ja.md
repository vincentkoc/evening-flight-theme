[![昼は野原を、夜は西湖の上を飛ぶ赤い凧。中央の黒い帯はモニターの縁を模したもの](../../panorama/preview.jpg)](../../panorama/)

# Evening Flight

ひとつの赤い凧、ふたつの空。絵画を壁紙にして、ターミナルとエディタもおそろいの色で彩ってみませんか。

[![4K 壁紙](https://img.shields.io/badge/4K-wallpapers-324C68)](#壁紙) [![Omarchy：昼と夜のテーマ](https://img.shields.io/badge/Omarchy-Day_%2B_Night-795640)](#両方のテーマをインストールする) [![vincentkoc を支援する](https://img.shields.io/badge/Sponsor-vincentkoc-b03b70)](https://github.com/sponsors/vincentkoc)

[English](../../README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md)

## 壁紙

[昼 · 4K PNG](../../backgrounds/1-evening-flight.png) · [夜 · 4K JPEG](../../night/backgrounds/1-west-lake.jpg) · [MacBook · 16:10 HEIC](../../macos/wallpapers/Evening-Flight-MacBook.heic) · [iPhone と iPhone Duo](#iphone-と-iphone-duo)

静止画を壁紙にするには、ファイルを開いて **Download raw file**（元のファイルをダウンロード）を選ぶだけです。インストーラーは必要ありません。上のパノラマにある黒い継ぎ目は、2 台のモニターの境目を示しています。壁紙自体には入っていません。

| 使用環境 | 用意されているもの |
| --- | --- |
| [macOS](../../macos/) | 1 つの HEIC ファイルで、ライトモードとダークモードに合わせて 2 枚の絵が切り替わります。[16:9](../../macos/wallpapers/Evening-Flight-4K.heic) と [16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic) から選べます。 |
| [Linux](../../linux/) | GNOME と KDE Plasma 用の昼夜の壁紙、Plasma の配色、単独で使える Waybar、Rofi、Mako、Hyprlock のスタイル。 |
| [Omarchy](#両方のテーマをインストールする) | Day と Night をまとめてインストールすると、動く 4K 壁紙と、それに合わせたシェルの配色が使えます。 |
| [デュアルディスプレイまたはウルトラワイド](../../panorama/) | 7680 × 2160 のパノラマ 1 枚、または左右につながる 3840 × 2160 の画像 2 枚から選べます。 |
| [エディタ](../../editors/) | Zed、VS Code、Cursor、Neovim、Base24 のほか、[Xcode](../../macos/xcode/) と [Raycast](../../macos/raycast/) にも対応。 |
| [ターミナル](../../ports/) | iTerm2、Windows Terminal、Kitty、Ghostty、Alacritty。 |

## 昼 · Evening Flight II

夕日が雲を照らし、アマツバメが野原を横切ります。ターミナルは深い藍色の背景にクリーム色の文字を配し、選択範囲をあんず色で示します。[Updraft](../../backgrounds/2-updraft.webp) と [Blue Hour](../../backgrounds/3-blue-hour.webp) は静止画のみです。

![野原に赤い凧が揚がる昼の壁紙と、その手前に開いた Neovim と Foot](../../preview.png)

## 夜 · West Lake, Hangzhou

凧は昼とは反対の方向へ。水面に映る塔の上で、柳の枝が揺れます。Night は深い墨色の背景に涼しげな青の文字を配し、フォーカスと選択範囲を金色で示します。[Ink](../../night/backgrounds/2-ink.webp) は、より静かな雰囲気の一枚です。こちらは静止画です。

![金色と青のシェルを配した夜のデスクトップのイメージ](../../night/preview.png)

どちらもダーク系の配色です。昼は Omarchy テーマをインストールし、ヘッドレスの Sway セッションで撮影したスクリーンショットです。夜はイメージ図です。

## 両方のテーマをインストールする

**Omarchy 専用です。** インストーラーは現在のテーマを変更せずに、両方のテーマを `~/.config/omarchy/themes/` にコピーします。どちらか一方でもすでに存在する場合は、上書きせずに停止します。root 権限やフック、追加のサービスは必要ありません。

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
```

または、**Code → Download ZIP** を選んでアーカイブを展開し、展開先のフォルダで `bash install.sh` を実行してください。Omarchy に URL を直接指定すると、インストールされるのは Day のみです。

**Super + Ctrl + T** でテーマを選ぶか、次のいずれかのコマンドを実行します。

```sh
omarchy theme set evening-flight-day
```

```sh
omarchy theme set evening-flight-night
```

両方のテーマを削除するには、まず別のテーマに切り替え、`evening-flight-day` と `evening-flight-night` をテーマディレクトリの外に移動します。更新する場合も、同じ手順で旧版を移動してから、新しいインストーラーを実行してください。

### 壁紙のアニメーション

各テーマで **Super + Ctrl + W** を押し、先頭の壁紙を選びます。OWE 対応の Quattro ビルドでアニメーションと壁紙のイントロを有効にし、AC 電源に接続してください。先頭の 2 枚にはそれぞれ、**5 秒のイントロ**と **16 秒のループ**が付属します。いずれも音声なしの 4K H.264 動画で、フレームレートは 24 fps です。イントロはデスクトップの切り替え演出で、ブートローダーの代わりにはなりません。アニメーションをオフにしても元の静止画を使えます。

[昼のイントロ](../../backgrounds/intros/1-evening-flight.mp4) · [昼のループ](../../backgrounds/loops/1-evening-flight.mp4) · [夜のイントロ](../../night/backgrounds/intros/1-west-lake.mp4) · [夜のループ](../../night/backgrounds/loops/1-west-lake.mp4)

## iPhone と iPhone Duo

![昼と夜の壁紙。どちらも左から、スマートフォン、カバー画面、開いた状態の縦画面と横画面](../../ios/preview.jpg)

[全 16 枚の PNG 画像を見る](../../ios/)。まず `day` または `night` を選び、次に画面を選びます。`lock` 版は絵の細部までくっきりと見えるようにし、対になる `home` 版はアイコンが見やすいように絵をぼかしています。**設定 → 壁紙**でロック画面用の写真を追加し、対になる画像でホーム画面をカスタマイズしてください。ぼかし済みの画像を使う場合は、追加のぼかしをオフにします。

- `iphone` — 1320 × 2868、縦長の iPhone（Pro Max サイズのキャンバス）
- `duo-outer` — 1398 × 2034、カバー画面
- `duo-inner-portrait` — 1878 × 2670、開いた状態の縦画面
- `duo-inner` — 2670 × 1878、開いた状態の横画面

縦向きの壁紙は、時計を置く余白を作るために空を上に広げ、前景の構図も調整しています。いずれも個別の静止画で、構成プロファイルではなく、昼夜で自動的に切り替わることもありません。保存前に iOS のプレビューで切り抜き範囲を確認してください。

## ターミナルとシェルの配色

どちらのテーマにも、`colors.toml`、簡潔にまとめた `shell.toml`、Fastfetch 用の凧のドット絵が含まれています。Quattro はアプリごとの配色をローカルで生成します。Omarchy の両テーマをインストールしたら、Kitty グラフィックスプロトコル対応のターミナルで次のコマンドを実行すると、Night の凧を表示できます。

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

[単体で使える設定ファイル](../../ports/)は、Day と Night のセットです。iTerm2 では `.itermcolors` を読み込み、Windows Terminal では各 `.json` オブジェクトを `schemes` 配列に追加します。ほかのターミナルでは、それぞれの設定から対応する `.kitty.conf`、`.ghostty.conf` または `.alacritty.toml` ファイルを読み込んでください。CSS ファイルでは `--ef-*` カスタムプロパティを利用できます。

## 動作確認とクレジット

[Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c) で、ヘッドレス環境でのインストールと Day → Night → Day の切り替えをテストしました。確認したのはテーマの選択、付属ファイルのパス、シェルの配色、テンプレートの生成です。実機での動画再生はテストしていません。

デスクトップの絵は Handkite シリーズの作品です。シェルのレイアウトは Oath Awake と Omarchy をもとにしています。元のソフトウェアのライセンス条項は [LICENSE-Omarchy.txt](../../LICENSE-Omarchy.txt) をご覧ください。このライセンスは絵の使用を許諾するものではありません。
