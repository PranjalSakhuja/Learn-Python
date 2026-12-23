x=int(input("Enter a number : "))
y=x
rev=0

while(x>0):
  r=x%10
  x=x//10
  rev=10*rev+r

print(f"Reverse of {y} is {rev}")