#pattern 5

n=int(input("Enter a number : "))

for i in range(1,n+1):
  for j in range(1,i+1):
    print(f"{j}",end=" ")
  print()