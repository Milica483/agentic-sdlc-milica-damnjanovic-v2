#!/usr/bin/env bash
set -euo pipefail

export DISPLAY="${DISPLAY:-:99}"
export NOVNC_PORT="${NOVNC_PORT:-6080}"
export VNC_PORT="${VNC_PORT:-5900}"

cleanup() {
    status=$?
    trap - EXIT INT TERM
    if [[ -n "${APP_PID:-}" ]]; then
        kill "${APP_PID}" 2>/dev/null || true
    fi
    kill "${WEBSOCKIFY_PID:-}" "${X11VNC_PID:-}" "${XVFB_PID:-}" 2>/dev/null || true
    wait 2>/dev/null || true
    exit "${status}"
}
trap cleanup EXIT INT TERM

Xvfb "${DISPLAY}" -screen 0 800x630x24 -ac +extension GLX +render -noreset &
XVFB_PID=$!

x11vnc \
    -display "${DISPLAY}" \
    -rfbport "${VNC_PORT}" \
    -forever \
    -shared \
    -nopw \
    -quiet &
X11VNC_PID=$!

websockify \
    --web=/usr/share/novnc \
    "${NOVNC_PORT}" \
    "localhost:${VNC_PORT}" &
WEBSOCKIFY_PID=$!

echo "Game of Life is available at http://localhost:${NOVNC_PORT}/vnc.html"

python -m src.tkinter_application &
APP_PID=$!
wait "${APP_PID}"
