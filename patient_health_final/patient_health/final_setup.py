import sys
sys.path.insert(0, r'c:\Users\LAKSHMI VAISHNAVI\OneDrive\Desktop\patient_health_final\patient_health')

from app import get_db

db = get_db()

print("=== Creating Test Data (Fixed) ===")

# Get or create doctor
cursor = db.cursor()
cursor.execute("SELECT id FROM doctors WHERE email = ?", ("jasmitha@hospital.com",))
doctor = cursor.fetchone()

if not doctor:
    db.execute(
        "INSERT INTO doctors (name, email, password, specialization, license_number) VALUES (?, ?, ?, ?, ?)",
        ("Dr. Jasmitha", "jasmitha@hospital.com", "hashed_password", "Cardiology", "LICENSE123")
    )
    db.commit()
    cursor.execute("SELECT id FROM doctors WHERE email = ?", ("jasmitha@hospital.com",))
    doctor_id = cursor.fetchone()[0]
    print(f"✅ Created test doctor ID: {doctor_id}")
else:
    doctor_id = doctor[0]
    print(f"✅ Using existing doctor ID: {doctor_id}")

# Get or create patient
cursor.execute("SELECT id FROM patients WHERE email = ?", ("devika@email.com",))
patient = cursor.fetchone()

if not patient:
    db.execute(
        "INSERT INTO patients (name, email, password, date_of_birth, gender) VALUES (?, ?, ?, ?, ?)",
        ("Devika", "devika@email.com", "hashed_password", "1990-05-15", "Female")
    )
    db.commit()
    cursor.execute("SELECT id FROM patients WHERE email = ?", ("devika@email.com",))
    patient_id = cursor.fetchone()[0]
    print(f"✅ Created test patient ID: {patient_id}")
else:
    patient_id = patient[0]
    print(f"✅ Using existing patient ID: {patient_id}")

# Delete old incorrect appointment if it exists
db.execute("DELETE FROM appointments WHERE patient_id = 0 OR doctor_id = 0")
db.commit()

# Create test appointment with correct IDs
cursor.execute("SELECT COUNT(*) as count FROM appointments WHERE patient_id = ? AND doctor_id = ?", (patient_id, doctor_id))
appt_exists = cursor.fetchone()[0] > 0

if not appt_exists:
    db.execute(
        "INSERT INTO appointments (patient_id, doctor_id, appointment_datetime, reason, status, viewed) VALUES (?, ?, ?, ?, ?, ?)",
        (patient_id, doctor_id, "2026-02-20T10:00", "Unbearable chest pain", "Scheduled", 0)
    )
    db.commit()
    print(f"✅ Created test appointment with viewed=0")

print("\n=== Final Appointments Status ===")
cursor.execute("""
    SELECT a.id, p.name, d.name as doctor_name, 
           a.appointment_datetime, a.reason, a.status, a.viewed
    FROM appointments a 
    JOIN patients p ON a.patient_id = p.id 
    JOIN doctors d ON a.doctor_id = d.id
    ORDER BY a.id DESC
""")
for row in cursor.fetchall():
    viewed_status = "✅ VIEWED" if row[6] else "❌ NOT VIEWED"
    print(f"  Appt ID: {row[0]} | Patient: {row[1]} | Doctor: {row[2]} | Time: {row[3]} | Reason: {row[4]} | {viewed_status}")

db.close()
print("\n✅ Setup complete! Feature is ready to test.")
