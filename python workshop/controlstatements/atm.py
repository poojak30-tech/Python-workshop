balance = 100000
while true:
type = input("Enter type (credit/debit): ").lower()

if type == "stop":
    break


elif type == "credit":
    balance += amount
    print("Amount successfully credited:", amount)
    print("New balance:", balance)
else:
    print("Invalid transaction type")\

    ch = input( "\n do you want to continue ? (yes/no):" ).lower()
    if ch != "yes":
        print("Final balance =", balance)
    
