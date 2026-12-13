#!/bin/sh
set -eu
base=/storage/ttt/ns12-native
here="$base/rg351v-native"
cd "$base"
export HOME=/storage
export E2M_NS11_DIR=/storage/ttt/ns12-native/rg351v-native/saves
export E2M_NS11_SYSDIR=/storage/ttt/ns12-native/rg351v-native/saves
export XDG_RUNTIME_DIR=/var/run/0-runtime-dir
restore_display() {
    systemctl start sway.service essway.service || true
}
trap restore_display EXIT
trap 'exit 143' HUP INT TERM
# Determine the keyboard interface dynamically; only hide it from this game.
keyboard=''
for node in /sys/class/input/event*; do
    name=$(cat "$node/device/name" 2>/dev/null || true)
    if [ "$name" = 'OpenSimHardware OSH PB Controller Keyboard' ]; then
        keyboard="/dev/input/${node##*/}"
        break
    fi
done
systemctl stop essway.service sway.service
unset DISPLAY WAYLAND_DISPLAY LD_PRELOAD LD_DEBUG LD_LIBRARY_PATH EGL_LOG_LEVEL LIBGL_DEBUG E2M_EGL_HEADLESS
ulimit -c 0
# Keep all ARM32 library variables inside the game process, not Python/systemd.
/usr/bin/python3 "$here/exit.py" /usr/bin/env \
    LD_LIBRARY_PATH="$base/mali-test-v2:/usr/lib32" \
    LD_PRELOAD="$here/compat.so:$here/topcrop.so" \
    RG351V_PAD_PROFILE="$here/1209_3100.cfg" \
    RG351V_IGNORE_KEYBOARD="$keyboard" \
    MALI_DEFAULT_DISPLAY=gbm EGL_PLATFORM=gbm WSIALLOC_USE_GBM=1 \
    E2M_PORT_LOG="$here/game.log" E2M_AUDIO_DEV=default E2M_LANDSCAPE=1 E2M_NS11_FULL480=1 \
    /usr/lib/ld-linux-armhf.so.3 ./ns12-e2m tektagtuc1.zip > "$here/run.log" 2>&1
