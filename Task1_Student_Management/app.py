
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    total_students = len(students)

    return render_template(
        "dashboard.html",
        total_students=total_students
    )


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
    return render_template(
        "students.html",
        students=students
    )


@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    global students

    students = [
        student for student in students
        if student["id"] != student_id
    ]

    return redirect("/students")


@app.route("/edit_student/<int:student_id>")
def edit_student(student_id):

    student = next(
        (s for s in students if s["id"] == student_id),
        None
    )

    if student is None:
        return "Student not found", 404

    return render_template(
        "edit_student.html",
        student=student
    )
    
@app.route("/update_student/<int:student_id>", methods=["POST"])
def update_student(student_id):

    for student in students:

        if student["id"] == student_id:

            student["name"] = request.form["name"]
            student["roll"] = request.form["roll"]
            student["email"] = request.form["email"]
            student["department"] = request.form["department"]
            student["phone"] = request.form["phone"]

            break

    return redirect("/students")

if __name__ == "__main__":
    app.run(debug=True)
