from pymongo import MongoClient


class Database:

    def __init__(self):

        self.client = MongoClient("mongodb+srv://wadhedarshan2_db_user:1kdk9pWYNVKYubs0@smart-atm.y2qxdkl.mongodb.net/")

        self.db = self.client["SmartATM"]

        self.accounts = self.db["accounts"]

        print("✅ MongoDB Connected Successfully")
        
    def create_account(self):
        
        print("\n========== CREATE ACCOUNT ==========")

        name = input("Enter Name: ").strip()
        
        if name == "":
            print("Name cannot be empty.")
            return

        account_number = input("Enter Account Number: ").strip()
        
        if not account_number.isdigit():
            print("Account Number must contain only digits.")
            return

        pin = input("Enter 4-digit PIN: ").strip()
        
        if len(pin) != 4 or not pin.isdigit():
            print("PIN must contain exactly 4 digits.")
            return
 
        balance = input("Enter Initial Balance: ").strip()
        
        try:
            balance = int(balance)
            
            if balance < 0:
                print("Balance cannot be negative")
                return
            
        except ValueError:
            print("Balance must be valid number")
            return
        
        existing_account = self.accounts.find_one(
            {
                "account_number": account_number
            }
        )
        
        if existing_account:
            print("Account number Already exists")
            return
    
        account = {

        "name": name,

        "account_number": account_number,

        "pin": pin,

        "balance": balance,

        "transactions": []

        }
        
        result = self.accounts.insert_one(account)

        print("\nAccount Created Successfully")

        print("MongoDB ID:", result.inserted_id) 
        
        # existing_account = self.accounts.find_one(
        #     {
        #         "account_number": account["account_number"]
        #     }
        # )
        
        # if existing_account:
        #     print("Account already exists")
            
        #     return

        # self.accounts.insert_one(account)

        # print("Account Created Successfully")
       
    def login(self):
    
        print("\n========== LOGIN ==========")
    
        account_number = input("Enter Account Number: ").strip()

        pin = input("Enter PIN: ").strip() 
        
        account = self.accounts.find_one(
            {
                "account_number": account_number
            }
         )   
        
        if account is None:
            print("Account Not Found")
            return None
    
        if account["pin"] != pin:
            print("Incorrect PIN")
            return None
        
        print(f"\nWelcome {account['name']}!")

        return account
    
    def menu(self, account):
    
        while True:

            print("\n========== SMART ATM ==========")

            print("1. Check Balance")

            print("2. Deposit Money")

            print("3. Withdraw Money")
 
            print("4. Change PIN")

            print("5. Transaction History")

            print("6. Logout")

            choice = input("Enter Your Choice: ").strip()
            
            if choice == "1":
                print(f"\nCurrent Balance : ₹{account['balance']}")
                
            elif choice == "2":
                self.deposit(account)

            elif choice == "3":
                 self.withdraw(account)

            elif choice == "4":
                self.change_pin(account)

            elif choice == "5":
                self.transaction_history(account)

            elif choice == "6":
                print("Logging Out...")
                break
        
            else:
                print("❌ Invalid Choice")
    
    def deposit(self, account):
        amount = input("Enter Amount to Deposit: ").strip()
        
        try:
            amount = int(amount)
            
            if amount <= 0:
                print("Amount must be greater than zero.")
                return
            
        except ValueError:
            print(" Please enter a valid number.")
            return
        
        new_balance = account["balance"] + amount
        
        self.accounts.update_one(
            {
                "account_number": account["account_number"]
            },
            {
                "$set": {
                    "balance": new_balance
                }
            }
        )
        
        self.accounts.update_one(
            {
               "account_number": account["account_number"]
            },
            { 
                "$push": {
                    "transactions": {
                        "type": "Deposit",
                        "amount": amount
                    }
                }
            }
        )
        
        account["balance"] = new_balance
        
        account["transactions"].append(
            {
                "type": "Deposit",
                "amount": amount
            }
        )
        
        print(f"\n ₹{amount} deposited successfully.")
        print(f"Updated Balance: ₹{new_balance}")

    def withdraw(self, account):
    
        amount = input("Enter Amount to Withdraw: ").strip()

        try: 
            amount = int(amount)
            if amount <= 0:
                print("Amount must be greater than zero")
                return
            
        except ValueError:
            print("Please enter a valid number")
            return
        
        if amount > account["balance"]:
            print("Insufficient Balance")
            
        new_balance = account["balance"] - amount
        
        self.accounts.update_one(
            {
                "account_number": account["account_number"]
            },
            {
                "$set": {
                    "balance": new_balance
                }
            }
        )

        self.accounts.update_one(
            {
                "account_number": account["account_number"]
            },
            {
                "$push": {
                    "transactions": {
                        "type": "withdraw",
                        "amount": amount
                    }
                }
            }
        )
    
        account["balance"] = new_balance
        
        account["transactions"].append(
            {
             "type": "Withdraw",
             "amount": amount
            }
)
    
        print(f"\n ₹{amount} withdrawn successfully.")
    
        print(f"Remaining Balance: ₹{new_balance}")
        
    def change_pin(self, account):
        
        current_pin = input("Enter your current PIN: ").strip()
        
        if current_pin != account["pin"]:
            print("Incorrect Current PIN")
            return
        
        new_pin = input("Enter New 4-digit PIN: ").strip()
        
        if len(new_pin) != 4 or not new_pin.isdigit():
            print("Pin must contain excatly 4 digits.")
            return
        
        if new_pin == current_pin:
            print("New PIN cannot be the same as the current PIN.")
            return
        
        self.accounts.update_one(
            {
                "account_number": account["account_number"]
            },
            {
                "$set": {
                    "pin": new_pin
                }
            }
        )
        
        account["pin"] = new_pin

        print("\n✅ PIN Changed Successfully.")
        
    def transaction_history(self, account):
        
        print("\n========== TRANSACTION HISTORY ==========")
        
        if len(account["transactions"]) == 0:
            print("No Transactions Found.")
            return
        
        for index, transaction in enumerate(account["transactions"], start=1):
            print(f"{index}. {transaction['type']}   ₹{transaction['amount']}")
        
        
        
        
        
        
        
        
        
        
        
        
        
        