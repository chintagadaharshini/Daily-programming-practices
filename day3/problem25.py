x=int(input("enter x:"))
y=int(input("enter y:"))
h=int(input("enter h:"))
k=int(input("enter k:"))
r=int(input("enter radius:"))
d=(x-h)*(x-h) + (y-k)*(y-k)
r=r*r
if d<r:
    print("inside the circle")
elif d>r:
    print("outside the circle")
else:
    print("on the circle")