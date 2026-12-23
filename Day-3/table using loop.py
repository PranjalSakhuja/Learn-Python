x=int(input("Enter a number : "))
y=int(input("Enter a number : "))
r=1

if(x>y):
  a=x
  b=y

elif(y>x):
  a=y
  b=x

for i in range(b,a+1):
  print(f"Table of {i}")
  for j in range(1,11):
    r=i*j
    print(f"{i}*{j}={r}")