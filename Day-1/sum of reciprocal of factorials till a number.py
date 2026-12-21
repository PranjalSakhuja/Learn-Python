i=int(input("enter a number"))
n=1
f=1
s=0

while n<=i:
    f=f*n
    n=n+1
    s=s+(1/f)

print(f"{s} is the sum of reciprocal of factorials")