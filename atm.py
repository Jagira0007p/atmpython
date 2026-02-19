
users = {
    "101": {
        "name": "Prince",
        "pin": "1234",
        "balance": 5000.0,
        "statement": ["Account opened with 5000.0"]
    },
    "102": {
        "name": "Ankit",
        "pin": "5678",
        "balance": 3000.0,
        "statement": ["Account opened with 3000.0"]
    }
}

def start_atm():
    print("--- Welcome to the Python Bank ---")
    
    
    acc_type = input("Enter Account Type (Domestic/International): ")
    language = input("Choose Language: ")
    
    
    acc_num = input("Please enter your Account Number: ")

    if acc_num in users:
        
        user_data = users[acc_num]
        
        
        print("\nAccess Granted. Hello,", user_data['name'])
        print("Account Type:", acc_type, "| Language:", language)
        
        
        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Mini Statement")
            print("3. Withdraw Money")
            print("4. Deposit Money")
            print("5. Exit")
            
            choice = input("Select an option (1-5): ")

            if choice == "5":
                print("Transaction ended. Have a nice day,", user_data['name'])
                break
            
            
            entered_pin = input("Enter your 4-digit PIN to confirm: ")
            
            if entered_pin == user_data['pin']:
                # 1. BALANCE CHECK
                if choice == "1":
                    print("Current Balance: ", user_data['balance'])
                
                # 2. STATEMENT
                elif choice == "2":
                    print("--- Transaction History for", user_data['name'], "---")
                    for line in user_data['statement']:
                        print("-", line)
                
                # 3. WITHDRAWAL
                elif choice == "3":
                    amount = float(input("Enter amount to withdraw: "))
                    if 0 < amount <= user_data['balance']:
                        user_data['balance'] = user_data['balance'] - amount
                        
                        user_data['statement'].append("Withdrew: " + str(amount))
                        print("Withdrawal Successful. New balance: ", user_data['balance'])
                    else:
                        print("Error: Insufficient funds or invalid amount.")

                # 4. DEPOSIT
                elif choice == "4":
                    dep_amount = float(input("Enter amount to deposit: "))
                    if dep_amount > 0:
                        user_data['balance'] = user_data['balance'] + dep_amount
                        
                        user_data['statement'].append("Deposited: " + str(dep_amount))
                        print("Deposit Successful. New balance: ", user_data['balance'])
                    else:
                        print("Invalid deposit amount.")
                
                else:
                    print("Invalid selection. Please try again.")
            else:
                print("Incorrect PIN. Access Denied for this action.")
    else:
        print("Error: Account number not found in our system.")


start_atm()