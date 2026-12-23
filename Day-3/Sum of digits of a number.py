x=int(input("Enter a number : "))
y=x
s=0

while(x>0):
  r=x%10
  x=x//10
  s=s+r

print(f"Sum of digits of {y} is {s}")