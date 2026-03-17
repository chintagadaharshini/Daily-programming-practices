x=int(input("enter x coordinate:"))
y=int(input("enter y coordinate:"))
if x>0 and y>0:
    print("1st quadrant")
elif x<0 and y<0:
    print("3rd quadrant")
elif x>0 and y<0:
    print("4th quadrant")
else:
    print("2nd quadrant")