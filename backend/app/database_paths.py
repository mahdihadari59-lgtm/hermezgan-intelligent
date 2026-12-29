from __future__ import annotations

import os
from pathlib import Path

DEFAULT_HDP_DB_PATH = (
    Path.home()
    / "hormozgan_geo_project"
    / "hormozgan_data"
    / "hormozgan_master_final.db"
)


def resolve_hdp_db_path(value: str | Path | None = None) -> Path:
    configured_path = value or os.getenv("HDP_DB_PATH") or DEFAULT_HDP_DB_PATH
    return Path(configured_path).expanduser().resolve()


HDP_DB_PATH = resolve_hdp_db_path()
