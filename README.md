# Evening Flight

One red kite, two skies. Painted desktops for Omarchy, macOS and Linux, with matching editor, terminal and phone themes.

[Day · 4K PNG](backgrounds/1-evening-flight.png) · [Night · 4K JPEG](night/backgrounds/1-west-lake.jpg) · [iOS](ios/) · [Terminal palettes](ports/) · [Install both Omarchy themes](#install-both)

## Choose a desktop

- **[macOS](macos/)** — appearance-aware 4K and MacBook wallpapers, Xcode and Raycast.
- **[Linux](linux/)** — paired GNOME and KDE Plasma backgrounds, Plasma colours and standalone Waybar, Rofi, Mako and Hyprlock styles.
- **[Omarchy](#install-both)** — animated 4K desktops with native shell palettes. The root installer is only for Omarchy.
- **[Editors](editors/)** — Zed, VS Code/Cursor, Neovim and Base24.
- **[Two displays](panorama/)** — 7680 × 2160 panoramas and matched left and right 4K panels.

[![Day and Night across two monitors, with a simulated bezel](panorama/preview.jpg)](panorama/)

## Day · Evening Flight II

![Day desktop illustration with the apricot and indigo shell](preview.png)

Late sun on a cloud bank, swifts crossing the field, wind in the grass. Day keeps the original dark indigo terminal with cream text and apricot selections. [Updraft](backgrounds/2-updraft.webp) and [Blue Hour](backgrounds/3-blue-hour.webp) are still-only alternatives.

## Night · West Lake, Hangzhou

![Night desktop illustration with the shoreline gold and blue shell](night/preview.png)

The kite flies the other way. Willow branches sway as the reflections move beneath the pagoda. Cool blue type on deep ink, with gold for focus and selection. [Ink](night/backgrounds/2-ink.webp) is a quieter still-only alternative.

The two desktop previews are illustrative mockups, not live screenshots. For the untouched 3840 × 2160 files, open the Day or Night link above and choose **Download raw file**.

## Install both

Clone with a GitHub account that can read this repository, or use **Code → Download ZIP** and open a terminal in the extracted folder.

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
omarchy theme set evening-flight-day
```

If you downloaded the ZIP, start at `bash install.sh`. No root, hooks or extra services. The installer copies only the two desktop themes to `~/.config/omarchy/themes/`. It refuses to overwrite an existing theme and does not change your selection. Use **Super + Ctrl + T** or:

```sh
omarchy theme set evening-flight-night
```

For updates or removal, switch to another theme first and move `evening-flight-day` and `evening-flight-night` out of the themes directory. Run the installer again from the new version to update. A direct Omarchy URL install only selects the root theme (Day); use the paired installer to get both.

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

## Beyond Omarchy

Both variants include `colors.toml`, compact `shell.toml`, and a pixel kite for Fastfetch. Quattro generates application colours locally. For a Kitty graphics compatible terminal, try:

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

[Standalone files](ports/) come in Day and Night pairs. Import `.itermcolors` in iTerm2; add each `.json` object to the Windows Terminal `schemes` array. Include the `.kitty.conf`, `.ghostty.conf` or `.alacritty.toml` file in the corresponding terminal configuration. The CSS files expose `--ef-*` custom properties.

### Verification and credits

Headless install and Day → Night → Day tested with [Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c). This checks theme selection, companion paths, shell colours and template generation, not hardware playback. Desktop artwork from the Handkite series. Shell layout adapted from Oath Awake and Omarchy; upstream software terms are in [LICENSE-Omarchy.txt](LICENSE-Omarchy.txt), not a licence for the artwork.
