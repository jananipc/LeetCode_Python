# Problem: Array Intersection
# Given two arrays, return their intersection (common elements).
# Each element in the result should appear as many times as it shows up in both arrays.

# Implementation 1
def intersection(a, b):
    res =[]
    for num in a:
        if num in b:
            res.append(num)
    return (res)
    #return [num for num in a if num in b]

print(intersection(a = [1, 2, 3, 4, 5], b = [0, 1, 3, 7]))

# Implementation 2
def intersection_v2(a, b):
    set1=set(a)
    set2= set(b)
    return (set1 & set2)
    # or 
    # return [i for i in a if i in b]

print(intersection_v2(a = [1, 2, 3, 4, 5], b = [0, 1, 3, 7]))
