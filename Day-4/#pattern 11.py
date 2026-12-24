#pattern 11

n=int(input("Enter a number : "))

for i in range(1,n+1):
  for j in range(1,i+1):
    if((i+j)%2==0):
      t=1
    else:
      t=0
    print(f"{t}", end=" ")
  print()