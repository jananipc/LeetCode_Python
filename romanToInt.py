# Problem: Roman to Integer
# Given a roman numeral, convert it to an integer.
# Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.
# Symbol       Value
# I             1
# V             5
# X             10
# L             50
# C             100
# D             500
# M             1000

# Implementation 1
def romanToInt(s: str) -> int:
    romdict = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
    sum = 0
    prev_val = 0 
    for num in s[::-1]:
        if num in romdict:
            current_val = romdict[num]
            if current_val > prev_val:
                sum = sum + romdict[num]
            else:
                sum = sum - romdict[num]
            prev_val = current_val
    return sum

print(romanToInt("MCMXCIV"))

# Implementation 2
def romanToInt_v2(s: str) -> int:
    romdict = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
    sum = 0
    prev_val = 0
    for char in reversed(s):
        if(char in romdict.keys()):
            current_val = romdict[char]
            if (current_val<prev_val):
                sum=sum+current_val
            else:
                sum=sum-current_val
            prev_val = current_val 
        else:
            print ("Invalid Roman Number")         
    print (abs(sum))     
    return()

romanToInt_v2("MCMXCIV")
