# Problem: Longest Common Prefix
# Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "".

# Implementation 1
def longestCommonPrefix(strs: list[str]) -> str:
    shortest = min(strs,key = len)
    for i,char in enumerate(shortest):
        for str in strs:
            if (str[i] != shortest[i]):
                return (shortest[:i])
    return ()

print(longestCommonPrefix(["flower","flow","flight"]))

# Implementation 2
def longestCommonPrefix_v2(strs: list[str]) -> str:
    shortest = min(strs,key=len)
    for i,char in enumerate(shortest):
        for others in strs:
            if (others[i] != char):
                return (shortest[:i])
    return ()
        
longestCommonPrefix_v2(["flower","flow","flight"])
