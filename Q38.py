value = "Global value"
def show():
    value = "Local value"
    print("Inside function:", value)
show()
print("Outside function:", value)
