def invert_dict(d):
    new_dict = {}
    for key in d:
        value = d[key]
        new_dict[value] = key
    return new_dict


print(invert_dict({'a': 1, 'b': 2}))
print(invert_dict({'admin': 'S001', 'guest': 'S002'}))
print(invert_dict({}))

# Output:
# {1: 'a', 2: 'b'}
# {'S001': 'admin', 'S002': 'guest'}
# {}