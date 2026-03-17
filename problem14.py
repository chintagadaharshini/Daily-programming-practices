CP=int(input("enter cost price:"))
SP=int(input("enter selling price:"))
if SP>CP:
    profit=SP-CP
    print("profit= ",profit)
elif CP>SP:
    loss=CP-SP
    print("loss= ",loss)
else:
    print("neither loss nor profit")