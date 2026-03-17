import math
a=int(input("enter a:"))
b=int(input("enter b:"))
c=int(input("enter c:"))
d=b*b-4*a*c
if d>0:
    r1=(-b + math.sqrt(d))/(2*a)
    r2=(-b - math.sqrt(d))/(2*a)
    print("roots are real and different")
    print("Root1=",r1)
    print("root2=",r2)
elif d==0:
    r1=r2=-b/(2*a)
    print("roots are real and equal")
    print("root1=",r1)
    print("root2=",r2)
else:
    real=-b/(2*a)
    imag=math.sqrt(-d)/(2*a)
    print("Root1 =", real, "+", imag, "i")
    print("Root2 =", real, "-", imag, "i")