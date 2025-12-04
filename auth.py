from flask import Blueprint, render_template, request, redirect, session, flash
import sqlite3

auth_blueprint = Blueprint("auth", __name__)

# Helper function to get database connection
def get_db():
    return sqlite3.connect("database.db", check_same_thread=False)

#Register Page
@auth_blueprint.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]   #Not hashed. Stored as plain text

        db = get_db()
        cursor = db.cursor()

        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                           (username, password))
            db.commit()
            flash("Account created! You can now log in.", "success")
            return redirect("/login")

        except sqlite3.IntegrityError:
            flash("Username already exists!", "error")

    return render_template("register.html")

#Login Page
@auth_blueprint.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        cursor = db.cursor()

        cursor.execute("SELECT id, password FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()

        if user and user[1] == password:  #Plain text comparison
            session["user_id"] = user[0]
            session["username"] = username
            flash("Logged in successfully!", "success")
            return redirect("/")
        else:
            flash("Invalid username or password.", "error")

    return render_template("login.html")

#Logout
@auth_blueprint.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect("/")
