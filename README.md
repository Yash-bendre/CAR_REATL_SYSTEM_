# 🚗 Car Rental System (Flask)

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-black?logo=flask)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/Yash-bendre/CAR_RENTAL_SYSTEM_-FLASK-?style=social)](https://github.com/Yash-bendre/CAR_RENTAL_SYSTEM_-FLASK-/stargazers)

A simple yet functional **Flask-based web application** for renting and managing cars.  
Users can browse available cars, make bookings, return cars, and administrators can manage the car inventory.

---
## ✨ Features
- 🔐 **User Authentication** – Login system for users and admins  
- 🚘 **View Cars** – Browse available cars with details  
- 📅 **Book & Return** – Simple booking and return process  
- 🛠 **Admin Panel** – Add or delete cars from inventory  
- 💬 **Flash Messages** – Instant feedback for user actions  
- 📱 **Responsive Design** – Works on desktop & mobile  

---

## 🛠 Tech Stack
- **Backend:** Python, Flask, SQLAlchemy  
- **Database:** SQLite  
- **Frontend:** HTML, CSS, Jinja2 Templates  
- **Version Control:** Git & GitHub  

---

## ⚡ Installation & Setup
```bash
# Clone the repository
git clone https://github.com/Yash-bendre/CAR_RENTAL_SYSTEM_-FLASK-.git
cd CAR_RENTAL_SYSTEM_-FLASK-

# Create a virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
flask --app run.py --debug run


app/
  ├── model.py        # Database models
  ├── routes/         # Application routes
  ├── templates/      # HTML templates
static/css/            # Stylesheets
instance/              # SQLite database
run.py                 # Application entry point
requirements.txt       # Dependencies

