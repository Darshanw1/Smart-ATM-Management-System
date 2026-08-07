from database import Database

db = Database()

while True:

    print("\n==============================")
    print("      SMART ATM SYSTEM")
    print("==============================")
    print("1. Create New Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Your Choice: ").strip()

    if choice == "1":

        db.create_account()

    elif choice == "2":

        account = db.login()

        if account:
            db.menu(account)

    elif choice == "3":

        print("\nThank you for using Smart ATM.")
        break

    else:

        print("\n❌ Invalid Choice.")