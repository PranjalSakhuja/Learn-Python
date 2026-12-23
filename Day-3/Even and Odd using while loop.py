x=int(input("Enter a number : "))
n=str(input("Even(E) or Odd(O) : "))

if n=="E":
  i=0
  while(i<x):
    print(f"{i}")
    i=i+2

elif n=="O":
  i=1
  while(i<x):
    print(f"{i}")
    i=i+2

else:
  print("Invalid key")