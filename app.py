import os
from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)
entries = []

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():
    data = {
        "name":        request.form.get("name", "").strip(),
        "age":         request.form.get("age", "").strip(),
        "address":     request.form.get("address", "").strip(),
        "phone":       request.form.get("phone", "").strip(),
        "email":       request.form.get("email", "").strip(),
        "roll_no":     request.form.get("roll_no", "").strip(),
        "student_id":  request.form.get("student_id", "").strip(),
        "subject":     request.form.get("subject", "").strip(),
        "year":        request.form.get("year", "").strip(),
        "marks":       request.form.get("marks", "").strip(),
        "center_code": request.form.get("center_code", "").strip(),
    }

    errors = {}
    if not data["name"]:
        errors["name"] = "Name is required."
    if not data["roll_no"]:
        errors["roll_no"] = "Roll number is required."
    if not data["subject"]:
        errors["subject"] = "Please select a subject."

    if errors:
        return render_template("index.html", errors=errors, old=data)

    entries.append(data)
    return redirect(url_for("view"))

@app.route("/view")
def view():
    return render_template("view.html", entries=entries)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
