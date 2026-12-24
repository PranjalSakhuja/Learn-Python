#pattern 6

n=int(input("Enter a number : "))

for i in range(1,n+1):
  t=1
  for j in range(1,i+1):
    print(f"{t}",end= " ")
    t=t+2
  print()