
# register/login
# if register: get username, password and store it in a file
# if login: get username and password from user check if the given details are correct from the file
#     if yes: get usertype from user detail
#         if the usertype is buyer: print 2 option: 1. view product 2. buy product
#             if choice 1: print out the product details
#             if choice 2: get the product name from user, check if the product exists, if yes print "you have bought the product"
#         if the usertype is seller: print 2 option: 1. view my product 2. add product
#             if choice 1: print out the product details that the seller has
#             if choice 2: get the product name, price, description from user and add it to the product file
# if user detail is incorrect or user does not exist: print statement

# function based
# exception handling
# file handling
# ---------------- FILE BASED BUYER-SELLER SYSTEM ---------------- #

def register():
    try:
        username = input("Enter username: ")
        password = input("Enter password: ")
        usertype = input("Enter usertype (buyer/seller): ")

        with open("users.txt", "a") as f:
            f.write(f"{username},{password},{usertype}\n")

        print("Registration Successful!")

    except Exception as e:
        print("Error during registration:", e)


def login():
    try:
        username = input("Enter username: ")
        password = input("Enter password: ")

        with open("users.txt", "r") as f:
            users = f.readlines()

        for user in users:
            u, p, t = user.strip().split(",")

            if username == u and password == p:
                print("Login Successful!")
                return username, t

        print("Invalid username or password!")
        return None, None

    except FileNotFoundError:
        print("User file not found!")
        return None, None

    except Exception as e:
        print("Error during login:", e)
        return None, None


# ---------------- BUYER FUNCTIONS ---------------- #

def view_products():
    try:
        with open("products.txt", "r") as f:
            products = f.readlines()

        if not products:
            print("No products available.")
            return

        for product in products:
            name, price, desc, seller = product.strip().split(",")
            print(f"Name: {name}, Price: {price}, Description: {desc}, Seller: {seller}")

    except FileNotFoundError:
        print("Product file not found!")


def buy_product():
    try:
        product_name = input("Enter product name to buy: ")

        with open("products.txt", "r") as f:
            products = f.readlines()

        for product in products:
            name, *_ = product.strip().split(",")
            if name == product_name:
                print("You have bought the product!")
                return

        print("Product not found!")

    except FileNotFoundError:
        print("Product file not found!")


# ---------------- SELLER FUNCTIONS ---------------- #

def view_my_products(username):
    try:
        with open("products.txt", "r") as f:
            products = f.readlines()

        found = False
        for product in products:
            name, price, desc, seller = product.strip().split(",")
            if seller == username:
                print(f"Name: {name}, Price: {price}, Description: {desc}")
                found = True

        if not found:
            print("You have no products.")

    except FileNotFoundError:
        print("Product file not found!")


def add_product(username):
    try:
        name = input("Enter product name: ")
        price = input("Enter price: ")
        desc = input("Enter description: ")

        with open("products.txt", "a") as f:
            f.write(f"{name},{price},{desc},{username}\n")

        print("Product added successfully!")

    except Exception as e:
        print("Error adding product:", e)


# ---------------- MAIN PROGRAM ---------------- #

def main():
    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            username, usertype = login()

            if usertype == "buyer":
                print("\n1. View Products")
                print("2. Buy Product")
                buyer_choice = input("Enter choice: ")

                if buyer_choice == "1":
                    view_products()
                elif buyer_choice == "2":
                    buy_product()
                else:
                    print("Invalid choice!")

            elif usertype == "seller":
                print("\n1. View My Products")
                print("2. Add Product")
                seller_choice = input("Enter choice: ")

                if seller_choice == "1":
                    view_my_products(username)
                elif seller_choice == "2":
                    add_product(username)
                else:
                    print("Invalid choice!")

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


# Run program
main()
