i=int(input("enter a number"))
j=i
rev=0

while i>0:
    r=i%10
    rev=rev*10+r
    i=i//10

if(rev==j):
    print(f"{j} is a palindrome number")

else:
    print(f"{j} is not a palindrome number")