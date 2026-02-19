import sys
sys.path.insert(0, r'c:\Users\LAKSHMI VAISHNAVI\OneDrive\Desktop\patient_health_final\patient_health')

from app import get_db
from datetime import datetime

db = get_db()

print("=== Creating Test Data ===")

# Check if test data exists
cursor = db.cursor()
cursor.execute("SELECT COUNT(*) as count FROM doctors")
doctor_count = cursor.fetchone()[0]
cursor.execute("SELECT COUNT(*) as count FROM patients")
patient_count = cursor.fetchone()[0]

if doctor_count == 0:
    # Create test doctor
    db.execute(
        "INSERT INTO doctors (name, email, password, specialization, license_number) VALUES (?, ?, ?, ?, ?)",
        ("Dr. Jasmitha", "jasmitha@hospital.com", "hashed_password", "Cardiology", "LICENSE123")
    )
    db.commit()
    doctor_id = cursor.lastrowid
    print(f"✅ Created test doctor: {doctor_id}")
else:
    cursor.execute("SELECT id FROM doctors LIMIT 1")
    doctor_id = cursor.fetchone()[0]
    print(f"✅ Using existing doctor: {doctor_id}")

if patient_count == 0:
    # Create test patient
    db.execute(
        "INSERT INTO patients (name, email, password, date_of_birth, gender) VALUES (?, ?, ?, ?, ?)",
        ("Devika", "devika@email.com", "hashed_password", "1990-05-15", "Female")
    )
    db.commit()
    patient_id = cursor.lastrowid
    print(f"✅ Created test patient: {patient_id}")
else:
    cursor.execute("SELECT id FROM patients LIMIT 1")
    patient_id = cursor.fetchone()[0]
    print(f"✅ Using existing patient: {patient_id}")

# Check if appointment exists
cursor.execute("SELECT COUNT(*) as count FROM appointments")
appt_count = cursor.fetchone()[0]

if appt_count == 0:
    # Create test appointment
    db.execute(
        "INSERT INTO appointments (patient_id, doctor_id, appointment_datetime, reason, status, viewed) VALUES (?, ?, ?, ?, ?, ?)",
        (patient_id, doctor_id, "2026-02-20T10:00", "Unbearable chest pain", "Scheduled", 0)
    )
    db.commit()
    print(f"✅ Created test appointment with viewed=0")

print("\n=== All Appointments ===")
cursor.execute("""
    SELECT a.id, p.name as patient_name, d.name as doctor_name, 
           a.appointment_datetime, a.reason, a.status, a.viewed, a.created_at 
    FROM appointments a 
    LEFT JOIN patients p ON a.patient_id = p.id 
    LEFT JOIN doctors d ON a.doctor_id = d.id
    ORDER BY a.id DESC
""")
for row in cursor.fetchall():
    viewed_status = "✅ VIEWED" if row[6] else "❌ NOT VIEWED"
    print(f"  ID: {row[0]} | Patient: {row[1]} | Doctor: {row[2]} | Time: {row[3]} | Reason: {row[4]} | Status: {row[5]} | {viewed_status}")

db.close()
print("\n✅ Test data verification complete!")
