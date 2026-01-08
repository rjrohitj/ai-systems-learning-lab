import sqlite3
import json
from main import process_item
from src.domain.registry import get_domain_components
from src.persistence.sqlite_store import SQLitePersistence

DB_PATH = "data/executions.db"
DOMAIN = "product"   # or "video"


def fetch_raw_input(execution_id: int):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT raw_input FROM execution_records WHERE execution_id = ?",
        (execution_id,)
    )

    row = cursor.fetchone()
    conn.close()

    if row is None:
        raise ValueError(f"No execution found with id {execution_id}")

    return json.loads(row[0])


def main():
    execution_id = int(input("Enter execution_id to reprocess: "))

    raw_input = fetch_raw_input(execution_id)

    evaluator, domain_adapter = get_domain_components(DOMAIN)
    store = SQLitePersistence(DB_PATH)

    print(f"Reprocessing execution {execution_id} as NEW run...\n")

    process_item(
        item=raw_input,
        domain=DOMAIN,
        evaluator=evaluator,
        domain_adapter=domain_adapter,
        store=store
    )

    print("Reprocessing complete. New execution record created.")


if __name__ == "__main__":
    main()
