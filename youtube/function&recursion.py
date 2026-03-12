#function 
# Function is a Block of statements that perform specific task.
# def calc_sum(a, b):
#     return a + b
# sum = calc_sum(12, 34)
# print("sum", sum)

# def avg(a, b, c):
#     sum = a + b + c
#     avg = sum / 3
#     print(avg)
#     return avg
# avg(12, 12, 12)

#function Recursion
def show(n):
    if (n == 0):
        return
    print(n)
    show(n-1)
    print("end")

show(3)

