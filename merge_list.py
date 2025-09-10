# Problem: Merge and Flatten Nested Lists
# Given a list that may contain nested lists and individual elements, 
# merge and flatten all elements into a single sorted list.

# Implementation 1
def merge_list(lst):
    res =[]
    for i in lst:
        if isinstance(i,list):
            for num in i:
                res.append(num)
        else:
            res.append(i)
    return sorted(res)

data = [[1,2],[5,6],[3,4],7]
print(merge_list(data))

# Implementation 2
def merge_list_v2(lst):
    return sorted([i for num in lst for i in (num if isinstance(num,list) else [num])])        

data = [[1,2],[5,6],[3,4],7]
print(merge_list_v2(data))

# Implementation 3 - Recursive approach
def merge_list_v3(lst):
    res = []
    for num in lst:
        if isinstance(num, list):
            res.extend(merge_list_v3(num))  # Extend with recursive results
        else:
            res.append(num)
    return sorted(res)

data = [[1,2],[5,6],[3,4]]
print(merge_list_v3(data))
