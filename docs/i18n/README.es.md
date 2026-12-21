[![Una cometa roja sobre un campo de día y sobre el lago del Oeste de noche, con una franja que simula el marco de los monitores](../../panorama/preview.jpg)](../../panorama/)

# Evening Flight

Una cometa roja, dos cielos. Combina un fondo de pantalla pintado con una paleta de colores a juego para tu terminal y tu editor.

[![Fondos de pantalla 4K](https://img.shields.io/badge/4K-wallpapers-324C68)](#fondos-de-pantalla) [![Omarchy: Día y Noche](https://img.shields.io/badge/Omarchy-Day_%2B_Night-795640)](#instalar-ambos-temas) [![Patrocina a vincentkoc](https://img.shields.io/badge/Sponsor-vincentkoc-b03b70)](https://github.com/sponsors/vincentkoc)

[English](../../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md)

## Fondos de pantalla

[Día · PNG 4K](../../backgrounds/1-evening-flight.png) · [Noche · JPEG 4K](../../night/backgrounds/1-west-lake.jpg) · [MacBook · HEIC 16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic) · [iPhone y iPhone Duo](#iphone-y-iphone-duo)

Para usar un fondo estático, abre el archivo y selecciona **Download raw file**. No necesitas instalar nada. La franja negra de la panorámica de arriba indica dónde se juntan los dos monitores. No aparece en el fondo de pantalla.

| Plataforma o configuración | Qué usar |
| --- | --- |
| [macOS](../../macos/) | Un único archivo HEIC alterna entre las dos pinturas según el modo de apariencia, claro u oscuro. Elige entre [16:9](../../macos/wallpapers/Evening-Flight-4K.heic) y [16:10](../../macos/wallpapers/Evening-Flight-MacBook.heic). |
| [Linux](../../linux/) | Parejas de fondos para GNOME y KDE Plasma, esquemas de color para Plasma y estilos independientes para Waybar, Rofi, Mako y Hyprlock. |
| [Omarchy](#instalar-ambos-temas) | Instala juntos los temas Día (Day) y Noche (Night) para disfrutar de fondos animados en 4K y colores a juego en la shell. |
| [Dos pantallas o una ultrapanorámica](../../panorama/) | Elige una panorámica de 7680 × 2160 o dos imágenes complementarias de 3840 × 2160. |
| [Editores](../../editors/) | Zed, VS Code, Cursor, Neovim y Base24, además de [Xcode](../../macos/xcode/) y [Raycast](../../macos/raycast/). |
| [Terminales](../../ports/) | iTerm2, Windows Terminal, Kitty, Ghostty y Alacritty. |

## Día · Evening Flight II

El sol de la tarde ilumina las nubes mientras los vencejos cruzan el campo. La terminal combina texto de color crema sobre un fondo índigo oscuro con selecciones de color albaricoque. [Updraft](../../backgrounds/2-updraft.webp) y [Blue Hour](../../backgrounds/3-blue-hour.webp) solo están disponibles como imágenes estáticas.

![Neovim y Foot sobre el fondo de Día, con una cometa roja sobre un campo](../../preview.png)

## Noche · West Lake, Hangzhou

La cometa vuela en sentido contrario. Las ramas de los sauces se mecen sobre el reflejo de la pagoda. La paleta de Noche usa un azul frío para el texto sobre un fondo de tinta oscura y reserva el dorado para el foco y la selección. [Ink](../../night/backgrounds/2-ink.webp) es una imagen estática más discreta.

![Maqueta del escritorio de Noche con la shell en dorado y azul](../../night/preview.png)

Ambas paletas son oscuras. La captura de Día muestra el tema de Omarchy instalado en una sesión de Sway sin monitor. La imagen de Noche es una maqueta.

## Instalar ambos temas

**Solo para Omarchy.** El instalador copia ambos temas en `~/.config/omarchy/themes/` sin cambiar el tema que tienes seleccionado. No sobrescribe ninguno de los dos. No se necesitan permisos de administrador, hooks ni servicios adicionales.

```sh
git clone https://github.com/vincentkoc/evening-flight-theme.git
cd evening-flight-theme
bash install.sh
```

También puedes elegir **Code → Download ZIP**, descomprimir el archivo y ejecutar `bash install.sh` en la carpeta resultante. Si instalas el tema directamente desde la URL en Omarchy, solo obtendrás el tema Día.

Elige un tema con **Super + Ctrl + T** o ejecuta uno de estos comandos:

```sh
omarchy theme set evening-flight-day
```

```sh
omarchy theme set evening-flight-night
```

Para quitar ambos temas, cambia primero a otro tema y luego mueve `evening-flight-day` y `evening-flight-night` fuera del directorio de temas. Para actualizarlos, sigue esos mismos pasos y ejecuta el nuevo instalador.

### Animaciones

Selecciona el primer fondo de cada tema (**Super + Ctrl + W**). Si tu versión de Quattro es compatible con OWE, activa las animaciones y las introducciones de los fondos de pantalla y conecta el equipo a la corriente. Cada imagen estática tiene una **introducción de 5 segundos** y un **bucle de 16 segundos** a juego, ambos en 4K H.264 a 24 fotogramas por segundo y sin sonido. La introducción es una transición del escritorio. No sustituye al gestor de arranque. La imagen original sigue disponible cuando las animaciones están desactivadas.

[Introducción de Día](../../backgrounds/intros/1-evening-flight.mp4) · [Bucle de Día](../../backgrounds/loops/1-evening-flight.mp4) · [Introducción de Noche](../../night/backgrounds/intros/1-west-lake.mp4) · [Bucle de Noche](../../night/backgrounds/loops/1-west-lake.mp4)

## iPhone y iPhone Duo

![Día y Noche, de izquierda a derecha: teléfono, pantalla exterior y dispositivo desplegado en vertical y en horizontal](../../ios/preview.jpg)

[Explora los 16 archivos PNG](../../ios/). Elige `day` o `night` y después la pantalla. La imagen `lock` conserva la nitidez de la pintura. La versión `home` la suaviza para que se distingan mejor los iconos. En **Ajustes → Fondo de pantalla**, añade la foto de la pantalla de bloqueo y luego personaliza la pantalla de inicio con la imagen a juego. Si usas la versión ya suavizada, desactiva el desenfoque adicional.

- `iphone` — 1320 × 2868, iPhone de formato alargado (dimensiones del Pro Max)
- `duo-outer` — 1398 × 2034, pantalla exterior
- `duo-inner-portrait` — 1878 × 2670, desplegado en vertical
- `duo-inner` — 2670 × 1878, desplegado en horizontal

En las versiones verticales se amplía el cielo para dejar espacio al reloj y se reajusta el encuadre del primer plano. Son imágenes estáticas individuales, no un perfil ni un sistema de cambio automático entre día y noche. Comprueba el recorte en la vista previa de iOS antes de guardar.

## Terminales y colores de la shell

Ambas variantes incluyen `colors.toml`, un archivo `shell.toml` compacto y una cometa de estilo pixel art para Fastfetch. Quattro genera los colores de las aplicaciones en tu equipo. Tras instalar ambos temas de Omarchy, puedes mostrar la cometa de Noche en una terminal compatible con el protocolo gráfico de Kitty:

```sh
fastfetch --logo-type kitty --logo "$HOME/.config/omarchy/themes/evening-flight-night/kite.png" --logo-width 28
```

Los [archivos independientes](../../ports/) vienen en parejas, uno para Día y otro para Noche. Importa los archivos `.itermcolors` en iTerm2 y añade cada objeto `.json` a la matriz `schemes` de Windows Terminal. Incluye el archivo `.kitty.conf`, `.ghostty.conf` o `.alacritty.toml` en la configuración de la terminal correspondiente. Los archivos CSS ofrecen propiedades personalizadas con el patrón `--ef-*`.

## Verificación y créditos

Se probaron la instalación sin interfaz gráfica y la secuencia Día → Noche → Día con [Omarchy Quattro](https://github.com/omacom/omarchy/tree/9cf54d3968224fa84cb3e8e8c326b62a0f6f4a6c). Las pruebas verifican la selección del tema, las rutas de los archivos complementarios, los colores de la shell y la generación de plantillas, pero no la reproducción en hardware real.

Las ilustraciones del escritorio pertenecen a la serie Handkite. El diseño de la shell es una adaptación de Oath Awake y Omarchy. Las condiciones de licencia del software original figuran en [LICENSE-Omarchy.txt](../../LICENSE-Omarchy.txt) y no otorgan ninguna licencia sobre las ilustraciones.
