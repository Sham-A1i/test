"""Module providing a function printing python version."""
import sys


def print_python_version():
    """Function printing pYthon version."""
    print(sys.version)

x = int(input("Enter value x = "))
y = int(input("Enter value y = "))
state = False
o = input("Pick operation + or - or * or / : ")

if(o == '+') or (o == '-') or (o == '*') or (o == '/'):
    state = True
else:
    o = input("Invalid Operation\n. Pick operation + or - or * or /")

while state is True:
    if o == "+":
        print(f"{x} + {y} = {x+y}")
        state = False        
    else:
        if o == "-":
            print(f"{x} - {y} = {x-y}")
            state = False            
        else:
            if o == "*":
                print(f"{x} * {y} = {x*y}")
                state = False                
            else:
                if o == "/":
                    print(f"{x} / {y} = {x/y}")
                    state = False                    
quit() # End-of-file (EOF)
