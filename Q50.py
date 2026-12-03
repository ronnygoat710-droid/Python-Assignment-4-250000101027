# This program imports two modules from the package mypackage.
try:
    from mypackage.addition import add
    from mypackage.multiplication import multiply
    print("Sum =", add(10, 20))
    print("Product =", multiply(10, 20))
except ImportError:
    print("Create mypackage/addition.py and mypackage/multiplication.py first.")
