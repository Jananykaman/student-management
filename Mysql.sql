CREATE DATABASE student_db;
USE student_db;
CREATE TABLE students(
id INT PRIMARY KEY,
name VARCHAR(50),
marks INT,
department VARCHAR(50)
);
SELECT * FROM students;