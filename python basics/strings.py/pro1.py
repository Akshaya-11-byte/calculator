a=int(input("enter first number:"))
b=int(input("enter second number:"))
print("1.add\n")
print("2.subtract\n")
print("3.multiply\n")
print("4.division\n")
c=int(input("enter any number:"))
if c==1:
    print("result:",a + b)
elif c==2:
    print("result:",a - b)
elif c==3:
    print("result:",a * b)
elif c==4:
    print("result:",a / b)
else:
    print("invalid choice")

