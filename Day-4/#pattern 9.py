#pattern 9

n=int(input("Enter an odd number : "))

if(n%2!=0):
  for i in range(1,n+1):
    for j in range(1,n+1):
      if(i==j or i+j==n+1):
        print("*", end=" ")
      else:
        print(" ", end=" ")
    print()

else:
  print("Not possible")