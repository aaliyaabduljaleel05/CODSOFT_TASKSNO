
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary student storage
students = []

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add_student", methods=["POST"])
def add_student():
    student = {
        "id": len(students) + 1,
        "name": request.form["name"],
        "roll": request.form["roll"],
        "email": request.form["email"],
        "department": request.form["department"],
        "phone": request.form["phone"]
    }

    students.append(student)

    return redirect("/students")


@app.route("/students")
def view_students():
    return render_template("students.html", students=students)


if __name__ == "__main__":
    app.run(debug=True)
