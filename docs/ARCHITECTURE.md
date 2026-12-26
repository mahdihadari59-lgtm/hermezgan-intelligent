name=docs/ARCHITECTURE.md
# Architecture

The supported application is the root project. Its runtime consists of:

- **API:** FastAPI application created in `backend/app/main.py`; routers are
  registered there and exposed under `/api/v1`.
- **Chat:** `POST /api/v1/chat` in `backend/app/api/chat.py` calls
  `backend/app/services/chat_service.py`, which delegates to
  `backend/hdp_ai_v6_dual.py` for Bandari-aware knowledge lookup and responses.
- **Web:** React application in `frontend/`; its route tree is in
  `frontend/src/router/index.jsx`.
- **Bandari knowledge:** `backend/hdp_ai_v6_dual.py` uses the local
  `backend/bandari.db`;
  standalone Bandari service variants are not part of the active runtime.

The canonical API startup command is `npm start` at the repository root.
The web development server is started separately with `npm start` from
`frontend/`. The archived `hdp-local-rag/` snapshot, old frontend trees, and
standalone Bandari versions are not runtime sources. See
[SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md) for the full ownership and retirement
list.