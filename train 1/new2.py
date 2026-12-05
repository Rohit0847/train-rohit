student_list = ['om ','aryan', 'atharva','tanmay']

for student in student_list :
     print(student)
    
    
employees = ['aryan','tanmay','atharva ','om']

for employee in employees :
    print(employee)
    
    
# list
student = ["arya", "atharv", "om"]
student[2] = "mihir"
print("Updated Student List:", student)
print("Third Student:", student[2])
print("\nStudent List with Index:")

print(student_list)
print("BEFORE ADDING RAM")

print("AFTER ADDING RAM")
student_list.append("ram")
print(student_list)

print("BEFORE ADDING NEHA")
student_list.remove("NEHA")

del student_list[1]


