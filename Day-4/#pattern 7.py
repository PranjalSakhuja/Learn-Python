#pattern 7

n=int(input("Enter an odd number : "))

if(n%2!=0):
  for i in range(0,n):
    for j in range(0,n):
      if(j==(n//2) or i==(n//2)):
        print("*",end=" ")
      else:
        print(" ",end=" ")
    print()

else:
  print("Not possible")