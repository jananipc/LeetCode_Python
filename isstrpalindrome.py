# Problem: String Palindrome
# Given a string s, return true if s is a palindrome string.
# A string is a palindrome when it reads the same backward as forward.

# Implementation 1
def isstrpalindrome(s: str) -> str:
    s_rev = s[::-1]
    if s_rev == s:
        return True
    else:
        return False

print(isstrpalindrome('Janani'))

# Implementation 2
def isstrpalindrome_v2(s: str) -> str:
    rev = s[::-1]
    if rev == s:
        return True
    else:
        return False
           
print(isstrpalindrome_v2('MadaM'))
