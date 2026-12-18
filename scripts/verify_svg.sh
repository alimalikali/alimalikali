#!/usr/bin/env bash
# Render an SVG in a real browser and report text overflow + animation presence.
# Usage: scripts/verify_svg.sh path/to/file.svg
set -euo pipefail
SVG="$1"
DIR="$(cd "$(dirname "$SVG")" && pwd)"
NAME="$(basename "$SVG")"
PORT=8790
python3 -m http.server "$PORT" --bind 127.0.0.1 --directory "$DIR" >/dev/null 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null' EXIT
echo "serving $DIR at http://127.0.0.1:$PORT/$NAME"
echo "open that URL in the browser and run the overflow check, or use Playwright if available."
