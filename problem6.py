ch=input("enter a character:")
if ch>='A' and ch<='Z' or ch>='a' and ch<='z':
    print("It is an alphabet!")
elif ch>='0'and ch<='9':
    print("It is a digit")
else:
    print("special character")