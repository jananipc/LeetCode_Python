# Problem: Square Root
# Given a non-negative integer x, compute and return the square root of x.
# Since the return type is an integer, the decimal digits are truncated, 
# and only the integer part of the result is returned.

# Implementation 1
def mySqrt(x: int) -> int:
    for i in range(1, x//2):
        if i*i == x:
            return True
    
    return False

print(mySqrt(49))

# Implementation 2
def mySqrt_v2(x: int) -> int:
    if x == 0:
        return 0
    
    left = 1
    right = x
    while (left <=right):
        mid=(left+right)//2
        if mid*mid==x:
            return (mid)
        elif mid*mid<x:
            left=mid+1
        else:
            right=mid-1
    return (right)

print(mySqrt_v2(8))
