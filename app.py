from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage
workout_logs = []
personal_records = []

# Exercise options
exercises = ["Squat", "Bench Press", "Deadlift", "Overhead Press"]

@app.route("/")
def dashboard():
    return render_template("dashboard.html", logs=workout_logs)

@app.route("/log_form", methods=["GET", "POST"])
def log_form():
    if request.method == "POST":
        name = request.form.get("name")
        exercise = request.form.get("exercise")
        weight = request.form.get("weight")
        sets = request.form.get("sets")
        reps = request.form.get("reps")

        entry = {
            "name": name,
            "exercise": exercise,
            "weight": weight,
            "sets": sets,
            "reps": reps
        }
        workout_logs.append(entry)
        return redirect(url_for("dashboard"))
    return render_template("log_form.html", exercises=exercises)

@app.route("/prs", methods=["GET", "POST"])
def prs():
    if request.method == "POST":
        exercise = request.form.get("exercise")
        pr_weight = request.form.get("pr_weight")
        if exercise and pr_weight:
            personal_records.append({"exercise": exercise, "pr_weight": pr_weight})
    return render_template("prs.html", prs=personal_records, exercises=exercises)

if __name__ == "__main__":
    app.run(debug=True)
