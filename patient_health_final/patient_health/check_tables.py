import sqlite3

db = sqlite3.connect('hospital_system.db')
cursor = db.cursor()

# Get all tables
print("=== All Tables ===")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
for row in cursor.fetchall():
    print(row[0])

db.close()
