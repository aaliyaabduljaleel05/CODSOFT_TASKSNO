
from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)



@app.route("/")
def home():
    return render_template("index.html")



@app.route("/dashboard")
def dashboard():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return render_template(
        "dashboard.html",
        total_students=total_students
    )



@app.route("/add_student", methods=["POST"])
def add_student():
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO students
        (name, roll, email, department, phone)
        VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        request.form["name"],
        request.form["roll"],
        request.form["email"],
        request.form["department"],
        request.form["phone"]
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/students")



@app.route("/students")
def view_students():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students ORDER BY id")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "students.html",
        students=students
    )



@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (student_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/students")



@app.route("/edit_student/<int:student_id>")
def edit_student(student_id):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student is None:
        return "Student not found", 404

    return render_template(
        "edit_student.html",
        student=student
    )


@app.route("/update_student/<int:student_id>", methods=["POST"])
def update_student(student_id):
    connection = get_connection()
    cursor = connection.cursor()

    query = """
        UPDATE students
        SET name = %s,
            roll = %s,
            email = %s,
            department = %s,
            phone = %s
        WHERE id = %s
    """

    values = (
        request.form["name"],
        request.form["roll"],
        request.form["email"],
        request.form["department"],
        request.form["phone"],
        student_id
    )

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/students")



if __name__ == "__main__":
    app.run(debug=True)
