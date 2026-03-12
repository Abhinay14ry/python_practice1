# Accounting Program

USERS_FILE = "users.txt"
BALANCES_FILE = "balances.txt"

def load_users():
    """Load users from text file"""
    try:
        with open(USERS_FILE, 'r') as f:
            users = {}
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    username, password = parts
                    users[username] = password
            return users
    except FileNotFoundError:
        return {}

def save_users(users):
    """Save users to text file"""
    with open(USERS_FILE, 'w') as f:
        for username, password in users.items():
            f.write(f"{username},{password}\n")

def load_balances():
    """Load balances from text file"""
    try:
        with open(BALANCES_FILE, 'r') as f:
            balances = {}
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    username, balance = parts
                    balances[username] = float(balance)
            return balances
    except FileNotFoundError:
        return {}

def save_balances(balances):
    """Save balances to text file"""
    with open(BALANCES_FILE, 'w') as f:
        for username, balance in balances.items():
            f.write(f"{username},{balance}\n")

def register():
    """Register new user"""
    username = input("Enter username: ")
    users = load_users()
    
    if username in users:
        print("Username already exists!")
        return
    
    password = input("Enter password: ")
    users[username] = password
    save_users(users)
    
    balances = load_balances()
    balances[username] = 0
    save_balances(balances)
    print("Registration successful!")

def login():
    """Login user"""
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    users = load_users()
    
    if username not in users or users[username] != password:
        print("Invalid username or password.")
        return
    
    print("Login successful!")
    balances = load_balances()
    
    while True:
        print("1. View balance")
        print("2. Add balance")
        print("3. Logout")
        choice = input("Enter your choice (1, 2, or 3): ")
        
        if choice == "1":
            print(f"Your current balance is: {balances[username]}")
        elif choice == "2":
            try:
                amount = float(input("Enter amount to add: "))
                if amount < 0:
                    print("Amount must be positive!")
                else:
                    balances[username] += amount
                    save_balances(balances)
                    print(f"Your new balance is: {balances[username]}")
            except ValueError:
                print("Invalid amount. Please enter a valid number.")
        elif choice == "3":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

# Main program
while True:
    choice = input("\n1. Register\n2. Login\n3. Exit\nEnter your choice (1, 2, or 3): ")
    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
            

    
