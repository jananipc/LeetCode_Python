# Problem: Remove Duplicates from Sorted Array
# Given an integer array nums sorted in non-decreasing order, remove the duplicates in-place 
# such that each unique element appears only once. The relative order of the elements should be kept the same.
# Return k after placing the final result in the first k slots of nums.

# Implementation 1
def removeDuplicates(nums: list[int]) -> int:
    output = []
    for i,num in enumerate(nums):
        if num not in output:
            output.append(num)
    print (output)    
    return (len(output))        
        
removeDuplicates([1,1,2])

# Implementation 2
def remove_duplicates(arr):
    res = []
    for num in arr:
        if num not in res:
            res.append(num)
    return res

arr = [1,2,3,2,4,1,5]
print(remove_duplicates(arr))  

# Implementation 3
def remove_duplicates_v2(arr):
    res = []
    return [num for num in arr if not (num in res or res.append(num))]

arr = [1,2,3,2,4,1,5]
print(remove_duplicates_v2(arr)) 

# Implementation 4
def remove_duplicates_v3(arr):
    res = []
    for i,num in enumerate(arr):
        if num in res:
            arr.pop(i)
        else:
            res.append(num)
    return (arr)

arr = [1,2,3,2,4,1,5]
print(remove_duplicates_v3(arr))

# Implementation 5
def remove_duplicates_v4(arr):
    res = []
    for i,num in enumerate(arr):
        if num in res:
            arr.pop(i)
        else:
            res.append(num)
    return (arr)
    
arr = [1,2,3,2,4,1,5]
print(remove_duplicates_v4(arr))  

# Implementation 6
def remove_duplicates_v5(arr):
    return [num for i,num in enumerate(arr) if num not in arr[:i]]

arr = [1,2,3,2,4,1,5]
print(remove_duplicates_v5(arr))  

# Implementation 7
def remove_duplicates_v6(arr):
    arr_set = set(arr)
    arr = arr_set
    return (arr)

# Implementation 8
def remove_duplicates_v7(arr):
    res = []
    for i in arr:
        if i not in res:
            res.append(i)
    return (res)

arr = [1,2,3,2,4,1,5]
print(remove_duplicates_v7(arr)) 

# Implementation 9
def remove_duplicates_v8(l):
    return list(dict.fromkeys(l))

print(remove_duplicates_v8(l=['1','2','3','3']))
