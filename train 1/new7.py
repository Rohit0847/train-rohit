import random

#Display Game rules
print("WELCOME TO ROCK PAPER SCISSOR!!")
print("WINNING RULE")
print("Rock vs paper wins paper")
print("Rock vs scissor wins rock")
print("Paper vs scissor wins scissor")

print("Choose and option: \n1.Rock \n2.Paper  \n3.Scissor")
choice=int(input("Enter your choice : "))
print(f"User choice {choice}")

comp_choice=random.randint(1,3)
print(f"Comp choice {comp_choice}")

if choice==1 and comp_choice==1:
    print("GAME IS TIE")


elif choice==2 and comp_choice==2:
    print("GAME IS TIE") 

elif choice==3 and comp_choice==3:
    print("GAME IS TIE")     

elif choice==1 and comp_choice==2:
    print("COMPUTER WINS") 

elif choice==2 and comp_choice==1:
    print("USER WIN")   

elif choice==1 and comp_choice==3:
    print("USER WIN")       

elif choice==3 and comp_choice==1:
    print("COMP WIN")   

elif choice==2 and comp_choice==3:
    print("COMP WIN")    

elif choice==3 and comp_choice==1:
    print("USER WIN WIN")  

else:
    print("CHOICE IS INVALID")