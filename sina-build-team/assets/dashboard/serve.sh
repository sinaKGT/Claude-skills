#!/usr/bin/env bash
# Serve the team dashboard on loopback only (no cloud, no deps beyond python3).
# Usage: ./serve.sh [port]   (default __PORT__) -> open http://localhost:<port>
set -euo pipefail
cd "$(dirname "$0")"
PORT="${1:-__PORT__}"
echo "Team dashboard -> http://localhost:${PORT}"
exec python3 -m http.server "${PORT}" --bind 127.0.0.1
