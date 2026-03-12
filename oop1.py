# class Student:
#     name = None
#     grade = None
#     address = None
#     def get_info(self, name, grade, address):
#         self.name = name
#         self.grade = grade
#         self.address = address


#     def
# create a method to print out the information of the student
# class Student:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

# #   def greet(self):
# #     print("Hello, my name is " + self.name)
# #     print("My age is " + str(self.age))

# p1 = Student("Rahul", 25)
# print(p1.name)
# print(p1.age)
# p1.greet()
class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth
    
    def area(self):
        return self.length * self.breadth



rect = Rectangle(10, 5)


print(f"Length: {rect.length}")
print(f"Breadth: {rect.breadth}")
print(f"Area of Rectangle: {rect.area()}")
    
