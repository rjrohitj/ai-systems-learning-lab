from flask import Flask, render_template
import sqlite3
import json

app = Flask(__name__)
DB_PATH = "data/executions.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():
    conn = get_db_connection()
    rows = conn.execute(
        """
        SELECT execution_id, timestamp, domain, item_id, evaluation_status
        FROM execution_records
        ORDER BY execution_id DESC
        """
    ).fetchall()
    conn.close()
    return render_template("index.html", rows=rows)


@app.route("/item/<int:execution_id>")
def detail(execution_id):
    conn = get_db_connection()
    row = conn.execute(
        """
        SELECT *
        FROM execution_records
        WHERE execution_id = ?
        """,
        (execution_id,),
    ).fetchone()
    conn.close()

    if row is None:
        return "Not found", 404

    record = dict(row)

    # Parse JSON fields for display
    for field in [
        "raw_input",
        "enriched_output",
        "evaluation_reasons",
        "final_output",
    ]:
        record[field] = json.loads(record[field])

    return render_template("detail.html", record=record)


if __name__ == "__main__":
    app.run(debug=True)
