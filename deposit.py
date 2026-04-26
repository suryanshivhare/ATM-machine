import utils
def deposit():
    amount=int(input("Enter the amount"))
    if amount>0:
        utils.balance+=amount
        print("Amount deposited successfully")
    else:
        print("Invalid amount")