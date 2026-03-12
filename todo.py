# # # # Create a dictionary of with username as key and password as value
# # # #check if a user is present in the dictionary or not
# users = {"abhinav":"1234", "john":"5678", "alice":"abcd"}
# username = input("Enter your username: ")
# password = input("Enter your password: ")
# if username in users and users[username] == password:
#     print("Login successful!")
# else:
#     print("Invalid username or password.")
# #  # get two numbers input from the user and compare the two numbers and print out the statement accordingly
# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))
# if num1 > num2:
#     print(f"{num1} is greater than {num2}")
# elif num1 < num2:
#     print(f"{num2} is greater than {num1}")
# else:
# # # simple calculator
# # #get two numbers input from the user and perform addition, subtraction, multiplication and division using while loop and if statement and for loop
while True:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    operation = input("Enter the operation you want to perform (+, -, *, /): ")
    if operation == "+":
      print(f"The result of {num1} + {num2} is {num1 + num2}")
    elif operation == "-":
      print(f"The result of {num1} - {num2} is {num1 - num2}")
    elif operation == "*":
      print(f"The result of {num1} * {num2} is {num1 * num2}")
    elif operation == "/":
      if num2 != 0:
        print(f"The result of {num1} / {num2} is {num1 / num2}")
      else:
        print("Error: Division by zero is not allowed.")
    break
        
    
    a += 1

    



# # # sessior, paper, rock
# # # get 2 inputs from user(s,p,r): user1, user2
# # # if user1 and user2 input same, print a statement
# # # if user1 's' and user2 'p', print the winner statement
# # # if user1 's' and user2 'r', print the winner statement
# # # if user1 'p' and user2 's', print the winner statement
# # # if user1 'p' and user2 'r', print the winner statement
# # # if user1 'r' and user2 's', print the winner statement
# # # if user1 'r' and user2 'p', print the winner statement
# # # implement while loop

while True:
    user1 = input("User 1, enter your choice (s for scissors, p for paper, r for rock): ")
    user2 = input("User 2, enter your choice (s for scissors, p for paper, r for rock): ")
    
    if user1 == user2:
        print("It's a tie!")
    elif (user1 == 's' and user2 == 'p') or (user1 == 'p' and user2 == 'r') or (user1 == 'r' and user2 == 's'):
        print("User 1 wins!")
    else:
        print("User 2 wins!")
        

# # Mark evaluator
# # get mark from user (mark < 100)
# # if mark is greater than and equal to 90 and less than 100, print a statement(Exce;lent)
# # if mark is greater than and equal to 80 and less than 90, print a statement
# # if mark is greater than and equal to 70 and less than 80, print a statement
# # if mark is greater than and equal to 60 and less than 70, print a statement
# # if mark is greater than and equal to 50 and less than 60, print a statement
# # if mark is greater than and equal to 40 and less than 50, print a statement
# # if mark is less than 40, then print out a statement
# # implement while loop
# # for loop
# students = int(input("Enter the number of students:"))
# for i in range(students):

#     marks = int(input(f"Enter the marks for student {i+1}:"))
#     if marks >= 90 and marks < 100:
#         print("Excellent")
#     elif marks >= 80 and marks < 90:
#         print("Very Good")
#     elif marks >= 70 and marks < 80:
#         print("Good")
#     elif marks >= 60 and marks <70:
#         print("Average")
#     elif marks >= 50 and marks < 60:
#         print("Below Average")
#     elif marks >= 40 and marks < 50:
#         print("Poor")
#     else:
#         print("Fail")