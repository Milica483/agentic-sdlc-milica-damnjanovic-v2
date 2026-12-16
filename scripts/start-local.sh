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

wait_for_xvfb() {
    for _ in {1..50}; do
        if python -c 'import tkinter as tk; root = tk.Tk(); root.destroy()' \
            >/dev/null 2>&1; then
            return 0
        fi
        sleep 0.1
    done
    echo "Xvfb did not become ready on ${DISPLAY}" >&2
    return 1
}

Xvfb "${DISPLAY}" -screen 0 800x700x24 -ac +extension GLX +render -noreset &
XVFB_PID=$!
wait_for_xvfb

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
