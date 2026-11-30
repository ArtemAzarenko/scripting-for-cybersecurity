def double_all(numbers):
    result = []
    for n in numbers:
        result.append(n * 2)
    return result


print(double_all([1, 2, 3]))
print(double_all([-5, 0, 10]))
print(double_all([]))

# Output:
# [2, 4, 6]
# [-10, 0, 20]
# []