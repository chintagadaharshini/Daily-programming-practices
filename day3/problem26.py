num1=int(input("enter number1:"))
num2=int(input("enter number2:"))
sum1=0
for i in range(1,num1+1):
    if num1%i==0:
        sum1+=i
sum2=0
for i in range(1,num2+1):
    if num2%i==0:
        sum2+=i
ratio1=sum1/num1
ratio2=sum2/num2

if ratio1==ratio2:
    print("The numbers are friendly pairs!")
else:
    print("The numbers are not friendly pairs!")