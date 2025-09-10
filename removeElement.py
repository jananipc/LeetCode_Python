# Problem: Remove Element
# Given an integer array nums and an integer val, remove all occurrences of val in nums in-place. 
# The relative order of the elements may be changed.
# Return the number of elements in nums which are not equal to val.

# Implementation 1
def removeElement(nums: list[int], val: int) -> int:
    for num in nums:
        if num == val:
            nums.remove(num)
    return (nums)

print(removeElement(nums=[0,1,2,2,3,0,4,2], val = 2))

# Implementation 2
def removeElement_v2(nums: list[int], val: int) -> int:
    for num in nums:
        print (num)
        if num==val:
            nums.remove(num)
    print (nums)
    return (len(nums))

removeElement_v2(nums=[0,1,2,2,3,0,4,2], val = 2)
