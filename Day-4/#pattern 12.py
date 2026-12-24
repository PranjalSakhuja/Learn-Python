#pattern 12

n=int(input("Enter a number : "))

for i in range(n+1,1,-1):
  for k in range(i-1,1,-1):
    print(" ", end=" ")
  for j in range(n+1,1,-1):
    print("*",end= " ")
  print()  