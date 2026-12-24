#pattern 10

n=int(input("Enter a number : "))
t=1

for i in range(1,n+1):
  for j in range(1,i+1):
    print(f"{t}",end=" ")
    t=t+1
  print()