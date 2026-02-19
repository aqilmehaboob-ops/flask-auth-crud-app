# Flask Authentication CRUD App

A simple backend web application built with Flask and SQLAlchemy that implements user registration, login authentication, session management, and full CRUD operations.

## Features

- User Registration with hashed passwords
- Login authentication using Werkzeug security
- Session-based authentication
- Protected routes
- View all users
- Update user information
- Delete users
- Flash messages for feedback
- SQLite database integration

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Werkzeug Security
- Jinja2 Templates

## Project Structure

app.py
form.py
templates/
  form.html
  login.html
  loginsuccessful.html
  alluser.html
  update.html


## Installation

1. Clone the repository

2. Create virtual environment

python -m venv venv


3. Activate virtual environment

Windows:
venv\Scripts\activate


4. Install dependencies

pip install flask flask_sqlalchemy flask_wtf werkzeug


5. Run the app

python app.py

Then open:

http://127.0.0.1:5000/


## Learning Purpose

This project was built to strengthen backend fundamentals including:
- HTTP request handling
- ORM concepts
- Authentication logic
- Session management
- CRUD operations

---

Future improvements:
- Role-based authorization
- Flask-Migrate integration
- REST API version
- Deployment to cloud


