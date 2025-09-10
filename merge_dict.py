# Problem: Merge Dictionaries
# Given two dictionaries, merge them by adding values for common keys.

# Implementation 1
def merge_dict(dict1,dict2):
    dict3 = {}
    for key in dict1.keys():
        if key in dict2.keys():
            dict3[key] = dict1.get(key,0)+dict2.get(key,0)
        else:
            dict3[key]=dict1.get(key)
    for key in dict2.keys():
        if key not in dict3.keys():
            dict3[key]=dict2.get(key)

    return dict3

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
print(merge_dict(dict1,dict2))

# Implementation 2
def merge_dict_v2(dict1,dict2):
    dict3 = dict1.copy()
    for key in dict2.keys():
        if key in dict3.keys():
            dict3[key] = dict3.get(key,0)+dict2.get(key,0)
        else:
            dict3[key]=dict2.get(key)
    return dict3

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
print(merge_dict_v2(dict1,dict2))

# Implementation 3
def merge_dict_v3(dict1,dict2):
    dict_fin = {}
    for key in dict1:
        if key in dict2:
            dict_fin[key] = dict1.get(key,0)+dict2.get(key,0)
            del dict2[key]
        else:
            dict_fin[key] = dict1.get(key)
    return (dict_fin | dict2)

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
print(merge_dict_v3(dict1,dict2))
