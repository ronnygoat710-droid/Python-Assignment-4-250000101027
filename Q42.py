# This program uses arithmetic_module.py from the same folder.
try:
    import arithmetic_module
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Addition:", arithmetic_module.add(a, b))
    print("Subtraction:", arithmetic_module.subtract(a, b))
    print("Multiplication:", arithmetic_module.multiply(a, b))
    if b != 0:
        print("Division:", arithmetic_module.divide(a, b))
    else:
        print("Cannot divide by zero.")
except ImportError:
    print("Create arithmetic_module.py in this folder first.")
