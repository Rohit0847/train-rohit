use employeedb

#2
INSERT INTO Departments
(DepartmentName, Location)
VALUES
('Research & Development ','hyderabad');

#3
SELECT * FROM employees WHERE Salary>( select AVG(Salary) FROM employees);

#1
SELECT e.FirstName , p.ProjectName 
FROM employees e
INNER JOIN employee_project ep
ON e.EmployeeID=ep.EmployeeID
INNER JOIN projects p
ON ep.ProjectID=p.ProjectID;

#4
DELETE FROM employee_project Where EmployeeID=10;
DELETE FROM employees Where EmployeeID=10;

#5
SELECT * FROM employees WHERE DepartmentID=5;

#6

