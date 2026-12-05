student_dict = {
    "roll_no": 12,
    "name": "ram",
    "std": 9,
    "marks": 90
}

#student_dict["marks"] = 100

print("Student Dictionary:", student_dict)

roll = student_dict["roll_no"]
print("Roll no =", roll)

roll_get = student_dict.get("roll_no")
print("by using get function roll no =", roll_get)

#adding new key-value pair
student_dict["school"] = "sarswati"
print("Updated Student Dictionary:", student_dict)

#getting all keys
allkeys = student_dict.keys()
print(allkeys)

#getting all values
allvalues = student_dict.values()
print(allvalues)

for student_key in student_dict.keys():
    print(student_key)
    
