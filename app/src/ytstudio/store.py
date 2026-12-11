"""SQLite storage. Every entity is a row with an id plus a JSON `data` blob —
the workflow state changes shape often, so columns stay minimal."""
from __future__ import annotations

import json
import os
import sqlite3
import threading
from pathlib import Path
from typing import Any

DATA_DIR = Path(os.environ.get("YTSTUDIO_DATA", Path(__file__).resolve().parents[2] / "data"))

TABLES = ("settings", "channels", "niche_runs", "videos", "published")

_lock = threading.RLock()


class Store:
    def __init__(self, data_dir: Path | None = None):
        self.dir = Path(data_dir or DATA_DIR)
        self.dir.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.dir / "ytstudio.db", check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        with _lock:
            self.db.execute("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)")
            for t in TABLES[1:]:
                self.db.execute(
                    f"CREATE TABLE IF NOT EXISTS {t} (id INTEGER PRIMARY KEY AUTOINCREMENT, "
                    "parent INTEGER, data TEXT NOT NULL, created TEXT DEFAULT CURRENT_TIMESTAMP)"
                )
            self.db.commit()

    # --- settings -------------------------------------------------------
    def get_setting(self, key: str, default: str = "") -> str:
        with _lock:
            row = self.db.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return row["value"] if row else default

    def set_setting(self, key: str, value: str) -> None:
        with _lock:
            self.db.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (key, value))
            self.db.commit()

    # --- generic JSON rows ---------------------------------------------
    def insert(self, table: str, data: dict, parent: int | None = None) -> int:
        assert table in TABLES
        with _lock:
            cur = self.db.execute(
                f"INSERT INTO {table} (parent, data) VALUES (?, ?)", (parent, json.dumps(data, ensure_ascii=False))
            )
            self.db.commit()
            return cur.lastrowid

    def get(self, table: str, id: int) -> dict | None:
        assert table in TABLES
        with _lock:
            row = self.db.execute(f"SELECT * FROM {table} WHERE id=?", (id,)).fetchone()
        return self._row(row) if row else None

    def update(self, table: str, id: int, data: dict) -> None:
        assert table in TABLES
        with _lock:
            self.db.execute(f"UPDATE {table} SET data=? WHERE id=?", (json.dumps(data, ensure_ascii=False), id))
            self.db.commit()

    def delete(self, table: str, id: int) -> None:
        assert table in TABLES
        with _lock:
            self.db.execute(f"DELETE FROM {table} WHERE id=?", (id,))
            self.db.commit()

    def list(self, table: str, parent: int | None = None) -> list[dict]:
        assert table in TABLES
        with _lock:
            if parent is None:
                rows = self.db.execute(f"SELECT * FROM {table} ORDER BY id").fetchall()
            else:
                rows = self.db.execute(f"SELECT * FROM {table} WHERE parent=? ORDER BY id", (parent,)).fetchall()
        return [self._row(r) for r in rows]

    @staticmethod
    def _row(row: sqlite3.Row) -> dict[str, Any]:
        d = json.loads(row["data"])
        d["id"] = row["id"]
        d["parent"] = row["parent"]
        d["created"] = row["created"]
        return d

    def save(self, table: str, obj: dict) -> None:
        """Persist a dict previously returned by get()/list()."""
        data = {k: v for k, v in obj.items() if k not in ("id", "parent", "created")}
        self.update(table, obj["id"], data)

    # --- files ----------------------------------------------------------
    def video_dir(self, video_id: int) -> Path:
        p = self.dir / "videos" / str(video_id)
        p.mkdir(parents=True, exist_ok=True)
        return p
