# Problem: Find Most Frequent Element
# Given a list, find the element that appears most frequently.

# Implementation 1 - Returns frequency count
def most_frequent(data):
    dict = {}
    for num in arr:
        dict[num] = dict.get(num,0)+1
    result = max(dict.items(),key=lambda x:x[1])[1]
    return result
   
arr = [1,2,3,2,4,2,5]
print(most_frequent(arr))

# Implementation 2 - Returns the most frequent element
def most_frequent_v2(arr):
    dict = {}
    for num in arr:
        dict[num] = dict.get(num,0)+1
    result = max(dict.items(),key=lambda x:x[1])[0]
    return(result)

arr = [1,2,3,2,4,2,5]
print(most_frequent_v2(arr))
