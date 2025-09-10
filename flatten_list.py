# Problem: Flatten Nested List
# Given a nested list, flatten it into a single-level list containing all elements.

# Implementation 1
def flatten_list(lst):
    res = []
    for num in lst:
        if isinstance(num,list):
            res.extend(flatten_list(num))
        else:
            res.append(num)
    return (res)

# Test
nested = [1,2,[3,4],[6,7]]
print(flatten_list(nested))

# Implementation 2
def flatten_list_v2(lst):
    return [item for num in lst for item in ((flatten_list_v2(num)) if isinstance(num,list) else [num])]

# Test
nested = [1,2,[3,4],[6,7]]
print(flatten_list_v2(nested))

# Implementation 3
def flatten_list_v3(lst):
    res = []
    for item in lst:    
        if isinstance(item,list):
            res.extend(flatten_list_v3(item))
        else:
            res.append(item)
    return res

# Test
nested = [1,2,[3,4],[6,7]]
print(flatten_list_v3(nested))

# Implementation 4 - Simple list comprehension (doesn't work for nested integers)
def flatten_list_v4(lst):
    return [item for sublist in lst for item in sublist] #doesnot work for int

# Test
nested = ['1','2',[3,4],[6,7]]
print(flatten_list_v4(nested))
