# Project 3 - Simple ATM Machine

balance = 50000
print("Welcome to My ATM")
print("Your balance is:", balance)

pin = input("Enter your PIN (use 1234): ")

if pin == "1234":
    amount = int(input("How much you want to withdraw? "))
    if amount <= balance:
        balance = balance - amount
        print("Take your cash:", amount)
        print("Remaining balance:", balance)
    else:
        print("Sorry, you no get that money")
else:
    print("Wrong PIN")
