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
username = input("Enter your username: ")
password = input("Enter your password: ")
user_details = {
    "user1": {"password": "pass1", "usertype": "buyer"},
    "user2": {"password": "pass2", "usertype": "seller"}
}
product_details = {
    "product1": {"name": "Laptop", "price": 1000, "description": "High performance laptop", "seller": "user2"},
    "product2": {"name": "Phone", "price": 500, "description": "Smartphone", "seller": "user2"}
}
if username in user_details and user_details[username]["password"] == password:
    usertype = user_details[username]["usertype"]
    if usertype == "buyer":
        print("1. View product")
        print("2. Buy product")
        choice = input("Enter your choice: ")
        if choice == "1":
            for product in product_details.values():
                print(f"Name: {product['name']}, Price: {product['price']}, Description: {product['description']}")
        elif choice == "2":
            product_name = input("Enter the product name you want to buy: ")
            if product_name in product_details:
                print("You have bought the product")
            else:
                print("Product does not exist")
    elif usertype == "seller":
        print("1. View my products")
        print("2. Add product")
        choice = input("Enter your choice: ")
        if choice == "1":
            for product in product_details.values():
                if product["seller"] == username:
                    print(f"Name: {product['name']}, Price: {product['price']}, Description: {product['description']}")
        elif choice == "2":
            new_product_name = input("Enter the new product name: ")
            new_product_price = float(input("Enter the new product price: "))
            new_product_description = input("Enter the new product description: ")
            product_details[new_product_name] = {"name": new_product_name, "price": new_product_price, "description": new_product_description, "seller": username}
