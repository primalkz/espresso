#!/bin/sh
set -e

cd "$(dirname "$0")"
if [ "$(id -u)" -eq 0 ]; then
    data=/usr/share
else
    data=${XDG_DATA_HOME:-$HOME/.local/share}
fi

fresh() {
    echo "  $1"
    rm -rf "$1"
    mkdir -p "$1"
}

echo "installing espresso into $data"
for t in Espresso Espresso-dark; do
    fresh "$data/themes/$t"
    for f in index.theme gtk-2.0 gtk-3.0 gtk-4.0 foot; do
        if [ -e "themes/$t/$f" ]; then cp -r "themes/$t/$f" "$data/themes/$t/"; fi
    done
done

fresh "$data/icons/Espresso"
cp -r icons/Espresso/index.theme icons/Espresso/LICENSE-lucide icons/Espresso/scalable icons/Espresso/symbolic "$data/icons/Espresso/"
if command -v gtk-update-icon-cache >/dev/null; then gtk-update-icon-cache -qf "$data/icons/Espresso"; fi

echo "done. pick Espresso as the gtk and icon theme"
