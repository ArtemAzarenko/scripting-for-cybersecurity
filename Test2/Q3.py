def is_palindrome(text):
    clean = text.lower().replace(" ", "")
    reversed_text = clean[::-1]
    if clean == reversed_text:
        return True
    else:
        return False


print(is_palindrome("Level"))
print(is_palindrome("Never odd or even"))
print(is_palindrome("python"))
print(is_palindrome(""))

# Output:
# True
# True
# False
# True