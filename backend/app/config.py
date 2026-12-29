from __future__ import annotations

import os
from pathlib import Path
from app.database_paths import DEFAULT_HDP_DB_PATH, resolve_hdp_db_path

try:
    from app.core.config.settings import Settings
    settings = Settings()
except Exception:
    class _FallbackSettings:
        def __getattr__(self, name):
            return None
    settings = _FallbackSettings()

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_KNOWLEDGE_DB = DEFAULT_HDP_DB_PATH
HDP_KNOWLEDGE_DB_PATH = resolve_hdp_db_path(getattr(settings, "HDP_DB_PATH", None))

DEFAULT_BANDARI_URL = os.getenv("BANDARI_ENGINE_URL", "http://127.0.0.1:5200")
