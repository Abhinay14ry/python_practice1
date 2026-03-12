# CLI2
# create a dictioanry that has username, password and usertype(buyer, seller)
# create a dictioanry that has product details(product name, price, description, seller name)
# get username and password from user
# check if the given details are correct
#     if yes: get usertype from user detail
#         if the usertype is buyer: print 2 option: 1. view product 2. buy product
#             if choice 1: print out the product details
#             if choice 2: get the product name from user, check if the product exists, if yes print "you have bought the product"
#         if the usertype is seller: print 2 option: 1. view my product 2. add product
#             if choice 1: print out the product details that the seller has
#             if choice 2: get the product name, price, description from user and add it to the product details dictionary
# Simple Buyer-Seller System
#function based
# exception handling    

# Users
users = {
    "user1": {"password": "pass1", "type": "buyer"},
    "user2": {"password": "pass2", "type": "seller"}
}

# Products
products = {
    "Laptop": {"price": 1000, "description": "High performance laptop", "seller": "user2"},
    "Phone": {"price": 500, "description": "Smartphone", "seller": "user2"}
}

# Login
username = input("Enter username: ")
password = input("Enter password: ")

# Check login
def authenticate_user(username, password):
    """Authenticate user credentials"""
    try:
        if username in users and users[username]["password"] == password:
            return users[username]["type"]
        else:
            print("Invalid username or password")
            return None
    except KeyError:
        print("Invalid username or password")
        return None

def view_products():
    """Display all products"""
    for name, details in products.items():
        print(f"Name: {name}")
        print(f"Price: ${details['price']}")
        print(f"Description: {details['description']}\n")

def buy_product():
    """Handle product purchase"""
    try:
        product_name = input("Enter product name: ")
        if product_name in products:
            print(f"You bought {product_name}")
        else:
            print("Product not found")
    except Exception as e:
        print(f"Error: {e}")

def view_seller_products(username):
    """Display products added by seller"""
    found = False
    for name, details in products.items():
        if details["seller"] == username:
            print(f"Name: {name}")
            print(f"Price: ${details['price']}")
            print(f"Description: {details['description']}\n")
            found = True
    if not found:
        print("No products found")

def add_product(username):
    """Add new product"""
    try:
        name = input("Enter product name: ")
        price = float(input("Enter price: "))
        desc = input("Enter description: ")
        
        products[name] = {"price": price, "description": desc, "seller": username}
        print("Product added successfully!")
    except ValueError:
        print("Invalid price. Please enter a numeric value")
    except Exception as e:
        print(f"Error: {e}")

# Main logic
try:
    usertype = authenticate_user(username, password)
    
    if usertype == "buyer":
        print("\n1. View Products\n2. Buy Product")
        choice = input("Enter choice: ")
        
        if choice == "1":
            view_products()
        elif choice == "2":
            buy_product()
        else:
            print("Invalid choice")
    
    elif usertype == "seller":
        print("\n1. View My Products\n2. Add Product")
        choice = input("Enter choice: ")
        
        if choice == "1":
            view_seller_products(username)
        elif choice == "2":
            add_product(username)
        else:
            print("Invalid choice")
            
except Exception as e:
    print(f"An error occurred: {e}")
