import sqlite3

DB_PATH = "warehouse.sqlite"

def create_tables():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # RAW table (JSON stored as TEXT)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS raw_sherpa_people_biography_json (
            ingested_at TEXT,
            payload_json TEXT
        )
    """)

    # STAGING table (flattened)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS stg_sherpa_people (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            age INTEGER,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close()
    print("Tables created successfully.")

if __name__ == "__main__":
    create_tables()
