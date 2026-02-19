import sys
sys.path.insert(0, r'c:\Users\LAKSHMI VAISHNAVI\OneDrive\Desktop\patient_health_final\patient_health')

from app import init_db, get_db
import sqlite3

print("=== Initializing Database ===")
init_db()
print("✅ Database initialized!")

print("\n=== Checking Appointments Table Schema ===")
db = get_db()
cursor = db.cursor()
cursor.execute("PRAGMA table_info(appointments)")
columns = cursor.fetchall()
for col in columns:
    print(f"  {col[1]}: {col[2]}")

print("\n=== All Appointments with Viewed Status ===")
cursor.execute("""
    SELECT a.id, p.name as patient_name, d.name as doctor_name, 
           a.appointment_datetime, a.reason, a.status, a.viewed, a.created_at 
    FROM appointments a 
    LEFT JOIN patients p ON a.patient_id = p.id 
    LEFT JOIN doctors d ON a.doctor_id = d.id
    ORDER BY a.created_at DESC
""")
for row in cursor.fetchall():
    print(row)

db.close()
print("\n✅ All tests completed successfully!")
