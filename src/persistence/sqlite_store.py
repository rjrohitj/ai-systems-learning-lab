import sqlite3
import json
from datetime import datetime


class SQLitePersistence:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS execution_records (
            execution_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            domain TEXT,
            item_id TEXT,
            raw_input TEXT,
            enriched_output TEXT,
            evaluation_status TEXT,
            evaluation_reasons TEXT,
            final_output TEXT
        )
        """)

        conn.commit()
        conn.close()

    def persist(
        self,
        domain: str,
        item_id: str,
        raw_input: dict,
        enriched_output: dict,
        evaluation_result,
        final_output: dict,
    ):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO execution_records (
            timestamp,
            domain,
            item_id,
            raw_input,
            enriched_output,
            evaluation_status,
            evaluation_reasons,
            final_output
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            datetime.utcnow().isoformat(),
            domain,
            item_id,
            json.dumps(raw_input),
            json.dumps(enriched_output),
            evaluation_result.status.value,
            json.dumps(evaluation_result.reasons),
            json.dumps(final_output),
        ))

        conn.commit()
        conn.close()
