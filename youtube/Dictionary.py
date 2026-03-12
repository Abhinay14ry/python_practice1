# Dictionaries are used to store data values in key:value pairs
# They are unordered, mutable and don't allow duplicate keys
# dict = {
#     "name" : "Abhinay",
#     "age" : 22, 
#     "lerning": "coding",
#     "is_adult": True,
#     "subject" : ["math", "python"]
# }
# print(dict)
# print(type(dict))
# print(id(dict))
# print(dict["age"])
# dict["name"] = "Aarti"
# print(dict)

# mydict = {}
# mydict ["name"]= input("Enter your name:")
# mydict ["age"] = int(input("Enter your age:"))
# print(mydict)
# # Nested Dictionaries
student = {
    "name" : "abhi",
    "subject" : {
        "phy" : 98, 
        "chem" : 57
    }
}
# print(student)
# print(student["subject"]["phy"])

# dic method
print(len(student))
print(student.keys())
print(list(student))
print(list(student.values()))
print(student.items())
pairs = list(student.items())
print(pairs[0])

