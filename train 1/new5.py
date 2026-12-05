employees = {
    "emp_id": 101,
    "emp_name": "Rohit",
    "emp_dept": "IT",
    "emp_salary": 50000,
    "emp_exp": 3
}

employees["emp_joinDt"] = 2025

print("\n Updated Employees Dictionary:")
print(employees)

print("\n Print Employee Department:")
print(employees["emp_dept"])

print("\n Print All Keys One by One:")
for key in employees.keys():
    print(key)

print("\n Print All Values One by One:")
for value in employees.values():
    print(value)