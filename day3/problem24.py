x1=int(input("enter x1:"))
y1=int(input("enter y1:"))
x2=int(input("enter x2:"))
y2=int(input("enter y2:"))
x3=int(input("enter x3:"))
y3=int(input("enter y3:"))

slope1=(y2-y1)/(x2-x1)
slope2=(y3-y2)/(x3-x2)
if slope1==slope2:
    print("The points are collinear")
else:
    print("points aren't collinear")