a=int(input("enter side1:"))
b=int(input("enter side2:"))
c=int(input("enter side3:"))
if a+b>c and a+c>b and b+c>a:
    print("the triangle is valid")
else:
    print("the triangle is invalid")