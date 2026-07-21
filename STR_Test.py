mylist = [1,2,2,3,3,4]
print(mylist)       # [1, 2, 2, 3, 3, 4]
print(mylist[:1])   # [1]
print(mylist[1:])   # [2, 2, 3, 3, 4]
print(mylist[3:])   # [3, 3, 4]
print(mylist[::2])  # [1, 2, 3]

mylist = [1,2,3,4,5,6]
print(mylist[::2])  # [1, 3, 5]
print(mylist[::3])  # [1, 4]

mylist = [1,2,3,4,5,6,7,8,9,10]
print(mylist[::3])  # [1, 4, 7, 10]
print(mylist[3:])   # [4, 5, 6, 7, 8, 9, 10]
print(mylist[:5])   # [1, 2, 3, 4, 5]
print(mylist[::5])  # [1, 6]
print(mylist[::-1])  # [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

text = "PythonProgramming"
print(text[:6])     # Output: Python
print(text[0:6])    # Output: Python
print(text[6:])     # Output: Programming
print(text[-11:-4]) # Program
print(text[::-1])   # gnimmargorPnohtyP

import numpy
mylist = [1,2,3,3,4,5,5,6,7,7,8,9,10]
print(numpy.unique(mylist)) 

print(list(set(mylist)))    # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

mylist = [1,2,3,4,5,6,7,8,9,10]
newlist = list(map(lambda num: num * 2, mylist))
print(newlist)

newlist = list(filter(lambda num: num % 2 == 0, mylist))
print(newlist)

# left shift
x = 7
print(x << 0)      # 7
print(x << 1)      # 14
print(x << 2)      # 28
print(x << 3)      # 56
print(x << 4)      # 112
print(x * 8)       # 56

print(11%3)         # 2
print(11//3)         # 3

import math
print(math.floor(234.5))    #234
print(math.floor(-3.2))     # -4

print(range(6))     # range(0, 6)
print(range(1,3))   # range(1, 3)

s = "Hello World"
print(s.split())    # ['Hello']
print(list(s))      # ['H', 'e', 'l', 'l', 'o']
l = list(s)
print(l)            # ['H', 'e', 'l', 'l', 'o']

print("".join(l))   # Hello
print(l)            # ['H', 'e', 'l', 'l', 'o']
l.pop(2)            # 'l'
print(l)            # ['H', 'e', 'l', 'o']


import re
emails = ["xyz@gmail.com", "xyz*123@mymail.com", "xyz-123@mymail.com"]
email_pattern = r'^[A-Za-z0-9._+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
for email in emails:
    if re.fullmatch(email_pattern, email):
        print("Valid Email")
    else:
        print("Invalid Email")

text = "The room costs 150 dollars and fits 3 people."
re.findall(r'\d+', text)    # ['150', '3']
n = [int(n) for n in re.findall(r'\d+', text)]
print(n)            # [150, 3]
print(sum(n))       # 153

tn = [str(t) for t in n]
print(tn)           # ['150', '3']
print("".join(tn))  # 1503

s1 = 'GeeksforGeeks'
s2 = lambda func: func.upper()
print(s2(s1))        # GEEKSFORGEEKS

numbers = [1,2,3,4]
print(list(map(lambda x: x*2, numbers)))        # [2, 4, 6, 8]
print(list(filter(lambda x: x%2==0, numbers)))  # [2, 4]
print(sum(numbers))                             # 10

from functools import reduce
print(reduce(lambda x,y:x+y, numbers))          # 10
