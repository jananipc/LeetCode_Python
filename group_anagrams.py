# Problem: Group Anagrams
# Given an array of strings, group the anagrams together. You can return the answer in any order.
# An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, 
# typically using all the original letters exactly once.

# Implementation 1
def group_anagrams(strs):
    res = {}
    for str in strs:
       str_app = ''.join(sorted(str))
    return str_app
    

# Test
print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))
# Expected: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
