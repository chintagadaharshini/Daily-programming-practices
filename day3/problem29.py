n=int(input("enter a number:"))
count=0
for i in range(1,n//2+1):
    if n%i==0:
        count+=i
if count>n:
    print("abundant")
else:
    print("deficient")