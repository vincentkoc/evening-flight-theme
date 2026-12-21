[![一只红风筝，白天飞过田野，夜晚飞越西湖；中间的黑边模拟显示器边框](../../panorama/preview.jpg)](../../panorama/)

# Evening Flight

一只红风筝，两片天空。选一幅画作当壁纸，再为终端和编辑器配上同色系的主题。

[![4K 壁纸](https://img.shields.io/badge/4K-wallpapers-324C68)](#壁纸) [![Omarchy：日间与夜间主题](https://img.shields.io/badge/Omarchy-Day_%2B_Night-795640)](#同时安装两款主题) [![赞助 vincentkoc](https://img.shields.io/badge/Sponsor-vincentkoc-b03b70)](https://github.com/sponsors/vincentkoc)

[English](../../README.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md)

## 壁纸

[日间 · 4K PNG](../../backgrounds/1-evening-flight.png) · [夜间 · 4K JPEG](../../night/backgrounds/1-west-lake.jpg) · [MacBook · 16:10 HEIC](../../macos/wallpapers/Evening-Flight-MacBook.heic) · [iPhone 和 iPhone Duo](#iphone-和-iphone-duo)

只想用静态壁纸？打开文件，选择 **Download raw file**（下载原始文件）即可，无需安装。上方全景预览中的黑缝标示两台显示器的接合处，壁纸本身没有这条黑缝。

| 使用场景 | 可选内容 |
| --- | --- |
| [macOS](../../macos/) | 一个 HEIC 文件包含两幅画，随系统的浅色和深色外观自动切换。可选 [16:9](../../macos/wallpapers/Evening-Flight-4K.heic) 或 [16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic)。 |
| [Linux](../../linux/) | 适用于 GNOME 和 KDE Plasma 的成对壁纸、Plasma 配色方案，以及可单独使用的 Waybar、Rofi、Mako 和 Hyprlock 样式。 |
| [Omarchy](#同时安装两款主题) | 同时安装 Day 和 Night，即可使用 4K 动态壁纸和配套的 Shell 配色。 |
| [双屏或超宽屏](../../panorama/) | 可选一张 7680 × 2160 的全景图，或两张可拼接的 3840 × 2160 分屏图。 |
| [编辑器](../../editors/) | Zed、VS Code、Cursor、Neovim 和 Base24，另有 [Xcode](../../macos/xcode/) 和 [Raycast](../../macos/raycast/)。 |
| [终端](../../ports/) | iTerm2、Windows Terminal、Kitty、Ghostty 和 Alacritty。 |

## 日间 · Evening Flight II

夕阳映亮云层，雨燕掠过田野。终端以深靛蓝为底，配上奶油色文字，选区用杏色突出显示。[Updraft](../../backgrounds/2-updraft.webp) 和 [Blue Hour](../../backgrounds/3-blue-hour.webp) 仅提供静态壁纸。

![日间壁纸上，红色风筝飞过田野，前景是 Neovim 和 Foot 窗口](../../preview.png)

## 夜间 · West Lake, Hangzhou

风筝朝相反的方向飞去。湖中映着塔影，柳枝在水面上方轻摇。Night 以浓墨色为底，文字用冷蓝色，焦点和选区用金色标示。[Ink](../../night/backgrounds/2-ink.webp) 是一幅更为静谧的静态壁纸。

![夜间桌面效果图，Shell 采用金色和蓝色](../../night/preview.png)

两款主题都采用深色配色。日间预览是安装 Omarchy 主题后在无显示器的 Sway 会话中截取的画面，夜间预览则是效果图。

## 同时安装两款主题

**仅适用于 Omarchy。** 安装脚本会将两款主题复制到 `~/.config/omarchy/themes/`，不会切换当前主题。只要其中任一主题已存在，脚本就会拒绝覆盖。无需 root 权限、钩子或额外服务。

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
```

也可以选择 **Code → Download ZIP**，解压后在解压目录中运行 `bash install.sh`。如果直接通过 Omarchy 的 URL 安装功能安装，则只会安装 Day。

按 **Super + Ctrl + T** 选择主题，或运行以下任一命令：

```sh
omarchy theme set evening-flight-day
```

```sh
omarchy theme set evening-flight-night
```

如需移除两款主题，请先切换到其他主题，再将 `evening-flight-day` 和 `evening-flight-night` 移出主题目录。如需更新，请先按上述步骤移除旧版，再运行新版安装脚本。

### 动态壁纸

按 **Super + Ctrl + W**，在每款主题中选择第一张壁纸。如果使用的是支持 OWE 的 Quattro 版本，请启用动画和壁纸入场效果，并接通交流电源。这两张静态壁纸各配有 **5 秒入场动画**和 **16 秒循环动画**，均为 24 帧/秒的 4K H.264 无声视频。入场动画是桌面过渡效果，不能替代引导加载程序。关闭动画后，仍可使用原图。

[日间入场动画](../../backgrounds/intros/1-evening-flight.mp4) · [日间循环动画](../../backgrounds/loops/1-evening-flight.mp4) · [夜间入场动画](../../night/backgrounds/intros/1-west-lake.mp4) · [夜间循环动画](../../night/backgrounds/loops/1-west-lake.mp4)

## iPhone 和 iPhone Duo

![日间和夜间壁纸预览，每组从左到右依次为手机、外屏、展开后的竖屏和横屏](../../ios/preview.jpg)

[浏览全部 16 张 PNG 图片](../../ios/)。先选 `day` 或 `night`，再选屏幕。`lock` 版保留画作的清晰细节，配套的 `home` 版则将画面柔化，让图标更易辨认。在**设置 → 墙纸**中添加锁定屏幕照片，再用配套图片自定主屏幕。如果使用的是已柔化的版本，请关闭额外的模糊效果。

- `iphone` — 1320 × 2868，长屏 iPhone（按 Pro Max 画布尺寸制作）
- `duo-outer` — 1398 × 2034，外屏
- `duo-inner-portrait` — 1878 × 2670，展开后竖屏显示
- `duo-inner` — 2670 × 1878，展开后横屏显示

竖屏版向上延展了天空，为时钟留出空间，并重新调整了前景构图。这些都是独立的静态图片，不是配置描述文件，也不会随昼夜自动切换。保存前，请在 iOS 预览中确认裁剪效果。

## 终端与 Shell 配色

两款主题都包含 `colors.toml`、精简版 `shell.toml` 和一张供 Fastfetch 使用的像素风筝图。Quattro 会在本地生成应用配色。安装两款 Omarchy 主题后，可以在支持 Kitty 图形协议的终端中运行以下命令，显示 Night 的风筝：

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

[独立配置文件](../../ports/)均提供 Day 和 Night 两个版本。在 iTerm2 中导入 `.itermcolors` 文件；在 Windows Terminal 中，将每个 `.json` 对象添加到 `schemes` 数组。其他终端请在相应的配置中引入 `.kitty.conf`、`.ghostty.conf` 或 `.alacritty.toml` 文件。CSS 文件提供 `--ef-*` 自定义属性。

## 验证与鸣谢

已在 [Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c) 上测试无图形界面安装和 Day → Night → Day 主题切换。测试涵盖主题选择、配套文件路径、Shell 配色和模板生成，不包括实际硬件上的视频播放。

桌面画作出自 Handkite 系列。Shell 布局改编自 Oath Awake 和 Omarchy。上游软件的许可条款见 [LICENSE-Omarchy.txt](../../LICENSE-Omarchy.txt)，这些条款不授予画作的使用许可。
