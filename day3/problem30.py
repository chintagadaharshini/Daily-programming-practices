n=int(input("enter a 4 digit number:"))
d1=(n//1000)
d2=(n//100)%10
d3=(n//10)%10
d4=(n%10)
sum1=d1+d2
sum2=d3+d4
if sum1==sum2:
    print("lucky number")
else:
    print("not a lucky number")