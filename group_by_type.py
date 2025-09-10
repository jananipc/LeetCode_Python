# Problem: Group Numbers by Even/Odd
# Given a list of numbers, group them into even and odd categories.

# Implementation 1
def group_by_type(data):
    return {
        "even" :[num for num in data if num%2 == 0],
        "odd" :[num for num in data if num%2 != 0]
    }
         
# Test
data = [1,2,3,4,5,6]
print(group_by_type(data))     # Output: {'even': [2,4,6], 'odd': [1,3,5]}

# Implementation 2
def group_by_type_v2(data):
    return {
        'even':[num for num in data if num%2==0],
        'odd':[num for num in data if num%2!=0]
    }    
         
# Test
data = [1,2,3,4,5,6]
print(group_by_type_v2(data))     # Output: {'even': [2,4,6], 'odd': [1,3,5]}
