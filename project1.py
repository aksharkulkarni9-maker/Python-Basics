def add(a,b):
    return(a+b)

def subtract(a,b):
    return(a-b)

def multiply(a,b):
     return(a*b)

def divide(a,b):
    return(a/b)

a=float(input("Enter the first value: "))
b=float(input("Enter the second value: "))
operator=(input("Enter the operator: "))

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

print(output)

