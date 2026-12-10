i=input("please Enter a Number:")
i= int(i)
j=input(" please Enter another Number:")
j=int(j)
k=input("Pleas Enter an operations(+,-,*,/):")
valid_operations=["+","-","*","/"]
if k not in valid_operations:
    print("valid operation")
else:
    print("Not a valid operation or operator")