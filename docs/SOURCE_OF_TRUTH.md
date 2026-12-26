# Canonical project paths

The root project is the only supported source of truth. Make runtime changes
here and do not copy them into snapshots or historical trees.

## Supported runtime

| Responsibility | Canonical path |
| --- | --- |
| FastAPI application and API registration | `backend/app/main.py` |
| Chat endpoint | `backend/app/api/chat.py` (`POST /api/v1/chat`) |
| Chat service and knowledge integration | `backend/app/services/chat_service.py` |
| Knowledge/dialect integration | `backend/hdp_ai_v6_dual.py` |
| Web client | `frontend/` |
| Shared startup command | `npm start` from the repository root |

Use the API's interactive documentation at `http://localhost:8000/docs` to
discover registered routes. The web client sends chat messages only to
`POST /api/v1/chat`.
Conversation history and clearing are client-side; there are no supported
server-side history endpoints.

## Retired trees and implementations

These paths are retained for historical reference or data recovery only. They
are not supported runtime sources and must not be used as a base for new work:

- `hdp-local-rag/` — archived project snapshot; its former start scripts now
  stop with an archive notice.
- `src/` and `app/` at the repository root — earlier client/API layouts.
- `frontend_OLD_redux_backup_*/`, `frontend-versions/`, `releases/`, and
  `versions/` — frontend and release snapshots.
- `HermezganMobile/` — separate Expo client, not part of the supported web
  application.
- `backup_imports/` — import/backup material.
- `bandari-engine-2026/` — standalone Node implementations and historical
  versions. They are not wired into the registered API or chat flow; the
  supported Bandari-aware chat implementation is
  `backend/hdp_ai_v6_dual.py` using `backend/bandari.db`.
- `hdp_ai_v6_dual.py` at the repository root — an older unreferenced
  implementation; the API imports the canonical `backend/` copy.
- `backend/app/services/bandari/` and
  `backend/app/api/v1/endpoints/bandari.py` — unregistered Python service/API
  alternative. Do not mount it alongside the supported chat pipeline.
- Standalone `neshan-business-finder/` projects — separate experiments, not
  part of the supported HDP application.
- `backend/app/api/v1/chat.py` and
  `backend/app/api/v1/endpoints/chat.py` — unregistered older chat route set.
  Do not register them alongside `backend/app/api/chat.py`.
- `backend/app/server.py` and `backend/geo/server.py` — retired standalone
  spatial API entrypoints. Use the canonical FastAPI application instead.
- The second orchestrator router under `backend/app/api/orchestrator.py` is
  not registered. `backend/app/api/v1/orchestrator.py` owns the
  `/api/v1/orchestrator` route prefix.

The historical Docker Compose files describe alternate deployment
topologies. Every service is disabled by default under the `retired` profile;
use the root package script and configuration documented in the root README.
