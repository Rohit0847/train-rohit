text="Hello World"
vowels = "aeiou"
count = 0
list = []

for i in text.lower():
    if i in vowels :
        count+=1
        
        print(f"There are {count} vowels in the string.")
        
        
        
text="Hello World"
vowels = "aeiou"
count = 0
list = []

for i in text.lower():
    if i in vowels :
        count+=1
        list.append(i)
        print(f"the vowel are : {list}")
        print(f"There are {count} vowels in the string.")
        
        
#
num_list = [34,45,90,55,80,12]

for num in num_list:
    if num % 5 == 0:
        list.append(num)
        print(num, "The number is divisible by 5")
    else:
        print(num, "Not divisible by 5")
        
#leap year 
year = int(input("Enter the year :"))

if (year%400 == 0):
    print("Year is leap year")
    
elif(year % 4 ==0 ) :
    print("Year is leap year") 
    
else :
    print("Year is not leap year")
    
# patterns
for i in range(1,6):
    for j in range(i):
        print(j,end= " ")
    print("\n")
    
#reversed pattern
for i in range(5,0,-1):
    for j in range(i):
        print(j,end= " ")
    print("\n")
    
NUM = 1234
rev_num = 0
while NUM > 0:
    digit = NUM % 10
    rev_num = rev_num * 10 + digit
    NUM //= 10
print("Reversed Number:", rev_num)

#palidrome number
num=int(input("Enter Num: "))
sum=0
for i in range(num):
    sum=sum+(i+1)
print(f"sum is {sum}")

num = int(input("Enter any number with more than 2 digits: "))
temp = num
print(num)
rev_num = 0
while num > 0:
    digit = num % 10
    rev_num = rev_num * 10 + digit
    num = num // 10
print(f"reversed number is {rev_num}")
if temp == rev_num:
    print(f"{temp} is a palindrome")
    
lst =[1,120,3,59,59]
largest = lst[0]
for num in lst:
    if num > largest:
        largest = num
print(f"The largest number is {largest}")

even_list = []
odd_list = []

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_list = []
odd_list = []

for num in numbers:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)

print("Even numbers:", even_list)
print("Odd numbers:", odd_list)


# function parameter 
def addition(num1, num2):
    sum = num1 + num2
    print(f"The sum of {num1} and {num2} is: {sum}")
    
addition(5, 10)


def area_circle(radius):
    area = 3.14 * radius * radius
    print(f"The area of the circle with radius {radius} is: {area}")
    
area_circle = area_circle(5)

simple intterest formula


#create a dictionary for countries and their capitals
world = {
    "USA": "Washington, D.C.",
    "Canada": "Ottawa",
    "UK": "London",
    "France": "Paris",
    "india": "New Delhi",
    "Germany": "Berlin"
    "nepal": "Kathmandu"
}
print("capitals")
for keys in world.keys() :
    print(keys)
    
print ("capitals")
for values in world.keys():
    print(values)
    
def Getcapitals(world, country):
    capital = world.get(country)
    print(f"The capital of {country} is {capital}")
getcapitals(world, "USA")

#student name and marks dictionary
students = {
    "rohit": 85,
    "sita": 92,
    "ram": 78,
    "tanmay": 90,
    "suresh": 88
} 
 
