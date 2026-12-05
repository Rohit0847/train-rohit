balance = 8000

print("----- BANK MENU -----")
print("1. Deposit")
print("2. Withdraw")
print("3. Show Balance")

choice = int(input("Enter your choice: "))

if choice == 1:
    amount = int(input("Enter deposit amount: "))
    balance = balance + amount
    print("Amount deposited successfully")
    print("Available Balance:", balance)

elif choice == 2:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance = balance - amount
        print("Withdrawal successful")
        print("Available Balance:", balance)
    else:
        print("Insufficient Balance")

elif choice == 3:
    print("Your Balance is:", balance)

else:
    print("Invalid Choice")