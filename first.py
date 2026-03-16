# number=int(input("enter a number:"))
# if number>0:
#     print("the number is positive!")
# elif number<0:
#     print("the number is negative!")
# else:
#     print("the number is zero")

# num=int(input("enter a number!"))
# if num%2==0:
#     print("the number is even!")
# elif num%2!=0:
#     print("the number is odd")
# else:
#     print("invalid character!")

# num=int(input("enter a number:"))
# if num%5==0 and num%11==0:
#     print("the number is divisible by 5 and 11!!")
# else:
#     print("the given number is not divisible by 5 and 11!!")

# a=int(input("enter number1:"))
# b=int(input("enter number2:"))
# if a>b:
#     print("a is greater!")
# else:
#     print("b is greater!")

# year=int(input("enter year:"))
# if year%4==0 and year%100!=0 or year%400==0:
#     print("This is a leap year")
# else:
#     print("This is not a leap year")

# ch=input("enter a character:")
# if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
#     print("It is an alphabet!")
# elif ch>='0'and ch<='9':
#     print("It is a digit")
# else:
#     print("special character")

# ch=(input("enter an alphabet:"))
# if ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u'or ch=='A' or ch=='E' or ch=='I' or ch=='O' or ch=='U':
#     print("The alphabet is vowel!")
# else:
#     print("The Alphabet is consonant!")

# month=input("enter a month number")
# if month=='1' or month=='3' or month=='5' or month=='7' or month=='8' or month=='10' or month=='12':
#     print("31 days")
# else:
#     print("30 days")

# day=input("enter a weeknumber:")
# if day=='1':
#     print("Sunday")
# elif day=='2':
#     print("Monday")
# elif day=='3':
#     print("Tuesday")
# elif day=='4':
#     print("wednesday")
# elif day=='5':
#     print("Thursday")
# elif day=='6':
#     print("Friday")
# else:
#     print("saturday")

# amount=int(input("enter amount:"))
# notes2000=amount//2000
# amount=amount%2000

# notes500=amount//500
# amount=amount%500

# notes200=amount//200
# amount=amount%200

# notes100=amount//100
# amount=amount%100

# notes50=amount//50
# amount=amount%50

# notes20=amount//20
# amount=amount%20

# notes10=amount//10
# amount=amount%10

# print("2000's notes",notes2000)
# print("500's notes",notes500)
# print("200's notes",notes200)
# print("100's notes",notes100)
# print("50's notes",notes50)
# print("20's notes",notes20)
# print("10's notes",notes10)

# ag1=int(input("enter angle1:"))
# ag2=int(input("enter angle2:"))
# ag3=int(input("enter angle3:"))
# if ag1+ag2+ag3==180 and ag1>=0 and ag2>=0 and ag3>=0:
#     print("it's a valid triangle")
# else:
#     print("It's an invalid triangle")

# a=int(input("enter side1:"))
# b=int(input("enter side2:"))
# c=int(input("enter side3:"))
# if a+b>c and a+c>b and b+c>a:
#     print("the triangle is valid")
# else:
#     print("the triangle is invalid")

a=int(input("enter side1:"))
b=int(input("enter side2:"))
c=int(input("enter side3:"))
if a==b and b==c:
    print("equilatoral triangle")
elif a==b or a==c or b==c:
    print("isoceles triangle")
elif a!=b and b!=c and a!=c:
    print("scalene triangle")
else:
    print("No triangle")

