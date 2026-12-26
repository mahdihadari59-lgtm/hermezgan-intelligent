name=docs/INSTALL.md
# Install and run

Prereqs:
- Python 3.10 or newer
- Node 18 (for the frontend)

From the repository root, install both backend and frontend dependencies:

  bash install.sh

The installer creates `backend/.venv`, installs `backend/requirements.txt`,
and runs `npm ci` for `frontend/`.

Run the API from the repository root:

  npm start

Run the web client in a second terminal:

  npm start --prefix frontend

The API is served at `http://localhost:8000` and the frontend at
`http://localhost:3000`. Historical Compose files and snapshot folders are
not supported runtime paths; see `SOURCE_OF_TRUTH.md`.