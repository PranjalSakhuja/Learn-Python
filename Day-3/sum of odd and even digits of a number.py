x=int(input("Enter a number : "))
y=x
sum1=sum2=0

while(x>0):
  r=x%10
  x=x//10
  if(r%2==0):
    sum1=sum1+r
  else:
    sum2=sum2+r

print(f"Sum of even and odd digits in {y} are {sum1} and {sum2}")