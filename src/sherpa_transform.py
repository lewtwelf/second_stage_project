import sqlite3
import json

DB_PATH = "warehouse.sqlite"

def transform():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Get latest RAW payload
    cur.execute("""
        SELECT payload_json
        FROM raw_sherpa_people_biography_json
        ORDER BY ingested_at DESC
        LIMIT 1
    """)
    row = cur.fetchone()

    if not row:
        print("No RAW data found.")
        return

    payload = json.loads(row[0])
    records = payload.get("data", [])

    # Full refresh of STG
    cur.execute("DELETE FROM stg_sherpa_people")

    for r in records:
        cur.execute("""
            INSERT INTO stg_sherpa_people
            (id, name, updated_at, age, notes)
            VALUES (?, ?, ?, ?, ?)
        """, (
            r["id"],
            r["name"],
            r["updated_at"],
            r.get("biography", {}).get("age"),
            r.get("biography", {}).get("notes")
        ))

    conn.commit()
    conn.close()

    print(f"Transformed {len(records)} rows into STG.")

if __name__ == "__main__":
    transform()
