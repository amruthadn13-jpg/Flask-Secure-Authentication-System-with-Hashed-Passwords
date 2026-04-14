from flask import Flask, render_template, request, redirect, session
import sqlite3

from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secret123"


def create_table():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()

create_table()


@app.route("/")
def home():
    return render_template("index.html", message="")


@app.route("/register", methods=["POST"])
def register():

    username = request.form.get("username")
    password = request.form.get("password")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    if user:
        message = " Username already exists"

    else:
 
        hashed_password = generate_password_hash(password)

        cursor.execute(
            "INSERT INTO users(username, password) VALUES (?, ?)",
            (username, hashed_password)
        )
        conn.commit()
        message = " Registered Successfully"

    conn.close()
    return render_template("index.html", message=message)
  
@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username")
    password = request.form.get("password")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    if user:
        stored_password = user[2]

        if check_password_hash(stored_password, password):
            session["user"] = username
            return redirect("/dashboard")
        else:
            message = " Wrong Password"
    else:
        message = "User Not Found"

    conn.close()
    return render_template("index.html", message=message)


@app.route("/dashboard")
def dashboard():

    if "user" in session:
        return render_template("dashboard.html", user=session["user"])
    else:
        return redirect("/")


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

app.run(debug=True)
