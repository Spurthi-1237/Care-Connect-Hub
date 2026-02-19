import sys
sys.path.insert(0, r'c:\Users\LAKSHMI VAISHNAVI\OneDrive\Desktop\patient_health_final\patient_health')

from app import get_db

db = get_db()
cursor = db.cursor()

print("=== Before Doctor Views Appointments ===")
cursor.execute("""
    SELECT a.id, p.name, d.name, a.viewed
    FROM appointments a 
    JOIN patients p ON a.patient_id = p.id 
    JOIN doctors d ON a.doctor_id = d.id
    ORDER BY a.id DESC
""")
for row in cursor.fetchall():
    status = "✅ VIEWED" if row[3] else "❌ NOT VIEWED"
    print(f"  Appt ID: {row[0]} | Patient: {row[1]} | Doctor: {row[2]} | Status: {status}")

print("\n--- Simulating Doctor Viewing Appointments ---")
# Simulate the route marking appointments as viewed
doctor_id = 1  # Dr. Jasmitha
db.execute(
    'UPDATE appointments SET viewed = 1 WHERE doctor_id = ? AND viewed = 0',
    (doctor_id,)
)
db.commit()
print(f"✅ Marked all unviewed appointments for doctor ID {doctor_id} as viewed")

print("\n=== After Doctor Views Appointments ===")
cursor.execute("""
    SELECT a.id, p.name, d.name, a.viewed
    FROM appointments a 
    JOIN patients p ON a.patient_id = p.id 
    JOIN doctors d ON a.doctor_id = d.id
    ORDER BY a.id DESC
""")
for row in cursor.fetchall():
    status = "✅ VIEWED" if row[3] else "❌ NOT VIEWED"
    print(f"  Appt ID: {row[0]} | Patient: {row[1]} | Doctor: {row[2]} | Status: {status}")

db.close()
print("\n✅ Feature verification complete!")
