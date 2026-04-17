users = {
    "joyeal": {"password": "joy13", "balance": 50000,"pan number":3002,"history": []},
    "faraz": {"password": "farazkhan01", "balance": 10000,"pan number":7400, "history": []},
    "harsh": {"password": "para23", "balance": 3000,"pan number":5012, "history": []},
    "manish":{"password": "manish45", "balance": 6000,"pan number":2397, "history": []},
    "rudra": {"password": "rudra99", "balance": 80000,"pan number":8930, "history": []},
    "kunal":{"password":"baddgujar98","balance":70000,"pan number":7773,"history":[]},
    "jai":{"password":"jaibaddgujar23","balance":40000,"pan number":8745,"history":[]},
    "manish khanna":{"password":"manish44","balance":6000,"pan number":6748,"history":[]},
    "shushant malhotra":{"password":"shushantmalhotra12","balance":900000,"pan number": 8756,"history":[]},
    "rohit":{"password": "hivenus","balance": 5976954300,"pan number": 1256,"history":[]}
}

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")
    pannumber=input("Enter your pan number:")
    user = users.get(username)

    if user and user["password"] == password:
        print(f"\n Welcome!Thank you for using our service, {username}!")
        account_menu(username)
    elif pannumber==["pan number"]:
        main_menu()
    else:
        print("Invalid username or password.\n")
        main_menu()

def signup():
    username = input("enter your name: ")
    if username in users:
        print("Username already exists. Try logging in.\n")
        return
    password = input("Choose a password: ")
    users[username] = {"password": password, "balance": 0, "history": []}
    print(f"Account created for {username}. Please login.\n")

def account_menu(username):
    while True:
        print(f"\n--- {username.upper()}'s ACCOUNT ---")
        print("1. View Account History")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Take Loan")
        print("5. Logout")
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n Transaction History:")
            if users[username]["history"]:
                for entry in users[username]["history"]:
                    print(f"- {entry}")
            else:
                print("No transactions yet.")
        elif choice == "2":
            amount = int(input("Enter amount to deposit: "))
            users[username]["balance"] += amount
            users[username]["history"].append(f"Deposited ₹{amount}")
            print(f"₹{amount} deposited. New balance: ₹{users[username]['balance']}")
        elif choice == "3":
            amount = int(input("Enter amount to withdraw: "))
            if amount <= users[username]["balance"]:
                users[username]["balance"] -= amount
                users[username]["history"].append(f"Withdrew ₹{amount}")
                print(f"₹{amount} withdrawn. New balance: ₹{users[username]['balance']}")
            else:
                print("Insufficient balance.")
        elif choice == "4":
            amount = int(input("Enter loan amount: "))
            users[username]["balance"] += amount
            users[username]["history"].append(f"Loan taken ₹{amount}")
            print(f"Loan of ₹{amount} approved. New balance: ₹{users[username]['balance']}")
        elif choice == "5":
            print("Logged out.\n")
            break
        else:
            print("Invalid choice. Try again.")

def main_menu():
    while True:
        print("=== Welcome to Python Bank ===")
        print("1. Login")
        print("2. Sign Up")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            login()
        elif choice == "2":
            signup()
        elif choice == "3":
            print("thank you for using Python Bank.")
            break
        else:
            print("Invalid choice. Try again.\n")

main_menu()

