
# рекурсия
#
#
# def summa (n):
#     if n==1:
#         return 1
#     return n+summa(n-1)
# print(summa(5))


#
# def print_numbers(n):
#     if n == 0:
#         return
#
#     print_numbers(n - 1)
#     print(n)
#
# print_numbers(8)


#
#
# def factorial(n):
#     if n==1:
#         return 1
#     return factorial(n-1)*n
# print(factorial(5))

#
# def rib(n):
#     if n==1:
#         return 0
#     if n==2:
#         return 1
#     return rib(n-1)+rib(n-2)
# print(rib(5))
# print(rib(6))
# print(rib(7))
# #



#
# def polindrom(s):
#     if len(s) <=1:
#         return True
#     if s[0] == s[-1]:
#         return False
#     return polindrom(s[1:-1])
# print(polindrom("abcd"))
# print(polindrom("abcd"))
# print(polindrom("abcd"))
# print(polindrom("daad"))



#
#
#
# def rec(s):
#     if len(s) ==1 or len(s) ==2:
#         return s
#     return  s[0]+'('+ rec(s[1:-1] )+ ')'+ s[-1]
# ss=input()
# print(rec(ss))
#
#
#
#
#
# #  aлгоритм сортировка пузырьков
# #
# def b_sort(array):
#     lenght= len(array)
#
#     for i in range(lenght):
#         for j in range(0,lenght-i-1):
#             if array[j] > array[j+1]:
#                 temp = array[j]
#                 array[j] = array[j+1]
#                 array[j+1] = temp
#
# array= [32,0,0.2,2,8,9,5,1,7,3,4,6,]
# b_sort(array)
# print(array)


# 1 [0,0.2,2,8,9,5,1,7,3,4,6,32]
# 2 [0,0.2,2,8,5,1,7,3,4,6,9,32]
# 3 [0,0.2,2,5,1,3,4,6,7,8,9,32]
# 4 [0,0.2,2,1,5,7,3,4,6,8,9,32]
# 5 [0,0.2,1,2,5,7,3,4,6,8,9,32]
# 6 [0,0.2,1,2,5,3,4,6,7,8,9,32]
# 7 [0,0.2,1,2,3,4,5,6,7,8,9,32]





# def b_sort(array):
#     lenght= len(array)
#     for i in range(lenght):
#         for j in range(0,lenght-i-1):
#             if array[j] < array[j+1]:
#                 temp = array[j]
#                 array[j] = array[j+1]
#                 array[j+1] = temp
#
# array= [32,0,7,3,4,6,]
# b_sort(array)
# print(array)

# 1 [0,7,3,4,6,32]
# 2 [0,3,4,6,7,32]










#
# l=[2,1,8,7,5,3,4,6]
# n=len(l)
# for i in range(1,n):
#     for j in range(i,0,-1):
#         if l[j]<l[j-1]:
#             l[j],l[j-1]=l[j-1],l[j]
#         else:
#             break
# print(l)

# 1 [1,2,8,7,5,3,4,6]
# 2 [1,2,7,5,3,4,6,8]
# 3 [1,2,5,3,4,6,7,8]
# 4 [1,2,3,4,5,6,7,8]



# # # # # #





































