# Problem: Fibonacci Sequence
# Generate the Fibonacci sequence up to n terms or calculate the sum of first n Fibonacci numbers.
# The Fibonacci sequence is a series of numbers where each number is the sum of the two preceding ones.
# Usually starting with 0 and 1: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

# Implementation 1
def fibonocci(n):
    a,b = 0,1
    sum = 0 
    for i in range(n):
        sum = sum+a
        a,b = b,a+b
    return (sum)

print(fibonocci(8))

# Implementation 2
def fibonocci_v2(n):
    res = []
    a,b=0,1
    for i in range(n):
        res.append(a)
        a,b=b,a+b        
    return (res)

print(fibonocci_v2(8))

# Implementation 3
def fibanocciseries(n:int) -> list:
    a=0
    b=1
    l = []
    l.append(a)
    l.append(b)
    for i in range(n):    
        c=a+b
        a=b
        b=c
        l.append(c)
    return (l)

print(fibanocciseries(8))
