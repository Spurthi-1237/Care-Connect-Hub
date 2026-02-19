import sqlite3
import os

# Change to the correct directory
os.chdir(r'c:\Users\LAKSHMI VAISHNAVI\OneDrive\Desktop\patient_health_final')

db = sqlite3.connect('hospital_system.db')
cursor = db.cursor()

# Get table info
print("=== Appointments Table Structure ===")
cursor.execute("PRAGMA table_info(appointments)")
columns = cursor.fetchall()
for col in columns:
    print(col)

# Get all appointments
print("\n=== All Appointments ===")
try:
    cursor.execute("""
        SELECT a.id, p.name as patient_name, d.name as doctor_name, 
               a.appointment_datetime, a.reason, a.status, a.created_at 
        FROM appointments a 
        LEFT JOIN patients p ON a.patient_id = p.id 
        LEFT JOIN doctors d ON a.doctor_id = d.id
        ORDER BY a.created_at DESC
    """)
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    print(f"\nTotal appointments: {len(rows)}")
except Exception as e:
    print(f"Error: {e}")

db.close()
