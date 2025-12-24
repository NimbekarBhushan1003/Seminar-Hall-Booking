🏛️ Seminar Hall Booking System – REST API
📌 Overview

The Seminar Hall Booking System is a REST API application built using Python, Flask, and SQLite.
It allows users to book a seminar hall based on the number of people attending. The system automatically assigns the smallest available hall that can accommodate the requested capacity.

This project is designed to evaluate core Python logic, REST API understanding, and backend fundamentals.

🧠 Problem Statement

The system manages 6 seminar halls with fixed capacities:

Hall Name	Capacity
A	50
B	100
C	200
D	350
E	500
F	1000

When a booking request is made:

The API selects the smallest hall that can fit the requested number of people.

If no hall is suitable, an error is returned.

⚙️ Tech Stack

Language: Python 3

Framework: Flask

Database: SQLite

Architecture: REST API with Flask Blueprints

🚀 Features

✅ Book seminar halls based on people count

✅ Automatic hall selection (smallest suitable hall)

✅ Input validation & edge-case handling

✅ Booking ID returned after successful booking

✅ Timestamp stored for each booking

✅ Fetch all bookings

✅ Health check endpoint

📂 Project Structure
seminar_hall_booking/
│
├── app/
│   ├── __init__.py        # Flask app factory
│   ├── routes.py          # API routes (booking logic)
│   ├── db.py              # SQLite DB connection
│
├── test/
│   └── test_api.py        # API tests
│
├── start.py               # Application entry point
├── requirements.txt       # Dependencies
├── README.md              # Project documentation
├── .gitignore

🛠️ Installation & Setup (VS Code)
1️⃣ Clone Repository
git clone https://github.com/<your-username>/seminar-hall-booking.git
cd seminar-hall-booking

2️⃣ Create Virtual Environment
python -m venv venv


Activate:

Windows

venv\Scripts\activate


Mac/Linux

source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

▶️ Running the Application
python start.py


Server will start at:

http://127.0.0.1:5000

🔍 API Endpoints
🔹 Health Check
GET /


Response:

API is working

🔹 Get All Bookings
GET /bookings


Returns all existing bookings from the database.

🔹 Book a Seminar Hall
POST /book
Content-Type: application/json


Request Body

{
  "people_count": 120
}


Success Response

{
  "booking_id": 3,
  "hall": "C",
  "timestamp": "2025-01-12 18:45:10"
}


Error Scenarios

Invalid JSON

Missing people_count

people_count <= 0

people_count > 1000

No hall available

🧪 Running Tests

The database is pre-populated with sample bookings.

Run:

python test/test_api.py


This script verifies:

Application is running

/bookings endpoint works

Existing booking records are returned

🧩 Core Logic Explanation (For Live Coding)

Why smallest hall?
Efficient space utilization and real-world optimization.

Why SQLite?
Lightweight, file-based DB suitable for demos and interviews.

Why Flask Blueprints?
Modular and scalable route management.

✅ Enhancements Implemented

Booking ID generation

Booking timestamp

Input validations

Clean REST responses

🎯 Live Coding Readiness Checklist

✔ Environment setup verified
✔ API tested using Postman / PowerShell
✔ Edge cases handled
✔ Code modularized
✔ GitHub ready

👤 Author

Bhushan Nimbekar