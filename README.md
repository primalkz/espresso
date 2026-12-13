# Espresso

GTK 2/3/4 theme and icon set derived from frappe's Espresso design tokens.
Designed for [obwl-de](https://github.com/primalkz/obwl-de), compatible with any desktop environment.

## Theme

### Light

![Espresso light](previews/theme-light.png)

### Dark

![Espresso dark](previews/theme-dark.png)

## Icons

Simple icons (based on lucide) using frappe colours for locations, applications and mime types.

![Espresso icons](previews/icons.png)

## Install

Either run:

```sh
./install.sh
```

Or (for system-wide installation into `/usr/share`):

```sh
sudo ./install.sh
```

This installs both `Espresso` and `Espresso-dark` themes together with the `Espresso` icon set (into `~/.local/share` by default). Re-run the script after pulling updates to re-install.

## Usage

Select `Espresso` (or `Espresso-dark` for GTK3 apps that ignore `color-scheme`) and `Espresso` icons in your settings. Alternatively run:

```sh
gsettings set org.gnome.desktop.interface gtk-theme Espresso
gsettings set org.gnome.desktop.interface icon-theme Espresso
```

Note: Espresso pairs best with **Inter** as your UI font. Further details on overriding libadwaita settings, GTK 2/3/4 notes and the `foot` terminal colour scheme are in [themes/Espresso/README.md](themes/Espresso/README.md).

## Licence

Code is provided under the GNU GPL version 3.0 or later, (C) 2026 primalkz. Icons are based on lucide (see [icons/Espresso/LICENSE-lucide](icons/Espresso/LICENSE-lucide) for details).
