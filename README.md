# Python-Basics
Here, I post the basic stuff about Python for beginners to learn the programming language.
Program 1:

[Python Calculator]

#Define Functions for operators
def add(a,b):
    return(a+b)

def subtract(a,b):
    return(a-b)

def multiply(a,b):
     return(a*b)

def divide(a,b):
    return(a/b)
#Define Variables
a=float(input("Enter the first value: "))
b=float(input("Enter the second value: "))
operator=(input("Enter the operator: "))
#Define control statements for outputs
if operator=="+":
    output=add(a,b)

elif operator=="-":
    output=subtract(a,b)

elif operator=="*":
     output=multiply(a,b)

elif operator=="/":
     output=divide(a,b)

else:
    print("Invalid operator")
#print output
print(output)
