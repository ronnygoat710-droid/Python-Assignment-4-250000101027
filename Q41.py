# This program uses square_module.py from the same folder.
# Run Q41.py after creating square_module.py.
try:
    import square_module
    number = int(input("Enter number: "))
    print("Square =", square_module.square(number))
except ImportError:
    print("Create square_module.py in this folder with: def square(n): return n * n")
