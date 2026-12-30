
# Student Management System

## Project Overview

The Student Management System is a web-based application developed using Python Flask and MySQL.

It helps administrators manage student information through a simple and user-friendly interface.

## Technologies Used

- Python
- Flask
- MySQL
- HTML5
- CSS3
- GitHub

## Features

1. Student Registration
2. View Student Records
3. Edit Student Details
4. Delete Student Records
5. Delete Confirmation
6. Search Students by Name
7. Search Students by Roll Number
8. Search Students by Department
9. Admin Dashboard
10. Total Registered Student Count

## Project Structure

```text
Task1_Student_Management/
│
├── app.py
├── db.py
├── database.sql
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── students.html
│   ├── edit_student.html
│   └── dashboard.html
│
└── static/
    └── style.css
```

## Database

The project uses MySQL.

The database schema contains:

- Students
- Teachers
- Attendance
- Exams
- Fees

The current Flask application implements student registration and student record management.

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## Database Configuration

1. Create a MySQL database using the supplied `database.sql` file.
2. Configure these environment variables:

```text
DB_HOST
DB_USER
DB_PASSWORD
DB_NAME
```

3. Never publish real database credentials on GitHub.

## Run the Application

After configuring Python and MySQL:

```bash
python app.py
```

## Project Status

Source code preparation in progress. Runtime testing and database integration verification are still pending.

## Internship

Developed as part of the CodSoft Full Stack Web Development Internship.
