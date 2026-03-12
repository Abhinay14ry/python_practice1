# Loops are used to repeat instructions.
# count = 0
# b = 5
# while count < b:
#     print("hello")
#     count += 1

# i = 1
# while i < 5:
#     print("what",i)
#     i += 1
# i = 1
# while i < 100:
#     i += 1
#     print(i)
# i = 100
# while i >= 1:
#     print(i)
#     i -= 1

# #multiplication of n number  
# n = int(input("Enter the value if you want to multiplication of it:"))
# i = 1
# while i <= 10:
#     print(n * i)
#     i += 1

    
# a = 1
# while a <= 10:
#     print(a**2)
#     a += 1

# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# idx = 0 
# while idx < len(nums):
#     print(nums[idx])
#     idx += 1

# x = int(input("Enter the value of x:"))
# number = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# i = 0
# while i < len(number):
#     if (number[i] == x):
#         print("Found at index", i)
#     else:
#         print("finding")

#     i += 1

# Break and continue
## Break: used to terminate the loop when encountered.
## Continue: terminates execution in the current iteration & continue execution of the loop with the next iteration.
# i = 1
# while 1 <= 5:
#     print(i)
#     if (i == 3):
#         break
#     i += 1

# x = int(input("Enter the value of x:"))
# number = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
# i = 0
# while i < len(number):
#     if (number[i] == x):
#         print("Found at index", i)
#         break
#     else:
#         print("..finding..")
       
    

#     i += 1
# print("End loop")
# i = 0 
# while i <= 10:
#     if(i == 3):
#         i += 1
#         continue
#     print(i)
#     i += 1

i = 1
while i <= 10:
    if (i % 2 != 0):
        i += 1
        continue
    print(i)
    i += 1



