n=int(input("enter a number:"))
temp=n
count=0
square=n*n
while temp>0:
    temp=temp//10
    count+=1
last_digit=square%(10**count)
if last_digit==n:
    print("automorphic")
else:
    print("not automorphic")