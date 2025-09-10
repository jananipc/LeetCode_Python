# Problem: Two Sum
# Given an array of integers nums and an integer target, return indices of the two numbers 
# such that they add up to target. You may assume that each input would have exactly one solution, 
# and you may not use the same element twice.

# Implementation 1
def twoSum(nums: list[int], target: int) -> list[int]:
    dict = {}
    for i,num in enumerate(nums):
        rem = target - num
        if rem in dict:
            return ([dict[rem],i])
        dict[num]=i
    return ()
    
print(twoSum(nums = [2,7,11,15], target = 9))