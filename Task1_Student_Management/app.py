
from flask import Flask, render_template, request

app = Flask(__name__)

# Temporary student storage
students = []

@app.route("/")
def home():
    return render_template("index.html")

# Add new student
@app.route("/add_student", methods=["POST"])
def add_student():

    name = request.form["name"]
    roll = request.form["roll"]
    email = request.form["email"]
    department = request.form["department"]
    phone = request.form["phone"]

    student = {
        "name": name,
        "roll": roll,
        "email": email,
        "department": department,
        "phone": phone
    }

    students.append(student)

    return "Student added successfully!"

if __name__ == "__main__":
    app.run(debug=True)
