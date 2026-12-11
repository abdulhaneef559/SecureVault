from flask import Flask, render_template, redirect, url_for, request, flash, session
from config import Config
from models import db, User, Password
from dotenv import load_dotenv
from cryptography.fernet import Fernet
from functools import wraps
import os

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

fernet_key = os.environ.get("FERNET_KEY")

if not fernet_key:
    raise RuntimeError("FERNET_KEY environment variable is missing")

cipher = Fernet(fernet_key.encode())


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not username or not email or len(password) < 8:
            flash("Enter all details. Password must be at least 8 characters.")
            return redirect(url_for("register"))

        if User.query.filter_by(username=username).first():
            flash("Username already exists.")
            return redirect(url_for("register"))

        if User.query.filter_by(email=email).first():
            flash("Email already registered.")
            return redirect(url_for("register"))

        user = User(username=username, email=email)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Registration successful. Please log in.")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            session.clear()
            session["user_id"] = user.id
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    passwords = Password.query.filter_by(
        user_id=session["user_id"]
    ).all()

    entries = []

    for item in passwords:
        entries.append({
            "id": item.id,
            "website": item.website,
            "username": item.account_username,
            "password": cipher.decrypt(
                item.encrypted_password.encode()
            ).decode()
        })

    return render_template("dashboard.html", passwords=entries)


@app.route("/add_password", methods=["POST"])
@login_required
def add_password():
    website = request.form.get("website", "").strip()
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not website or not password:
        flash("Website and password are required.")
        return redirect(url_for("dashboard"))

    encrypted = cipher.encrypt(password.encode()).decode()

    entry = Password(
        website=website,
        account_username=username,
        encrypted_password=encrypted,
        user_id=session["user_id"]
    )

    db.session.add(entry)
    db.session.commit()

    flash("Password saved successfully.")
    return redirect(url_for("dashboard"))


@app.route("/delete_password/<int:password_id>", methods=["POST"])
@login_required
def delete_password(password_id):
    entry = Password.query.filter_by(
        id=password_id,
        user_id=session["user_id"]
    ).first_or_404()

    db.session.delete(entry)
    db.session.commit()

    flash("Password deleted.")
    return redirect(url_for("dashboard"))


@app.route("/logout")
@login_required
def logout():
    session.clear()
    flash("You have logged out.")
    return redirect(url_for("login"))


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=False)
