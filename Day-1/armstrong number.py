i=int(input("enter a number"))
x=0
n=i
m=i
while i>0:
    i=i//10
    x=x+1
s=0
while n>0:
    r=n%10
    s=s+r**x
    n=n//10

if(m==s):
    print(f"{m} is an armstrong number")

else:
    print(f"{m} is not armstrong number")