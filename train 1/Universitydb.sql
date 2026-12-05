create database university_db;
USE university_db;

-- Create Departments Table
CREATE TABLE Departments(
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50) NOT NULL,
    hod VARCHAR(50)
);

-- Create Students Table
CREATE TABLE Students(
    student_id INT PRIMARY KEY,
    student_name VARCHAR(50),
    gender ENUM('Male','Female'),
    city VARCHAR(50),
    dept_id INT,
    admission_year INT,
    FOREIGN KEY(dept_id)
    REFERENCES Departments(dept_id)
);

-- Create Courses Table
CREATE TABLE Courses(
    course_id INT PRIMARY KEY,
    course_name VARCHAR(50),
    credits INT CHECK(credits BETWEEN 2 AND 6)
);

-- Create Enrollments Table
CREATE TABLE Enrollments(
    enroll_id INT PRIMARY KEY,
    student_id INT,
    course_id INT,
    marks INT CHECK(marks BETWEEN 0 AND 100),
    FOREIGN KEY(student_id)
    REFERENCES Students(student_id),
    FOREIGN KEY(course_id)
    REFERENCES Courses(course_id)
);

-- Insert Departments
INSERT INTO Departments VALUES
(1,'Computer Engineering','Dr. Sharma'),
(2,'Information Technology','Dr. Patil'),
(3,'AI & ML','Dr. Joshi'),
(4,'Data Science','Dr. Shah'),
(5,'Electronics','Dr. Mehta'),
(6,'Mechanical','Dr. Rao'),
(7,'Civil','Dr. Kulkarni'),
(8,'Electrical','Dr. Desai');

-- Insert Students
INSERT INTO Students VALUES
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Nashik',1,2022),
(104,'Sneha','Female','Mumbai',3,2021),
(105,'Rohan','Male','Nagpur',2,2023),
(106,'Neha','Female','Pune',4,2022),
(107,'Ajay','Male','Thane',1,2021),
(108,'Pooja','Female','Mumbai',7,2023),
(109,'Vikas','Male','Pune',7,2022),
(110,'Kiran','Female','Nashik',8,2021),
(111,'Arjun','Male','Mumbai',3,2023),
(112,'Reema','Female','Nagpur',4,2022),
(113,'Sagar','Male','Pune',5,2021),
(114,'Anjali','Female','Thane',6,2023),
(115,'Mohit','Male','Mumbai',8,2022),
(151,'Amit','Male','Mumbai',1,2023),
(152,'Priya','Female','Pune',2,2023),
(153,'Rahul','Male','Nashik',1,2022);

-- Insert Courses
INSERT INTO Courses VALUES
(1,'DBMS',4),
(2,'Operating Systems',4),
(3,'Java Programming',4),
(4,'Python Programming',4),
(5,'Data Structures',5),
(6,'Computer Networks',4),
(7,'Machine Learning',5),
(8,'AI Fundamentals',5),
(9,'Software Engineering',4),
(10,'Cloud Computing',4),
(11,'Cyber Security',4),
(12,'Big Data',5),
(13,'Statistics',3),
(14,'IoT',4),
(15,'Compiler Design',4);

-- Insert Enrollments
INSERT INTO Enrollments VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,88),
(5,105,5,76),
(6,106,6,81),
(7,107,7,93),
(8,108,8,89),
(9,109,9,72),
(10,110,10,84),
(11,111,11,67),
(12,112,12,91),
(13,113,13,86),
(14,114,14,79),
(15,115,15,95);

-- Insert New Student
INSERT INTO Students VALUES
(100,'Raj','Male','Thane',1,2026);

-- Display All Students
SELECT * FROM Students;

-- Search Student
SELECT * FROM Students
WHERE student_name='Raj';

-- Update
UPDATE Students
SET city='Mumbai'
WHERE student_id=100;

-- Delete
DELETE FROM Students
WHERE student_id=101;

-- WHERE
SELECT * FROM Students
WHERE admission_year=2023;

SELECT * FROM Students
WHERE city='Mumbai';

-- LIKE
SELECT * FROM Students
WHERE student_name LIKE 'Raj';

SELECT * FROM Students
WHERE student_name LIKE 'K%';

-- COUNT
SELECT COUNT(*) AS number
FROM Students
WHERE gender='Female';

-- AND
SELECT * FROM Students
WHERE gender='Female' AND city='Mumbai';

-- ORDER BY
SELECT * FROM Students
ORDER BY student_name;

-- DESCENDING ORDER
SELECT * FROM Students
ORDER BY student_name DESC;

SELECT * FROM Enrollments
ORDER BY marks;

-- MIN / MAX / AVG / SUM
SELECT MAX(marks) FROM Enrollments;

SELECT MIN(marks) FROM Enrollments;

SELECT AVG(marks) FROM Enrollments;

SELECT SUM(marks) FROM Enrollments;

-- GROUP BY
SELECT dept_id,
COUNT(*) AS total_students
FROM Students
GROUP BY dept_id;

SELECT course_id,
AVG(marks)
FROM Enrollments
GROUP BY course_id;

SELECT city,
COUNT(*) AS number
FROM Students
GROUP BY city;

-- HAVING
SELECT dept_id,
COUNT(*) AS number
FROM Students
GROUP BY dept_id
HAVING COUNT(*) > 2;

SELECT course_id,
COUNT(*) AS number
FROM Enrollments
GROUP BY course_id
HAVING AVG(marks) > 80;

SELECT * FROM Enrollments;

-- SUBQUERIES
SELECT * FROM Enrollments
WHERE marks = (
    SELECT MAX(marks)
    FROM Enrollments
);

SELECT * FROM Students
WHERE dept_id = (
    SELECT dept_id
    FROM Students
    WHERE student_name='Ajay'
);

-- INNER JOIN
SELECT s.student_name,
d.dept_name
FROM Students s
INNER JOIN Departments d
ON s.dept_id = d.dept_id;

-- STORED PROCEDURE
USE university_db;

DELIMITER $$

CREATE PROCEDURE GETALLSTUDENT()
BEGIN
    SELECT * FROM Students;
END $$

DELIMITER ;

-- CALL PROCEDURE
CALL GETALLSTUDENT();
```