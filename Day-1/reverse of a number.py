i=int(input("enter a number"))
rev=0
while i>0:
    r=i%10
    rev = (rev * 10) + r
    i=i//10

print(f"{rev} is the reverse of number")