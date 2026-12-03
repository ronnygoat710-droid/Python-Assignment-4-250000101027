def count_case(text):
    upper = lower = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    return upper, lower
print(count_case(input("Enter text: ")))
