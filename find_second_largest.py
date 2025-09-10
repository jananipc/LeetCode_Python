# Problem: Find Second Largest Element
# Given a list of numbers, find and return the second largest element.

# Implementation 1
def find_second_largest(lst):
    data_sort = sorted(data,reverse = True)
    return (data_sort[1])

data = [1,2,8,4,5,6]
print(find_second_largest(data))

# Implementation 2 - Using set to remove duplicates
def find_second_largest_v2(lst):
    top = sorted(set(lst),reverse = True)
    return (top[1])

data = [1,2,3,4,5,6]
print(find_second_largest_v2(data))
