employees = {
    "emp_id": 101,
    "emp_name": "Rahul",
    "emp_age": 25,
    "emp_salary": 50000,
    "emp_department": "IT",
    "emp_city": "Mumbai"
}

employees["emp_joining"] = 2025

print("Employee Data")
print(employees)

#4

print("All Keys")
print(employees.keys())

# 5
print("All Values")
print(employees.values())

#6
print("Keys One by One")
for key in employees:
    print(key)

#7

print("Values One by One")
for value in employees.values():
    print(value)