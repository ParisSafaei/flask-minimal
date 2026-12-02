from flask import Flask, render_template, request, redirect, url_for, abort
import json
from pathlib import Path
from uuid import uuid4

app = Flask(__name__)

DATA_FILE = Path(__file__).resolve().parent / "applications.json"


# Load saved job applications
def load_applications():
    if DATA_FILE.exists():
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []


# Save job applications
def save_applications(applications):
    with open(DATA_FILE, "w") as file:
        json.dump(applications, file, indent=4)


# Display and add job applications
@app.route("/", methods=["GET", "POST"])
def home():
    applications = load_applications()

    if request.method == "POST":
        new_application = {
            "id": str(uuid4()),
            "company": request.form.get("company", "").strip(),
            "position": request.form.get("position", "").strip(),
            "date": request.form.get("date", ""),
            "status": request.form.get("status", ""),
            "notes": request.form.get("notes", "").strip()
        }

        if not all(new_application[field] for field in
                   ["company", "position", "date", "status"]):
            abort(400, "Please complete all required fields.")

        applications.append(new_application)
        save_applications(applications)

        return redirect(url_for("home"))

    return render_template("index.html", applications=applications)


# Edit an existing job application
@app.route("/edit/<application_id>", methods=["GET", "POST"])
def edit_application(application_id):
    applications = load_applications()

    for application in applications:
        if application["id"] == application_id:

            if request.method == "POST":
                updated_fields = {
                    "company": request.form.get("company", "").strip(),
                    "position": request.form.get("position", "").strip(),
                    "date": request.form.get("date", ""),
                    "status": request.form.get("status", ""),
                    "notes": request.form.get("notes", "").strip()
                }

                if not all(updated_fields[field] for field in
                           ["company", "position", "date", "status"]):
                    abort(400, "Please complete all required fields.")

                application.update(updated_fields)
                save_applications(applications)

                return redirect(url_for("home"))

            return render_template("edit.html", application=application)

    abort(404, "Application not found.")


# Delete an existing job application
@app.route("/delete/<application_id>", methods=["POST"])
def delete_application(application_id):
    applications = load_applications()

    for application in applications:
        if application["id"] == application_id:
            applications.remove(application)
            save_applications(applications)

            return redirect(url_for("home"))

    abort(404, "Application not found.")


if __name__ == "__main__":
    app.run(debug=True)