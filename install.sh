#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
FRONTEND_DIR="$ROOT_DIR/frontend"
VENV_DIR="$BACKEND_DIR/.venv"

fail() {
  printf 'Install failed: %s\n' "$1" >&2
  exit 1
}

command -v python3 >/dev/null 2>&1 || fail "python3 is required."
command -v npm >/dev/null 2>&1 || fail "Node.js and npm are required."
command -v node >/dev/null 2>&1 || fail "Node.js and npm are required."

python3 - <<'PY' || fail "Python 3.10 or newer is required."
import sys
if sys.version_info < (3, 10):
    raise SystemExit(1)
PY

node -e 'if (Number(process.versions.node.split(".")[0]) < 18) process.exit(1)' \
  || fail "Node.js 18 or newer is required."

[[ -f "$BACKEND_DIR/requirements.txt" ]] || fail "backend/requirements.txt is missing."
[[ -f "$FRONTEND_DIR/package-lock.json" ]] || fail "frontend/package-lock.json is missing."

printf 'Creating backend virtual environment...\n'
python3 -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install --upgrade pip
"$VENV_DIR/bin/python" -m pip install -r "$BACKEND_DIR/requirements.txt"

printf '\nInstalling locked frontend dependencies...\n'
npm ci --prefix "$FRONTEND_DIR"

printf '\nInstallation complete.\n'
printf 'Start API:      npm start              (repository root)\n'
printf 'Start frontend: npm start --prefix frontend\n'
printf 'API docs:       http://localhost:8000/docs\n'
printf 'Frontend:       http://localhost:3000\n'
