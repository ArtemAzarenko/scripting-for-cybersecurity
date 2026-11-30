def unique_sorted(items):
    unique = []
    for item in items:
        if item not in unique:
            unique.append(item)
    unique.sort()
    return unique


print(unique_sorted([3, 1, 3, 2, 1]))
print(unique_sorted(["b", "a", "b"]))
print(unique_sorted([]))

# Output:
# [1, 2, 3]
# ['a', 'b']
# []