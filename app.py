
from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "hospital_project_secret_key"

def get_db():
    conn = sqlite3.connect("hospital.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = get_db()

        try:
            conn.execute(
                "INSERT INTO patients (name, email, password) VALUES (?, ?, ?)",
                (name, email, hashed_password)
            )
            conn.commit()
            flash("Registration successful! Please log in.")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:
            flash("This email is already registered.")

        finally:
            conn.close()

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        patient = conn.execute(
            "SELECT * FROM patients WHERE email = ?",
            (email,)
        ).fetchone()
        conn.close()

        if patient and check_password_hash(patient["password"], password):
            session["patient_id"] = patient["id"]
            session["patient_name"] = patient["name"]
            return redirect(url_for("home"))

        flash("Invalid email or password.")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/doctors")
def doctors():
    if "patient_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    doctor_list = conn.execute(
        "SELECT * FROM doctors"
    ).fetchall()
    conn.close()

    return render_template(
        "doctors.html",
        doctors=doctor_list
    )


@app.route("/book/<int:doctor_id>", methods=["GET", "POST"])
def book_appointment(doctor_id):

    if "patient_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()

    doctor = conn.execute(
        "SELECT * FROM doctors WHERE id = ?",
        (doctor_id,)
    ).fetchone()

    if doctor is None:
        conn.close()
        return "Doctor not found", 404

    if request.method == "POST":
        date = request.form["date"]
        time = request.form["time"]

        conn.execute("""
            INSERT INTO appointments
            (patient_id, doctor_id, date, time)
            VALUES (?, ?, ?, ?)
        """, (
            session["patient_id"],
            doctor_id,
            date,
            time
        ))

        conn.commit()
        conn.close()

        return "Appointment booked successfully!"

    conn.close()

    return render_template(
        "book.html",
        doctor=doctor
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    

