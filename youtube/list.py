# #list
# # list is used to assin multiple data in single variable and it is mutable.
# marks = [12, 34.33, 13]
# # print(marks)
# # print(type(marks))
# # print(marks[0])
# # print(marks[1])
# # marks.append(100)
# # print(marks)
# # marks[0] = 122
# # print(marks)
# #list Sliciing
# print(marks[1:])

# list Methods
# append method
# list = [12, 3, "abhi", 4]
# list.append(5)
# print(list)
# #sort method
# list2 = [12, 3, 4, 56]
# list2.sort()
# #for reverse number
# print(list2)
# list2.sort(reverse=True)
# print(list2)
# #insert method
# list2.insert(1, 5)
# print(list2)
# #remove method
# list2.pop(2)
# print(list2)
# fav_movie = input("Enter your favorite movies:")
# fav_movie2 = input("Enter your second fav_movies:")
# fav_movie3 = input("Enter your third fav_movies:")
# movies = []
# movies.append(fav_movie)
# movies.append(fav_movie2)
# movies.append(fav_movie3)
# print(movies)

list = [1, 2, 3, 2, 1]
mylist =list.copy()
mylist.reverse()
if(list == mylist):
    print("This is a palindrom")
else:
    print("Not palindrom list")

