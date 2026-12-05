balance = 8000
min_balance = 2000
withdraw = int(input("Enter withdrawal amount: "))

if balance - withdraw >= min_balance:
    balance = balance - withdraw
    print("Withdrawal successful")
    print("Remaining balance:", balance)
else:
    print("withdrawal unsuccessful. Minimum balance requirement")
    
    
    
    
