import sqlite3

DB_PATH = "warehouse.sqlite"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

print("Tables in database:")
cur.execute("""
    SELECT name FROM sqlite_master
    WHERE type='table'
""")
for row in cur.fetchall():
    print("-", row[0])

print("\nRAW table contents:")
cur.execute("""
    SELECT ingested_at, substr(payload_json, 1, 200)
    FROM raw_sherpa_people_biography_json
""")

for row in cur.fetchall():
    print("\nIngested at:", row[0])
    print("Payload preview:", row[1], "...")

conn.close()
