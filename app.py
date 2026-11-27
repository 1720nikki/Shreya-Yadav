from flask import Flask, render_template, request, redirect
import mysql.connector
import os
import time

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "employee_db")
    )

@app.route("/")
def index():
    try:
        db = get_db()
        cursor = db.cursor(dictionary=True)
        cursor.execute("SELECT * FROM employees")
        employees = cursor.fetchall()
        cursor.close()
        db.close()
        return render_template("index.html", employees=employees)
    except Exception as e:
        return f"Database error: {e}", 500

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    email = request.form["email"]
    salary = request.form["salary"]

    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO employees (name, email, salary) VALUES (%s, %s, %s)",
        (name, email, salary)
    )
    db.commit()
    cursor.close()
    db.close()

    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM employees WHERE id=%s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
