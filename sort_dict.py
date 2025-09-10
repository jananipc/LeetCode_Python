# Problem: Sort Dictionary
# Sort a dictionary by its keys or values and return the sorted items.

# Implementation 1 - Sort by value
def sort_dict_by_value(d):
    return [sorted(d.items())]

d = {'b': 2, 'a': 3, 'c': 1}
print(sort_dict_by_value(d))  # Output: {'c': 1, 'b': 2, 'a': 3}

# Implementation 2 - Sort by key
def sort_dict_by_key(d):
    return [sorted(d.items(),key = lambda x:x[1])]

d = {'b': 2, 'a': 3, 'c': 1}
print(sort_dict_by_key(d))

# Implementation 3 - Sort by value (corrected)
def sort_dict_by_value_v2(d):
    return (sorted(d.items(),key=lambda x:x[1]))

d = {'b': 2, 'a': 3, 'c': 1}
print(sort_dict_by_value_v2(d))  # Output: {'c': 1, 'b': 2, 'a': 3}

# Implementation 4 - Sort by key (corrected)
def sort_dict_by_key_v2(d):
    return (sorted(d.items()))

d = {'b': 2, 'a': 3, 'c': 1}
print(sort_dict_by_key_v2(d))
