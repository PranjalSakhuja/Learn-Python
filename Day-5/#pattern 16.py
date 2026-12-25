#pattern 16

n=int(input("Enter a number : "))

for i in range(0,n):
  for j in range(0,n):
    print(chr(j+65),end=" ")
  print()