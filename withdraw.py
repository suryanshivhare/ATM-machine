import utils 
def withdraw():
    amount=int(input("Enter amount"))
    if amount<=utils.balance:
        utils.balance-=amount
        print("Collect your cash")
    else:
        print("Insufficient Balance")
