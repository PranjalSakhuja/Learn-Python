#pattern 14

n=int(input("Enter an odd number : "))

if(n%2!=0):
  for i in range(1,n+1):
    for j in range(0,n-i):
      print(" ",end=" ")
    for k in range(0,i):
      print("*",end=" ")
    for l in range(1,i):
      print("*",end=" ")
    print()
else:
  print("Not possible")