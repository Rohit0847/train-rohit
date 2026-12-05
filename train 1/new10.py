'''1. create a student dictionary to store a student's details:
		Name: Rahul
		Age: 20
		Branch: Computer Engineering
		
	i) Display the complete dictionary.
	ii) Write a program to display the student's age using the key Age.'''


student_dict = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}

# Display complete dictionary
print(student_dict)
print("\n")

# Display student's age
print(student_dict["Age"])
print("\n")

	
'''2. Create a dictionary named products with the following data:
'Laptop': 50000,
'Mouse': 500,
'Keyboard': 1000
i) display the price of Mouse.
ii) update price of keyboard to 1200'''
		

products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1000
}

print(products)
print("\n")

# Display price of Mouse
print(products["Mouse"])
print("\n")

# Update price of Keyboard
products["Keyboard"] = 1200
print("\n")

# Display updated dictionary
print(products)
print("\n")
'''3.Write a function calculate_grade() that accepts marks and returns:

	A for marks >= 90
	B for marks >= 75
	C for marks >= 50
	F for marks < 50'''
	

def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 75:
        return "B"

    elif marks >= 50:
        return "C"

    else:
        return "F"


# Calling the function
print(calculate_grade(95))
print(calculate_grade(80))
print(calculate_grade(60))
print(calculate_grade(35))
print("\n")
'''4. Write a function reverse_number() that accepts an integer and returns the reversed number.'''


def reverse_number(num):

    reverse = 0

    while num > 0:
        digit = num % 10
        reverse = reverse * 10 + digit
        num = num // 10

    return reverse


# Calling the function
print(reverse_number(1234))
print("\n")