U=int(input("enter number of units consumed:"))
if U<=100:
    bill=(U*1.5)
elif 100<U<=200:
    bill=(100 * 1.5) + (U - 100) * 2
else:
    bill = (100 * 1.5) + (100 * 2) + (U - 200) * 3
print("Total bill= ",bill)
