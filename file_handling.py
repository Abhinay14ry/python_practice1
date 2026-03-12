# a = open("file_handling.py", "r")
# a = a.read()
# print(a)



a = open("file_handling.txt", "a")
a.write("\nprint('This is a new line added to the file.')")
print(a)
a.close()