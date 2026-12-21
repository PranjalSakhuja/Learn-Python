x=int(input("enter a number : "))
n=int(input("enter a number for power : "))

s=0
m=0

while m<=n:
    s=s+x**m
    m=m+1

print(f"{s} is the sum of power series till {n}")