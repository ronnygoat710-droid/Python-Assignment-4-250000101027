# This program uses student_module.py from the same folder.
try:
    import student_module
    marks = [int(input("Enter marks: ")) for i in range(5)]
    print("Total:", student_module.total_marks(marks))
    print("Average:", student_module.average_marks(marks))
except ImportError:
    print("Create student_module.py in this folder first.")
