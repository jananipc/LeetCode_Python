# Problem: Find Unique Elements
# Given two lists, find unique elements (union or elements unique to each list).

# Implementation 1 - Union of two lists
def find_unique(list1, list2):
    dict = {}
    for i in list1+list2:
        dict[i] = True
    return list(dict)

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_unique(list1, list2))

# Implementation 2 - Union of two lists
def find_unique_v2(list1, list2):
    res = []
    for i in list1+list2:
        if i not in res:    
            res.append(i)
    return (res)

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_unique_v2(list1, list2))
     
# Implementation 3 - Using sets for union
def find_unique_v3(list1, list2):
    set1 = set(list1)
    set2 = set(list2)
    return set1.union(set2)

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_unique_v3(list1, list2))
               
# Implementation 4 - List comprehension
def find_unique_v4(list1, list2):
    res = []
    return [i for i in list1+list2 if not (i in res or res.append(i))]

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_unique_v4(list1, list2))

# Implementation 5 - Elements unique to each list (not in both)
def find_unique_v5(list1, list2):
    res = []
    for num in list1:
        if num not in list2:
            res.append(num)
    for num in list2:
        if num not in list1:
            res.append(num)
    return (res)

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_unique_v5(list1, list2))

# Implementation 6 - Elements unique to each list using list comprehension
def find_unique_v6(list1, list2):
    return [num for num in list1 if num not in list2] + [num for num in list2 if num not in list1]

list1 = [1,2,3,4]
list2 = [3,4,5,6]
print(find_unique_v6(list1, list2))
