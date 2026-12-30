

CREATE DATABASE IF NOT EXISTS student_db;

USE student_db;




CREATE TABLE IF NOT EXISTS students (

    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    roll VARCHAR(30) UNIQUE NOT NULL,

    email VARCHAR(100) NOT NULL,

    department VARCHAR(100) NOT NULL,

    phone VARCHAR(20) NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);




CREATE TABLE IF NOT EXISTS teachers (

    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    email VARCHAR(100) UNIQUE NOT NULL,

    department VARCHAR(100) NOT NULL,

    phone VARCHAR(20)

);




CREATE TABLE IF NOT EXISTS attendance (

    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id INT NOT NULL,

    attendance_date DATE NOT NULL,

    status ENUM('Present', 'Absent') NOT NULL,

    FOREIGN KEY (student_id) REFERENCES students(id)

);




CREATE TABLE IF NOT EXISTS exams (

    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id INT NOT NULL,

    subject VARCHAR(100) NOT NULL,

    marks DECIMAL(5,2) NOT NULL,

    exam_date DATE,

    FOREIGN KEY (student_id) REFERENCES students(id)

);




CREATE TABLE IF NOT EXISTS fees (

    id INT AUTO_INCREMENT PRIMARY KEY,

    student_id INT NOT NULL,

    amount DECIMAL(10,2) NOT NULL,

    payment_status ENUM('Paid', 'Pending') DEFAULT 'Pending',

    payment_date DATE,

    FOREIGN KEY (student_id) REFERENCES students(id)

);
