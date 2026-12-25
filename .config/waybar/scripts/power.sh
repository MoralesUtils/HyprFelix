#!/usr/bin/env bash

chosen=$(printf '%b' \
    "Logout\x00icon\x1fsystem-log-out\n" \
    "Shutdown\x00icon\x1fsystem-shutdown\n" \
    "Reboot\x00icon\x1fsystem-reboot\n" \
    | rofi -dmenu -show-icons -i -no-custom -p "Power" \
    -me-select-entry '' -me-accept-entry MousePrimary \
    -theme-str 'entry { placeholder: "Power menu..."; }')

[ -z "$chosen" ] && exit 0

case "$chosen" in
    "Logout")
        if command -v hyprshutdown >/dev/null 2>&1; then
            hyprctl dispatch 'hl.dsp.exec_cmd("hyprshutdown")'
        else
            hyprctl dispatch 'hl.dsp.exit()'
        fi
        ;;
    "Shutdown")
        if command -v hyprshutdown >/dev/null 2>&1; then
            hyprctl dispatch 'hl.dsp.exec_cmd("hyprshutdown --post-cmd \"systemctl poweroff\"")'
        else
            systemctl poweroff
        fi
        ;;
    "Reboot")
        if command -v hyprshutdown >/dev/null 2>&1; then
            hyprctl dispatch 'hl.dsp.exec_cmd("hyprshutdown --post-cmd \"systemctl reboot\"")'
        else
            systemctl reboot
        fi
        ;;
esac
