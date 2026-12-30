
# Student Management System

## Project Overview

The Student Management System is a web-based application developed using Python Flask and MySQL.

It helps administrators manage student information and maintain academic records through a simple interface.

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
5. Admin Dashboard
6. Total Student Count
7. MySQL Database Integration

## Project Structure

Task1_Student_Management/
|
|-- app.py
|-- db.py
|-- database.sql
|-- requirements.txt
|
|-- templates/
|   |-- index.html
|   |-- students.html
|   |-- edit_student.html
|   |-- dashboard.html
|
|-- static/
    |-- style.css

## Database

The application uses MySQL to store student information.

The database includes tables for:

- Students
- Teachers
- Attendance
- Exams
- Fees

## Installation

Install the required Python packages:

pip install -r requirements.txt

## Database Configuration

Configure the following environment variables
in your hosting environment:

DB_HOST
DB_USER
DB_PASSWORD
DB_NAME

Never publish database passwords in GitHub.

## Running the Application

After configuring Python and MySQL:

python app.py

## Project Status

Development in progress.

## Internship

Developed as part of the CodSoft
Full Stack Web Development Internship.

