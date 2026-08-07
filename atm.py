class ATM:
    
    def __init__(self):
        self.name = "Darshan"
        self.account_number = "1234567890"
        self.pin = "1234"
        self.balance = 1000
        self.transactions = []

    def login(self):
        entered_pin = input("Enter your 4-digit PIN: ")

        if entered_pin == self.pin:
            print("\n Login Successful")
            print(f"Welcome, {self.name}!")
            self.menu()
        else:
            print("\n Incorrect PIN")

    def menu(self):

        while True:

            print("\n==============================")
            print("      SMART ATM MENU")
            print("==============================")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Change PIN")
            print("5. Mini Statement")
            print("6. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                print(f"\nYour current balance is ₹{self.balance}")

            elif choice == "2":
                self.deposit()

            elif choice == "3":
               self.withdraw()

            elif choice == "4":
                self.change_pin()
                
            elif choice == "5":
                 self.mini_statement()

            elif choice == "6":
                print("\nThank you for using Smart ATM!")
                break

            else:
                print("\n Invalid choice. Please try again.")

    def deposit(self):
       
       try:
           amount = int(input("\nEnter the amount of deposit: ₹"))
           
           if amount <= 0:
               print("\nAmount must be greater than zero")
               return
           
           self.balance += amount
           self.transactions.append(f"Deposited: ₹{amount}")
           
           print(f"\n ₹{amount} deposited successfully.")
           print(f"Updated balance: ₹{self.balance}")
           
       except ValueError:
           print("Please enter a valid number.")
        
    def withdraw(self):
        try: 
            amount = int(input("]nEnter the amount to withdraw: ₹"))
            
            if amount <= 0:
                print("\n Amount must be greater than zero")
                return
            
            if amount > self.balance:
                print("\n Insufficient balance")
                return
            
            self.balance -= amount
            self.transactions.append(f"Withdrew: ₹{amount}")
            print(f"\n ₹{amount} withdrawn successfully.")
            print(f"Updated balance: ₹{self.balance}")
            
        except ValueError:
            print("Please enter a valid number.")
            
    def change_pin(self):
        
        current_pin = input("\nEnter your current PIN: ")
        
        if current_pin != self.pin:
            print("\n Incorrect current PIN")
            return
        
        new_pin = input("Enter your new 4-digit PIN: ")
        
        if len(new_pin) != 4 or not new_pin.isdigit():
            print("\n PIN must be a 4-digit number")
            return
        
        confirm_pin = input("Confirm your new PIN: ")
        
        if new_pin != confirm_pin:
            print("\n PINs do not match")
            return
        
        self.pin = new_pin
        print("\n PIN changed successfully")

    def mini_statement(self):
        print("\n======= MINI STATEMENT =======")
            
        if len(self.transactions) == 0:
            print("No transactions found.")
                
        else:
            count = 1
                
            for transaction in self.transactions:
                print(f"{count}. {transaction}")
                count += 1
                    
        print("===============================")

atm = ATM()
atm.login()