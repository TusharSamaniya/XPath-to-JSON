def sum(a, b):
    c = a + b
    print("Sum is", c)

# sum(10, 5)
# sum('hello', 'tushar')

def even_odd(n):
    if n%2 == 0:
        print(n, "is even number")
    else:
        print(n, 'n is odd number')
# even_odd(10)

def factorial1(n):
    a = 1
    for i in range(1, n+1):
        a = a * i
    return a

# n = int(input('Enter any number: '))
# print(factorial1(n))

def factorial2(n):
    a = 1
    while n >= 1:
        a = a *n
        n = n-1
    return a

# for i in range(1, 11):
#     print('factorial of', i , '=', factorial2(i))

def prime(n):
    flag = 1
    for i in range(2, n):
        if n%i == 0:
            flag = flag + 1
    if flag == 1:
        print(n, 'is a prime number')
    else:
        print(n, 'is not a prime number')

# for i in range(1, 21):
#     prime(i)

def operations(a, b):
    add = a +b
    subtract = a - b
    multiply = a * b
    divide = 1
    if a> b:
        divide = a/b
    else:
        divide = b/a
    return add, subtract, multiply, divide

# num1 , num2 = [int(x) for x in input("Enter 2 number: ").split()]
# resule = operations(num1, num2)
# print('add is ', resule[0])
# print('subtract is ', resule[1])
# print('multiply is ', resule[2])
# print('divide is ', resule[3])


# def modify1(x):
#     x = 15
#     print('inside function x is', x)
# x = 10
# modify1(x)
# print('outside function x is', x)

# def modify2(lst):
#     lst.append(9)
#     print('inside function list is', lst)

# lst = [2,4,5,8]
# modify2(lst)
# print('outside function list is ', lst)

def modify3(lst):
    lst = [10, 15, 87]
    lst.append(9)
    print('inside function list is ', lst)
lst = [2,4,5,8]
modify3(lst)
print('outside function list is', lst)        
        
