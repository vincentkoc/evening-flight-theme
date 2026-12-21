[![A red kite over a field by day and over West Lake at night, with a simulated monitor bezel](panorama/preview.jpg)](panorama/)

# Evening Flight

One red kite, two skies. Pair a painted wallpaper with matching colours for your terminal and editor.

[![4K wallpapers](https://img.shields.io/badge/4K-wallpapers-324C68)](#wallpapers) [![Omarchy: Day and Night](https://img.shields.io/badge/Omarchy-Day_%2B_Night-795640)](#install-both) [![Sponsor vincentkoc](https://img.shields.io/badge/Sponsor-vincentkoc-b03b70)](https://github.com/sponsors/vincentkoc)

**English** · [简体中文](docs/i18n/README.zh-CN.md) · [日本語](docs/i18n/README.ja.md) · [한국어](docs/i18n/README.ko.md) · [Español](docs/i18n/README.es.md) · [Français](docs/i18n/README.fr.md) · [Deutsch](docs/i18n/README.de.md) · [Русский](docs/i18n/README.ru.md)

## Wallpapers

[Day · 4K PNG](backgrounds/1-evening-flight.png) · [Night · 4K JPEG](night/backgrounds/1-west-lake.jpg) · [MacBook · 16:10 HEIC](macos/wallpapers/Evening-Flight-MacBook.heic) · [iPhone and iPhone Duo](#iphone-and-iphone-duo)

For a still wallpaper, open a file and choose **Download raw file**. No installer needed. The black seam in the panorama above shows where two monitors meet. It isn't in the wallpaper.

| Where | What to use |
| --- | --- |
| [macOS](macos/) | One HEIC switches between the two paintings with Light and Dark appearance. Choose [16:9](macos/wallpapers/Evening-Flight-4K.heic) or [16:10](macos/wallpapers/Evening-Flight-MacBook.heic). |
| [Linux](linux/) | Paired GNOME and KDE Plasma backgrounds, Plasma colours and standalone Waybar, Rofi, Mako and Hyprlock styles. |
| [Omarchy](#install-both) | Install Day and Night together for animated 4K backgrounds and matching shell colours. |
| [Two displays or ultrawide](panorama/) | Choose one 7680 × 2160 panorama or two matching 3840 × 2160 panels. |
| [Editors](editors/) | Zed, VS Code, Cursor, Neovim and Base24, plus [Xcode](macos/xcode/) and [Raycast](macos/raycast/). |
| [Terminals](ports/) | iTerm2, Windows Terminal, Kitty, Ghostty and Alacritty. |

## Day · Evening Flight II

Late sun catches the clouds as swifts cross the field. The terminal pairs cream text with dark indigo and apricot selections. [Updraft](backgrounds/2-updraft.webp) and [Blue Hour](backgrounds/3-blue-hour.webp) are stills only.

![Neovim and Foot over the Day wallpaper, with a red kite above a field](preview.png)

## Night · West Lake, Hangzhou

The kite flies the other way. Willow branches sway above the pagoda’s reflection. The Night palette uses cool blue text on deep ink, with gold for focus and selection. [Ink](night/backgrounds/2-ink.webp) is a quieter still.

![Night desktop mockup with a gold and blue shell](night/preview.png)

Both palettes are dark. Day shows the installed Omarchy theme in a headless Sway session. Night is a mockup.

## Install both

**Omarchy only.** The installer copies both themes to `~/.config/omarchy/themes/` without changing your selection. It refuses to overwrite either theme. No root access, hooks or extra services are needed.

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
```

Alternatively, use **Code → Download ZIP**, extract the archive and run `bash install.sh` in the extracted folder. A direct Omarchy URL install gives you Day only.

Choose a theme with **Super + Ctrl + T** or run one of these commands:

```sh
omarchy theme set evening-flight-day
```

```sh
omarchy theme set evening-flight-night
```

To remove both themes, switch to another theme first, then move `evening-flight-day` and `evening-flight-night` out of the themes directory. To update, follow the same steps and run the new installer.

### Motion

Select the first wallpaper in each theme (**Super + Ctrl + W**). On an OWE-capable Quattro build, enable animations and background intros, and connect AC power. Each still has a matching **5-second intro** and **16-second loop**, silent 4K H.264 at 24 fps. The intro is a desktop transition, not a bootloader replacement. The original image remains available when motion is off.

[Day intro](backgrounds/intros/1-evening-flight.mp4) · [Day loop](backgrounds/loops/1-evening-flight.mp4) · [Night intro](night/backgrounds/intros/1-west-lake.mp4) · [Night loop](night/backgrounds/loops/1-west-lake.mp4)

## iPhone and iPhone Duo

![Day and night, from left: phone, cover, unfolded portrait and landscape](ios/preview.jpg)

[Browse the 16 PNGs](ios/). Choose `day` or `night`, then the display. The `lock` image keeps the painting sharp. The `home` companion softens the painting for icon legibility. In **Settings → Wallpaper**, add the lock photo, then customize the Home Screen with its companion. Turn off extra blur if using the already softened version.

- `iphone` — 1320 × 2868, tall iPhone (Pro Max canvas)
- `duo-outer` — 1398 × 2034, cover
- `duo-inner-portrait` — 1878 × 2670, unfolded upright
- `duo-inner` — 2670 × 1878, unfolded landscape

Portrait editions extend the sky for the clock and reframe the foreground. These are individual stills, not a profile or an automatic day/night switch. Check the crop in the iOS preview before saving.

## Terminals and shell colours

Both variants include `colors.toml`, compact `shell.toml`, and a pixel kite for Fastfetch. Quattro generates application colours locally. After installing both Omarchy themes, you can show the Night kite in a terminal that supports Kitty graphics:

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

[Standalone files](ports/) come in Day and Night pairs. Import `.itermcolors` in iTerm2; add each `.json` object to the Windows Terminal `schemes` array. Include the `.kitty.conf`, `.ghostty.conf` or `.alacritty.toml` file in the corresponding terminal configuration. The CSS files expose `--ef-*` custom properties.

## Verification and credits

Headless install and Day → Night → Day tested with [Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c). This checks theme selection, companion paths, shell colours and template generation, not hardware playback.

Desktop artwork from the Handkite series. Shell layout adapted from Oath Awake and Omarchy; upstream software terms are in [LICENSE-Omarchy.txt](LICENSE-Omarchy.txt), not a licence for the artwork.
