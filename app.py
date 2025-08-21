from db import signup, login, view_transaction, add_transaction, generate_summary  # import your database functions

print("🪙 Welcome to Personal Finance Manager 🪙")
print("1. Login")
print("2. Signup")
choice = input("Do you wish to login or signup, 1/2? ").strip()
username = input("Enter your username: ")
password = input("Enter password: ")
if choice == "1":
    user_id = login(username, password)
    if user_id:
        print(f"✅ Welcome back, {username}!")
        while True:
            print("\n📋 What would you like to do?")
            print("1. Add a transaction")
            print("2. View transaction")
            print("3. view summary")
            print("4. View transactions from file")
            print("5. Exit")

            action = input("Choose 1, 2, 3, 4 or 5: ")

            if action == "1":
                date = input("Enter date (YYYY-MM-DD): ")
                description = input("Enter description: ")
                amount = float(input("Enter amount: "))
                tx_type = input("Type (income/expense): ").lower()
                category = input("Enter category: ")

                add_transaction(user_id, date, description, amount, tx_type, category)
            elif action == "2":
                view_transaction(user_id)
            elif action == "3":
                generate_summary(user_id)
            elif action == "4":
                from file_handler import read_from_json
                read_from_json()

            elif action == "5":
                print("👋 Exiting... See you again!")
                break
            else:
                print("❌ Invalid option. Please choose 1 or 2.")
    else:
        print("❌ Login failed! Incorrect username or password.")


elif choice == "2":
    signup(username, password)

else:
    print("❌ Invalid choice. Please enter 1 or 2.")
