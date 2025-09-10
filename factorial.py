# Problem: Factorial
# Given a non-negative integer n, return the factorial of n.
# The factorial of a non-negative integer n, denoted by n!, is the product of all positive integers less than or equal to n.

# Implementation 1
def factorial(n):
    sum = 1
    for i in range(1,n+1):
      sum=sum*i
    return (sum)

print(factorial(6))

# Implementation 2
def factorial_v2(n):
    sum = 1
    if n<=0:
        return 1
    else:
        for i in range(2,n+1):
            sum = sum * i
        return (sum)

print(factorial_v2(5))
