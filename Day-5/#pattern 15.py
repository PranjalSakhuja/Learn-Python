#pattern 15

n=int(input("Enter a number : "))

for i in range(0,n):
  for j in range(0,i):
    print(" ",end= " ")
  for k in range(0,n-i):
    print("*",end= " ")
  print()