from pydantic import BaseModel,Field,EmailStr

class Student(BaseModel):
    name : str = Field(min_length = 3, max_length= 30)
    email : EmailStr
    age : int = Field(gt= 18,description = "Age should be greater than 18.")

registration = Student(
    name =input("Enter Name :"),
    email =input("Enter Email :"),
    age = int(input("Enter Age :"))

)

print(registration)