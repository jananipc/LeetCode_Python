# Problem: Valid Parentheses
# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', 
# determine if the input string is valid.
# An input string is valid if:
# 1. Open brackets must be closed by the same type of brackets.
# 2. Open brackets must be closed in the correct order.

# Implementation 1
def isValid(s: str) -> bool:
    brackets = {
            ')': '(',
            '}': '{',
            ']': '['
        }
    data = []
    for char in s:
        if char in brackets:
            if not data or data.pop()!=brackets[char]:
                return False
            else:
                data.append(char)
    if len(data)==0:
        return True
        
print(isValid("{()}["))

# Implementation 2
def isValid_v2(s: str) -> bool:
    stack = []
    
    # Dictionary to map closing brackets to their corresponding opening brackets
    brackets = {
            ')': '(',
            '}': '{',
            ']': '['
        }
        
    # Iterate through each character in the string
    for char in s:
        # If it's a closing bracket
        if char in brackets:
            # If stack is empty or top of stack doesn't match
            if not stack or stack.pop() != brackets[char]:
                return False
        # If it's an opening bracket
        else:
            stack.append(char)
    # Return True if stack is empty (all brackets matched)
    return len(stack) == 0

isValid_v2("()}")
