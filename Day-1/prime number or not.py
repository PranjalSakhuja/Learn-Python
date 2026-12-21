i=int(input("enter a number"))
n=2

while n<=(i-1):
    r=i%n
    if(r==0):
        break
    n=n+1

if(r==0):
    print(f"{i} is not a prime number")

else:
    print(f"{i} is a prime number")