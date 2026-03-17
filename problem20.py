n=int(input("enter a three digit number:"))
last=n%10
n=n//10
second=n%10
n=n//10
first=n%10
sum=first+second
if sum==last:
    print("sum of first two digits equals to last")
elif sum>last:
    print("sum of first two digits is greater than last")
else:
    print("sum of first two digits is less than last")