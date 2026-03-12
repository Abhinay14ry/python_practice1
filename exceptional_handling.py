# simple caluculator with exception handling and loop
while True:
    try: 
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number:"))
        operator = input("Enter operator (+, -, *, /): ")
        if operator == "+":
            result = num1 + num2
        elif operator == "-":     
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2  
        elif operator == "/":
            result = num1 / num2
        else:
            print("Invalid operator.")
        print("Result:", result)
    except ValueError:
        print("Invalid input. Please enter a number.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except Exception as error:
        print("An error occurred:", error)
    cont = input("Do you want to continue? (yes/no): ")
    if cont.lower() != "yes":
        break
           

                         