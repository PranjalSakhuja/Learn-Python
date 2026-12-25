#pascal triangle using function

def fact(n):
  f=1
  for i in range(1,n+1):
    f=f*i
  return f

x=int(input("Enter a number : "))

for i in range(0,x+1):
  for k in range(0,x-i):
    print(" ",end="")
  for j in range(0,i+1):
    print((fact(i))//(fact(j)*fact(i-j)),end=" ")
  print()