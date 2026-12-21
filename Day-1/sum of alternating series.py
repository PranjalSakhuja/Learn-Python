i=int(input("enter a number"))
n=1
s=0
while n<=i:
    if(n%2==0):
        s=s-n

    else:
        s=s+n

    n=n+1

print(f"sum of alternating series till {i} = {s}")