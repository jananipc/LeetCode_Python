# Problem: Flatten Nested Dictionary
# Given a nested dictionary, flatten it by concatenating keys with a separator.

# Implementation 1
def flatten_dict(d, parent_key='', sep='_'):
    res = []
    for key,value in d.items():
        new_key = f"{parent_key}{sep}{key}"if parent_key else key
        if isinstance(value,dict):
            res.extend(flatten_dict(value,new_key,sep).items())
        else:
            res.append((new_key,value))
    return dict(res)

nested = {'a': 1, 'b': {'c': 2, 'd': 3}}
print(flatten_dict(nested))  
# Output: {'a': 1, 'b_c': 2, 'b_d': 3}

# Implementation 2
def flatten_dict_v2(d, parent_key='', sep='_'):
    res = []
    for key,val in d.items():    
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(val,dict):
            res.extend(flatten_dict_v2(val,new_key,sep).items())
        else:
            res.append((new_key,val))
    return dict(res)

# Test
nested = {'a': 1, 'b': {'c': 2, 'd': 3}}
print(flatten_dict_v2(nested))  
# Output: {'a': 1, 'b_c': 2, 'b_d': 3}
