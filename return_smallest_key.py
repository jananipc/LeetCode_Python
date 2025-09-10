# Problem: Return Smallest Key
# Given a dictionary and a number n, return the nth smallest value from the dictionary.
# If n is 0 or greater than the number of items in the dictionary, return None.

def return_smallest_key(inputDict, n):
    # Write your code here
    if n == 0 or n > len(inputDict.items()):
        return None
    else:
        inputDict_sort = sorted(inputDict.items(),key=lambda x:x[1])
        return [inputDict_sort[n-1][1]]        
    
inputDict= {"a": 10,"b": 20,"c": 3,"d": 2,"e": 9}
n= 1
print(return_smallest_key(inputDict,n))

# Implementation 2
# if n == 0 or n > len(inputDict.items()):
#     return "null"
# else:
#     inputDict_sort = sorted(inputDict,key = lambda x:x[1])
#     return (list(inputDict_sort)[n])
