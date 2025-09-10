# Problem: Plus One / Add One
# You are given a large integer represented as an integer array digits, where each digits[i] 
# is the ith digit of the integer. The digits are ordered from most significant to least significant 
# in left-to-right order. The large integer does not contain any leading zero, except the number 0 itself.
# Increment the large integer by one and return the resulting array of digits.

# Implementation 1
def add_one(digits):
    for i in range(len(digits)-1,-1,-1):
        if digits[i] == 9:
            digits[i] = 0
        else:
            digits[i] = digits[i]+1
            return digits
    return [1]+digits
     
print(add_one(digits = [1, 9, 8]))

# Implementation 2
def add_one_v2(digits):
    digit_rev = digits[::-1]
    for i,num in enumerate(digit_rev):
        if (digit_rev[i] == 9):
            digit_rev[i]=0
        else:
            digit_rev[i] = digit_rev[i]+1
            return digit_rev[::-1]
    digit_res = digit_rev[::-1]
    return [1]+digit_res

print(add_one_v2(digits = [2, 3, 9]))

# Implementation 3
def add_one_v3(digits):
    # Start from the rightmost digit
    for i in range(len(digits)-1, -1, -1):
        # If digit is less than 9, simply increment and return
        if digits[i] < 9:
            digits[i] += 1
            return digits
        # If digit is 9, make it 0 and continue to next digit
        digits[i] = 0
    return [1] + digits
     
print(add_one_v3(digits = [9, 9, 9]))

# Implementation 4
def plusOne(digits: list[int]) -> list[int]:
    for i in (range(len(digits)-1,-1,-1)):
        if digits[i]<9:
            digits[i]+=1
            return digits
        elif digits[i]==9:
            digits[i]=0
    return [1]+digits

print(plusOne([9,9,9]))
