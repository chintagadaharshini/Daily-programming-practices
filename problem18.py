n=int(input("enter a three digit number:"))
temp=n
d1=n%10
n=n//10
d2=n%10
n=n//10
d3=n%10
sum=(d1*d1*d1)+(d2*d2*d2)+(d3*d3*d3)
if sum==temp:
    print("it is an armstrong number:")
else:
    print("not an armstrong number!")
