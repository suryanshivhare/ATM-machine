from verify_pin import verify_pin
from check_balance import check_balance
from deposit import deposit
from withdraw import withdraw
def atm():
    if not verify_pin():
        return
    while True:
        print("\n****ATM MENU****")
        print("1. Check balance")
        print("2. Deposit")
        print("3. withdraw")
        print("4 Exit")
        
        choice=int(input("Enter your choice"))

        if choice==1: check_balance()
        elif choice==2: deposit()
        elif choice==3: withdraw()
        elif choice==4:
            print("Thank you")
            break
        else:
            print("Invalid choice")
atm()