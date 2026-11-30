def count_words(text):
    counts = {}
    words = text.lower().split()
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
    return counts


print(count_words("The cat and the hat"))
print(count_words(""))

# Output:
# {'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
# {}