def is_palindrome(text):
    return text == text[::-1]
word = input("Enter text: ")
print("Palindrome" if is_palindrome(word) else "Not palindrome")
