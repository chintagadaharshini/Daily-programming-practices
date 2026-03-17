marks=int(input("enter the marks of a student:"))
if marks<100 and marks>90:
    print("A+")
elif marks<90 and marks>80:
    print("A")
elif marks<80 and marks>70:
    print("B")
elif marks<70 and marks>60:
    print("C")
else:
    print("fail")