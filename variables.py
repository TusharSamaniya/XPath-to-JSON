a = 10
b = 20
c = a + b
# print("sum", c)

# complex number
c1 = 2.5 + 2.5j
c2 = 3.0-0.5j
c3 = c1+c2
# print(c3)

# converting the data type
x = 15.56
# print(int(x))
y = 12
# print(float(y))
z = 19
zz= -5
# print(complex(z, zz))

# boolean datatype
a = 10
b = 20
# if(a < b): print("hello")

# sequence (str)
ss = "welcome"
s = 'welcome'
sss = '''This is a book of python'''
ssss = """This is also a book of python"""
# print(ssss)
# print(ssss[0])
# print(ssss[3:7])
# print(s[-1])

# sequence (byte)
element = [10,20,9, 30,90]
# x[0] = 12 connot be modified
x = bytes(element)
# print(x[2])
# for i in x: print(i)

element2 = [10,20,9, 30,90]
y = bytearray(element2)
y[0] = 220
# print(y[0])

# sequence (list)
# list = [10, -20, 'Ajay', "vijay"]
# print(list)
# print(list[0])
# print(list[1:3])
# print(list*2)
# print(list[-1])

# sequence (tuple)
tpl = (10, -20, 'Ajay', "vijay")
# tpl[0] = 90  modification is not possible
# print(tpl)

# sequence (range)
r = range(10)
# for i in r: print(i)

r = range(30, 40 ,2)
# for i in r: print(i)

# list with range of numbers from 0 to 9
lst = list(range(10))
# print(lst)

# set --> dublicates are not allowed + random
s = {10, 20, 30 , 20 , 50}
# print(s)

ch = set("hello")
print(ch)
# print(ch[2:4]) can'nt retrieve the element from slicing and indexing
ch.remove('h')
# print(ch)

# mapping
d = {10: 'kamal', 20: "sonam", 15: 'pipal'}
# print(d[20])

#string literals
str = "this is the first line" \
"this is the second line"
# print(str)

#determining the type of data
a = 15
print(type(a))

ch = 'A'
# print(type(ch)) --> character is not present

str = "Bharat"
for i in str: print(i.islower())
