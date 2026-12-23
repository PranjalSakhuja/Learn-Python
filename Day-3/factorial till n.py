x=int(input("Enter a number : "))
i=1
f=1

for j in range(1,x+1):
  print(f"Factorial of {j} = ")
  while(i<j+1):
    f=i*f
    i=i+1
  print(f" {f}")