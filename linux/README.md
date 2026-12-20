# Evening Flight · Linux

[Evening Flight II](../backgrounds/1-evening-flight.png) in sunlight, [West Lake](../night/backgrounds/1-west-lake.jpg) after dark. These packs use the original 3840 × 2160 stills, not the Omarchy animation player. The palettes follow [Day](../colors.toml) and [Night](../night/colors.toml): **both have dark surfaces**, with apricot on indigo by day and gold on ink at night.

From the repository root, choose **one** command (Python 3.8+ and GNU `mv`, no `sudo`):

```sh
python3 linux/install.py gnome
python3 linux/install.py kde
python3 linux/install.py hyprland
python3 linux/install.py all     # all three instead
```

The installer copies the selected packs into `data=${XDG_DATA_HOME:-$HOME/.local/share}`. It stages everything first, refuses existing destinations (including broken symlinks), and prints each installed path. Nothing is selected, launched or added to startup. The GNOME and Hyprlock source files are templates: use the **installed** versions with absolute paths. Each pack gets its own stills so you can remove the checkout or another pack independently.

## GNOME 42+

Reopen **Settings → Appearance** and choose **Evening Flight** from Background. Choose the paired entry rather than importing a single picture. Default and Dark appearance use `filename` and `filename-dark` respectively. Installed paths under `data`:

- `gnome-background-properties/evening-flight.xml`
- `backgrounds/evening-flight/`

## KDE Plasma 6

Right-click the desktop, open its wallpaper settings, select **Image**, then **Evening Flight**. Plasma can pick `contents/images/` or `contents/images_dark/` based on the current appearance. Choose **Evening Flight Day** or **Evening Flight Night** separately in **System Settings → Colors & Themes → Colors**. Both schemes count as dark; switching between them alone won't force the daylight painting. To pin Day, select the PNG directly from `contents/images/` or use the light wallpaper override where available.

- `wallpapers/EveningFlight/`
- `color-schemes/EveningFlightDay.colors`
- `color-schemes/EveningFlightNight.colors`

## Hyprland and standalone Wayland apps

`evening-flight/hyprland/` contains independent `day/` and `night/` sets. Use these arguments in your own launch commands. **Do not start a second bar or notification daemon** if one is already running. Waybar uses your existing module layout; Rofi needs a Wayland-capable build on a Wayland-only session.

```sh
ef="${XDG_DATA_HOME:-$HOME/.local/share}/evening-flight/hyprland/day"  # or night
waybar -s "$ef/waybar.css"
rofi -show drun -theme "$ef/rofi.rasi"
mako -c "$ef/mako.conf"
```

Hyprlock puts the clock and password field on the left by day, right by night. The standalone file uses Hyprlock's default authentication; retain your own authentication settings if you use a custom setup. **Only when ready to lock**, run `hyprlock -c "$ef/hyprlock.conf"`. The installer rejects `#`, `$` and line breaks in the Hyprlock data path to avoid configuration parsing ambiguities.

## Update or remove

Select another wallpaper and scheme first, and remove any app launch references. Move just the installed paths listed above out of the data directory. Re-run the desired install command to update. If you move your home or data directory, reinstall to resolve the new paths.
