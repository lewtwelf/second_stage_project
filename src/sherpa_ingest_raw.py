import sqlite3
import json
from datetime import datetime

DB_PATH = "warehouse.sqlite"
FIXTURE_PATH = "fixtures/sherpa_people_biography.json"

def ingest_raw():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    with open(FIXTURE_PATH, "r", encoding="utf-8") as f:
        payload = json.load(f)

    cur.execute(
        """
        INSERT INTO raw_sherpa_people_biography_json
        (ingested_at, payload_json)
        VALUES (?, ?)
        """,
        (
            datetime.utcnow().isoformat(),
            json.dumps(payload)
        )
    )

    conn.commit()
    conn.close()

    print("Raw Sherpa payload ingested successfully.")

if __name__ == "__main__":
    ingest_raw()
