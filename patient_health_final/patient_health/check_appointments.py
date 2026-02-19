import sqlite3

db = sqlite3.connect('hospital_system.db')
cursor = db.cursor()

# Get table schema
print("=== Appointments Table Schema ===")
cursor.execute("PRAGMA table_info(appointments)")
for row in cursor.fetchall():
    print(row)

# Get all appointments
print("\n=== All Appointments ===")
cursor.execute("""
    SELECT a.id, a.patient_id, a.doctor_id, p.name as patient_name, d.name as doctor_name, 
           a.appointment_datetime, a.reason, a.status, a.created_at 
    FROM appointments a 
    LEFT JOIN patients p ON a.patient_id = p.id 
    LEFT JOIN doctors d ON a.doctor_id = d.id
""")
for row in cursor.fetchall():
    print(row)

db.close()
