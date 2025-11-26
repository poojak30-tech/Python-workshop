balance = 100000
amount = int(input("Enter amount: "))
type = input("Enter type (credit/debit): ").lower()

if type == "debit":
    if amount <= balance:
        print("Amount successfully debited:", amount)
        balance -= amount
        print("New balance:", balance)
    else:
        print("Insufficient balance")
elif type == "credit":
    balance += amount
    print("Amount successfully credited:", amount)
    print("New balance:", balance)
else:
    print("Invalid transaction type")

