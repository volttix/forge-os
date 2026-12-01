#!/usr/bin/bash
set -euo pipefail

config_dir="${XDG_CONFIG_HOME:-$HOME/.config}"
state_dir="${XDG_STATE_HOME:-$HOME/.local/state}/forge"
marker="$config_dir/forge/theme-applied"

[[ -e "$marker" ]] && exit 0
mkdir -p "$config_dir" "$state_dir"

if ! command -v kwriteconfig6 >/dev/null 2>&1; then
    printf '%s\n' "kwriteconfig6 is unavailable; leaving the first-run marker unset." > "$state_dir/first-login.log"
    exit 0
fi

kwriteconfig6 --file kdeglobals --group General --key ColorScheme ForgeDark
kwriteconfig6 --file kdeglobals --group KDE --key widgetStyle Breeze
kwriteconfig6 --file kdeglobals --group Icons --key Theme Forge

touch "$marker"
printf '%s\n' "Forge desktop defaults applied." > "$state_dir/first-login.log"
