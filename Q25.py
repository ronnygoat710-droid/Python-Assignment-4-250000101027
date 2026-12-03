def string_length(text):
    count = 0
    for ch in text:
        count += 1
    return count
print("Length =", string_length(input("Enter text: ")))
