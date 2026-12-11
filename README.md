# SecureVault – Secure Password Manager

## Project Overview
SecureVault is a web-based password manager developed using Python and Flask. It allows users to create accounts, log in securely, and store website credentials in an encrypted database.

## Technologies Used
- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML
- CSS
- JavaScript
- Werkzeug Password Hashing
- Cryptography (Fernet Encryption)

## Main Features
1. User Registration
2. Secure User Login
3. Password Storage
4. Password Encryption
5. Show/Hide Stored Passwords
6. Delete Saved Passwords
7. User-specific Password Dashboard

## Project Structure
- `app.py` – Main Flask application
- `config.py` – Application configuration
- `models.py` – Database models
- `.env` – Secret configuration and encryption key
- `templates/` – HTML pages
- `static/css/` – CSS styling
- `static/js/` – JavaScript files
- `requirements.txt` – Python dependencies

## How to Run
1. Install Python.
2. Open the project folder in the terminal.
3. Activate the virtual environment.
4. Install dependencies using `pip install -r requirements.txt`.
5. Run `python app.py`.
6. Open `http://127.0.0.1:5000` in a browser.

## Security Features
- User passwords are stored as password hashes.
- Stored website passwords are encrypted using Fernet.
- Each user's saved credentials are associated with their account.

## Project Purpose
This project demonstrates web development, database management, authentication, and basic encryption concepts.

## Note
This is an educational college project and is not intended for storing real-world sensitive credentials.