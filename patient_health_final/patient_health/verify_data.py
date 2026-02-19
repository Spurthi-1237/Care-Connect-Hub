import sys
sys.path.insert(0, r'c:\Users\LAKSHMI VAISHNAVI\OneDrive\Desktop\patient_health_final\patient_health')

from app import get_db

db = get_db()
cursor = db.cursor()

print("=== Doctors ===")
cursor.execute("SELECT id, name FROM doctors")
for row in cursor.fetchall():
    print(f"  ID: {row[0]}, Name: {row[1]}")

print("\n=== Patients ===")
cursor.execute("SELECT id, name FROM patients")
for row in cursor.fetchall():
    print(f"  ID: {row[0]}, Name: {row[1]}")

print("\n=== Appointments (Raw Data) ===")
cursor.execute("""
    SELECT id, patient_id, doctor_id, appointment_datetime, reason, status, viewed, created_at 
    FROM appointments
    ORDER BY id DESC
""")
for row in cursor.fetchall():
    viewed_status = "✅ VIEWED" if row[6] else "❌ NOT VIEWED"
    print(f"  ID: {row[0]} | Patient ID: {row[1]} | Doctor ID: {row[2]} | Time: {row[3]} | {viewed_status}")

db.close()
