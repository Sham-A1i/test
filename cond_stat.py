"""Module providing a function printing python version."""
import sys

def print_python_version():
    """Function printing pYthon version."""
    print(sys.version)

weight = float(input("Key in weight (in kg): "))
height = float(input("Key in height (in m): " ))
bmi = weight/(height**2)
bmi_state = ""

if bmi < 18.5:
    bmi_state = "underweight"
elif (bmi < 24.9 and bmi > 18.5):
    bmi_state = "normal weight"
elif (bmi < 29.9 and bmi > 24.9):
    bmi_state = "overweight"
elif bmi > 30.0:
    bmi_state = "obesity"


print(f"BMI = {bmi:.2f}. You are {bmi_state}")

quit() # End-of-file (EOF)
