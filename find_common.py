# Problem: Find Common Elements
# Given two lists, find and return the common elements between them.

# Implementation 1
def find_common(list1, list2):
    res = []
    for num in list1:
        if num in list2:
            res.append(num)
    return (res)

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_common(list1, list2))
    
# Implementation 2
def find_common_v2(list1, list2):
    return [num for num in list1 if num in list2]

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_common_v2(list1, list2))

# Implementation 3 - Using sets
def find_common_v3(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    return list(set1.intersection(set2))
    #return list(set1.union(set2))
    #return list(set1 ^ set2)
    #return list(set1 & set2)

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_common_v3(list1, list2))

# Implementation 4
def find_common_v4(list1, list2):
    res = []
    for num in list1:
        if num in list2:
            res.append(num)
    return (res)

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_common_v4(list1, list2))
