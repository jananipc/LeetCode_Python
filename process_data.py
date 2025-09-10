# Problem: Process Data - Double Even Numbers
# Given a list of numbers, return a new list with only even numbers doubled.

# Implementation 1
def process_data(data):
    res = []
    for num in data:
        if num%2 == 0:
            res.append(num*2)
    return (res)

# Test
data = [1,2,3,4,5,6]
print(process_data(data))      # Output: [4,8,12]

# Implementation 2
def process_data_v2(data):
    return [num*2 for num in data if num%2==0]

# Test
data = [1,2,3,4,5,6]
print(process_data_v2(data))      # Output: [4,8,12]

# Implementation 3
def process_data_v3(data):    
    res = []
    for num in data:
        if num%2 == 0:
            res.append(num*2)
    return res

# Test
data = [1,2,3,4,5,6]
print(process_data_v3(data))      # Output: [4,8,12]
