def largest(items):
    biggest = items[0]
    for value in items:
        if value > biggest:
            biggest = value
    return biggest
print(largest([10, 25, 7, 40, 12]))
