# Problem: Palindrome Number
# Given an integer x, return true if x is palindrome integer.
# An integer is a palindrome when it reads the same backward as forward.

# Implementation 1
def isPalindrome(x: int) -> bool:
    y = 0
    x_temp = x
    while x>0:
        y = y*10 + x%10
        x=x//10

    if y == x_temp:
        return True
    else:
        return False

print (isPalindrome(1321))

# Implementation 2
def isPalindrome_v2(x: int) -> bool:
    input = x
    y=0
    while (x>0):
        y=(y*10)+(x%10)
        x=round(x/10)
    if input==y:
        print("It is palindrome")
    else:
        return False
        print("It is not palindrome")
    return()

isPalindrome_v2(121)
