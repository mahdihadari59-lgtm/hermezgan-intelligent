from __future__ import annotations

from pathlib import Path


def test_database_path_is_resolved(db_path: Path):
    assert db_path == db_path.resolve()


def test_hdp_database_path_expands_home():
    from app.database_paths import resolve_hdp_db_path

    assert resolve_hdp_db_path(
        "~/hormozgan_geo_project/hormozgan_data/hormozgan_master_final.db"
    ) == (
        Path.home()
        / "hormozgan_geo_project"
        / "hormozgan_data"
        / "hormozgan_master_final.db"
    ).resolve()
