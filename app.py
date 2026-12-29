from flask import Flask, render_template,request,redirect,url_for,session
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key= "change-this-to-a-long-random-secret"
def init_db():
    conn = sqlite3.connect("drivehub.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            review TEXT NOT NULL,
            rating INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


init_db()

@app.route("/")
def home():
    conn = sqlite3.connect("drivehub.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM reviews ORDER BY id DESC")
    reviews = cursor.fetchall()

    conn.close()

    return render_template("index.html", reviews=reviews)


@app.route("/bmw")
def bmw():
    return render_template("bmw.html")

@app.route("/range-rover")
def range_rover():
    return render_template("range-rover.html")
    
@app.route("/mercedes")
def mercedes():
    return render_template("mercedes.html")  

@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        password = request.form["password"]

        if password == os.getenv("ADMIN_PASSWORD"):
            session["admin"] = True
            return redirect(url_for("admin_reviews"))

        return "Incorrect password. Try again."

    return render_template("admin-login.html")
   
@app.route("/admin-reviews")    
def admin_reviews():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    conn = sqlite3.connect("drivehub.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM reviews ORDER BY id DESC")
    reviews = cursor.fetchall()

    conn.close()

    return render_template("admin-reviews.html", reviews=reviews)  

@app.route("/admin-logout")
def admin_logout():
    session.pop("admin", None)
    return redirect(url_for("admin_login"))  

@app.route("/submit-review", methods=["POST"]) 
def submit_review():
    customer_name = request.form["customer_name"].strip()
    review = request.form["review"].strip()
    rating = request.form["rating"]

    if not customer_name or not review or rating not in ["1", "2", "3", "4", "5"]:
       return "Please enter your name, review and a valid rating."

    conn = sqlite3.connect("drivehub.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reviews (customer_name, review, rating)
        VALUES (?, ?, ?)
    """, (customer_name, review, rating))

    conn.commit()
    conn.close()

    return redirect(url_for("home"))
@app.route("/delete-review/<int:review_id>", methods=["POST"])
def delete_review(review_id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    review_id = request.view_args["review_id"]

    conn = sqlite3.connect("drivehub.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM reviews WHERE id = ?", (review_id,))

    conn.commit()
    conn.close()

    return redirect(url_for("admin_reviews"))

if __name__ == "__main__":
    app.run(debug=True)