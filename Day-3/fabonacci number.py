#fabonacci number

x=int(input("Enter a number : "))
a=b=1
c=0
i=0

while(i+2<x):
  c=a+b
  a=b
  b=c
  i=i+1

print(f"{x}th term of fabonacci series is {c}")