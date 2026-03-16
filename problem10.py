ag1=int(input("enter angle1:"))
ag2=int(input("enter angle2:"))
ag3=int(input("enter angle3:"))
if ag1+ag2+ag3==180 and ag1>=0 and ag2>=0 and ag3>=0:
    print("it's a valid triangle")
else:
    print("It's an invalid triangle")