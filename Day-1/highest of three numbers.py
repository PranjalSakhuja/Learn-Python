a=int(input("enter first number"))
b=int(input("enter second number"))
c=int(input("enter third number"))

if((a>b) and (a>c)):
    print(f"{a} is the largest among the 3 numbers")

elif((b>a) and (b>c)):
    print(f"{b} is the largest among the 3 numbers")

elif((c>b) and (c>a)):
    print(f"{c} is the alrgest among the 3 numbers")

else:
    print("All 3 are the same")