# #  to map with real world scenarios, we started using objects in code .
# # this is called object oriented programming

# # class & Object in python
# ## class is a blueprint for creating object.
# class Student:
#     name = input("Enter the name of Stundent:")
# # Creating object(insttance)
# s1 = Student()
# print(f"Student name is {s1.name}")

# Constructor
## All class have a function called _init_(), which is always executed when the class is being initiated.
# class Student:
#     def __init__(self, fullname, marks):
        
#         self.name = fullname
#         self.marks = marks

#         print("Adding new Student in Database..")
# s1 = Student(input("Enter your name:"), int(input("Enter your marks:")))
# print(f"New Student is {s1.name}")
# print(f"Her/Him marks are {s1.marks}")

# class Student:
#     # default constructors
#     def __init__(self):
#         pass

# class Student:
#     def __init__(self, name, mark1, mark2, mark3):
#         self.name = name
#         self.mark1 = mark1
#         self.mark2 = mark2
#         self.mark3 = mark3
        
#     def calculate_average(self):
#         Average_of_marks = (self.mark1 + self.mark2 + self.mark3) / 3
#         print("Average of marks is :", Average_of_marks)

# s1 = Student(input("Enter the name of Student:"),int(input("Enter your marks1:")),int(input("Enter mark2:")),int(input("Enter mark3:")) )
# print(f"Your name is {s1.name}")
# print(f"Your mark1 is :{s1.mark1}")
# print(f"your mark2 is :{s1.mark2}")
# print(f"Your mark3 is :{s1.mark3}")
# s1.calculate_average()

# Static methods
## Methods that don't use the self parameter(work at class level)

# Abstraction
## Hiding the implementation details of a class  and only showing the essential features to the user.
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False
    def start(self):
        self.clutch = True
        self.acc = True
        print("Car Started")
car1 = Car()
car1.start()

## Encapsulation

        