students = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 90
}
student_name = input("Enter the student's name: ")
def get_student_marks(students, name):
    marks = students.get(name)
    if marks is not None:
        print(f"{name} scored {marks} marks.")
    else:
        print(f"No record found for {name}.")
get_student_marks(students, student_name)
print("The students and their marks are:")
for name, marks in students.items():
    print(f"{name}: {marks} marks")
    