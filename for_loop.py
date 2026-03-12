# create a dictiory with useranem as key and password as value
# create a dictionay that contains username as key and inital_balance as value
# get the username, password from user
# check if the username exists in the list of username, and password is right
# if yes : print 2 options: 1. view balance 2. add balance , if choice 1: print out the initial balance, if choice 2: get balance and add it to the initial balance and print it out
# if no print a statement

users = {"abhinay": "1234", "user2": "5678", "user3": "abcd"}
balances = {"abhinay": 1000, "user2": 2000, "user3": 1500}

username = input("Enter your username: ")
password = input("Enter your password: ")

found = False
for user, pwd in users.items(): 
    if username == user and password == pwd:
        print("Login successful!")
        found = True
        break

if found:
    if username in balances:
        print("1. View balance")
        print("2. Add balance")
        choice = input("Enter your choice (1 or 2): ")
        
        if choice == "1":
            print(f"Your current balance is: {balances[username]}")
        elif choice == "2":
            amount = float(input("Enter the amount to add: "))
            balances[username] += amount
            print(f"Your new balance is: {balances[username]}")
        else:
            print("Invalid choice.")
    else:
        print("Username not found in balance records.")
else:
    print("Invalid username or password.")
    
