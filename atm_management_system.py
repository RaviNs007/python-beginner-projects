transaction_count = 0
balance = 1000
def main():
    access = pin_validator()
    if not access == "Granted":
        return
    
    while True:
        
        choice = atm_menu(access)
    
        if choice == "Exit":
            print(f"Thank you \nYour final balance is ₹{balance} and your transection count is: {transaction_count}")
            break

        print(money_manager(choice))
       
    

def money_manager(choice):
    global transaction_count
    global balance
    deposit = ""
    withdraw = ""
    if choice == "Check Balance":
        transaction_count += 1
        return f"You have balance of ₹{balance}"
        
    elif choice == "Deposit":
        while True:
            deposit = cash_handler(input("Enter the amount to deposit: ").strip())
            
            if not deposit:
                print("Please enter a valid cash amount")
                continue
            
            balance += deposit
            transaction_count += 1
            
            print(f"Successfully deposited ₹{deposit}. Your new balance is ₹{balance}")
            
            retry = input("Do you want to deposit more cash? ").strip().lower()
            
            if  retry  == "yes" or retry == "y":
                continue
                
            return "Returning to main menu"
            
    elif choice == "Withdraw":
        while True:
            withdraw = cash_handler(input("Enter amount to withdraw: ").strip())
            
            if not withdraw:
                print("Please enter a valid cash amount")
                continue
                
            if withdraw > balance:
                print(f"Cannot withdraw more than current balance: ₹{balance}")
                continue
                
            balance -= withdraw
            transaction_count += 1
            
            print(f"Successfully withdrew ₹{withdraw}. Your new balance is ₹{balance}")
            
            if balance == 0:
                return "Returning to main menu"
            
            retry = input("Do you want to withdraw more cash? ").strip().lower()
            
            if  retry  == "yes" or retry == "y":
                continue
                
            return "Returning to main menu"
    
def cash_handler(money):
    try:
        money = float(money)
    except ValueError:
        return
    if money <= 0:
        return
    return money
        
        
def atm_menu(access):
    if access == "Granted":
        print(f"""
        ################################
        #        ---Main Menu---       #
        #------------------------------#
        #    1. Check Balance          #
        #    2. Deposit                #
        #    3. Withdraw               #
        #    4. Exit                   #
        ################################
        """)
        
        while True:
            choice = input("Choose from menu (1-4): ").strip().lower()
        
            if choice == "1":
                return "Check Balance"
            
            elif choice == '2':
                return "Deposit"
                
            elif choice == '3':
                return "Withdraw"
            elif choice == "4":
                return "Exit"
                
            print('Invalid choice')
            continue

def pin_validator():
    attempt = 3
    while True:
        
        if attempt == 0:
            print("Account locked")
            return
        pin = input("pin:")
        
        if pin == "":
            print("pin cannot be empty")
            continue
        
        if pin == "4321":
            print("Welcome to ATM")
            return "Granted"
            
        else:
            attempt -= 1
            print(f"Wrong pin. Attempts left: {attempt}")

main()