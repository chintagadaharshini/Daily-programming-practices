a=int(input("enter side1:"))
b=int(input("enter side2:"))
c=int(input("enter side3:"))
if a==b and b==c:
    print("equilatoral triangle")
elif a==b or a==c or b==c:
    print("isoceles triangle")
elif a!=b and b!=c and a!=c:
    print("scalene triangle")
else:
    print("No triangle")