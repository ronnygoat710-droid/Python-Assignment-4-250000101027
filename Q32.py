def add_all(*args):
    total = 0
    for value in args:
        total += value
    return total
print("Sum =", add_all(10, 20, 30, 40))
