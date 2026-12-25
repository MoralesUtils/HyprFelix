# HyprFélix

A desktop for [Hyprland](https://hypr.land) with a [Waybar](https://github.com/Alexays/Waybar) bar and a [Rofi](https://github.com/davatorium/rofi) launcher, all managed as dotfiles.

![HyprFélix desktop](screenshots/desktop.png)

![HyprFélix launcher](screenshots/launcher.png)

## Features

- Background blur, translucency and spring-based animations

- Waybar floating bar with music, clock, CPU, RAM, network...

- Rofi app launcher

- Minimize and restore windows, region screenshots and autostart entries

## What's inside

| Folder            | Config                                                                              |
|-------------------|-------------------------------------------------------------------------------------|
| `.config/hypr/`   | `hyprland.lua` — Lua-based Hyprland config.                                         |
| `.config/waybar/` | `config.jsonc` + `style.css` — floating bar with music, clock, CPU, RAM, network... |
| `.config/rofi/`   | `config.rasi` + `squircle.svg` — app launcher.                                      |

`.config` is a hidden folder. Press `Ctrl+H` in most file managers, or use `ls -a`, to see it.

## Requirements

**Core**

- Hyprland—a version with Lua config support—and `xdg-desktop-portal-hyprland`

- Waybar and Rofi

**Tools used by the keybinds and autostart**

- `python3` (music module), `playerctl`, `pavucontrol`, `wpctl` from WirePlumber, `brightnessctl`

- `kitty`, `thunar`, `hyprshot`, `hyprshutdown`, `easyeffects`

- `awww`, `xfce4-settings-daemon`, `qt6ct`

**Fonts**

- SF Pro Text, Noto Sans CJK JP, a Nerd Font such as Symbols Nerd Font or JetBrainsMono Nerd Font Propo, Font Awesome 6 Free, Apple Color Emoji

- SF Pro and Apple Color Emoji are proprietary and **not** included. The configs fall back to the next font in the list if they're missing.

**Cursor theme**

`macOS` and `macOS-hypr` — not included.

## Installation

Install the configs manually. Clone the repo and copy the folders you want from `.config` into `~/.config`.

```sh
git clone https://github.com/tortilladepatatas123/HyprFelix.git
cd HyprFelix
```

Back up your existing configs first, since the next step overwrites them.

```sh
for d in hypr waybar rofi; do
  [ -e ~/.config/$d ] && mv ~/.config/$d ~/.config/$d.bak
done
```

Then copy the configs.

```sh
mkdir -p ~/.config
for d in hypr waybar rofi; do
  cp -r ".config/$d" ~/.config/
done
```

Restart Hyprland to apply the changes.

## Things you'll want to adjust

- **Monitors** in `.config/hypr/hyprland.lua` — every monitor uses its preferred mode by default. Run `hyprctl monitors` to find your output names and override them.

- **Keyboard layout** is set to `es`. Change it in `hyprland.lua` to match your layout.

- **Music module** is a custom script (`waybar/scripts/media.py`) built on `playerctl`, so it works with any MPRIS-compatible player, like Spotify, Firefox, mpv...

- **Language** — the UI strings, like Waybar tooltips and Rofi placeholder, are in English.

## Disclaimer

HyprFélix is an independent project. It is not affiliated with or endorsed by Apple Inc. macOS, SF Pro and Apple Color Emoji are trademarks or property of Apple Inc.

## License

[MIT](LICENSE)
