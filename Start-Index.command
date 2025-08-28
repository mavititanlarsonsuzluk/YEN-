#!/bin/zsh
set -e

# Always run from project root
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

# Activate virtualenv if present
if [ -f "venv/bin/activate" ]; then
    source "venv/bin/activate"
fi

# Kill previous instances on these ports
lsof -ti tcp:8000 2>/dev/null | xargs -r kill -9 || true
lsof -ti tcp:5500 2>/dev/null | xargs -r kill -9 || true

# Start backend (FastAPI) in background
nohup uvicorn backend.main:app --host 127.0.0.1 --port 8000 > backend.log 2>&1 &

# Start static server from the CURRENT DIRECTORY (project root)
nohup python3 -m http.server 5500 -b 127.0.0.1 > static.log 2>&1 &

# Wait until index.html responds 200 (max ~5s)
ATTEMPTS=25
until curl -s -o /dev/null -w "%{http_code}" http://127.0.0.1:5500/index.html | grep -q "200"; do
  ATTEMPTS=$((ATTEMPTS-1))
  [ $ATTEMPTS -le 0 ] && break
  sleep 0.2
done

# Open homepage
open 'http://127.0.0.1:5500/index.html'

exit 0