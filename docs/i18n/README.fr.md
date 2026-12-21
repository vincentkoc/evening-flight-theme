[![Un cerf-volant rouge au-dessus d’un champ le jour et du lac de l’Ouest la nuit, avec une bande qui simule les bords des écrans](../../panorama/preview.jpg)](../../panorama/)

# Evening Flight

Un cerf-volant rouge, deux ciels. Associez un fond d’écran peint à une palette de couleurs assortie pour votre terminal et votre éditeur.

[![Fonds d’écran 4K](https://img.shields.io/badge/4K-wallpapers-324C68)](#fonds-décran) [![Omarchy : Jour et Nuit](https://img.shields.io/badge/Omarchy-Day_%2B_Night-795640)](#installer-les-deux-thèmes) [![Soutenir vincentkoc](https://img.shields.io/badge/Sponsor-vincentkoc-b03b70)](https://github.com/sponsors/vincentkoc)

[English](../../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Русский](README.ru.md)

## Fonds d’écran

[Jour · PNG 4K](../../backgrounds/1-evening-flight.png) · [Nuit · JPEG 4K](../../night/backgrounds/1-west-lake.jpg) · [MacBook · HEIC 16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic) · [iPhone et iPhone Duo](#iphone-et-iphone-duo)

Pour utiliser un fond d’écran fixe, ouvrez le fichier et sélectionnez **Download raw file**. Vous n’avez rien à installer. La bande noire sur le panorama ci-dessus marque la jonction entre les deux écrans. Elle ne figure pas sur le fond d’écran.

| Plateforme ou configuration | Que choisir ? |
| --- | --- |
| [macOS](../../macos/) | Un seul fichier HEIC alterne entre les deux peintures selon le mode d’apparence, clair ou sombre. Choisissez le format [16:9](../../macos/wallpapers/Evening-Flight-4K.heic) ou [16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic). |
| [Linux](../../linux/) | Des fonds d’écran assortis par paires pour GNOME et KDE Plasma, des palettes de couleurs pour Plasma et des styles indépendants pour Waybar, Rofi, Mako et Hyprlock. |
| [Omarchy](#installer-les-deux-thèmes) | Installez ensemble les thèmes Jour (Day) et Nuit (Night) pour profiter de fonds d’écran animés en 4K et de couleurs assorties dans le shell. |
| [Deux écrans ou un écran ultralarge](../../panorama/) | Choisissez un panorama de 7680 × 2160 ou deux volets assortis de 3840 × 2160. |
| [Éditeurs](../../editors/) | Zed, VS Code, Cursor, Neovim et Base24, ainsi que [Xcode](../../macos/xcode/) et [Raycast](../../macos/raycast/). |
| [Terminaux](../../ports/) | iTerm2, Windows Terminal, Kitty, Ghostty et Alacritty. |

## Jour · Evening Flight II

Le soleil de fin de journée éclaire les nuages tandis que les martinets survolent le champ. Dans le terminal, le texte crème se détache sur un fond indigo foncé et la sélection se teinte d’abricot. [Updraft](../../backgrounds/2-updraft.webp) et [Blue Hour](../../backgrounds/3-blue-hour.webp) ne sont disponibles qu’en images fixes.

![Neovim et Foot sur le fond d’écran Jour, avec un cerf-volant rouge au-dessus d’un champ](../../preview.png)

## Nuit · West Lake, Hangzhou

Le cerf-volant vole dans l’autre sens. Les branches des saules oscillent au-dessus du reflet de la pagode. La palette Nuit associe un texte bleu froid à un fond d’encre sombre et réserve le doré au focus et à la sélection. [Ink](../../night/backgrounds/2-ink.webp) est une image fixe plus discrète.

![Maquette du bureau avec le thème Nuit et un shell aux tons dorés et bleus](../../night/preview.png)

Les deux palettes sont sombres. La capture de Jour montre le thème Omarchy installé dans une session Sway sans écran physique. L’aperçu de Nuit est une maquette.

## Installer les deux thèmes

**Pour Omarchy uniquement.** Le programme d’installation copie les deux thèmes dans `~/.config/omarchy/themes/` sans modifier votre sélection. Il refuse d’écraser l’un ou l’autre des thèmes. Aucun accès root, hook ou service supplémentaire n’est nécessaire.

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
```

Vous pouvez aussi choisir **Code → Download ZIP**, décompresser l’archive et exécuter `bash install.sh` dans le dossier obtenu. Une installation directe par URL dans Omarchy ne vous donne que le thème Jour.

Choisissez un thème avec **Super + Ctrl + T** ou exécutez l’une des commandes suivantes :

```sh
omarchy theme set evening-flight-day
```

```sh
omarchy theme set evening-flight-night
```

Pour supprimer les deux thèmes, passez d’abord à un autre thème, puis déplacez `evening-flight-day` et `evening-flight-night` hors du répertoire des thèmes. Pour les mettre à jour, suivez les mêmes étapes, puis lancez le nouveau programme d’installation.

### Animations

Sélectionnez le premier fond d’écran de chaque thème (**Super + Ctrl + W**). Si votre version de Quattro prend en charge OWE, activez les animations et les introductions des fonds d’écran, puis branchez votre ordinateur sur le secteur. À chaque image fixe correspondent une **introduction de 5 secondes** et une **boucle de 16 secondes**, toutes deux en 4K H.264 à 24 images par seconde, sans son. L’introduction est une transition sur le bureau. Elle ne remplace pas le chargeur d’amorçage. L’image d’origine reste disponible lorsque les animations sont désactivées.

[Introduction du thème Jour](../../backgrounds/intros/1-evening-flight.mp4) · [Boucle du thème Jour](../../backgrounds/loops/1-evening-flight.mp4) · [Introduction du thème Nuit](../../night/backgrounds/intros/1-west-lake.mp4) · [Boucle du thème Nuit](../../night/backgrounds/loops/1-west-lake.mp4)

## iPhone et iPhone Duo

![Jour et Nuit, de gauche à droite : téléphone, écran externe, appareil déplié en mode portrait puis en mode paysage](../../ios/preview.jpg)

[Parcourez les 16 fichiers PNG](../../ios/). Choisissez `day` ou `night`, puis l’écran. L’image `lock` préserve la netteté de la peinture. La version `home` l’adoucit pour que les icônes restent bien lisibles. Dans **Réglages → Fond d’écran**, ajoutez la photo de l’écran verrouillé, puis personnalisez l’écran d’accueil avec l’image assortie. Si vous utilisez la version déjà adoucie, désactivez le flou supplémentaire.

- `iphone` — 1320 × 2868, iPhone au format allongé (dimensions du Pro Max)
- `duo-outer` — 1398 × 2034, écran externe
- `duo-inner-portrait` — 1878 × 2670, appareil déplié en mode portrait
- `duo-inner` — 2670 × 1878, appareil déplié en mode paysage

Dans les versions portrait, le ciel est prolongé pour laisser de la place à l’horloge et le premier plan est recadré. Il s’agit d’images fixes individuelles, et non d’un profil ou d’un système de bascule automatique entre le jour et la nuit. Vérifiez le cadrage dans l’aperçu d’iOS avant d’enregistrer.

## Terminaux et couleurs du shell

Les deux variantes comprennent `colors.toml`, un fichier `shell.toml` compact et un cerf-volant en pixel art pour Fastfetch. Quattro génère les couleurs des applications en local. Une fois les deux thèmes Omarchy installés, vous pouvez afficher le cerf-volant du thème Nuit dans un terminal compatible avec le protocole graphique de Kitty :

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

Les [fichiers autonomes](../../ports/) sont proposés par paires, un pour le thème Jour et un pour le thème Nuit. Importez les fichiers `.itermcolors` dans iTerm2 et ajoutez chaque objet `.json` au tableau `schemes` de Windows Terminal. Incluez le fichier `.kitty.conf`, `.ghostty.conf` ou `.alacritty.toml` dans la configuration du terminal correspondant. Les fichiers CSS mettent à disposition des propriétés personnalisées de la forme `--ef-*`.

## Vérification et crédits

L’installation sans interface graphique et la séquence Jour → Nuit → Jour ont été testées avec [Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c). Ces tests vérifient la sélection du thème, les chemins des fichiers associés, les couleurs du shell et la génération des modèles, mais pas la lecture vidéo sur du matériel réel.

Les illustrations du bureau sont issues de la série Handkite. La disposition du shell est adaptée d’Oath Awake et d’Omarchy. Les conditions de licence des logiciels d’origine figurent dans [LICENSE-Omarchy.txt](../../LICENSE-Omarchy.txt) et n’accordent aucune licence sur les illustrations.
