i=int(input("enter a number"))
n=1
print(f"divisors of {i} are:")
while n<=i:
    r=i%n
    if(r==0):
        print(n)
    n = n + 1
