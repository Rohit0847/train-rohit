ColumnsColumnsColumnsCREATE DATABASE university_db;
USE university_db;
create table Department(
dept_id int primary key,
dept_name varchar(90) unique not null,
hod varchar(50));

create table students(
student_id int primary key,
student_name varchar(90) not null,
gender enum('male','female'),
city varchar(90),
dept_id int,
admision_yr int,
foreign key(dept_id)
references Department(dept_id)
);

create table courses(
course_id int primary key,
course_name varchar(9),
credits int check(credits between 2 and 6));

Create table enrollmemts(
enroll_id int primary key,
student_id int,
course_id int,
marks int check(marks between 1 and 100),
foreign key (student_id) references students(student_id),
foreign key (course_id) references courses (course_id));

insert into Department values
(1,'ml','dr.sharma'),
(2,'it','dr.varma'),
(3,'comp','dr.karma'),
(4,'ds','dr.farma'),
(5,'ai','dr.barma');

insert into students values
(6,'sidd','male','karjat',1,2026),
(7,'aryan','male','pune',2,2028),
(8,'raj','male','khopoli',3,2020),
(9,'yash','male','mumbai',4,2029),
(10,'daksh','male','raigad',5,2027);

insert into courses values
(16,'sci',2),
(17,'hindi',2),
(18,'eng',2),
(19,'math',2),
(20,'sst',2);

insert into enrollmemts values
(11,6,16,49),
(12,7,17,50),
(13,8,18,69),
(14,9,19,89),
(15,10,20,67);
USE university_db;
CREATE DATABASE IF NOT EXISTS university_db;
USE university_db;

INSERT INTO Students
VALUES (11, 'pranav', 'male', 'navi mumbai', 1, 2026);

INSERT INTO Students
VALUES (12, 'sawari', 'female', 'navi mumbai', 1, 2026);

UPDATE Students
SET student_name = 'sujita'
WHERE student_id = 12;

DELETE FROM Courses
WHERE course_id = 21;

USE students;

SELECT * FROM Students;

SELECT * FROM Students WHERE student_name LIKE 'A%';

SELECT * FROM Students WHERE student_id = 101;

SELECT * FROM Students WHERE admission_year = 2021;

SELECT * FROM Students WHERE city = 'Mumbai';

SELECT * FROM Students WHERE gender = 'female';
SELECT MIN(marks) AS minimum_marks
FROM enrollmemts;
SELECT AVG(marks) AS average_marks
FROM enrollmemts;
SELECT SUM(marks) AS sum_marks
FROM enrollmemts;

SELECT MAX(marks) AS maximum_marks
FROM enrollmemts;

#avg marks of each course grouped by course_id

SELECT course_id,
AVG(marks)
FROM Enrollments
GROUP BY course_id;
 
 SELECT dept_id,
COUNT(*)
FROM Students
GROUP BY dept_id
HAVING COUNT(*)>2;

select course_id,
avg (marks)
from enrollmemts
group by course_id
having avg (marks)>80;

SELECT from enrollmemts WHERE student_id = 104;
SELECT * from students WHERE student_id = 104;
DELETE from students WHERE student_id = 104;
DELETE from enrollmemts WHERE student_id = 104;

subsqueries =

SELECT *
FROM Enrollmemts
WHERE marks=
(
SELECT MAX(marks)
FROM Enrollments
);

SELECT * FROM students;

SELECT s.student_name,
d.dept_name
FROM Students s
INNER JOIN Department d
ON s.dept_id=d.dept_id;

SELECT s.student_name,
c.course_name,
e.marks
FROM students s
JOIN enrollmemts e
ON s.student_id = e.student_id
JOIN courses c 
ON c.course_id=e.course_id;


DELIMITER $$

CREATE PROCEDURE GetAllStudents()
BEGIN
    SELECT * FROM Students;
END $$

DELIMITER ;

CALL GetAllStudents();