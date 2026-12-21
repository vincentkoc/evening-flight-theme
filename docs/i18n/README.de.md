[![Ein roter Flugdrachen, tagsüber über einem Feld und nachts über dem Westsee, mit simuliertem Bildschirmrahmen](../../panorama/preview.jpg)](../../panorama/)

# Evening Flight

Ein roter Drachen, zwei Himmel. Kombiniere ein gemaltes Hintergrundbild mit den passenden Farben für Terminal und Editor.

[![4K-Hintergrundbilder](https://img.shields.io/badge/4K-wallpapers-324C68)](#hintergrundbilder) [![Omarchy: Tag und Nacht](https://img.shields.io/badge/Omarchy-Day_%2B_Night-795640)](#beide-themes-installieren) [![vincentkoc unterstützen](https://img.shields.io/badge/Sponsor-vincentkoc-b03b70)](https://github.com/sponsors/vincentkoc)

[English](../../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Русский](README.ru.md)

## Hintergrundbilder

[Tag · 4K-PNG](../../backgrounds/1-evening-flight.png) · [Nacht · 4K-JPEG](../../night/backgrounds/1-west-lake.jpg) · [MacBook · 16:10-HEIC](../../macos/wallpapers/Evening-Flight-MacBook.heic) · [iPhone und iPhone Duo](#iphone-und-iphone-duo)

Für ein statisches Hintergrundbild öffnest du die gewünschte Datei und wählst **Download raw file**. Eine Installation ist nicht nötig. Der schwarze Streifen im Panorama oben zeigt, wo die beiden Monitore aneinanderstoßen. Im Hintergrundbild selbst ist er nicht zu sehen.

| Einsatzbereich | Was du verwenden kannst |
| --- | --- |
| [macOS](../../macos/) | Eine einzige HEIC-Datei wechselt je nach heller oder dunkler Darstellung zwischen den beiden Gemälden. Wähle [16:9](../../macos/wallpapers/Evening-Flight-4K.heic) oder [16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic). |
| [Linux](../../linux/) | Aufeinander abgestimmte Hintergrundbildpaare für GNOME und KDE Plasma, Farbschemata für Plasma und eigenständige Stile für Waybar, Rofi, Mako und Hyprlock. |
| [Omarchy](#beide-themes-installieren) | Installiere Day und Night zusammen, um animierte 4K-Hintergründe und passende Shell-Farben zu erhalten. |
| [Zwei Monitore oder ein Ultrawide-Monitor](../../panorama/) | Wähle ein Panorama mit 7680 × 2160 Pixeln oder zwei zusammenpassende Teilbilder mit je 3840 × 2160 Pixeln. |
| [Editoren](../../editors/) | Zed, VS Code, Cursor, Neovim und Base24 sowie [Xcode](../../macos/xcode/) und [Raycast](../../macos/raycast/). |
| [Terminals](../../ports/) | iTerm2, Windows Terminal, Kitty, Ghostty und Alacritty. |

## Tag · Evening Flight II

Die Abendsonne lässt die Wolken aufleuchten, während Mauersegler über das Feld fliegen. Im Terminal steht cremefarbene Schrift auf dunklem Indigo. Markierungen sind apricotfarben. [Updraft](../../backgrounds/2-updraft.webp) und [Blue Hour](../../backgrounds/3-blue-hour.webp) gibt es nur als Standbilder.

![Neovim und Foot vor dem Day-Hintergrund mit einem roten Drachen über einem Feld](../../preview.png)

## Nacht · West Lake, Hangzhou

Der Drachen fliegt in die andere Richtung. Weidenzweige wiegen sich über dem Spiegelbild der Pagode. Die Farbpalette von Night kombiniert kühlblaue Schrift mit einem tintendunklen Hintergrund. Gold hebt den Fokus und die Auswahl hervor. [Ink](../../night/backgrounds/2-ink.webp) ist ein ruhigeres Standbild.

![Desktop-Entwurf für Night mit einer Shell in Gold und Blau](../../night/preview.png)

Beide Farbpaletten sind dunkel. Day zeigt das installierte Omarchy-Theme in einer Sway-Sitzung ohne Bildschirm. Night ist ein Entwurf.

## Beide Themes installieren

**Nur für Omarchy.** Das Installationsskript kopiert beide Themes nach `~/.config/omarchy/themes/`, ohne das aktive Theme zu ändern. Es überschreibt keines der beiden Themes. Du brauchst weder Root-Rechte noch Hooks oder zusätzliche Dienste.

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
```

Alternativ kannst du **Code → Download ZIP** wählen, das Archiv entpacken und im entpackten Ordner `bash install.sh` ausführen. Wenn du das Theme in Omarchy direkt über die URL installierst, erhältst du nur Day.

Wähle mit **Super + Ctrl + T** ein Theme aus oder führe einen der folgenden Befehle aus:

```sh
omarchy theme set evening-flight-day
```

```sh
omarchy theme set evening-flight-night
```

Um beide Themes zu entfernen, wechsle zuerst zu einem anderen Theme. Verschiebe dann `evening-flight-day` und `evening-flight-night` aus dem Theme-Verzeichnis an einen anderen Ort. Für ein Update gehst du genauso vor und führst anschließend das neue Installationsskript aus.

### Animationen

Wähle in jedem Theme das erste Hintergrundbild aus (**Super + Ctrl + W**). Aktiviere in einer Quattro-Version mit OWE-Unterstützung die Animationen und die Intros für Hintergrundbilder. Schließe das Gerät ans Stromnetz an. Zu jedem der beiden Standbilder gibt es ein **5 Sekunden langes Intro** und eine **16 Sekunden lange Endlosschleife**, beide ohne Ton in 4K mit H.264 und 24 Bildern pro Sekunde. Das Intro ist ein Übergang auf dem Desktop und ersetzt keinen Bootloader. Bei deaktivierten Animationen bleibt das Originalbild verfügbar.

[Intro für Day](../../backgrounds/intros/1-evening-flight.mp4) · [Schleife für Day](../../backgrounds/loops/1-evening-flight.mp4) · [Intro für Night](../../night/backgrounds/intros/1-west-lake.mp4) · [Schleife für Night](../../night/backgrounds/loops/1-west-lake.mp4)

## iPhone und iPhone Duo

![Tag und Nacht, jeweils von links: iPhone, Außendisplay, aufgeklappt im Hochformat und im Querformat](../../ios/preview.jpg)

[Alle 16 PNG-Dateien ansehen](../../ios/). Wähle zuerst `day` oder `night` und dann das Display. In der Version `lock` bleibt das Gemälde scharf. In der passenden Version `home` ist es leicht weichgezeichnet, damit die App-Symbole besser zu erkennen sind. Füge unter **Einstellungen → Hintergrundbild** das Foto für den Sperrbildschirm hinzu und passe dann den Home-Bildschirm mit dem zugehörigen Bild an. Wenn du die bereits weichgezeichnete Version verwendest, deaktiviere den zusätzlichen Weichzeichner.

- `iphone` — 1320 × 2868, langes iPhone-Format (Abmessungen des Pro Max)
- `duo-outer` — 1398 × 2034, Außendisplay
- `duo-inner-portrait` — 1878 × 2670, aufgeklappt im Hochformat
- `duo-inner` — 2670 × 1878, aufgeklappt im Querformat

Im Hochformat ist der Himmel nach oben erweitert, um Platz für die Uhr zu lassen. Der Bildausschnitt im Vordergrund ist entsprechend angepasst. Es handelt sich um einzelne Standbilder, nicht um ein Profil oder eine automatische Umschaltung zwischen Tag und Nacht. Prüfe vor dem Speichern den Bildausschnitt in der iOS-Vorschau.

## Terminals und Shell-Farben

Beide Varianten enthalten `colors.toml`, eine kompakte `shell.toml` und einen Drachen in Pixelgrafik für Fastfetch. Quattro erzeugt die Anwendungsfarben lokal. Nach der Installation beider Omarchy-Themes kannst du den Drachen aus Night in einem Terminal mit Unterstützung für das Kitty-Grafikprotokoll anzeigen:

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

Die [separat nutzbaren Dateien](../../ports/) gibt es jeweils als Paar für Day und Night. Importiere die `.itermcolors`-Dateien in iTerm2. Füge in Windows Terminal jedes `.json`-Objekt zum Array `schemes` hinzu. Binde die Datei `.kitty.conf`, `.ghostty.conf` oder `.alacritty.toml` in die Konfiguration des jeweiligen Terminals ein. Die CSS-Dateien stellen benutzerdefinierte Eigenschaften mit dem Namensmuster `--ef-*` bereit.

## Tests und Mitwirkende

Die Installation ohne grafische Oberfläche und der Wechsel Day → Night → Day wurden mit [Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c) getestet. Geprüft wurden die Theme-Auswahl, die Pfade zu den zugehörigen Dateien, die Shell-Farben und die Vorlagenerzeugung, nicht die Wiedergabe auf echter Hardware.

Die Desktop-Gemälde stammen aus der Reihe Handkite. Das Shell-Layout basiert auf Oath Awake und Omarchy. Die Lizenzbedingungen der zugrunde liegenden Software stehen in [LICENSE-Omarchy.txt](../../LICENSE-Omarchy.txt). Sie gelten nicht für die Kunstwerke.
