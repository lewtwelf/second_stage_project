import sqlite3
import json
from datetime import datetime

DB_PATH = "warehouse.sqlite"
OUTPUT_PATH = "outputs/run_summary.json"

def run_sherpa():
    start_time = datetime.utcnow().isoformat()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Row counts
    cur.execute("SELECT COUNT(*) FROM raw_sherpa_people_biography_json")
    raw_count = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM stg_sherpa_people")
    stg_count = cur.fetchone()[0]

    # Data quality checks
    cur.execute("""
        SELECT COUNT(*) FROM stg_sherpa_people
        WHERE id IS NULL OR name IS NULL OR updated_at IS NULL
    """)
    null_violations = cur.fetchone()[0]

    cur.execute("""
        SELECT COUNT(*) - COUNT(DISTINCT id)
        FROM stg_sherpa_people
    """)
    duplicate_ids = cur.fetchone()[0]

    status = "SUCCESS"
    if stg_count == 0 or null_violations > 0 or duplicate_ids > 0:
        status = "FAILED"

    end_time = datetime.utcnow().isoformat()

    run_summary = {
        "use_case": "Sherpa",
        "start_time": start_time,
        "end_time": end_time,
        "status": status,
        "raw_rows_ingested": raw_count,
        "stg_rows_produced": stg_count,
        "data_quality": {
            "null_violations": null_violations,
            "duplicate_ids": duplicate_ids
        }
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(run_summary, f, indent=2)

    conn.close()

    # Console summary (required)
    print("\nSherpa Run Summary")
    print("------------------")
    print(f"RAW rows ingested: {raw_count}")
    print(f"STG rows produced: {stg_count}")
    print(f"Null violations: {null_violations}")
    print(f"Duplicate IDs: {duplicate_ids}")
    print(f"Overall status: {status}")
    print(f"Run summary written to {OUTPUT_PATH}")

if __name__ == "__main__":
    run_sherpa()
