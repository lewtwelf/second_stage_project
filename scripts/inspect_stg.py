import sqlite3

DB_PATH = "warehouse.sqlite"

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

print("STG table row count:")
cur.execute("SELECT COUNT(*) FROM stg_sherpa_people")
print(cur.fetchone()[0])

print("\nSTG table sample rows:")
cur.execute("""
    SELECT id, name, updated_at, age, notes
    FROM stg_sherpa_people
""")

for row in cur.fetchall():
    print(row)

conn.close()
