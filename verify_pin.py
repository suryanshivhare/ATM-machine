from utils import pin 
def verify_pin():
    user_pin=input("Enter your pin")
    if user_pin==pin:
        return True
    else:
        print ("Wrong pin")
        return False