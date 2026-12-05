num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

from maths_ops.basic.add import addition
from maths_ops.basic.subtract import subtraction
from maths_ops.advance.div import division
from maths_ops.advance.mul import multiplication

print("Addition is:", addition(num1, num2))
print("Subtraction is:", subtraction(num1, num2))
print("Division is:", division(num1, num2))
print("Multiplication is:", multiplication(num1, num2))