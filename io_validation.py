"""Module providing a function printing python version."""
import sys

def print_python_version():
    """Function printing pYthon version."""
    print(sys.version)

NAME = input("Enter name: ")
HEIGHT = float(input("Enter your height (in feet and inches)"))

# Input validation
while True:
    try:
        age = int(input("Enter your age: "))
        if age > 0:
            break
        else:
            print("Age must be positive!")
    except ValueError:
        print("Please enter  valid number")

# Output validation
print(f"Hello, {NAME}!")
print(f"You are {age} years old and {HEIGHT} feet tall.")
quit() # End-of-file (EOF)
