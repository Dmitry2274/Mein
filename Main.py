from flask import Flask, render_template, request
from db import add_user, init_db
app = Flask(__name__)

@app.route("/main", methods=["GET, POST"])
def index():
    return render_template("main_page.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    return render_template("login.html")

@app.route("/", methods=["POST", "GET"])
def adduser():
    name = request.form.get("name")
    age = request.form.get("age")
    email = request.form.get("email")

    if request.method == "POST":
        add_user(name, age, email)
    return render_template("add_user.html")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)