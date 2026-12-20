# Evening Flight for editors

Both themes are **dark**. Day pairs indigo with apricot; Night pairs lake blue with gold. They use [Day](../colors.toml) and [Night](../night/colors.toml) colours, including the same 16 ANSI colours as the [terminal ports](../ports/). No Omarchy installation or build step is needed.

Run the examples from the repository root on Linux or macOS. The copy commands assume a fresh install.

## Zed

```sh
mkdir -p ~/.config/zed/themes
cp editors/zed/evening-flight.json ~/.config/zed/themes/
```

Open **theme selector: toggle** from the command palette and choose **Evening Flight Day** or **Evening Flight Night**. Both are in [one theme family](zed/evening-flight.json).

## VS Code and Cursor

Copy the entire [local theme extension](vscode/) into the extensions directory of the editor you use. It contains only a manifest and two JSON themes.

```sh
# VS Code
mkdir -p ~/.vscode/extensions
cp -R editors/vscode ~/.vscode/extensions/vincentkoc.evening-flight-1.0.0

# Cursor
mkdir -p ~/.cursor/extensions
cp -R editors/vscode ~/.cursor/extensions/vincentkoc.evening-flight-1.0.0
```

Restart the editor. Run **Preferences: Color Theme** and select **Evening Flight Day** or **Evening Flight Night**.

## Neovim

Use Neovim 0.10+ with a true-colour terminal. Install [the whole runtime](nvim/), including both `colors/` and `lua/`:

```sh
mkdir -p ~/.config/nvim/pack/themes/start
cp -R editors/nvim ~/.config/nvim/pack/themes/start/evening-flight
```

In `init.lua`:

```lua
vim.opt.termguicolors = true
vim.cmd.colorscheme('evening-flight-day') -- or 'evening-flight-night'
```

Switch live with `:colorscheme evening-flight-night` or `:colorscheme evening-flight-day`.

## Base24

Use [Day](base24/evening-flight-day.yaml) or [Night](base24/evening-flight-night.yaml) as a scheme in a [Tinted Theming Base24](https://github.com/tinted-theming/base24) builder. Copy the YAML into the builder's `base24/` schemes directory and select the filename without `.yaml`. These are palettes for templates, not editor settings.
