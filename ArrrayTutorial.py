# import array
from array import array

# a = array.array('i', [1,2,3,4,])
# for element in a:
#     print(element)
# print(type(a))

# arr = array('u', ['a','b','c','d'])
# for ch in arr:
#     print(ch)

# print(type(arr))

# creating an array from another array
# arr1 = array('d', [1.5, 2.5, -3.5, 4])
# arr2 = array(arr1.typecode, (a*3 for a in arr1))
# for i in arr2:
#     print(i)

X = array('i', [10, 20, 30, 40, 50, 60, 70, 80, 90])
# n = len(X)
# for i in range(n):
#     print(X[i], end = ' ')

# i = 0
# while i < n:
#     print(X[i], end = ' ')
#     i+=1

# y = X[-4:]
# print(y)

for i in X[2:5]:
    print(i)