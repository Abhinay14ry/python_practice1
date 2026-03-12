# CLI 1 with exception handling and Function 
user_details = {
    "ram": "ram123",
    "shyam": "shyam123",
    "hari": "hari123",
}

user_balance = {
    "ram": 1000,
    "shyam": 2000,
    "hari": 3000,
}


def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in user_details and user_details[username] == password:
        print("Login successful")
        return username
    else:
        print("Invalid")
        return None


def ui(username):
    try:
        choice = input('''1. View | 2. Add |  Enter choice: ''')

        if choice == "1":
            print(f"Your balance: {user_balance[username]}")

        elif choice == "2":
            amt = int(input("Enter amount to add: "))
            user_balance[username] += amt
            print(f"Total amount: {user_balance[username]}")

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number.")


def main():
    user = login()
    if user:
        ui(user)


main()
