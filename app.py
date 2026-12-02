
from flask import Flask, render_template, request, redirect
import mysql.connector
import os
import time

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root123"),
        database=os.getenv("DB_NAME", "attendance_db")
    )

def create_table():
    for i in range(30):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS attendance (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    attendance_date DATE NOT NULL,
                    status VARCHAR(20) NOT NULL
                )
            """)

            conn.commit()
            cursor.close()
            conn.close()
            return
        except mysql.connector.Error:
            time.sleep(2)

    raise Exception("Database connection failed")

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        attendance_date = request.form["attendance_date"]
        status = request.form["status"]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO attendance (name, attendance_date, status) VALUES (%s, %s, %s)",
            (name, attendance_date, status)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM attendance ORDER BY id DESC")
    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html", records=records)

if __name__ == "__main__":
    create_table()
    app.run(host="0.0.0.0", port=5000)
