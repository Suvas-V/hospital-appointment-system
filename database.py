
import sqlite3

conn = sqlite3.connect("hospital.db")

cursor = conn.cursor()

# Patient table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# Doctor table
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT NOT NULL
)
""")

# Appointment table
cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    date TEXT,
    time TEXT,
    status TEXT DEFAULT 'Booked'
)
""")

# Add sample doctors
cursor.execute("SELECT COUNT(*) FROM doctors")

if cursor.fetchone()[0] == 0:
    doctors = [
        ("Dr. Arun", "Cardiology"),
        ("Dr. Priya", "Neurology"),
        ("Dr. Rahul", "Orthopedics")
    ]

    cursor.executemany(
        "INSERT INTO doctors (name, specialization) VALUES (?, ?)",
        doctors
    )

conn.commit()
conn.close()

print("Hospital database created successfully!")
