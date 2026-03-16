amount=int(input("enter amount:"))
notes2000=amount//2000
amount=amount%2000

notes500=amount//500
amount=amount%500

notes200=amount//200
amount=amount%200

notes100=amount//100
amount=amount%100

notes50=amount//50
amount=amount%50

notes20=amount//20
amount=amount%20

notes10=amount//10
amount=amount%10

print("2000's notes",notes2000)
print("500's notes",notes500)
print("200's notes",notes200)
print("100's notes",notes100)
print("50's notes",notes50)
print("20's notes",notes20)
print("10's notes",notes10)