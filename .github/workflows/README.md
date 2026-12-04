
# Hospital Appointment Booking System Using DevOps

## Project Description
This project is a web-based hospital appointment booking system developed using Python Flask and SQLite. Patients can register, log in, view doctors and book appointments.

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- Git
- GitHub
- Docker
- GitHub Actions

## Features
- Patient Registration
- Patient Login
- View Doctors
- Book Doctor Appointments
- Database Management

## DevOps Implementation
- Git for version control
- GitHub for source code management
- Docker for containerization
- GitHub Actions for Continuous Integration (CI)

## How to Run
1. Install Python.
2. Install dependencies using:
   pip install -r requirements.txt
3. Run the application:
   python app.py
4. Open http://127.0.0.1:5000 in your browser.

## Docker
Build the image:
docker build -t hospital-app .

Run the container:
docker run -d -p 5000:5000 --name hospital-container hospital-app

## Conclusion
This project demonstrates how DevOps tools and practices can be integrated with a Flask-based hospital appointment booking application.
