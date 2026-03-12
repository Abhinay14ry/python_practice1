# # create a list of hobbies
# # print the statement using each hobbies in the list
hobbies = ["football", "video games", "cooking", "traveling", "painting"]
for llist_of_hobbies in hobbies:
    list_of_hobbies = int(input("Enter the number of hobbies you have: "))
    if list_of_hobbies == 1:
        print("your first hobby is:", hobbies[0])
    elif list_of_hobbies == 2:
        print("your second hobby is:", hobbies[1])
    elif list_of_hobbies == 3:
        print("your third hobby is:", hobbies[2])
    elif list_of_hobbies == 4:
        print("your fourth hobby is:", hobbies[3])
    ask = input("Do you want to know more about your hobbies? (yes/no): ")
    if ask.lower() == "yes":
        continue
    else:
        print("Thank you for sharing your hobbies!")
        break


"""Create a list of username and get the username
    from user and check if the
     username exists in the list 
     of username ,if yes print statement and if no print
       a statement 
"""
# list_of_usernames = ["abhinay", "sachin", "sire", "dhiraj"]
# username = input("Enter your username: ")
# for i in list_of_usernames:
#     if username == i:
#         print("Username exists in the list.")
#         continue
#     else:
#         print("your username is not in the list")
#         break
        
    
"""
create a dicitonary of username as key and password 
as value and get the username , password from user and 
check if yes print statement and if no print a statement
using for loop.
"""

# user_dict = {
#     "abhinay": "password123",
#     "sachin": "mypassword",
#     "sire": "secret123",
#     "dhiraj": "dhirajpass"
# }

# username = input("Enter your username: ")
# password = input("Enter your password: ")

# for user, pwd in user_dict.items(): ## .items() is used to get both key and value from the dictionary
#     if username == user and password == pwd: 
#         print("Login successful!")
#         break
# else:
#     print("Invalid username or password.")

# users = {"abhinay":"1234", "john":"5678", "alice":"abcd"}
# user = input("Enter your user:")
# passw = input("Enter your pass:")
# found = False
# for key in users:
#     if key == user and users[key] == passw:
#         print("Login successful!")
#         found = True
#         break
#     print("Invalid username or password.")
    




